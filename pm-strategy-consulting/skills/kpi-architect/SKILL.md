---
name: kpi-architect
description: "Design a KPI system that links strategy to operations: value driver tree from the financial objective to operational drivers, leading and lagging indicators, KPI definition cards (formula, source, owner, frequency, baseline, target, thresholds), cascade by level, guardrails against gaming, and data-availability checks. Wraps the repository's metrics-dashboard and north-star-metric skills with a consulting value-driver layer. Use when a strategy or transformation needs measurable targets, or when existing KPIs do not explain performance."
---

# KPI Architect

> **A KPI that nobody can influence, or that can be hit while the business gets worse, is a liability, not a measure.**

Consultants build KPI systems by starting from the value the business must create and decomposing it into drivers that people can actually move. Each KPI then gets a precise definition, an owner, a baseline, a target with its status, and a guardrail so that hitting the number does not damage something else.

## When to use

- Use when a strategy, transformation or business case needs measurable targets and tracking.
- Use when the current dashboard has many metrics but nobody can explain performance from it.
- Use to design steering-committee and management-review metrics.
- Do not use for product analytics instrumentation in isolation; the repository's metrics-dashboard skill covers that depth.

## Delegation

If the sibling plugins are installed or the repository is readable, load:

- `pm-product-discovery/skills/metrics-dashboard/SKILL.md` for metric contracts, instrumentation checks, baselines and evidence-based alert thresholds;
- `pm-marketing-growth/skills/north-star-metric/SKILL.md` when a single customer-value metric is needed.

This skill adds the consulting layer: the financial value driver tree, leading versus lagging structure, cascade by organisational level, and benefit-tracking links to the business case.

If the sibling skills are not available, apply the method below in full and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Objective | Value the KPIs must explain (profit, cash, ROIC, growth, service) | Ask the sponsor |
| Strategy and initiatives | KPIs must reflect the chosen path | Use upstream outputs |
| Organisation levels | Board, executive, function, team | Agree scope |
| Data sources and quality | KPIs need reliable data | Inventory; mark gaps `UNKNOWN` |
| Existing KPIs | Avoid duplication; reuse definitions | Request the current list |
| Target-setting authority | Targets need owners | Name them |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Build the value driver tree

Start at the objective and decompose with mathematical identities (see `issue-tree-architect`):

```text
Return on capital = operating profit after tax / capital employed
Operating profit = revenue - operating costs
Revenue = customers x purchase frequency x average order value
Operating costs = sum of cost drivers (labour hours x rate, units x unit cost, ...)
Capital employed = fixed assets + working capital (inventory days, receivable days, payable days)
```

Descend until the leaves are operational drivers that a team controls (conversion rate, orders per shift, first-time-fix rate, inventory days). The tree shows how each operational KPI moves the financial result.

### Step 2: Select KPIs, leading and lagging

From the tree, select a small set per level:

- **Lagging:** outcomes (profit, revenue, share, churn). Confirm results, slow to react.
- **Leading:** drivers that move before outcomes (pipeline coverage, first-time-fix rate, active users, on-time delivery). Useful for steering.

Prefer KPIs that are on the driver tree, controllable by their owner, measurable with existing or cheaply added data, and hard to game.

Limit each level to the number of KPIs its forum can actually discuss in one review; extra metrics can live in a supporting dashboard rather than the scorecard.

### Step 3: Write a definition card for each KPI

| Field | Content |
|---|---|
| Name | |
| Purpose | Which node of the driver tree it measures |
| Formula | Numerator, denominator, inclusions, exclusions |
| Unit and granularity | |
| Data source and system | |
| Owner | Accountable person (role, not name) |
| Frequency | |
| Baseline | Value, period, evidence state |
| Target | Value, date, status: `TARGET` owner-approved or `PROPOSAL` |
| Thresholds | Green / amber / red definitions |
| Guardrail | The metric that must not degrade while this one improves |

A KPI without a formula and a data source is not ready.

### Step 4: Set targets honestly

Targets can come from the business case (benefits), benchmarks (`benchmark-analyzer`), historical capability or strategic ambition. State which. A benchmark gap is not automatically an achievable target. Stretch targets are legitimate but must be labelled as such and not used to build budgets as if certain.

