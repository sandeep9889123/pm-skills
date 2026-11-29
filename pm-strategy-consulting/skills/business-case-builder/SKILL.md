---
name: business-case-builder
description: "Build a board-ready business case: value at stake, transparent NPV, IRR and payback with stated formulas, base, downside and upside scenarios, a sensitivity tornado, cost to achieve, benefit double-count checks, BUILD/BUY/PARTNER/DO NOTHING comparison and benefit-realisation owners. Wraps the repository's evidence-first pm-business-case engine with a consulting financial-case layer. Use when an initiative, investment, transformation or acquisition needs a financial justification a CFO will challenge."
---

# Business Case Builder

> **A business case is a model of the future with its assumptions showing. If a CFO cannot rebuild the NPV from the page, it is not a business case.**

Consulting business cases translate a recommendation into money: what it costs, what it returns, when, under which assumptions, and how wrong it can be before the decision flips. This skill builds that financial case and connects it to the evidence discipline of the repository's business-case engine.

## When to use

- Use when a recommended option, initiative portfolio or transformation needs financial justification.
- Use when a CFO, board or investment committee will review the numbers.
- Use to audit an existing business case for hidden assumptions, double counting or missing costs.
- Do not use to decide whether there is a customer problem worth solving; run discovery and evidence work first.

## Delegation

The repository's `pm-business-case` plugin is the fail-closed evidence engine for business cases: `pm-business-case/skills/business-case-orchestrator/SKILL.md` and its specialists (`evidence-ledger`, `opportunity-market-proof`, `customer-jtbd-proof`, `economics-commercial-proof`, `investment-red-team`). If that plugin is installed or the repository is readable, run the orchestrator's sequence for evidence, alternatives and the PoC, and use this skill for the consulting financial layer: value at stake, cash-flow model, scenarios, sensitivity, cost to achieve and benefit realisation. If the sibling plugin is not available, use this skill's method and apply the evidence rules in the reliability contract strictly. Never claim the evidence engine ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Decision and options | A case compares options, including do nothing | Use `strategic-options-grid` output |
| Baseline (do-nothing cash flows) | Benefits are measured against it | Build or mark `UNKNOWN` |
| Discount rate and horizon | Drive NPV | Finance owns them; label `ASSUMPTION` until confirmed |
| Cost inputs | Capex, opex, one-off implementation, people, run costs | Request from owners |
| Benefit inputs and their evidence | Revenue, cost, capital, risk | Each benefit needs a mechanism and evidence |
| Tax and accounting treatment | Changes cash and P&L | Flag `UNKNOWN` until finance confirms |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Define the case boundary

State the options compared (always including do nothing or current state, and where relevant BUILD, BUY and PARTNER), the horizon, the currency, nominal or real terms, and whether figures are pre- or post-tax. Use the same boundary for every option.

### Step 2: Build the value-at-stake view

Before the model, size the prize: the gap between the momentum case and the target state, broken into benefit categories (revenue, margin, cost, capital, risk). This anchors the conversation and shows which categories carry the case.

### Step 3: Model cash flows by year

For each option, build annual incremental cash flows versus the baseline:

```text
Incremental cash flow (year t) = incremental benefits(t) - incremental run costs(t) - one-off costs(t) - capex(t) +/- working capital change(t) - tax effect(t)
```

Every line carries its owner, evidence state and source. Benefits ramp; do not start at full run-rate in year one unless evidence shows it.

### Step 4: Compute the metrics with formulas shown

```text
NPV = sum over t of CF(t) / (1 + r)^t
IRR = the r at which NPV = 0
Payback = first year in which cumulative undiscounted CF turns positive (interpolate within the year)
```

State r (discount rate) and its owner. If the cost of capital is not confirmed, show NPV at two or three rates.

### Step 5: Check for double counting and missing costs

- Benefits counted in two categories (procurement savings and supplier consolidation; headcount reduction and process automation savings).
- Benefits that are cost avoidance presented as P&L savings.
- Missing costs: change management, training, data migration, decommissioning, dual running, contingency, management time, retention payments.
- Cannibalisation of existing revenue.
- Dis-synergies or customer attrition.

Record each check and its result.

### Step 6: Build scenarios and sensitivity

- **Base, downside, upside:** each a coherent story, not independent tweaks. The downside should include the most damaging plausible competitor response (see `competitor-war-gamer`) and an implementation delay.
- **Tornado:** vary each major driver by a stated plausible range and rank the NPV impact.
- **Break-even:** the value of the most uncertain driver at which NPV = 0.

### Step 7: Compare options and risk-adjust

