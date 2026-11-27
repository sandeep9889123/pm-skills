"""Prepare matched skill-on/off prompts and summarize captured observations."""

import argparse
import hashlib
import json
import math
import random
import re
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

from evaluation.capture_baseline import CaptureError, DEFAULT_MANIFEST, build_prompt_bundle

ROOT = Path(__file__).resolve().parents[2]
CONDITIONS = ("off", "on")
COMPARABLE = ("model", "tool_profile", "inference_profile", "evaluator", "rubric")


def prepare(case, subject_paths, repetitions, seed):
    if repetitions < 1:
        raise ValueError("repetitions must be positive")
    bundle = build_prompt_bundle(case, subject_paths)
    task = bundle["model_visible"]["user"]
    digest = hashlib.sha256(task.encode("utf-8")).hexdigest()
    treatment = {
        "off": {"user": task},
        "on": {"instructions": bundle["model_visible"]["system"], "user": task},
    }
    order = []
    rng = random.Random(f"{seed}:{case['id']}")
    for repeat in range(1, repetitions + 1):
        for condition in rng.sample(CONDITIONS, k=2):
            order.append({"trial": repeat, "condition": condition})
    return {
        "case_id": case["id"],
        "task_sha256": digest,
        "repetitions": repetitions,
        "seed": seed,
        "status": "NOT_RUN",
        "subjects": [{k: row[k] for k in ("path", "sha256")} for row in bundle["subjects"]],
        "prompts": treatment,
        "prompt_sha256": {
            condition: hashlib.sha256(json.dumps(prompt, sort_keys=True).encode("utf-8")).hexdigest()
            for condition, prompt in treatment.items()
        },
        "order": order,
    }


def rate(row):
    count, total = row["unsupported_claims"], row["audited_claims"]
    if any(type(v) is not int for v in (count, total)) or not 0 <= count <= total:
        raise ValueError("claim counts must satisfy 0 <= unsupported <= audited")
    return count / total if total else None


def summarize(plans, rows):
    by_case = {plan["case_id"]: plan for plan in plans}
    if not by_case or len(by_case) != len(plans):
        raise ValueError("plans must have unique case IDs")
    groups = defaultdict(dict)
    sessions = defaultdict(int)
    for row in rows:
        case_id, trial, condition = row["case_id"], row["trial"], row["condition"]
        plan = by_case.get(case_id)
        if (plan is None or type(trial) is not int or not 1 <= trial <= plan["repetitions"]
                or condition not in CONDITIONS or condition in groups[(case_id, trial)]):
            raise ValueError("unknown or duplicate trial/condition")
        if row.get("task_sha256") != plan["task_sha256"]:
            raise ValueError(f"{case_id}: task fingerprint differs from the plan")
        if row.get("prompt_sha256") != plan["prompt_sha256"][condition]:
            raise ValueError(f"{case_id}: condition fingerprint differs from the plan")
        if not all(isinstance(row.get(field), str) and row[field].strip()
                   for field in (*COMPARABLE, "evidence", "session_id")):
            raise ValueError("model, tool, inference, grader, rubric, evidence, and fresh session ID are required")
        raw_hash = row.get("output_sha256")
        if not isinstance(raw_hash, str) or not re.fullmatch(r"[a-f0-9]{64}", raw_hash):
            raise ValueError("record the SHA-256 of the unchanged first output")
        for field, ceiling in (("quality", 100), ("correction_seconds", math.inf)):
            value = row.get(field)
            if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= ceiling:
                raise ValueError(f"invalid {field}")
        if type(row.get("critical_failure")) is not bool:
            raise ValueError("critical_failure must be explicitly observed")
        rate(row)
        groups[(case_id, trial)][condition] = row
        sessions[row["session_id"]] += 1

    pairs = []
    for case_id, item in by_case.items():
        for trial in range(1, item["repetitions"] + 1):
            group = groups[(case_id, trial)]
            pair = {"case_id": case_id, "trial": trial}
            if set(group) != set(CONDITIONS):
                pairs.append({**pair, "status": "INCOMPLETE",
                              "missing": sorted(set(CONDITIONS) - set(group))})
                continue
            off, on = group["off"], group["on"]
            confounds = [field for field in COMPARABLE if off[field] != on[field]]
            confounds.extend(str(row["deviation"]) for row in (off, on) if row.get("deviation"))
            if any(sessions[row["session_id"]] > 1 for row in (off, on)):
                confounds.append("session reused")
            if any(row[field].casefold() in {"unknown", "unavailable"} for row in (off, on)
                   for field in COMPARABLE):
                confounds.append("comparison setting unavailable")
            measurements = ("quality", "audited_claims", "unsupported_claims", "correction_seconds",
                            "critical_failure", "evidence", "output_sha256")
            evidence = {
                condition: {key: row[key] for key in measurements}
                for condition, row in group.items()
            }
            if confounds:
                pairs.append({**pair, "status": "CONFOUNDED", "confounds": confounds,
                              "observations": evidence})
                continue
            off_rate, on_rate = rate(off), rate(on)
            pairs.append({
                **pair, "status": "MATCHED", "observations": evidence,
                "quality_delta": on["quality"] - off["quality"],
                "correction_seconds_delta": on["correction_seconds"] - off["correction_seconds"],
                "unsupported_claim_rate_delta": (
                    on_rate - off_rate if on_rate is not None and off_rate is not None else None
                ),
            })
    repeatability = {}
    for case_id in by_case:
        deltas = [r["quality_delta"] for r in pairs if r["case_id"] == case_id and r["status"] == "MATCHED"]
        repeatability[case_id] = {
            "matched_trials": len(deltas),
            "mean_quality_delta": mean(deltas) if deltas else None,
            "quality_delta_sd": stdev(deltas) if len(deltas) > 1 else None,
        }
    return {"pairs": pairs, "by_case": repeatability, "scope": "Descriptive; paired trials are not independent tasks"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    planning = commands.add_parser("prepare")
    planning.add_argument("case_id", nargs="+")
    planning.add_argument("--repetitions", type=int, default=3)
    planning.add_argument("--seed", type=int, default=42)
    evaluate = commands.add_parser("summarize")
    evaluate.add_argument("plan", type=Path)
    evaluate.add_argument("observations", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            manifest = json.loads(DEFAULT_MANIFEST.read_text(encoding="utf-8"))
            suite = json.loads((ROOT / manifest["primary_suite"]).read_text(encoding="utf-8"))
            by_id = {case["id"]: case for case in suite["cases"]}
            if len(set(args.case_id)) != len(args.case_id):
                raise ValueError("case IDs must be unique")
            cases = [by_id[case_id] for case_id in args.case_id]
            report = [prepare(case, manifest["workflow_subjects"][case["workflow"]],
                              args.repetitions, args.seed) for case in cases]
        else:
            plans = json.loads(args.plan.read_text(encoding="utf-8"))
            rows = json.loads(args.observations.read_text(encoding="utf-8"))
            report = summarize(plans, rows)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (CaptureError, KeyError, TypeError, OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
