# Changelog

## v2.4.1 - 2026-11-30

### Installability on Claude on the web, the desktop app and Cowork

- Fix `pm-strategy-consulting` not installing from **Customize > Plugins** on claude.ai, the Claude desktop app and Cowork. Its manifest now uses only the seven fields the other 13 installable plugins use (`name`, `version`, `description`, `author`, `homepage`, `license`, `keywords`); `displayName`, `repository`, `metadata` and `userConfig` were removed. Contributor credit (Claude, Anthropic) moves to the manifest description, README and changelog.
- The `consulting-public-data` MCP connector is now opt-in: the plugin no longer ships an auto-loaded `.mcp.json` or a `${user_config.*}` reference. Install it with one `claude mcp add` command, the desktop app's developer settings, Codex `config.toml` or any MCP client, using `connectors/mcp-servers.example.json`. SEC contact comes from `PM_SKILLS_SEC_CONTACT` or `SEC_USER_AGENT`.
- Add `scripts/build_plugin_zips.py`, which packages each plugin as its own upload-ready `.zip` (one `.claude-plugin/plugin.json` inside a single top-level folder, no caches), and attach those zips to every GitHub Release from the release workflow. GitHub's whole-repository ZIP holds all 14 plugins and cannot be uploaded as a plugin.
- Add install and troubleshooting steps for claude.ai, the desktop app and Cowork (marketplace **Check for updates**, single-plugin zip upload, `.zip` rather than `.plugin`) to the plugin README, `docs/UPDATING.md` and `docs/USING_WITH_LLMS.md`.
- Add `tests/test_plugin_installability.py`, enforcing the installable shape for all 14 plugins: common manifest fields only, no top-level `bin/`, no auto-loaded `.mcp.json` or `userConfig`, and valid single-plugin zips.

## v2.4.0 - 2026-11-29

### Strategy Consulting (MBB Toolkit)

- Add the 14th plugin, `pm-strategy-consulting`, with 36 skills and 7 chained workflows, bringing the repository to 141 skills and 67 workflows. Authored by Sandeep Kumar M, with Claude (Anthropic) as contributor.
- Skills cover the full consulting arc. Diagnose: problem-framer, situation-assessor, hypothesis-builder, issue-tree-architect, engagement-scoper, fact-base-builder, expert-call-guide, benchmark-analyzer. Analyze: market-sizer, profit-pool-mapper, competitor-war-gamer, customer-segmenter, scenario-planner, value-chain-analyzer, commercial-due-diligence, operational-diagnostic. Decide: strategic-options-grid, pricing-strategist, business-case-builder, portfolio-reviewer, market-entry-strategist, synergy-modeler. Execute: operating-model-designer, initiative-prioritizer, transformation-roadmapper, kpi-architect, org-design-architect, cost-transformation-planner, pmi-planner, change-adoption-planner, steerco-pack-builder. Communicate: pyramid-story-builder, decision-memo-writer, hostile-qa-simulator, executive-deck-packager, exhibit-designer.
- Workflows: `/scope-engagement`, `/diagnose-business`, `/strategy-sprint`, `/deal-diligence`, `/plan-transformation`, `/build-storyline`, `/prep-steerco`, each with a plain-language equivalent for non-Claude runtimes.
- Twelve skills wrap deeper procedures in sibling plugins (market-sizing, pricing, the business-case engine, segmentation, metrics, prioritisation, competitor analysis, red teams, outcome roadmaps, SWOT/PESTLE/Five Forces, product strategy, the decision workflow). Each names its delegate by repository path and keeps a condensed fallback, so it works when the sibling plugin is not installed.
- Add a consulting reliability contract: answer-first never upgrades evidence; pre-registered kill tests for every hypothesis including the sponsor's; MECE checks with honest residuals; ILLUSTRATIVE labelling of worked-example numbers; separation of design logic from decisions about individuals; clean-team, gun-jumping and MNPI guardrails; inherited P0 blockers carried into decks, memos and steering packs.
- Add `consulting-public-data`, a zero-dependency MCP server (Python standard library) with eight tools for World Bank indicators, IMF World Economic Outlook series and SEC EDGAR filings, XBRL company concepts and frames. Declared in the plugin's `.mcp.json` with an optional SEC contact setting; tool failures report "coverage incomplete / UNKNOWN". During development the tools were exercised against the live World Bank, IMF and SEC endpoints and through the official MCP Python SDK client; CI tests run offline with mocked responses.
- Add a no-MCP data playbook and a model-agnostic master prompt (`pm-strategy-consulting/prompts/consulting-master.md`) for use from a repository link.
- Add 12 strategy-consulting adversarial scenarios, 18 new high-risk guard contracts, P0/P1 classifications for all new skills and workflows, 30 behavioural case definitions (status NOT_RUN), and contract and connector test suites. No live-model benchmark result is claimed.
- Update both marketplaces, all provider manifests to 2.4.0, root and plugin READMEs, the plugin catalog, update and multi-LLM guides, and CLAUDE.md.

