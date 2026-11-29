---
name: transformation-roadmapper
description: "Turn a prioritised initiative set into a transformation roadmap: waves (stabilise, build, scale), dependencies and critical path, stage gates from idea to realised value, benefits ramp with confidence levels, change-load heatmap, transformation office governance and decision points. Wraps the repository's outcome-roadmap skill with a consulting transformation-programme layer. Use when planning a multi-year transformation, turnaround or post-merger programme."
---

# Transformation Roadmapper

> **A transformation roadmap is a sequence of decisions and gates, not a Gantt chart of hopes.**

Large transformations fail through overload, broken dependencies and benefits that never reach the P&L. A good roadmap sequences work in waves the organisation can absorb, makes the critical path visible, tracks each initiative through stage gates up to realised value, and names the decision points where leadership can stop, accelerate or redirect.

## When to use

- Use after `initiative-prioritizer` has produced a shortlist and must-dos.
- Use for multi-year transformations, turnarounds, cost programmes and integration programmes.
- Use to audit an existing roadmap for overload, missing dependencies or benefit inflation.
- Do not use for a single-team product roadmap; the repository's outcome-roadmap skill fits better.

## Delegation

If the `pm-execution` plugin is installed or the repository is readable, load `pm-execution/skills/outcome-roadmap/SKILL.md` for outcome framing, learning milestones and claim-lineage rules that keep delivery certainty honest. This skill adds the consulting layer: waves, critical path, stage gates to realised value, benefits ramp, change-load heatmap and transformation-office governance.

If the sibling skills are not available, apply the method below in full and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Prioritised initiatives with value and owners | The content of the roadmap | Run `initiative-prioritizer` |
| Dependencies | Sequence | Map with owners |
| Capacity and change load by function | Feasibility | Request; else flag `UNKNOWN` |
| Benefit estimates and their evidence | Benefits ramp | From `business-case-builder` |
| Fixed dates | Regulatory deadlines, contract expiries, budget cycles | List |
| Governance appetite | How leadership wants to steer | Ask |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Define waves

Group initiatives into waves with a purpose each:

- **Wave 1, stabilise and fund:** quick wins, must-dos, foundations (data, governance), and initiatives that release cash or capacity for later waves.
- **Wave 2, build:** capability-building and structural changes that depend on wave 1 foundations.
- **Wave 3, scale:** roll-out of proven pilots, larger bets.

Waves are logical, not fixed time boxes; state the expected timing as a range.

### Step 2: Map dependencies and the critical path

Draw dependencies between initiatives (data platform before analytics use cases; new organisation before process redesign). Identify the critical path: the chain whose delay delays the whole programme. Initiatives on the critical path get extra governance attention and contingency.

### Step 3: Define stage gates to realised value

Track each initiative through gates such as:

| Gate | Meaning | Evidence required |
|---|---|---|
| G0 Idea | Identified with an indicative value | Description, owner |
| G1 Validated | Value and feasibility tested | Business case or sized estimate |
| G2 Planned | Plan, budget and resources approved | Approved plan |
| G3 Executed | Implementation complete | Completion evidence |
| G4 Realised | Benefit visible in financial or KPI results | Finance-validated measurement |

Value at G1 is an `ESTIMATE`. Only G4 value counts as realised, and only once finance validates it. The gap between G1 and G4 totals is a key programme health measure.

### Step 4: Build the benefits ramp

For each wave, ramp benefits by quarter from start to run-rate, using the initiative's evidence rather than a uniform curve. Show the programme benefits ramp as a range, with the share of value at each gate. A roadmap that shows all value as committed when most is at G0 or G1 overstates certainty.

### Step 5: Check change load

Build a heatmap: functions or role groups on one axis, quarters on the other, cells showing how many initiatives change their work significantly. Where cells exceed what the organisation can absorb (agree a threshold with HR and leaders), re-sequence. Change overload is a leading cause of benefit slippage.

### Step 6: Design governance

- **Transformation office:** small team that runs the cadence, tracks gates and benefits, manages interdependencies and escalations.
- **Steering committee:** decides on gate approvals, re-prioritisation and escalations, on a fixed cadence.
- **Initiative owners:** line leaders accountable for delivering and realising value, not the transformation office.
- **Finance:** validates G4 benefits and baselines.

