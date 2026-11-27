"""Convert a redacted OTLP/JSON trace export into task_metrics JSONL."""

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from evaluation.ai_pm.task_metrics import amount, summarize


def attributes(span):
    result = {}
    for entry in span.get("attributes", []):
        key, value = entry["key"], entry["value"]
        if not key.startswith("pm."):
            continue
        if key in result or len(value) != 1:
            raise ValueError(f"invalid or duplicate attribute: {key}")
        kind, decoded = next(iter(value.items()))
        if kind == "intValue" and type(decoded) in (str, int):
            decoded = int(decoded)
        elif not (
            (kind == "stringValue" and type(decoded) is str)
            or (kind == "boolValue" and type(decoded) is bool)
            or (kind == "doubleValue" and type(decoded) in (int, float))
        ):
            raise ValueError(f"unsupported value for {key}")
        result[key] = decoded
    return result


def span_id(value, size, field):
    if not isinstance(value, str) or not re.fullmatch(rf"[0-9a-fA-F]{{{size}}}", value):
        raise ValueError(f"invalid {field}")
    if int(value, 16) == 0:
        raise ValueError(f"zero {field}")
    return value.lower()


def instant(value):
    if type(value) not in (int, str) or not re.fullmatch(r"[0-9]+", str(value)):
        raise ValueError("timestamp must be an unsigned OTLP nanosecond integer")
    return int(value)


def parse_spans(export):
    spans = {}
    for resource in export["resourceSpans"]:
        for scope in resource["scopeSpans"]:
            for span in scope["spans"]:
                trace = span_id(span["traceId"], 32, "traceId")
                ident = trace, span_id(span["spanId"], 16, "spanId")
                parent = span.get("parentSpanId")
                if ident in spans:
                    raise ValueError(f"duplicate trace/span ID: {ident}")
                ns_start, ns_end = instant(span["startTimeUnixNano"]), instant(span["endTimeUnixNano"])
                if ns_end < ns_start:
                    raise ValueError(f"span ends before it starts: {ident}")
                spans[ident] = {
                    "attributes": attributes(span),
                    "parent": (trace, span_id(parent, 16, "parentSpanId")) if parent else None,
                    "start": ns_start, "end": ns_end,
                }
    return spans


def task_owner(ident, spans):
    """Find the nearest explicit task owner, rejecting inconsistent ancestry."""
    visited = set()
    owner = None
    while ident in spans:
        if ident in visited:
            raise ValueError("span parent cycle")
        visited.add(ident)
        span = spans[ident]
        label = span["attributes"].get("pm.task.id")
        if label is not None:
            if not isinstance(label, str) or not label.strip() or (owner is not None and owner != label):
                raise ValueError("invalid or inconsistent pm.task.id in span hierarchy")
            owner = label
        ident = span["parent"]
    return owner


def convert(export):
    spans = parse_spans(export)
    grouped = defaultdict(dict)
    unlinked = 0
    for ident, span in spans.items():
        owner = task_owner(ident, spans)
        if owner is None:
            unlinked += 1
        else:
            grouped[owner][ident] = span
    rows, diagnostics = [], []
    for owner, group in sorted(grouped.items()):
        roots = [(ident, span) for ident, span in group.items()
                 if span["attributes"].get("pm.task.root") is True]
        if len(roots) != 1:
            raise ValueError(f"{owner}: expected one task root")
        root_id, root = roots[0]
        meta = root["attributes"]
        if type(meta.get("pm.task.success")) is not bool:
            raise ValueError(f"{owner}: task root must contain a supplied success boolean")
        if "pm.cost.amount" in meta:
            raise ValueError(f"{owner}: task root is a summary, use child spans for charges")
        if type(meta.get("pm.cost.complete")) is not bool:
            raise ValueError(f"{owner}: task root must declare cost completeness")
        currency = meta.get("pm.cost.currency", "")
        if not isinstance(currency, str) or not re.fullmatch(r"[A-Z]{3}", currency):
            raise ValueError(f"{owner}: task root requires a three-letter currency")
        count = meta.get("pm.spans.expected")
        if count is not None and (type(count) is not int or count < 1):
            raise ValueError(f"{owner}: pm.spans.expected must be a positive integer")
        gaps = []
        if count is None or count != len(group):
            gaps.append("expected span count absent or unmatched")
        if unlinked:
            gaps.append("export includes spans with no task lineage")
        charges = Decimal(0)
        child_charges = set()
        for ident, span in group.items():
            item = span["attributes"]
            span_ref = "/".join(ident)
            if span is not root and span["parent"] is not None and span["parent"] not in spans:
                gaps.append(f"missing parent: {span_ref}")
            if span["start"] < root["start"] or span["end"] > root["end"]:
                gaps.append(f"outside task interval: {span_ref}")
            if "pm.cost.expected" in item and type(item["pm.cost.expected"]) is not bool:
                raise ValueError(f"{owner}: pm.cost.expected must be a boolean")
            if item.get("pm.cost.expected") is True and "pm.cost.amount" not in item:
                gaps.append(f"missing charge: {span_ref}")
            if "pm.cost.amount" in item:
                if item.get("pm.cost.currency", currency) != currency:
                    raise ValueError(f"{owner}: span currency differs from its task")
                parent = span["parent"]
                while parent in group:
                    if "pm.cost.amount" in group[parent]["attributes"]:
                        raise ValueError(f"{owner}: overlapping ancestor and descendant charges")
                    parent = group[parent]["parent"]
                child_charges.add(ident)
                charges += amount(item["pm.cost.amount"], "span cost")
        if not child_charges:
            gaps.append("no charge records, including no explicit zero charge")
        if not meta["pm.cost.complete"]:
            gaps.append("operator marked cost incomplete")
        rows.append({"task_id": owner, "success": meta["pm.task.success"], "cost": format(charges, "f"),
                     "currency": currency, "cost_basis": "partial" if gaps else "complete",
                     "duration_ms": format(Decimal(root["end"] - root["start"]) / 1_000_000, "f")})
        diagnostics.append({"task_id": owner, "root_span": "/".join(root_id), "span_count": len(group),
                            "charged_spans": len(child_charges),
                            "charge_span_ids": ["/".join(ident) for ident in sorted(child_charges)],
                            "gaps": gaps})
    if not rows:
        raise ValueError("no task roots in export")
    return rows, {"unlinked_spans": unlinked, "tasks": diagnostics,
                  "evidence_basis": "Supplied task result and cost attributes"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--diagnostics", type=Path, required=True)
    args = parser.parse_args()
    try:
        data = args.input.read_bytes()
        report, diagnostics = convert(json.loads(data))
        diagnostics["input_sha256"] = hashlib.sha256(data).hexdigest()
        # Reuse the current calculator's data contract before emitting each task.
        # Currency totals are reported through task_metrics after splitting by currency.
        for currency in {row["currency"] for row in report}:
            summarize((row for row in report if row["currency"] == currency))
        if args.input.resolve() == args.diagnostics.resolve():
            raise ValueError("diagnostics must use a different path from the input")
        with args.diagnostics.open("x", encoding="utf-8") as stream:
            json.dump(diagnostics, stream, indent=2)
            stream.write("\n")
        for row in report:
            print(json.dumps(row))
    except (AttributeError, KeyError, OSError, TypeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
