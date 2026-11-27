# Optional AI PM evidence extensions

These repository-level tools complement the portable skills and existing evidence contracts. The Python commands use the standard library. Run them from the repository root. Examples use local synthetic fixtures. Captured runtime observations, operator attestations, and fixture results have different evidence scopes.

| Addition | Entry point |
| --- | --- |
| Native host activation smoke | `evaluation.ai_pm.host_smoke` |
| Paired skill effect | `evaluation.ai_pm.skill_effects` |
| Local extractive retrieval reference | `evaluation.ai_pm.rag_reference` |
| Optional Promptfoo parity check | `evaluation.ai_pm.promptfoo_adapter` |
| Redacted trace and cost import | `evaluation.ai_pm.otel_tasks` plus the existing calculator |
| Feedback evidence intake | `evaluation.ai_pm.feedback_intake` |
| Technology discovery register | `evaluation.ai_pm.technology_register` |
| Local interaction evidence | `evaluation/ai_pm/interaction_evidence.cjs` |

## Installed-host smoke tests

```sh
python3 -m evaluation.ai_pm.host_smoke
python3 -m evaluation.ai_pm.host_smoke host-observations.json
```

The first command emits the positive and negative cases for Claude, ChatGPT and Codex. Run each on the recorded installed revision in a fresh session. Observe activation and reference use with a host diagnostic or an operator-observable trace. Use `BLOCKED` when only the model's self-report is available.

Each observation has `host`, `scenario`, `tested_on` (ISO date), `installed_revision`, `verification` (`host_diagnostic`, `operator_observed`, or `unavailable`), and `evidence`. For an observed case include boolean `skill_loaded` and `rag_reference_observed`. For unavailable verification supply the blocking reason in `evidence`. Pending rows stay `NOT_RUN` and a recorded non-matching outcome becomes `FAIL`.

## Paired skill-on/off comparison

```sh
python3 -m evaluation.ai_pm.skill_effects prepare W7_MR_ZERO_RESULT_BASE --repetitions 3 > skill-plan.json
python3 -m evaluation.ai_pm.skill_effects summarize skill-plan.json pair-observations.json
```

The plan uses existing Wave 7 case prompts and the current workflow subject map. Copy the relevant prompt into a fresh session for each planned condition in the recorded order. The on condition loads the frozen workflow bundle. Both conditions share the same user task. Keep tool availability, model/inference settings and context constant. Save the unchanged first response, assess it with the existing rubric, and keep version or condition labels away from the reviewer where practical.

The observation file is a JSON array. Every row records `case_id`, `trial`, `condition` (`on` or `off`), `task_sha256`, the matching condition's `prompt_sha256` from the plan, the raw `output_sha256`, a unique `session_id`, `model`, `tool_profile`, `inference_profile`, `evaluator`, `rubric`, `quality` (0 to 100), `unsupported_claims`, `audited_claims`, `correction_seconds`, boolean `critical_failure`, and an `evidence` reference. Use `deviation` for a known confound such as different tool access. Use `unknown` for materially unavailable comparison settings. The tool validates supplied metadata and preserves unmatched and confounded trials. It reports descriptive on-minus-off changes and per-case variability. Qualified Wave 7 status still uses the existing full benchmark.

## Local RAG reference and optional Promptfoo parity

```sh
python3 -m evaluation.ai_pm.rag_reference
python3 -m evaluation.ai_pm.promptfoo_adapter prepare promptfoo-fixture
```

The local reference uses deterministic keyword matching, pre-retrieval tenant/role filtering and an extractive answer with document ID and revision. Five synthetic cases map to selected existing RAG scenarios. The run uses a small fixed corpus and exercises answer, abstention, access and empty-index behavior. The existing 15-case RAG specification and 51 Prototype OS scenario records retain their historical statuses. Model, semantic retrieval and application behavior are outside this fixture's scope.

The optional parity check uses an existing reviewed Promptfoo 0.126.0 installation.