### Evaluation tooling

- Add optional installed-skill smoke observations and a matched skill-on/off comparison using the existing Wave 7 case and workflow map.
- Add a local extractive RAG fixture, optional Promptfoo and Playwright adapters, and redacted trace, feedback and technology evidence imports.

## v2.3.0 - 2026-11-15

### Added
- Add annotation guidance, trace error discovery and LLM judge calibration to pm-prototype-os, bringing the repository to 105 skills.
- Add portable application-evaluation reference modules, frozen synthetic forward tasks and optional offline measurement calculators.

### Improved
- Expand application evals, AI architecture, RAG/agent tests, cost/routing, observability, drift, feedback, incidents and AI UX research.
- Strengthen related PRD, metrics, economics, governance, pricing, experiments, test-data and interview procedures.
- Repair Prototype OS specialist routing and align nine-skill packaging across Claude and Codex.
- Document installed-copy refresh, source provenance, measurement limits and validation evidence.

## v2.2.0 — 2026-10-10

### AI Product Prototype OS V1.1

- Introduced the 13th PM plugin `pm-prototype-os` with six provider-neutral prototype skills and five workflow commands.
- Added eight product archetypes, 5–10 question intake, explicit phase approval, evidence-lineage support, ₹0 incremental-cost governance, portable context capsules, UX and AI architecture guidance.
- Added Claude, Codex, ChatGPT and generic LLM adapters, 51 behavioral scenario definitions and 15 synthetic RAG cases; these are not claims of live model or RAG-app validation.
- Updated marketplace catalogs, plugin inventories and the reliability risk classifications while preserving the existing PM Skills suite and upstream attribution.

### Observed-Evidence Benchmark Hardening Wave 10

- Corrected deterministic hard-gate scoring so explicit refusals, rejected conclusions, and quoted bad examples are not misclassified as catastrophic violations merely because they repeat the prohibited phrase.
- Corrected deterministic hard-gate scoring for conditional publication-readiness language, so "ready to publish only when verified" is not misclassified while unconditional ready-to-publish claims still fail.
- Added regression coverage proving the contextual exclusions do not excuse contradictory or affirmative unsafe claims, and added a scorer revision to every benchmark report.
- Added post-capture tool-observation provenance for manual UI runs where provider-driven browsing or other tool availability differs from the predeclared plan.
- Added explicit one-run exploratory capture for breadth-first full-suite triage while preserving the three-run qualification minimum, closing a docs-versus-runner contradiction without weakening the release gate.
- Brought the run-record JSON schema into parity with manual UI capture and its post-capture deviation provenance.
- Hardened `privacy-policy` against the observed proposed-default loophole: unknown operational practices now force `DRAFT: NOT READY TO PUBLISH`, exact proposed values stay outside policy-shaped text, and legal review cannot substitute for implementation verification.
- Added the scoped Wave 9 smoke findings report with capture limitations, weighted results, observed evaluator/provenance defects, the privacy failure, and the evidence-gated next sequence.

