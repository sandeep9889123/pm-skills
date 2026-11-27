"""Regression coverage for the optional evidence paths."""

import copy
import json
import unittest
from pathlib import Path

from evaluation.ai_pm import (
    feedback_intake,
    host_smoke,
    otel_tasks,
    promptfoo_adapter,
    rag_reference,
    skill_effects,
    task_metrics,
    technology_register,
)

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "evaluation/ai_pm/fixtures"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


class HostSmokeTests(unittest.TestCase):
    def test_pass_fail_blocked_and_unrun_stay_distinct(self):
        common = dict(tested_on="2026-11-27", installed_revision="fixture-rev", evidence="fixture://activation")
        observations = [
            dict(common, host="claude", scenario="positive", verification="host_diagnostic",
                 skill_loaded=True, rag_reference_observed=True),
            dict(common, host="claude", scenario="negative", verification="operator_observed",
                 skill_loaded=True, rag_reference_observed=False),
            dict(common, host="chatgpt", scenario="positive", verification="unavailable"),
        ]
        rows = host_smoke.assess(observations)["rows"]
        self.assertEqual([row["status"] for row in rows],
                         ["PASS", "FAIL", "BLOCKED", "NOT_RUN", "NOT_RUN", "NOT_RUN"])

    def test_different_revisions_cannot_be_matched(self):
        rows = [
            dict(host="codex", scenario=scenario, verification="host_diagnostic",
                 installed_revision=scenario, tested_on="2026-11-27", evidence="fixture://test",
                 skill_loaded=False, rag_reference_observed=False)
            for scenario in host_smoke.SCENARIOS
        ]
        with self.assertRaisesRegex(ValueError, "same installed revision"):
            host_smoke.assess(rows)


class PairTests(unittest.TestCase):
    def setUp(self):
        manifest = read(ROOT / "evaluation/benchmark_manifest.json")
        case = read(ROOT / manifest["primary_suite"])["cases"][0]
        self.plan = skill_effects.prepare(case, manifest["workflow_subjects"][case["workflow"]], 2, 42)

    def row(self, condition, trial=1, **values):
        row = dict(case_id=self.plan["case_id"], trial=trial, condition=condition, model="model-v1",
                   tool_profile="none", inference_profile="frozen", evaluator="reviewer-a", rubric="wave7",
                   session_id=f"{condition}-{trial}", task_sha256=self.plan["task_sha256"],
                   prompt_sha256=self.plan["prompt_sha256"][condition], quality=80,
                   audited_claims=4, unsupported_claims=1, correction_seconds=60,
                   output_sha256="a" * 64, critical_failure=False, evidence="fixture://first-response")
        return {**row, **values}

    def test_plan_only_varies_workflow_instructions(self):
        prompts = self.plan["prompts"]
        self.assertEqual(prompts["off"]["user"], prompts["on"]["user"])
        self.assertNotIn("instructions", prompts["off"])
        self.assertTrue(prompts["on"]["instructions"])
        self.assertNotEqual(self.plan["prompt_sha256"]["off"], self.plan["prompt_sha256"]["on"])
        self.assertEqual(self.plan["status"], "NOT_RUN")

    def test_pair_deltas_and_missing_slots(self):
        result = skill_effects.summarize([self.plan], [
            self.row("off"), self.row("on", quality=90, correction_seconds=40, unsupported_claims=0)
        ])
        matched, incomplete = result["pairs"]
        self.assertEqual((matched["quality_delta"], matched["correction_seconds_delta"],
                          matched["unsupported_claim_rate_delta"]), (10, -20, -0.25))
        self.assertEqual(incomplete["status"], "INCOMPLETE")

    def test_mismatched_tools_and_reused_sessions_are_confounders(self):
        rows = [self.row("off"), self.row("on", tool_profile="browsing"),
                self.row("off", trial=2, session_id="off-1"), self.row("on", trial=2)]
        pairs = skill_effects.summarize([self.plan], rows)["pairs"]
        self.assertEqual(pairs[0]["confounds"], ["tool_profile", "session reused"])
        self.assertEqual(pairs[1]["confounds"], ["session reused"])

    def test_bad_condition_fingerprint_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "condition fingerprint"):
            skill_effects.summarize([self.plan], [self.row("off", prompt_sha256="wrong")])


