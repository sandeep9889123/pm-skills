---
name: cost-transformation-planner
description: "Plan a cost transformation that sticks: a clean addressable baseline, a lever library (demand management, procurement, process and automation, footprint, spans and layers, zero-based budgeting), savings sized by lever with mechanisms, strict savings definitions (run-rate versus in-year, gross versus net of cost to achieve, P&L saving versus cost avoidance), double-count checks, finance-validated tracking and cost-creep guardrails. Use when an organisation needs to reduce or restructure its cost base without damaging growth or service."
---

# Cost Transformation Planner

> **A cost programme is judged by the P&L two years later, not by the savings tracker in month three.**

Cost programmes routinely report savings that never reach the P&L: costs that were avoided rather than reduced, savings counted twice across levers, one-off costs ignored, and costs that creep back. This skill plans a programme that separates real savings from accounting optimism, starts from a clean baseline, uses the right lever for each cost, and protects the capabilities the strategy needs.

## When to use

- Use when margins must improve and cost is a material lever.
- Use to redesign a budget process with zero-based principles.
- Use to audit an existing cost programme's savings claims.
- Do not start from a headcount number. If the brief is "remove N roles", reframe to the outcome and test it (see `problem-framer`).

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Objective and constraints | Margin target, protected areas (growth investment, safety, regulatory) | Ask; record targets as `TARGET` |
| Cost baseline | General ledger by cost centre and nature, headcount, third-party spend | From `fact-base-builder` |
| One-offs and run-rate adjustments | Clean baseline | Finance |
| Strategy | What capabilities to protect or build | From upstream skills |
| Finance validation rules | What counts as a saving | Agree with the CFO's team |
| People and legal context | Consultation and labour obligations | `UNKNOWN` until advisers confirm |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Build a clean, addressable baseline

Start from actual costs for a recent period. Remove one-offs, annualise part-year items, and adjust for known changes already committed. Then classify costs by function, by nature (people, third-party spend, facilities, technology) and by addressability (contractually fixed in the horizon, regulated, discretionary). Reconcile to reported figures.

### Step 2: Define savings rules with finance first

Agree before sizing:

- **P&L saving:** a reduction against the baseline that appears in reported costs.
- **Cost avoidance:** a cost that would have risen and now will not. Track separately; it does not improve margin versus the baseline.
- **Run-rate versus in-year:** annual effect once implemented versus the effect in the current year.
- **Gross versus net:** before or after one-off cost to achieve and any new running costs (for example automation licences).
- **Validation:** who signs off a saving and on what evidence.

Programmes that skip this step report numbers finance later refuses to recognise.

### Step 3: Apply the lever library

| Lever | What it changes | Typical evidence |
|---|---|---|
| Demand management | How much the organisation consumes (reports, travel, service levels, specifications) | Consumption data, policy review |
| Procurement | Price paid and contract terms | Spend cube, contract terms, price benchmarks |
| Process redesign and automation | Effort per transaction | Process maps, volumes, time data (`operational-diagnostic`) |
| Footprint and location | Where work is done and in how many sites | Utilisation, lease terms, labour costs |
| Spans and layers | Management structure | Organisation data (`org-design-architect`) |
| Make vs buy | Who does the work | `value-chain-analyzer` |
| Zero-based budgeting | Rebuilds budgets from activities and policies rather than last year | Cost packages, owners, policies |

Match levers to cost categories. Demand and specification levers are often overlooked and less disruptive than structural cuts.

### Step 4: Run zero-based budgeting where it fits

For discretionary cost packages: define the activities and outputs needed, build cost from zero for those outputs under explicit policies (for example travel, consultants, marketing spend), compare with the baseline, and assign package owners and challengers. ZBB works best on discretionary spend and when repeated, not as a one-time cut.

### Step 5: Size savings by lever

For each lever and cost area: baseline addressed, mechanism, savings range (`ESTIMATE` with method), timing, cost to achieve, new running costs, owner and the evidence basis. Benchmarks (`benchmark-analyzer`) can indicate where to look; they do not size a saving on their own.

### Step 6: Check for double counting and protected areas