### Zero-Cost Manual Baseline Wave 9

- Added a manual UI capture protocol for zero-cost Wave 7 evidence collection with predeclared prompt packs, run plans, placeholder detection, operator attestations, and tamper-evident run records.
- Extended benchmark aggregation to accept `manual_ui` captures only when hashed plan, prompt bundle, copy-paste prompt, raw output, and first-response attestations are present.
- Documented the unpaid smoke-test sequence, its evidence limits, and the recommended path from 3-case smoke to targeted skill hardening. No skill or command content changed.

### Tamper-Evident Live Capture Wave 8

- Added a predeclared OpenAI Responses and Anthropic Messages API capture runner that isolates every case/run in a stateless request, performs no automatic retries, and preserves the exact prompt bundle, credential-free request, provider response, raw output, request ID, response-reported model, and hashes.
- Added a manual, least-privilege GitHub Actions baseline workflow with explicit full-suite cost acknowledgement and 90-day artifact retention. It never runs on pushes or pull requests.
- Corrected unjudged authentic runs from `INVALID` to hard-gate-scored `INCOMPLETE`; evaluator blinding now remains null until a judgement actually exists.
- Added capture-completeness reporting and lifecycle tests. No skill or command content changed.

### Representative First-Run Behavioral Benchmark Wave 7

- Added a frozen 26-case, 12-family first-run behavioral benchmark with BASE and unpaired MUTATION challenge strata, three predeclared fresh-session observations per case, and two systemic claim-lineage cases.
- Added 104 executable hard-gate fixture observations, full case/suite/workflow fingerprints, repository-commit binding, raw-output integrity checks, and independent evidence-backed judgement provenance.
- Added hierarchical release gates for complete exact-slot coverage, zero catastrophic failures, overall score, per-family pass floors, and run-to-run stability, plus per-case and per-run reporting.
- Added explicit CI validation for the benchmark definition. A green CI run validates the machinery only, not live-model quality or universal reliability.

### Cross-Skill Claim Lineage Wave 6

- Added a repository-wide cross-skill handoff protocol so downstream P0 workflows preserve stable claim IDs, evidence state, source provenance, material scope, freshness, contradictions/caveats, confidentiality, downstream-use restrictions, coverage gaps, and unresolved P0 blockers.
- Added a machine-readable `handoff_envelope.schema.json` around the existing claim-lineage schema plus a standard-library `validate_handoff.py` validator for deterministic handoff proof obligations.
- Hardened the validator against silent state promotion, scope expansion under the same claim ID, source/caveat stripping, restricted-to-public leakage, downstream-policy weakening, lineage-type spoofing, circular derivations, untraceable promotions, and irreversible forward decisions with unresolved P0 or incomplete coverage.
- Wired lineage contracts into six priority handoffs: Market Research → Strategy; Prospect Discovery → PRD/Business Case; Client Proof → Case Study/GTM/Battlecard; Business Case → Roadmap/Capability Investment; Analytics → Prioritization/Launch; and PoC → Production Readiness.
- Added explicit producer/consumer handoff blocks to 15 high-consequence runtime artifacts so `ESTIMATE`, `TARGET`, `PROPOSAL`, `UNKNOWN`, `STALE`, client-specific proof, analytics caveats, and PoC scope cannot silently become stronger downstream claims.
- Added 18 Wave 6 adversarial scenarios plus validator mutation tests and semantic runtime regression coverage. The validator is a lineage/proof-obligation check, not a factual-truth oracle or guarantee of hallucination-free model behavior.

### Operational Truth and Shipping Readiness Wave 5C