### Step 5: Add guardrails against gaming

For each KPI, name the likely way to hit it while harming the business (Goodhart's law in practice), and pair it with a guardrail metric: call-handling time with resolution rate; inventory days with fill rate; sales growth with gross margin; cost per unit with quality defects.

### Step 6: Cascade by level

Board and executive see a handful of lagging KPIs plus critical leading ones. Functions see the drivers they own. Teams see operational metrics. Each level's KPIs must roll up through the driver tree; orphan metrics at lower levels that link to nothing are removed or justified.

### Step 7: Check data readiness

For each KPI: is the data available today, at what quality, with what latency? Mark `UNKNOWN` or `NOT READY` where data is missing, and list what must be built. Launching a scorecard on unreliable data damages trust in the whole system.

### Step 8: Link to benefit tracking and governance

Connect KPIs to the business case benefits and the roadmap gates. Define the review cadence and forum for each level (see `steerco-pack-builder`).

## Output template

```markdown
## KPI Architecture: [Scope]

### Answer
[The few KPIs that matter most and why; readiness status]

### Value driver tree
[Tree with identities; leaves marked controllable / not controllable]

### KPI set by level
| Level | KPI | Leading / lagging | Driver tree node | Owner (role) |

### KPI definition cards
[One card per KPI]

### Targets and their basis
| KPI | Baseline (state) | Target | Basis (business case / benchmark / ambition) | Status |

### Guardrails
| KPI | Gaming risk | Guardrail metric |

### Data readiness
| KPI | Source | Quality | Latency | Status (READY / NOT READY / UNKNOWN) |

### Review cadence
### What would change the design
```

## Worked example (ILLUSTRATIVE)

Fictional client "Quillon Field Services", a building maintenance company. Invented content.

**Driver tree:** operating profit = jobs x revenue per job - (technician hours x rate + parts + travel). Leaves include first-time-fix rate, jobs per technician-day, travel minutes per job, parts availability.

**Selected leading KPI:** first-time-fix rate. Definition: jobs closed on the first visit / jobs completed, excluding jobs flagged as planned multi-visit. Baseline 71% (`FACT`, job system, last two quarters). Target 80% by year end (`PROPOSAL`, pending operations director approval). Guardrail: customer callback rate within 14 days, because technicians could close jobs prematurely to hit the KPI.

**Data readiness:** the multi-visit flag is used inconsistently by dispatchers (`FACT`, data audit); status `NOT READY` until a dispatcher rule and audit are in place.

**Answer:** "Steer the business on four KPIs: first-time-fix rate, jobs per technician-day, travel minutes per job and parts availability, each linked to operating profit through the driver tree. Two are ready now; first-time-fix needs a data rule fix before it is reported to the executive team."

## Failure modes and hard gates

- **Metrics not on the driver tree.**
- **No formula or source.** Hard gate: definition card complete or KPI marked `NOT READY`.
- **Targets without basis or status.**
- **Missing guardrails** for gameable KPIs.
- **Benchmark gap treated as an achievable target.**
- **Scorecard on unreliable data.**
- **Too many KPIs:** a board pack with 60 metrics steers nothing.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Every KPI sits on the driver tree.
- [ ] Each KPI card has formula, source, owner, frequency, baseline and target status.
- [ ] Targets name their basis.
- [ ] Gameable KPIs have guardrails.
- [ ] Data readiness is stated per KPI.
- [ ] Each level's KPI count fits its forum.
- [ ] Orphan metrics are removed or justified.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `KP`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each KPI's baseline state, target status, and data-readiness status. Prohibited interpretations: a `PROPOSAL` target is not approved; a green KPI with a red guardrail is not success.

## Related skills

- Upstream: `issue-tree-architect`, `business-case-builder`, `benchmark-analyzer`, `transformation-roadmapper`.
- Next: `steerco-pack-builder`, `exhibit-designer`.
- In this repository, if installed: `pm-product-discovery` metrics-dashboard and `pm-marketing-growth` north-star-metric.
