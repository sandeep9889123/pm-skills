# PM Strategy Consulting (MBB Toolkit)

## Overview

Thirty-six skills and seven chained workflows that cover the full arc of a top-tier strategy consulting engagement: scoping, problem framing, issue trees, hypotheses, fact bases, expert calls, benchmarks, market sizing, profit pools, segmentation, competitor war games, scenarios, strategic options, market entry, pricing, business cases, portfolio reviews, commercial due diligence, synergies, post-merger integration, operating models, organisation design, cost transformation, initiative prioritisation, transformation roadmaps, KPIs, change adoption, Pyramid storylines, exhibits, executive decks, decision memos, hostile Q&A and steering committee packs.

Outputs are answer-first, as consulting deliverables should be, and every recommendation is a draft for a human decision-maker. The plugin's reliability contract adds one rule classic consulting rarely states: **answer-first never upgrades evidence**. Claims carry evidence states (`FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE`, `UNKNOWN`, `STALE`, `TARGET`, `PROPOSAL`), hypotheses carry pre-registered kill tests, and inherited blockers survive into decks and memos.

Author: Sandeep Kumar M. Contributor: Claude (Anthropic). Licence: MIT. Part of the [pm-skills](https://github.com/sandeep9889123/pm-skills) Reliability-First Enterprise AI Edition.

## Install and use

See the shared guide: [docs/USING_WITH_LLMS.md](https://github.com/sandeep9889123/pm-skills/blob/main/docs/USING_WITH_LLMS.md).

### Claude Code / Cowork

#### Claude on the web, the Claude desktop app and Cowork

Plugins you add here are saved to your claude.ai account and appear in chat, Cowork and Claude Code.

**Option A: from the marketplace (recommended).**

1. Open **Customize > Plugins**.
2. If you have not added this repository yet: **Add > Add marketplace**, enter `sandeep9889123/pm-skills`.
3. If you added it earlier, open the marketplace and select **Check for updates** (or turn on **Sync automatically**) first; a new plugin or version does not appear until the marketplace refreshes.
4. Find **pm-strategy-consulting** and select **Add**.

**Option B: upload the plugin file.**

1. Download `pm-strategy-consulting.zip` from the assets of the [latest release](https://github.com/sandeep9889123/pm-skills/releases/latest).
2. **Customize > Plugins > Add > Upload plugin**, and select the zip.

Do not upload GitHub's green **Code > Download ZIP** file: it contains all 14 plugins, and the upload accepts an archive with exactly one `.claude-plugin/plugin.json`. Upload a `.zip`, not a `.plugin` file.

After adding, type `/` in a chat and filter by `pm-strategy-consulting` to see the skills and workflows. In chat, workflows load as skills; in Cowork you can run them as `/pm-strategy-consulting:scope-engagement`.

#### Claude Code command line

```bash
claude plugin marketplace add sandeep9889123/pm-skills
claude plugin install pm-strategy-consulting@pm-skills
```

Then run a workflow such as `/pm-strategy-consulting:scope-engagement`, or ask in plain language ("Use the issue-tree-architect skill on this question"). The optional `consulting-public-data` connector is added separately with one command; see `connectors/README.md`.

#### If the plugin will not install

- **It is not listed under the marketplace:** select **Check for updates** on the marketplace, then look again.
- **Upload says plugin.json must be at the zip root:** you uploaded a multi-plugin archive. Use `pm-strategy-consulting.zip` from the release assets.
- **"Upload failed" with a `.plugin` file:** rename or rebuild it as `.zip`.
- **Still failing:** note the exact message and the step (add marketplace, add plugin, or upload) and open an issue on the repository.

### Codex

Add the repository marketplace and install `pm-strategy-consulting` from `.agents/plugins/marketplace.json`, or point Codex at the `skills/` folder. Commands are Claude slash commands; in Codex, ask for the workflow by name in plain language ("follow commands/strategy-sprint.md"). To add the data connector, see `connectors/README.md` for the `config.toml` entry.

### ChatGPT

Option A: upload an individual skill folder (for example `skills/pyramid-story-builder/`) as a Skill where your workspace supports Skills. Option B: connect GitHub or paste the repository link and ask the model to read `pm-strategy-consulting/prompts/consulting-master.md` and follow it. ChatGPT cannot run the local MCP connector; use `connectors/data-source-playbook.md` with browsing instead.

### Other LLMs

Any model that can read Markdown can use the skills: give it `prompts/consulting-master.md`, `references/consulting-reliability-contract.md` and the `SKILL.md` files it needs. If the model cannot browse or run tools, it must mark external facts `coverage incomplete / UNKNOWN` rather than fill them from memory.

### From a repository link

```text
Read pm-strategy-consulting/prompts/consulting-master.md from sandeep9889123/pm-skills and follow it.
Task: [your request, the decision, the decision-maker and the deadline]
```

## Skills (36)

### Diagnose

- `problem-framer`: Situation-Complication-Question, key question, scope, sponsor hypothesis H0
- `situation-assessor`: performance vs peers, momentum case, PESTLE, Five Forces, TOWS (wraps the repository's SWOT, PESTLE and Five Forces skills)
- `hypothesis-builder`: day-one answer, kill tests, competing hypotheses, status log
- `issue-tree-architect`: MECE issue, driver and hypothesis trees with proven splits and honest residuals
- `engagement-scoper`: scope, deliverables, hypothesis-driven workplan, governance
- `fact-base-builder`: data request, quality checks, reconciliation, provenance
- `expert-call-guide`: compliant expert programmes and triangulated synthesis
- `benchmark-analyzer`: peer sets, normalisation, value at stake, structural checks

### Analyze

- `market-sizer`: triangulated sizing against a decision threshold (wraps market-sizing)
- `profit-pool-mapper`: revenue vs profit share by value-chain stage and migration
- `competitor-war-gamer`: response profiles, move rounds, payoffs, contingent moves (wraps competitor-analysis and battlecard)
- `customer-segmenter`: actionable segments with cost-to-serve economics (wraps market-segments and user-segmentation)
- `scenario-planner`: critical uncertainties, scenarios, robust strategies, signposts
- `value-chain-analyzer`: activity costs, drivers, linkages, make vs buy
- `commercial-due-diligence`: thesis testing and management-plan bridge
- `operational-diagnostic`: bottlenecks, flow, variability, waste

### Decide

- `strategic-options-grid`: distinct options, "what would have to be true", weighted evaluation (wraps product-strategy)
- `pricing-strategist`: price waterfall, pocket-price band, economic value, profit sensitivity (wraps pricing-strategy and monetization-strategy)
- `business-case-builder`: NPV with formulas, scenarios, tornado, break-even, realisation owners (wraps the pm-business-case engine)
- `portfolio-reviewer`: value creation, attractiveness vs position, best owner, exit effects
- `market-entry-strategist`: staged screens, right to win, entry modes, pilots, kill criteria
- `synergy-modeler`: cost and revenue synergies net of dis-synergies and cost to achieve

### Execute

- `operating-model-designer`: design criteria, eight components, decision rights, walkthroughs
- `initiative-prioritizer`: value vs ease with defined scales, capacity, kill list (wraps prioritize-features and prioritization-frameworks)
- `transformation-roadmapper`: waves, critical path, stage gates to validated value (wraps outcome-roadmap)
- `kpi-architect`: value driver trees, KPI cards, guardrails, data readiness (wraps metrics-dashboard and north-star-metric)
- `org-design-architect`: structure options, spans and layers, RAPID or RACI, sizing from work drivers
- `cost-transformation-planner`: clean baseline, lever library, ZBB, savings rules, anti-creep
- `pmi-planner`: integration approach, pre-close guardrails, Day 1, 100-day plan
- `change-adoption-planner`: impact, resistance causes, four-lever influence plan, behavioural metrics
- `steerco-pack-builder`: decision-led packs with objective RAG and a watermelon check

### Communicate

- `pyramid-story-builder`: SCQA, calibrated governing thought, MECE key line, ghost deck
- `decision-memo-writer`: decision line, options, strongest case against, decision record (wraps the business-case decision workflow and investment red team)
- `hostile-qa-simulator`: persona-based grounded questions, readiness, genuine weaknesses (wraps investment and strategy red teams)
- `executive-deck-packager`: action titles, slide specifications in Markdown, number reconciliation
- `exhibit-designer`: chart choice by message, honest scales, estimate markers

Twelve skills wrap deeper procedures that live in sibling plugins of this repository. Each wrapper names its delegate skill and path, and contains a condensed core method so it still works when the sibling plugin is not installed. See `references/skill-chain-and-handoffs.md`.

## Commands (7)

- `/pm-strategy-consulting:scope-engagement`: client ask to hypothesis-driven workplan and first data request
- `/pm-strategy-consulting:diagnose-business`: evidence-led current-state diagnosis
- `/pm-strategy-consulting:strategy-sprint`: market analysis to recommended option and business case
- `/pm-strategy-consulting:deal-diligence`: diligence, synergies and integration outline
- `/pm-strategy-consulting:plan-transformation`: operating model to gated roadmap and adoption plan
- `/pm-strategy-consulting:build-storyline`: storyline, exhibits, deck specification, memo and Q&A
- `/pm-strategy-consulting:prep-steerco`: steering committee preparation

Slash commands are a Claude Code feature. In other tools, ask the model to follow the matching file in `commands/` as written instructions.

## Connectors

- **`consulting-public-data` MCP server** (`connectors/public_data_mcp.py`): World Bank indicators, IMF World Economic Outlook series, SEC EDGAR filings and XBRL financials. Free, no API keys, Python standard library only. It is opt-in: the plugin does not start it, so the plugin installs everywhere. Add it in Claude Code, the desktop app, Codex or Cursor with the steps in `connectors/README.md`. SEC tools need a contact name and email per SEC fair-access policy.
- **No-MCP playbook** (`connectors/data-source-playbook.md`): direct API patterns for models that can browse, including Claude on the web.
- **Skill hand-offs** (`references/skill-chain-and-handoffs.md`): claim IDs, states and blockers move between skills without inflation.

Details: [connectors/README.md](connectors/README.md).

## Reliability

- Shared contract: [references/consulting-reliability-contract.md](references/consulting-reliability-contract.md)
- Adversarial scenarios: `reliability/STRATEGY_CONSULTING_SCENARIOS.md` and `reliability/scenario_matrix.json` in the repository
- Behavioural case definitions: `evaluation/strategy_consulting/scenarios.json` (status NOT_RUN; no live-model benchmark is claimed)
- Structural and contract tests: `tests/test_strategy_consulting_contracts.py` and `tests/test_strategy_consulting_connector.py`

Worked examples in every skill use fictional companies and invented numbers labelled ILLUSTRATIVE. They show mechanics only and are never benchmarks.

## Update this installed plugin

```bash
claude plugin marketplace update pm-skills
claude plugin update pm-strategy-consulting@pm-skills
claude plugin list
```

Check for version 2.4.1 or later and 36 skill folders. A marketplace refresh and a plugin update are separate operations. Uploaded skill snapshots do not track later GitHub changes; re-upload the folder to update.

## Attribution

Created by Sandeep Kumar M for the pm-skills fork, with Claude (Anthropic) as contributor. Consulting methods referenced here (issue trees, the Pyramid Principle, profit pools, scenario planning, RAPID and RACI decision rights, zero-based budgeting, value chains and others) are widely published practices; no firm's proprietary material is reproduced. MIT licence, see the repository `LICENSE`.