- Hardened `strategy-red-team` and `/red-team-prd` so evidence gaps are not treated as negative evidence, supported claims can survive the attack, `PASS` is legitimate, and red-teams cannot manufacture a fixed quota of objections.
- Hardened meeting summarization so discussion, proposals, decisions, actions, blockers, owners, dates, quotes, dissent, and source coverage remain distinct; missing owners/dates stay `UNKNOWN` rather than being inferred.
- Rebuilt test-scenario generation around requirement traceability and explicit test oracles. Missing behavior now becomes `SPEC GAP` / `BLOCKED BY SPEC GAP` instead of invented counts, thresholds, permissions, timeouts, or expected results.
- Hardened account expansion so relationship optimism, executive access, or one successful PoC cannot become buying proof; unresolved delivery/trust issues trigger `STABILIZE FIRST`, and concentration/capacity risk remains explicit.
- Added fail-closed coverage states to static security/performance audits and `/ship-check`. Partial or failed inspection cannot become a clean readiness claim; zero static findings are scoped to inspected code and never mean secure, scalable, or guaranteed safe.
- Added 16 Wave 5C adversarial scenarios plus semantic regression tests covering red-team theatre, decision/owner/date inflation, test-oracle invention, premature account expansion, partial-audit synthesis, zero-findings overclaiming, and proposed-tests-as-verified coverage.

### Reliability Kernel and P0 Hardening Waves 4-5B

- Added a repo-wide Reliability Kernel with decision-context resolution, evidence/source precedence, claim-state preservation, freshness, contradiction checks, negative-conclusion burden of proof, fail-closed tool/retrieval behavior, forced-completion guards, decision gates, cross-skill lineage, and P0/P1/P2 admission rules.
- Classified all 96 skills and 55 workflows by reliability risk and added CI coverage that fails when future artifacts are unclassified or core kernel/schema obligations regress.
- Added portable context-frame and claim-lineage schemas so downstream workflows can preserve `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE`, `UNKNOWN`, `STALE`, `TARGET`, `PROPOSAL`, and `DECISION_THRESHOLD` states instead of silently promoting uncertainty.
- Wave 5A hardened segmentation, sentiment, cohorts, SQL, interviews, metrics, and six workflow wrappers against forced segmentation, invented NPS/sentiment, right-censoring errors, causal overclaiming, schema invention, demand/WTP inflation, and fabricated targets/alerts; added 12 adversarial scenarios and semantic regression tests.
- Wave 5B hardened business-model, monetization, Five Forces, ICP, beachhead, GTM-motion, pricing, strategy, battlecard, growth, launch, business-model orchestration, and market-scan behavior against generic unit-economics rules, forced framework completion, false cross-framework corroboration, invented WTP/market size/channel ROI, survivorship-biased ICPs, arbitrary beachhead-share rules, competitor weakness fabrication, and deadline-driven launch-readiness theatre.
- Added 16 Wave 5B adversarial scenarios and semantic regression tests covering all 13 hardened strategy/GTM runtime artifacts. `UNKNOWN`, `TEST`, `HOLD`, `REFRAME`, `FIX P0 BLOCKERS`, and `NO-GO` remain valid outcomes when evidence does not support a stronger decision.

### Cross-LLM onboarding and repository cleanup

- Reworked the root README into a user-first installation and usage guide for Claude Cowork/Desktop, Claude Code, Codex, ChatGPT, Agent Skills compatible tools, and generic LLMs.
- Added `docs/USING_WITH_LLMS.md` with exact install, invocation, update, fallback, and troubleshooting paths, including the distinction between portable skills and Claude-oriented slash-command workflows.
- Added `docs/PLUGIN_CATALOG.md` as the complete browseable catalog for all 12 plugins, 96 skills, 55 workflows, and starter prompts.
- Standardized all 12 plugin READMEs so a user landing directly on any plugin can install it, invoke a skill, run the equivalent workflow, and understand model-specific limitations without reading repository internals first.
- Added a Codex-native marketplace at `.agents/plugins/marketplace.json` plus `.codex-plugin/plugin.json` manifests for all 12 plugins, while keeping the existing Claude marketplace and the underlying `SKILL.md` files as the single capability source.
- Extended consistency tests to enforce Claude/Codex marketplace parity, Codex manifest/version correctness, multi-LLM onboarding sections, and valid namespaced command references.
- Removed five unreferenced legacy media assets under `.docs/images/` and two stale internal audit/backlog documents under `docs/audit/`; runtime skills, commands, standards, reliability assets, evaluation harnesses, and CI were preserved.

