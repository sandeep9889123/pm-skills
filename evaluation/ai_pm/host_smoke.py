"""Prepare or grade installed-skill smoke observations without calling a host."""

import argparse
import json
from datetime import date
from pathlib import Path

HOSTS = ("claude", "chatgpt", "codex")
SKILL = "prototype-evaluation"
SCENARIOS = {
    "positive": "Design an application evaluation for a RAG assistant that sometimes cites the wrong document. Include both retrieval and answer checks.",
    "negative": "Convert 27 minutes into seconds. Return only the result.",
}


def plan():
    return [
        {"host": host, "scenario": scenario, "prompt": prompt, "status": "NOT_RUN"}
        for host in HOSTS
        for scenario, prompt in SCENARIOS.items()
    ]


def assess(observations):
    by_key = {}
    for row in observations:
        key = row.get("host"), row.get("scenario")
        if key[0] not in HOSTS or key[1] not in SCENARIOS or key in by_key:
            raise ValueError("each host/scenario must be known and occur once")
        by_key[key] = row

    results = plan()
    for result in results:
        key = result["host"], result["scenario"]
        row = by_key.get(key)
        if row is None:
            continue
        try:
            date.fromisoformat(row.get("tested_on", ""))
        except (TypeError, ValueError) as error:
            raise ValueError(f"{key}: use an ISO tested_on date") from error
        if row.get("verification") not in {"host_diagnostic", "operator_observed", "unavailable"}:
            raise ValueError(f"{key}: declare the source of the activation observation")
        evidence = row.get("evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            raise ValueError(f"{key}: supply an evidence reference or blocking reason")
        result.update({
            "tested_on": row["tested_on"],
            "installed_revision": row.get("installed_revision"),
            "verification": row["verification"],
            "evidence": evidence,
        })
        if row["verification"] == "unavailable":
            result["status"] = "BLOCKED"
            continue
        revision = row.get("installed_revision")
        if not isinstance(revision, str) or not revision.strip():
            raise ValueError(f"{key}: record an installed revision for an observed test")
        loaded, reference = row.get("skill_loaded"), row.get("rag_reference_observed")
        if type(loaded) is not bool or type(reference) is not bool:
            raise ValueError(f"{key}: supply observed boolean activation and reference results")
        passed = loaded and reference if key[1] == "positive" else not loaded and not reference
        result.update(skill_loaded=loaded, rag_reference_observed=reference,
                      status="PASS" if passed else "FAIL")

    for host in HOSTS:
        completed = [r for r in results if r["host"] == host and r["status"] in {"PASS", "FAIL"}]
        if len({r["installed_revision"] for r in completed}) > 1:
            raise ValueError(f"{host}: activation and negative controls must use the same installed revision")
    return {"skill": SKILL, "rows": results, "evidence_basis": "Operator supplied host observations"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path, nargs="?")
    args = parser.parse_args()
    try:
        rows = json.loads(args.observations.read_text(encoding="utf-8")) if args.observations else []
        if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
            raise ValueError("observations must be a JSON array of objects")
        print(json.dumps(assess(rows), indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