### Step 7: Set decision points

Name the points where leadership should decide to continue, accelerate, redirect or stop, with the evidence each decision needs (pilot results, G4 benefits in wave 1, critical-path status). A roadmap with no decision points commits the organisation to the original plan regardless of what it learns.

### Step 8: Present answer-first

Lead with the shape of the programme, the critical path, the value by gate, the biggest risks and the first decision point.

### Programme health indicators

Track these alongside the roadmap so leadership sees drift early:

- **Value leakage:** G1 value versus G4 realised value for completed initiatives.
- **Gate velocity:** median time initiatives spend at each gate; stalls at G2 often signal funding or capacity problems.
- **Critical-path slippage:** weeks of delay on the critical chain.
- **Change-load breaches:** functions above the agreed threshold this quarter.
- **Pipeline refill:** new initiatives entering G0 and G1, so the programme does not run dry after wave 1.

Each indicator needs a definition card (see `kpi-architect`) before it is reported.

## Output template

```markdown
## Transformation Roadmap: [Programme]

### Answer
[Waves, critical path, value by gate, first decision point]

### Waves
| Wave | Purpose | Initiatives | Timing (range) | Exit criteria |

### Dependencies and critical path
[List or diagram description; critical path highlighted]

### Stage-gate pipeline
| Initiative | Current gate | Value at gate (range, state) | Next gate date | Owner |

### Benefits ramp
| Quarter | G1 estimate (range) | Expected realised (G4) range | Assumptions |

### Change-load heatmap
| Function / role group | Q1 | Q2 | Q3 | Q4 | Over threshold? |

### Governance
| Body | Role | Cadence | Decision rights |

### Decision points
| Date / trigger | Decision | Evidence required | Owner |

### Risks
### What would change the roadmap
```

## Worked example (ILLUSTRATIVE)

Fictional client "Severn Rail Freight", a three-year cost and service transformation. Invented numbers.

**Waves:** wave 1 (months 0 to 9): fuel-efficiency driving programme, procurement renegotiation, data platform foundation. Wave 2 (months 6 to 24): predictive maintenance (depends on data platform), new crew-planning system. Wave 3 (months 18 to 36): network redesign using wave 2 data.

**Critical path:** data platform -> predictive maintenance -> network redesign. A three-month platform delay shifts the largest benefit by a similar period.

**Pipeline value:** 42m a year at G1 (`ESTIMATE`), of which 6m at G3 and 0 at G4 today. Only finance-validated G4 values will be reported as realised.

**Change load:** depot maintenance teams carry four major changes in quarters 3 and 4; crew planning moves to wave 2b to reduce overload.

**Answer:** "Run a three-wave programme with the data platform on the critical path. Expect 42m a year at full run-rate if wave 2 pilots succeed (`ESTIMATE`, Low to Medium confidence), with realised value starting in month 6. First decision point: month 9, continue to network redesign only if predictive maintenance pilots show availability gains above the agreed threshold."

## Failure modes and hard gates

- **Gantt of hopes:** no gates, no decision points. Hard gate: at least one decision point per wave.
- **Committed value at G0/G1** presented as realised or certain.
- **Ignoring change load.**
- **Critical path invisible.**
- **Transformation office owning benefits** instead of line owners.
- **Uniform benefit curves** not tied to initiative evidence.
- **Benefits counted before finance validation.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Waves have purposes and exit criteria.
- [ ] The critical path is visible.
- [ ] Value is shown by stage gate; only finance-validated value is called realised.
- [ ] The benefits ramp follows initiative evidence.
- [ ] The change-load heatmap has an agreed threshold.
- [ ] Each wave has at least one decision point.
- [ ] Line owners, not the transformation office, own benefits.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `TR`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each initiative's gate and value state, the critical path, change-load thresholds and decision points. Prohibited interpretations: G1 value is not committed savings; a planned date is not a delivery commitment until G2 approval.

## Related skills

- Upstream: `initiative-prioritizer`, `business-case-builder`, `operating-model-designer`, `cost-transformation-planner`.
- Next: `kpi-architect`, `steerco-pack-builder`, `change-adoption-planner`, `pmi-planner` for integration programmes.
- In this repository, if installed: `pm-execution` outcome-roadmap.