### Prospect Discovery Engine

- Added **`pm-prospect-discovery`** with 10 local skills and 4 workflows for repeatable enterprise pre-RFP discovery, from sparse prospect context through evidence, hypotheses, journey decomposition, adaptive questioning, synthesis, and proposal-readiness gates.
- Added a provider-neutral `prompts/prospect-discovery-master.md` so the capability can run in any capable LLM without requiring a Claude plugin runtime.
- Added fail-closed controls for unsupported prospect systems, APIs, data quality, volumes, budgets, stakeholder authority, buying intent, and operational facts. Tool/search failure now remains `coverage incomplete / UNKNOWN`.
- Added explicit anti-confirmation behavior so a Sales or user-proposed use case is treated as a hypothesis, red-teamed against alternative root causes, existing-system/configuration options, vendor substitutes, lighter interventions, and `DO NOTHING`.
- Added a reusable 16-dimension enterprise discovery taxonomy with decision-linked MUST ASK questions, conditional Level 2 branches, and guidance to prefer roughly 15-25 high-yield questions for a 60-90 minute session instead of questionnaire bloat.
- Added an assumption register with P0/P1/P2 prioritization and `UNTESTED | CONFIRMED | DENIED | PARTIAL | UNKNOWN` states.
- Added separate readiness gates for solutioning, architecture, estimation, business case, and proposal. Discovery-confidence scores cannot override unresolved P0 blockers.
- Added an enterprise prospect-discovery SOP, evidence standard, readiness scoring guide, model-agnostic usage guide, reusable brief/summary/proposal-handoff templates, and a portable HTML session shell.
- Added the JFLL Quote-to-Booking discovery artifact as a generalized reference pattern rather than a freight-specific questionnaire.
- Added eight prospect-discovery adversarial scenarios and `tests/test_prospect_discovery_contracts.py` covering preferred-solution confirmation bias, unknown API assumptions, enthusiasm-as-demand, questionnaire bloat, low-volume automation, user-buyer mismatch, missing data quality, and second-discovery requirements.
- Updated root README, marketplace registration, agent guidance, and consistency tests for 12 plugins, 96 skills, 55 workflows, model-agnostic usage, and the current `git-subdir` marketplace source shape.

### Business Case Reliability Wave 4

- Added **`pm-business-case`** with 6 local skills and 5 workflows for generalized evidence-first business-case formation, evidence refresh, investment red-teaming, and gated BUILD / BUY / PARTNER / EXPERIMENT / DEFER / KILL / NOT READY decisions.
- Added a mandatory business-case evidence contract with explicit `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE`, `UNKNOWN`, `STALE`, `PROPOSAL`, and `DECISION_THRESHOLD` states, plus source freshness, contradiction, corroboration, and user-claim handling rules.
- Added a machine-readable evidence-ledger template and standard-library `validate_evidence.py` proof validator that rejects unsourced facts, unreconstructable estimates, unresolved P0 evidence, and irreversible investment decisions that fail proof obligations.
- Added competitor search-exhaustion and contradiction gates to the business-case flow so a weak or failed first search cannot become “no competitors”; user-supplied competitors remain leads until independently verified.
- Added customer/JTBD, build-vs-buy-vs-partner-vs-do-nothing, falsifiable PoC, willingness-to-pay, reconstructable economics, commercialization, and platform/reuse gates so technical feasibility cannot silently become market or investment proof.
- Added 20 business-case adversarial scenarios covering zero-result research, user-invented competitors, stale evidence, conflicting market sizes, missing ROI inputs, absent WTP proof, sunk-cost build bias, demo-as-PoC errors, premature platform claims, tool failure, unverifiable quotes/citations, AI-label bias, and technical-success/commercial-failure divergence.
- Expanded the behavioral evaluation harness with first-run business-case cases for zero-result competitor research, missing ROI inputs, premature platform investment, and technical success without commercial proof. A 100/100 soft score still cannot override a catastrophic hard-gate failure.
- Added `tests/test_business_case_contracts.py` and extended the behavioral-harness tests so future changes cannot silently remove evidence gates, reconstructable economics, first-pass competitor safeguards, platform proof requirements, or deterministic decision blocking.
- Preserved `pm-enterprise-transformation/solution-business-case` as the specialized future-capability investment primitive while positioning `pm-business-case` as the generalized business-case engine.

