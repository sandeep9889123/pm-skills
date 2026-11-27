"""Validate a dated technology evidence register and recompute documentary scores."""

import argparse
import json
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit

from evaluation.ai_pm.task_metrics import amount

FACTORS = ("relevance", "impact", "evidence", "ease", "maintenance", "portability", "recency")
STATES = {"FACT", "INFERENCE", "ASSUMPTION", "ESTIMATE", "UNKNOWN", "STALE"}


def by_id(rows, kind):
    result = {}
    for row in rows:
        ident = row.get("id")
        if not isinstance(ident, str) or not ident.strip() or ident in result:
            raise ValueError(f"{kind}: IDs must be unique, nonempty strings")
        result[ident] = row
    return result


def date_on_or_before(value, snapshot, field):
    if not isinstance(value, str) or date.fromisoformat(value) > snapshot:
        raise ValueError(f"{field}: date must be on or before the snapshot")


def score_register(register):
    snapshot = date.fromisoformat(register["as_of"])
    weights = register["weights"]
    if set(weights) != set(FACTORS):
        raise ValueError("supply all seven weights")
    weights = {name: amount(weights[name], name) for name in FACTORS}
    if sum(weights.values()) != Decimal(100):
        raise ValueError("weights must sum to 100 percentage points")

    sources = by_id(register["sources"], "source")
    claims = by_id(register["claims"], "claim")
    candidates = by_id(register["candidates"], "candidate")
    queries = register["queries"]
    if not isinstance(queries, list) or not queries or not all(isinstance(q, str) and q.strip() for q in queries):
        raise ValueError("record the search queries")
    for row in sources.values():
        url = urlsplit(row["url"])
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            raise ValueError("sources must use absolute HTTPS URLs without credentials")
        date_on_or_before(row["accessed_on"], snapshot, "accessed_on")
        if not row.get("locator"):
            raise ValueError("sources need a location within the page or record")
    for row in claims.values():
        refs = row["source_ids"]
        state = row["state"]
        if row["candidate_id"] not in candidates or state not in STATES or not row.get("claim"):
            raise ValueError("claims need a candidate, text and recognized evidence state")
        if not isinstance(refs, list) or any(ref not in sources for ref in refs):
            raise ValueError("claim contains an invalid source reference")
        if state == "FACT" and not refs:
            raise ValueError("FACT needs a source reference")
        if state == "ESTIMATE" and not row.get("method"):
            raise ValueError("ESTIMATE needs a method")

    assessed = []
    for ident, row in candidates.items():
        ratings = row["ratings"]
        if set(ratings) != set(FACTORS) or any(type(v) is not int or not 1 <= v <= 5 for v in ratings.values()):
            raise ValueError(f"{ident}: seven integer ratings from 1 to 5 required")
        if not all(row.get(key) for key in ("name", "license_scope", "rating_rationale", "release_channel")):
            raise ValueError(f"{ident}: license scope, release channel, name and rationale are required")
        if row["eligibility"] not in {"cleared", "review_required", "excluded"}:
            raise ValueError(f"{ident}: invalid eligibility")
        linked = [r for r in claims.values() if r["candidate_id"] == ident]
        if not linked:
            raise ValueError(f"{ident}: missing claims")
        if row.get("release_on"):
            date_on_or_before(row["release_on"], snapshot, "release_on")
            event = claims.get(row.get("release_claim_id"))
            if (event is None or event["candidate_id"] != ident or event["state"] != "FACT"
                    or event.get("event_on") != row["release_on"]
                    or event.get("release_channel") != row["release_channel"]):
                raise ValueError(f"{ident}: a dated release requires a linked FACT for that date and channel")
        score = sum(weights[k] * ratings[k] / 5 for k in FACTORS)
        assessed.append((score, ident, row, [r["id"] for r in linked]))

    rank = None
    previous_score = None
    ranked_count = 0
    outputs = []
    for score, ident, row, refs in sorted(assessed, key=lambda x: (-x[0], x[1])):
        if row["eligibility"] == "excluded":
            analytic_rank = None
        else:
            ranked_count += 1
            if previous_score != score:
                rank = ranked_count
                previous_score = score
            analytic_rank = rank
        outputs.append({**row, "id": ident, "score": format(score, "f"),
                        "documentary_rank": analytic_rank, "claim_ids": refs})
    return {**register, "candidates": outputs, "verification": "Link and arithmetic checks only"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        register = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(score_register(register), indent=2, allow_nan=False))
    except (AttributeError, InvalidOperation, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