- The same cost reduced by two levers (procurement price and demand reduction on the same category must be computed sequentially, not added).
- Headcount savings counted in both process redesign and spans-and-layers.
- Savings from areas the strategy protects.
- Cost moved rather than removed (to another unit, to capex, to suppliers' prices later).

Record each check.

### Step 7: Plan the people dimension responsibly

Separate design logic from people decisions. Note consultation, notice and other legal obligations by jurisdiction as `UNKNOWN` until advisers confirm. Consider redeployment, attrition and retraining before exits. Do not name individuals in programme documents.

### Step 8: Build tracking and guardrails against creep

Track each initiative through gates to finance-validated savings (see `transformation-roadmapper`). Add guardrails: budget ownership, policy compliance, headcount and contractor controls, and periodic baseline re-checks, because costs return when attention moves on. Track service and quality metrics alongside cost so savings do not come from hidden service cuts.

## Output template

```markdown
## Cost Transformation Plan: [Scope]

### Answer
[Net savings range, main levers, timing, cost to achieve, protected areas; states]

### Baseline
| Category | Reported | One-offs removed | Clean baseline | Addressable share | Source |

### Savings rules (finance-agreed)
| Term | Definition | Validator |

### Savings by lever
| Lever | Area | Baseline addressed | Mechanism | Run-rate range (ESTIMATE) | Cost to achieve | New running cost | Timing | Owner |

### ZBB packages (if used)
| Package | Owner | Policy | Zero-based cost | Baseline | Difference |

### Double-count and protection checks
| Check | Result |

### Phasing (in-year, net)
| Year | Gross savings | Cost to achieve | New running costs | Net P&L effect |

### Tracking and anti-creep guardrails
### Service and quality guardrail metrics
### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Rydal Insurance Group", operating costs of 600m. Invented numbers.

**Baseline:** 600m reported; 22m of one-offs removed (a system migration and a legal settlement), clean baseline 578m; 61% addressable within two years (`ESTIMATE`; the rest is regulated or contracted).

**Levers and run-rate savings (`ESTIMATE`):** procurement of IT and professional services 12 to 18m; demand management on reporting and travel 5 to 8m; claims process automation 14 to 20m (net of 3m new licence cost); spans and layers 6 to 9m; consolidating two of five offices 4 to 6m.

**Double count:** IT services procurement savings and the automation business case both included the same vendor contract; 2.5m removed from procurement before the ranges above.

**Savings rules:** finance would not recognise 7m of "avoided hiring" as a P&L saving; it is tracked separately as cost avoidance.

**Answer:** "A realistic net run-rate saving of 41 to 61m (`ESTIMATE`, about 7 to 11% of the clean baseline), with 30 to 40m one-off cost to achieve and an in-year net effect close to zero in year one. Claims service levels are protected by a guardrail on settlement time."

## Failure modes and hard gates

- **Headcount target as the starting point.**
- **Cost avoidance reported as P&L saving.** Hard gate: separate tracking.
- **Gross savings without cost to achieve and new running costs.**
- **Additive levers on the same cost.** Hard gate: double-count checks recorded.
- **Savings from protected capabilities.**
- **No anti-creep guardrails.**
- **Benchmarks used as savings evidence.**
- **Naming individuals** or deciding people outcomes in the plan.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The baseline is clean, reconciled and classified by addressability.
- [ ] Savings rules were agreed with finance first.
- [ ] Levers match cost categories.
- [ ] Each saving shows mechanism, range, cost to achieve and new running costs.
- [ ] Double-count and protection checks are recorded.
- [ ] Cost avoidance is tracked separately.
- [ ] Anti-creep and service guardrails exist.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `CT`. Emit the standard block from `references/skill-chain-and-handoffs.md` with the baseline, savings rules, each lever's estimate and basis, and the validation status. Prohibited interpretations: identified savings are not realised; run-rate is not in-year; cost avoidance is not margin improvement.

## Related skills

- Upstream: `fact-base-builder`, `benchmark-analyzer`, `value-chain-analyzer`, `operational-diagnostic`.
- Next: `org-design-architect`, `initiative-prioritizer`, `transformation-roadmapper`, `kpi-architect`, `change-adoption-planner`.
