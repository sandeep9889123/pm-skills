---
name: change-adoption-planner
description: "Plan change and adoption for a transformation: change impact assessment by stakeholder group, readiness and resistance diagnosis with root causes, an influence plan across understanding and conviction, role modelling, skills and formal reinforcement mechanisms, communication and training sequenced to the change, behavioural adoption metrics rather than activity counts, and a sustain plan. Use when a strategy, operating model, system or process change depends on people working differently."
---

# Change and Adoption Planner

> **A communication plan is not a change plan, and training attendance is not adoption.**

Most transformation value depends on people working differently: using a new system, following a new process, making decisions in a new forum. Change efforts fail when they stop at announcements and training sessions. This skill plans change from the impact on each group, diagnoses why people might resist, uses several reinforcing levers, and measures whether behaviour actually changed.

## When to use

- Use when a transformation, operating model, integration, system rollout or process change depends on behaviour change.
- Use when adoption of a launched change is below plan.
- Use alongside `transformation-roadmapper` to manage change load.
- Do not use as a substitute for fixing a design that does not work for the people using it; resistance is sometimes correct.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| The change, concretely | What will people do differently, from when | Describe in behaviours, not slogans |
| Affected groups and sizes | Impact differs by group | From the operating model or HR data |
| Leadership sponsors | Visible sponsorship drives adoption | Name roles |
| Current sentiment evidence | Surveys, interviews, past change history | Gather; mark `UNKNOWN` if none |
| Timeline and other concurrent changes | Change load | From the roadmap |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Describe the change as behaviours

For each affected group, write "from" and "to" behaviours: "From: approving discounts by email. To: submitting every discount above 5% through the deal desk tool within 24 hours." Vague changes ("be more data-driven") cannot be planned or measured.

### Step 2: Assess change impact by group

| Dimension | Question |
|---|---|
| Process | How much of their daily work changes? |
| Tools and systems | New tools to learn? |
| Role and reporting | Do reporting lines, decision rights or accountabilities change? |
| Skills | New skills needed? |
| Incentives | Do measures or rewards change? |
| Location and hours | Physical or schedule changes? |
| Job security perception | Is the change perceived as a threat? |

Rate impact (high, medium, low) with reasons. Combine with the roadmap to see cumulative change load per group over time.

### Step 3: Diagnose readiness and resistance

Use evidence (pulse surveys, interviews, focus groups, past change outcomes). For likely resistance, identify the root cause, because each needs a different response:

- **Do not understand** the reason or the change: explanation and dialogue.
- **Do not agree** it is right: engage on the evidence; listen for valid objections.
- **Cannot do it:** skills, tools, time or capacity.
- **Not rewarded or measured** for it: change formal mechanisms.
- **Fear of loss:** status, job, autonomy; address honestly and early.
- **Valid concern about the design:** feed back into the design.

### Step 4: Build the influence plan across four levers

Behaviour change is more likely when several levers reinforce each other:

1. **Understanding and conviction:** a change story that explains why, what and what it means for each group, told by leaders and repeated in two-way forums.
2. **Role modelling:** leaders and respected peers visibly doing the new behaviour; change champions in each group.
3. **Skills and capabilities:** training timed close to use, practice in real work, floor support during go-live.
4. **Formal mechanisms:** processes, systems, KPIs, incentives and policies aligned with the new behaviour; removal of the old way where possible.

For each high-impact group, specify actions on all four levers.

### Step 5: Sequence communication and training

Communication: sponsor announcements, manager cascades with briefing packs, two-way sessions, FAQs updated from real questions, and feedback channels. Training: role-based, timed close to go-live, with practice and support. Sequence both to the roadmap and avoid peak change-load periods.

Where adoption lags in one group, return to Step 3 for that group: the root cause is often different from the one assumed at the start.

### Step 6: Define adoption metrics

Measure behaviour, not activity:

| Activity metric (weak) | Adoption metric (strong) |
|---|---|
| Training attendance | Share of transactions done in the new process |
| Emails sent | Share of target users active weekly in the new tool |
| Town halls held | Decisions taken in the new forum vs outside it |
| Champions appointed | Error or rework rate in the new process |

Set baselines and targets (`TARGET`) with owners; report adoption by group to find laggards.

### Step 7: Plan sustainment

Remove old tools and workarounds after a defined period, embed new behaviours in performance management, keep champions active, and review adoption metrics in regular governance (`steerco-pack-builder`). Plan for the dip in productivity that often follows go-live.

### Step 8: Present answer-first

The groups most affected, the main resistance causes, the plan on four levers for each, adoption metrics, and the risks to adoption.

## Output template

```markdown
## Change and Adoption Plan: [Change]

### Answer
[Most affected groups, main resistance causes, key levers, adoption targets; states]

### From / to behaviours
| Group | From | To | Starting when |

### Change impact
| Group | Size | Process | Tools | Role | Skills | Incentives | Overall impact |

### Change load over time
| Group | Q1 | Q2 | Q3 | Q4 |

### Readiness and resistance
| Group | Evidence | Likely resistance | Root cause | Response |

### Influence plan
| Group | Understanding and conviction | Role modelling | Skills | Formal mechanisms |

### Communication and training sequence
### Adoption metrics
| Metric | Group | Baseline | Target (TARGET) | Owner | Source |

### Sustain plan
### What would change the plan
```

## Worked example (ILLUSTRATIVE)

Fictional client "Wexley Distribution" introducing a deal desk for discount approvals (from `pricing-strategist`). Invented content.

**From/to (sales representatives):** from negotiating discounts freely within personal authority; to submitting discounts above 5% to the deal desk, with a 24-hour turnaround.

**Impact:** high for 140 sales representatives (process, tool, perceived autonomy); medium for 12 sales managers; high for a new six-person deal desk.

**Resistance diagnosis (from 15 interviews and a pulse survey, n = 96):** representatives fear losing deals to slow approvals (fear of loss and capacity concern, `INFERENCE`); commission is paid on revenue, not margin (formal mechanism, `FACT`).

**Influence plan:** sales director and two top-performing representatives pilot the desk first (role modelling); commission plan adds a margin component from next quarter (formal mechanism); 24-hour SLA published and reported weekly (addresses the fear); short training plus desk support during the first month (skills).

**Adoption metrics:** share of discounts above 5% approved through the desk (baseline 0%, target 90% by month three, `TARGET`); average pocket price versus band (guardrail: win rate).

**Answer:** "Adoption depends more on the commission change and the turnaround guarantee than on communication. Without the margin component, representatives are rewarded for bypassing the desk (`INFERENCE`)."

## Failure modes and hard gates

- **Communication plan presented as change plan.** Hard gate: all four levers addressed for each high-impact group.
- **Training attendance as adoption.** Hard gate: at least one behavioural adoption metric per group.
- **Vague behaviours.**
- **Treating all resistance as irrational.**
- **Ignoring incentives** that reward the old behaviour.
- **Change overload** from concurrent initiatives.
- **No sustain plan.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Changes are written as from/to behaviours.
- [ ] Impact is rated by group with reasons.
- [ ] Resistance has evidence and a root cause.
- [ ] All four levers are covered for high-impact groups.
- [ ] Training is timed close to use.
- [ ] At least one behavioural adoption metric per group.
- [ ] A sustain plan removes old workarounds.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `CA`. Emit the standard block from `references/skill-chain-and-handoffs.md` with impact ratings, resistance evidence and states, and adoption metrics with targets. Prohibited interpretations: a plan is not adoption; survey sentiment is not behaviour.

## Related skills

- Upstream: `operating-model-designer`, `org-design-architect`, `transformation-roadmapper`, `pmi-planner`.
- Next: `kpi-architect`, `steerco-pack-builder`.