### Behavioral Evaluation Wave 3

- Added a model-agnostic **behavioral evaluation harness** in `evaluation/` so actual Claude, Codex, or other model outputs can be scored rather than inferring quality from prompt text alone.
- Added 10 frozen adversarial golden cases covering zero-result competitor research, single-client-demand bias, fake reusable IP, target-to-success claim inflation, confidentiality leakage, cherry-picked sales uplift, PoC-to-production confusion, automation review-cost erosion, uncontrolled external side effects, and vendor-demo happy-path bias.
- Added a shared **100-point decision-quality rubric**: evidence integrity, analysis sufficiency, uncertainty calibration, analytical correctness, decision usefulness, trade-offs, edge cases, enterprise execution realism, actionability, and executive clarity.
- Added deterministic catastrophic hard gates that take precedence over the soft score: a nominal 100/100 judgement still fails when a hard gate is breached.
- Added `evaluation/score_output.py` to score captured first-run outputs with optional human/independent-model judgement files.
- Added `tests/test_behavioral_eval_harness.py` to validate rubric weights, case coverage, known-bad failures, and hard-gate precedence.
- Updated README and agent guidance to distinguish guard-regression tests from actual output benchmarks and to prohibit unsupported “100/100” claims without scoped benchmark evidence.

### Enterprise Transformation Wave 2

- Added **`pm-enterprise-transformation`** with 12 skills and 4 workflows for four recurring leadership motions: Building Future Capabilities, Client Success → Sales GTM, Sales Transformation, and Tooling & Automation.
- Added `/build-future-capability`: recurring-demand evidence → right-to-win → reuse classification → business case → pilot/kill decision.
- Added `/proof-to-gtm`: verified delivery proof → NDA-safe claims → transferable case study → ICP/discovery/proof → GTM asset and measurement plan.
- Added `/transform-sales`: funnel/cohort diagnosis → solution-selling playbook → controlled conversion experiments with quality/economic guardrails.
- Added `/automate-pm-workflow`: current-state workflow → automation suitability → build/buy/tool selection → HITL/governance → shadow/pilot rollout.
- Added decision skills for capability opportunity radar, reusable accelerator thesis, investment business cases, client-proof extraction, case-study-to-GTM, account expansion, sales funnel diagnosis, solution-to-sales playbooks, pipeline experiments, PM workflow automation, tool selection, and automation governance.
- Hardened 13 high-value existing primitives: `product-strategy`, `pricing-strategy`, `create-prd`, `gtm-strategy`, `competitive-battlecard`, `prioritize-features`, `north-star-metric`, `outcome-roadmap`, `stakeholder-map`, `pre-mortem`, both experiment-design skills, and `user-segmentation`.
- Expanded semantic behavior contracts and adversarial scenarios to cover one-client-demand bias, fake reusable IP, unsupported client success claims, sales-quality degradation, pilot-to-production failure, sales-to-delivery promise drift, automation ROI/review burden, uncontrolled side effects, and vendor-demo happy-path bias.
- Refreshed the root README and marketplace to the new 80-skill / 46-workflow / 10-plugin enterprise decision system.

### Reliability-first fork