```sh
(cd promptfoo-fixture && PROMPTFOO_DISABLE_TELEMETRY=1 PROMPTFOO_DISABLE_UPDATE=1 promptfoo eval -c promptfooconfig.json --no-cache --output results.json)
python3 -m evaluation.ai_pm.promptfoo_adapter reconcile promptfoo-fixture/results.json
```

The generated config uses exact equality and the bundled recorded-answer provider. Only synthetic inputs are used in this example. The provider makes zero model or network calls. Promptfoo itself runs as a separate optional process. Use isolated egress for strictly offline execution. Reconciliation compares one verdict per fixture and keeps missing rows and execution errors visible. [Provider format](https://www.promptfoo.dev/docs/providers/custom-api/) · [Output format](https://www.promptfoo.dev/docs/configuration/outputs/) · [Offline considerations](https://www.promptfoo.dev/docs/faq/)

## Trace and cost import

```sh
python3 -m evaluation.ai_pm.otel_tasks evaluation/ai_pm/fixtures/trace_tasks.json --diagnostics trace-gaps.json > trace-tasks.jsonl
python3 evaluation/ai_pm/task_metrics.py trace-tasks.jsonl --provenance synthetic
```

Use redacted OTLP/JSON with `resourceSpans[].scopeSpans[].spans[]`. A span can inherit a task ID through parent linkage or provide `pm.task.id` explicitly. Each task has one `pm.task.root=true` span with a supplied boolean `pm.task.success`, explicit `pm.cost.currency`, declared `pm.cost.complete`, and expected observed span count `pm.spans.expected` including the root. Child span charges use `pm.cost.amount`. Chargeable spans can declare `pm.cost.expected=true` to identify missing charges. Mark zero charges explicitly. Charge records are nonoverlapping, including retries and review charges. Ancestor and descendant charges in the same trace would overlap and are rejected.

Task duration uses the root's wall-clock interval. Unknown span counts, missing charge evidence and lineage gaps keep cost partial. The resulting records use the existing `task_metrics.py` schema. Split mixed currencies before using the calculator. Product or provider exports need an explicit mapping to this small profile. [OTLP format](https://opentelemetry.io/docs/specs/otlp/)

## Feedback intake

```sh
python3 -m evaluation.ai_pm.feedback_intake evaluation/ai_pm/fixtures/feedback.csv
```

Provide CSV or JSONL from a reviewed export. Required fields are `source`, `source_id`, `segment`, `text` and `evidence`. Optional `themes` are human-supplied labels, entered as pipe-delimited CSV text or a JSON array. Source ID plus source identifies an occurrence. The report keeps all source references and counts groups by case-folded, whitespace-normalized exact content within a segment. Exact text matches are possible duplicates and distinct respondent counts require separate identity evidence. Results can accompany the existing sentiment analysis or feature-request workflow.

## Technology discovery evidence register

```sh
python3 -m evaluation.ai_pm.technology_register evaluation/ai_pm/fixtures/technology_register.json
```

Use a snapshot date, search queries, sources with locators, candidate IDs, claim IDs and the seven 1–5 ratings from the technology research. Dated releases are linked to a documented claim for the same artifact and channel. Indexing freshness and publication dates have separate meanings. Documentary scores are calculated from recorded weights. Keep `review_required` when cost, permission, deployment, or license eligibility is unresolved. Excluded rows retain their score and have no rank. The script verifies link integrity and arithmetic over the supplied evidence.

## Prototype interaction evidence

```sh
node evaluation/ai_pm/interaction_evidence.cjs new-evidence-directory
```

The optional runner uses an existing Playwright and Chromium installation. Set `PM_SKILLS_CHROMIUM_PATH` if using a system executable. It opens the included local prototype and records the lookup, unavailable state and keyboard recovery with screenshots and a JSON report. An unavailable browser produces a `BLOCKED` report. An optional second argument is a JSON file with an authorized Figma design reference containing `url`, `node_id` and `revision`. That reference appears in the report as supplied design context. [Playwright browser setup](https://playwright.dev/docs/browsers)