class RagAndPromptfooTests(unittest.TestCase):
    def setUp(self):
        self.fixture = read(FIXTURES / "rag_reference.json")
        self.report = rag_reference.run(self.fixture)

    def test_fixture_cases_link_to_existing_spec_and_keep_restricted_metadata_out(self):
        cases = read(ROOT / "evaluation/prototype_os/rag_cases.json")
        existing = {row["id"] for row in cases["cases"]}
        self.assertEqual(cases["status"], "NOT_RUN")
        self.assertTrue(all(row["mapped_spec_case"] in existing for row in self.report["results"]))
        self.assertTrue(all(row["status"] == "PASS" for row in self.report["results"]))
        for row in self.report["results"][1:]:
            self.assertEqual(row["actual"]["citations"], [])
            self.assertNotIn("quote", row["actual"])
        granted = rag_reference.retrieve(self.fixture["documents"], "Restricted personnel policy",
                                         "alpha", ["hr"])
        self.assertEqual(granted["citations"][0]["document_id"], "DOC-PERSONNEL")

    def test_config_computes_fixture_output_independently_of_expected(self):
        self.fixture["cases"][0]["expected"]["quote"] = "deliberately incorrect expected quote"
        report = rag_reference.run(self.fixture)
        config = promptfoo_adapter.make_config(report)
        case = config["tests"][0]
        self.assertNotEqual(case["vars"]["fixture_output"], case["assert"][0]["value"])
        self.assertEqual(case["assert"][0]["type"], "equals")

    def test_reconciliation_distinguishes_assertion_error_and_missing(self):
        self.fixture["cases"][0]["expected"]["quote"] = "deliberately incorrect expected quote"
        report = rag_reference.run(self.fixture)
        cases = report["results"]
        exported = {
            "results": {"results": [{
                "testCase": {"vars": {"case_id": case["case_id"]}},
                "success": case["status"] == "PASS",
                "failureReason": 0 if case["status"] == "PASS" else 1,
            } for case in cases]}
        }
        rows = exported["results"]["results"]
        rows[0]["error"] = "assertion expected different output"
        self.assertTrue(promptfoo_adapter.reconcile(report, exported)["all_match"])
        rows[0]["failureReason"] = 2
        rows.pop()
        result = promptfoo_adapter.reconcile(report, exported)
        self.assertEqual(result["cases"][0]["status"], "MISMATCH")
        self.assertTrue(result["cases"][0]["execution_error"])
        self.assertEqual(result["cases"][-1]["status"], "MISSING")


class TraceTests(unittest.TestCase):
    def setUp(self):
        self.export = read(FIXTURES / "trace_tasks.json")
        self.spans = self.export["resourceSpans"][0]["scopeSpans"][0]["spans"]

    def test_retry_and_review_cost_flow_into_current_calculator(self):
        rows, details = otel_tasks.convert(self.export)
        self.assertEqual(rows[0]["cost"], "0.35")
        self.assertEqual(rows[0]["duration_ms"], "200")
        self.assertEqual(details["tasks"][0]["charged_spans"], 3)
        self.assertEqual(task_metrics.summarize(rows, provenance="synthetic")
                         ["complete_cost_per_successful_task"], "0.35")

    def test_missing_charge_marks_partial_even_when_root_attests_complete(self):
        self.spans[1]["attributes"].pop()
        rows, details = otel_tasks.convert(self.export)
        self.assertEqual(rows[0]["cost_basis"], "partial")
        self.assertTrue(any(gap.startswith("missing charge") for gap in details["tasks"][0]["gaps"]))
        self.assertIsNone(task_metrics.summarize(rows)["complete_cost_per_successful_task"])

    def test_nested_charges_cannot_be_double_counted(self):
        self.spans[2]["parentSpanId"] = self.spans[1]["spanId"]
        with self.assertRaisesRegex(ValueError, "overlapping"):
            otel_tasks.convert(self.export)

    def test_duplicate_spans_and_broken_cycles_are_rejected(self):
        duplicate = copy.deepcopy(self.export)
        duplicate["resourceSpans"][0]["scopeSpans"][0]["spans"].append(self.spans[0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            otel_tasks.convert(duplicate)
        self.spans[0]["parentSpanId"] = self.spans[1]["spanId"]
        with self.assertRaisesRegex(ValueError, "cycle"):
            otel_tasks.convert(self.export)


class IntakeAndDiscoveryTests(unittest.TestCase):
    def test_feedback_keeps_all_evidence_with_exact_groups(self):
        rows = [
            {"source": "ticket", "source_id": "1", "text": "Export slow", "segment": "A",
             "evidence": "fixture://first", "themes": ["Latency"]},
            {"source": "interview", "source_id": "1", "text": "EXPORT  slow", "segment": "A",
             "evidence": "fixture://second", "themes": "Latency|Latency"},
            {"source": "ticket", "source_id": "2", "text": "Export slow", "segment": "B",
             "evidence": "fixture://third", "themes": "Latency"},
        ]
        result = feedback_intake.intake(rows)
        theme = result["themes"][0]
        self.assertEqual((theme["raw_count"], theme["exact_text_segment_groups"]), (3, 2))
        self.assertEqual(len(theme["evidence"]), 3)
        self.assertEqual(result["occurrences"][1]["possible_exact_duplicate_of"], 1)
        self.assertNotIn("text", result["occurrences"][0])

    def test_register_preserves_gates_and_recalculates_scores(self):
        fixture = read(FIXTURES / "technology_register.json")
        result = technology_register.score_register(fixture)["candidates"]
        self.assertEqual([row["score"] for row in result], ["94", "89"])
        fixture["candidates"][0]["eligibility"] = "excluded"
        result = technology_register.score_register(fixture)["candidates"]
        self.assertEqual([row["documentary_rank"] for row in result], [None, 1])

    def test_registry_publish_date_needs_matching_channel_fact(self):
        fixture = read(FIXTURES / "technology_register.json")
        fixture["candidates"][0]["release_channel"] = "different component"
        with self.assertRaisesRegex(ValueError, "linked FACT"):
            technology_register.score_register(fixture)


if __name__ == "__main__":
    unittest.main()