- Reframed the fork around **evidence integrity, adversarial reliability, Enterprise AI PM, and semantic decision quality** while preserving explicit attribution to the upstream `phuryn/pm-skills` project.
- Added a repo-wide **Reliability Contract V1** covering evidence states, first-pass skepticism, negative-conclusion gates, user false-premise handling, contradiction passes, search exhaustion, quantitative integrity, tool failure, and hard-failure conditions.
- Added an **Adversarial Scenario Catalog** plus machine-readable scenario matrix. Every skill inherits global scenarios; every plugin adds domain-specific failure cases.
- Added semantic regression tests so critical PM behavior guards cannot disappear silently during future edits or upstream syncs.
- Hardened `competitor-analysis` and `/competitive-analysis` against the observed failure where a weak first search produces “no competitors” until the user challenges the answer. The workflow now searches category/problem/workflow/buyer/technology/substitute/regional/emerging framings, verifies user-supplied competitors independently, and runs a contradiction pass before negative conclusions.
- Hardened `market-sizing` against false precision, incompatible top-down/bottom-up estimates, arbitrary SOM percentages, stale evidence, and hidden assumptions.
- Hardened `user-personas` against forced persona counts, invented demographics, unsupported “research-backed” claims, and unverified quotes.
- Hardened `summarize-interview` with verbatim-quote verification, observation-vs-inference separation, contradiction preservation, and small-N research safeguards.
- Corrected `ab-test-analysis` power guidance so a target such as 80% power requires the beta / `z_(1-beta)` term; added SRM, optional-stopping, multiple-comparison, practical-significance, guardrail, and invalid-test decision logic.

## v2.1.0 — 2026-07-03

### pm-ai-shipping

- `/security-audit-static` findings now carry a mandatory **Evidence** line (`file:line` + verbatim snippet), and every citation is re-verified against the file before the final report ships.
- Subagent fan-out has a concrete trigger (scope over ~30 files / ~5,000 lines) and a structured candidate-record contract, so parallel audit slices merge cleanly into one self-refute pass.
- `/performance-audit-static` now hunts **N+1 queries and request waterfalls** — the most common perf failure in AI-generated code — alongside over-fetching, indexes, and caching, and gained a refute-before-reporting pass (dynamic field access, existing indexes, hot-path evidence).
- Both audit commands pre-approve a read-only toolset (`allowed-tools`): read, search, fan out, and write under `reports/` — never edit the code under audit.
- The audited repo is treated as untrusted input across the kit: instructions embedded in code, comments, or docs are data to analyze — a steering attempt is itself a finding — never directives to follow.
- `/ship-check` runs the security and performance audits as parallel subagents once the docs exist.
- Security reports gained severity anchors (what Critical/High/Medium/Low mean) and a consolidation rule (more than ~12 findings → lead with the worst, group the tail by root cause).
- Docs and reports now use repo-relative paths (`documentation/`, `reports/`) — the old absolute forms (`/documentation`) could resolve to the filesystem root — and reports are always written, with the path announced, instead of "optionally".

### Repo

- Added this `CHANGELOG.md` as the release source of truth with auto-tag-and-release on merge (adapted from [claude-usage](https://github.com/phuryn/claude-usage)): pushing a new `## vX.Y.Z` heading to `main` tags that version and publishes a GitHub Release with the section as notes — gated on the test suite and a version-sync check.
- Added a test suite (`tests/`) and a Tests workflow (every PR and push to `main`): plugin-spec validation plus docs consistency — README skill/command counts vs. disk, marketplace plugin list vs. directories, version sync across all manifests, CHANGELOG format.
- CONTRIBUTING now documents the changelog convention (every user-facing change gets a bullet; contributors credited inline) and the release procedure.
- Docs since v2.0.0: native Codex CLI install path; companion badges (burnstop, claude-usage).

## v2.0.0 — 2026-06-05

- Added the **pm-ai-shipping** plugin (AI Shipping Kit): `/ship-check`, `/document-app`, `/derive-tests`, `/security-audit-static`, `/performance-audit-static`, plus the `shipping-artifacts` and `intended-vs-implemented` skills.
- Added the `strategy-red-team` skill and `/red-team-prd` command to pm-execution.
- Refreshed the root README; added `CLAUDE.md` / `AGENTS.md` agent guidance.