Compare NPV, IRR, payback, peak funding need and risk across options. Where benefits are uncertain, show a risk-adjusted view by applying explicit, stated haircuts to benefit categories, never a hidden one. Note strategic value not captured in the numbers separately, without inventing a number for it.

### Step 8: Define benefit realisation

For each benefit: owner, KPI, baseline, target (`TARGET`), measurement method, and the date it is expected. This becomes the tracking basis for `kpi-architect` and `steerco-pack-builder`.

### Step 9: State the decision and the conditions

Answer-first: the recommended option, its NPV range, the decisive assumptions, the break-even values, and what would change the recommendation. Decision vocabulary: `RECOMMEND | RECOMMEND WITH CONDITIONS | TEST FIRST | HOLD | REFRAME | NOT READY`. If decision-critical inputs are `UNKNOWN`, `NOT READY` or `TEST FIRST` is the honest answer.

## Output template

```markdown
## Business Case: [Decision]

### Answer
[Recommended option, NPV range, decision status, decisive assumptions]

### Boundary
[Options, horizon, currency, nominal/real, pre/post tax]

### Value at stake
| Category | Size (ESTIMATE) | Mechanism | Evidence |

### Cash flows by option (per year)
| Line | Y0 | Y1 | Y2 | ... | Owner | State | Source |

### Metrics
| Option | NPV @ r | IRR | Payback | Peak funding |

### Double-count and missing-cost checks
| Check | Result |

### Scenarios
| Scenario | Story | NPV | Key differences |

### Sensitivity (tornado)
| Driver | Range tested | NPV low | NPV high |

### Break-even values
### Benefit realisation plan
| Benefit | Owner | KPI | Baseline | Target (TARGET) | Measurement | Date |

### What would change the recommendation
```

## Worked example (ILLUSTRATIVE)

Fictional client "Fenwick Insurance" considering automated claims triage. Invented numbers, in millions.

**Cash flows (base):** Y0 -12 (10 capex, 2 implementation), then net benefits of 3, 5, 6, 6, 6 in Y1 to Y5 as automation ramps.

**Metrics at 10% (`ASSUMPTION`, finance to confirm):** NPV about 7.2, IRR about 29%, payback about 2.7 years (undiscounted).

**Scenarios:** downside (one-year delay and benefits 30% lower): NPV about -2.2. Upside (benefits 15% higher): NPV about 10.1.

**Tornado (base NPV 7.2):** one-year delay gives 2.1; benefits -20% give 3.4; capex +25% gives 4.7; discount rate 12% gives 6.2. Timing and benefit size dominate.

**Double-count check:** the vendor proposal counted "handler time saved" and "reduced overtime" separately; overtime is part of handler time. Removed 0.8 a year from benefits before the figures above.

**Break-even:** NPV reaches zero at about 63% of projected benefits if delivery is on schedule, and at about 85% if implementation slips a year (`ESTIMATE`, same inputs).

**Answer:** "RECOMMEND WITH CONDITIONS: proceed if a three-month pilot confirms handler-time savings comfortably above the break-even level, about 63% of projected benefits on schedule or about 85% if delivery slips a year (`ESTIMATE`, Medium confidence). The case turns negative if implementation slips a year and benefits come in 30% low."

## Failure modes and hard gates

- **Non-reconstructable NPV.** Hard gate: formulas, rates and annual cash flows are shown.
- **No do-nothing baseline.**
- **Benefits double counted** or cost avoidance presented as savings.
- **Missing one-off and change costs.**
- **Day-one run-rate benefits** without evidence.
- **Independent-tweak scenarios** instead of coherent stories.
- **Hidden haircuts** or optimism adjustments.
- **Strategic value given an invented number.**
- **Vendor or sponsor benefit claims accepted as `FACT`.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Options include do nothing on the same boundary.
- [ ] Annual cash flows, rate and formulas are shown.
- [ ] Double-count and missing-cost checks are recorded.
- [ ] Scenarios are coherent stories, including a competitor response and delay.
- [ ] Tornado and break-even values are shown.
- [ ] Haircuts are explicit.
- [ ] Every benefit has an owner, KPI and TARGET status.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `BC`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each cash-flow line's state and owner, the discount rate's status, scenario definitions and break-even values. Prohibited interpretations: NPV is an `ESTIMATE`; targets in the realisation plan are not achieved results; a positive base case is not evidence the downside is unlikely.

## Related skills

- Upstream: `strategic-options-grid`, `market-sizer`, `pricing-strategist`, `competitor-war-gamer`, `cost-transformation-planner`, `synergy-modeler`.
- Next: `decision-memo-writer`, `hostile-qa-simulator`, `kpi-architect`, `transformation-roadmapper`.
- In this repository, if installed: `pm-business-case` (orchestrator, evidence ledger, economics proof, investment red team).
