"""Generate a Promptfoo test config and reconcile exported fixture verdicts."""

import argparse
import json
import shutil
from pathlib import Path

from evaluation.ai_pm.rag_reference import FIXTURE, run

PROVIDER = Path(__file__).with_name("promptfoo_recorded_provider.cjs")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def make_config(report):
    return {
        "description": "PM Skills synthetic RAG regression fixture",
        "prompts": ["Reference case {{case_id}}"],
        "providers": ["file://promptfoo_recorded_provider.cjs"],
        "tests": [
            {"vars": {"case_id": row["case_id"], "fixture_output": canonical(row["actual"])},
             "assert": [{"type": "equals", "value": canonical(row["expected"])}]}
            for row in report["results"]
        ],
    }


def reconcile(report, export):
    expected = {row["case_id"]: row["status"] == "PASS" for row in report["results"]}
    observed = {}
    for row in export["results"]["results"]:
        case_id = row["testCase"]["vars"]["case_id"]
        if case_id not in expected or case_id in observed:
            raise ValueError("unexpected or duplicate case in Promptfoo export")
        verdict, reason = row.get("success"), row.get("failureReason")
        if type(verdict) is not bool or type(reason) is not int or reason not in {0, 1, 2}:
            raise ValueError("export needs a boolean verdict and a supported Promptfoo failureReason")
        # Promptfoo 0.126.0 reserves 1 for failed assertions and 2 for execution errors.
        classified = (verdict and reason == 0) or (not verdict and reason == 1)
        observed[case_id] = {"verdict": verdict, "execution_error": not classified}
    cases = []
    for ident, verdict in expected.items():
        row = observed.get(ident)
        match = row is not None and not row["execution_error"] and row["verdict"] == verdict
        cases.append({"case_id": ident, "native_pass": verdict,
                      "promptfoo_pass": row["verdict"] if row is not None else None,
                      "execution_error": row["execution_error"] if row is not None else None,
                      "status": "MATCH" if match else "MISMATCH" if row is not None else "MISSING"})
    return {"scope": "Recorded synthetic answers, exact equality checks", "cases": cases,
            "all_match": all(row["status"] == "MATCH" for row in cases)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, default=FIXTURE)
    commands = parser.add_subparsers(dest="command", required=True)
    make = commands.add_parser("prepare")
    make.add_argument("new_directory", type=Path)
    check = commands.add_parser("reconcile")
    check.add_argument("export", type=Path)
    args = parser.parse_args()
    try:
        report = run(json.loads(args.fixture.read_text(encoding="utf-8")))
        if args.command == "prepare":
            args.new_directory.mkdir()
            config = args.new_directory / "promptfooconfig.json"
            config.write_text(json.dumps(make_config(report), indent=2) + "\n", encoding="utf-8")
            shutil.copyfile(PROVIDER, args.new_directory / PROVIDER.name)
            print(config)
        else:
            export = json.loads(args.export.read_text(encoding="utf-8"))
            result = reconcile(report, export)
            print(json.dumps(result, indent=2))
            raise SystemExit(int(not result["all_match"]))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
