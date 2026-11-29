---
name: steerco-pack-builder
description: "Build a steering committee pack that drives decisions, not just reports status: objective RAG criteria, progress against plan and gates, KPIs and benefits versus targets with evidence states, decisions required with options and a recommendation, risks and issues with escalation, inherited blockers, and next-period focus, with a guard against watermelon reporting (green outside, red inside). Use for recurring programme, transformation, integration or engagement steering committees."
---

# Steerco Pack Builder

> **A steering committee exists to decide. A pack that only reports status wastes the most expensive hour in the programme.**

Steering committees often receive long status decks where everything is green until suddenly it is red. This skill builds a pack that leads with the decisions needed, uses objective status criteria so colours mean something, shows benefits honestly by validation stage, and surfaces risks early enough for leaders to act.

## When to use

- Use for recurring steering committees of transformations, integrations, large projects and consulting engagements.
- Use to redesign a pack that leaders say they do not read.
- Use when a programme's reported status and its actual health seem to differ.
- Do not use for one-off decision papers; use `decision-memo-writer`.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Committee members and decision rights | The pack serves their decisions | From governance design |
| Plan baseline | Progress is measured against it | From `transformation-roadmapper` or the workplan |
| KPI and benefit definitions | Status must be measurable | From `kpi-architect`, `business-case-builder` |
| Workstream updates with evidence | Raw content | Collect with a standard template |
| Open decisions and escalations | The heart of the pack | Collect from workstream leads |
| Previous pack and actions | Continuity | Retrieve |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Define objective RAG criteria once

Write criteria the whole programme uses, for example:

| Status | Schedule | Benefits | Budget | Risk |
|---|---|---|---|---|
| Green | Milestones on plan or less than 2 weeks late | Forecast within 5% of target | Within 5% | No high risks without mitigation |
| Amber | 2 to 6 weeks late, recovery plan exists | 5 to 15% below target | 5 to 10% over | High risk with mitigation in progress |
| Red | More than 6 weeks late or no recovery plan | More than 15% below target | More than 10% over | High risk without mitigation |

Adjust thresholds with the sponsor and keep them stable. Status is set by the criteria, not by the workstream lead's mood. Add a "trend" arrow so improving ambers and worsening greens are visible.

### Step 2: Lead with decisions required

The first content page lists decisions needed today: the question, options, recommendation, consequence of delay, and owner. If no decisions are needed, say so and shorten the meeting.

### Step 3: Summarise programme health

One page: overall status with the criterion that drives it, top three issues, benefits position, and the critical path status. Mismatches between workstream colours and the overall colour are explained.

### Step 4: Report progress against plan and gates

Milestones due this period (met, missed, at risk), initiatives by stage gate, and movement since last time. Use the plan baseline; re-baselining must be explicit and approved, never silent.

### Step 5: Report KPIs and benefits with evidence states

Show benefits by validation stage: identified, planned, implemented, realised, finance-validated. Only finance-validated benefits are described as achieved. Show KPIs with baselines, targets (`TARGET`) and current values, plus guardrail metrics. Missing data is `UNKNOWN`, not omitted.

### Step 6: Show risks and issues with escalation

Risks (could happen) and issues (happening) with impact, likelihood, owner, mitigation and what is needed from the committee. Escalate early: a risk that needs a decision should reach the committee before it becomes an issue.

### Step 7: Run the watermelon check

Before release, test for green-outside, red-inside reporting:

- Is any workstream green while its milestones slipped or its benefits forecast fell?
- Are there red items in workstream detail that are amber or green in the summary?
- Have any targets or baselines changed without approval?
- Are inherited P0 blockers from upstream analyses still open but absent from the pack?
- Is any status based on activity ("workshops held") rather than outcomes?

Fix mismatches or explain them on the summary page.

### Step 8: Close with actions and next focus

Actions from the last meeting with status, new actions with owners and dates, and the focus for the next period.

### Status language

Use plain statements with evidence: "Milestone M4 is three weeks late because supplier data arrived late; recovery plan adds a weekend cutover; new date 14 May." Avoid "on track overall", "minor delays" and "progressing well" without numbers. Write risks as cause, event and consequence. Write asks to the committee as specific decisions with a date.

If the same risk appears in three consecutive packs without a change in mitigation, escalate it as a decision rather than reporting it again.

### Meeting design

- Send the pack at least two working days before the meeting; the meeting discusses, it does not read.
- Spend most of the time on decisions and escalations, little on status already in the pack.
- Invite workstream leads only for their decision items.
- Record decisions and actions in the room, with owners and dates, and circulate within a day.
- Keep the pack format stable between meetings so changes stand out.
- Review the RAG criteria themselves every few months; criteria that never produce red may be too loose.

## Output template

```markdown
## Steering Committee Pack: [Programme], [date], meeting [n]

### Decisions required today
| # | Decision | Options | Recommendation | Consequence of delay | Owner |

### Programme health
| Dimension | Status | Trend | Driving criterion | Comment |

### Progress against plan
| Milestone | Due | Status | Note |

### Stage-gate movement
| Gate | Count last period | Count now | Value (state) |

### Benefits by validation stage
| Stage | Value | Change since last | Note |

### KPIs and guardrails
| KPI | Baseline | Target (TARGET) | Current | Status | Guardrail status |

### Risks and issues
| Item | Type | Impact | Owner | Mitigation | Ask of committee |

### Watermelon check
| Check | Result |

### Inherited blockers
### Actions
| Action | Owner | Due | Status |

### Next period focus
### What would change the recommendations on today's decisions
```

## Worked example (ILLUSTRATIVE)

Fictional programme: "Thornbury Retail" supply-chain transformation, steering committee 7. Invented content.

**Decisions required:** approve a six-week delay to the warehouse management system go-live in two sites to fix data quality issues (options: delay, go live with manual workarounds, go live in one site only). Recommendation: one site now, second site after six weeks. Consequence of delay: about 0.4m of benefits shift by a quarter (`ESTIMATE`).

**Watermelon check found:** the inventory workstream reported green, but two of its three milestones slipped by four weeks (amber under the criteria), and its benefit forecast fell 9% (amber). Status corrected to amber with an improving trend, and the summary explains the change.

**Benefits:** 18m identified, 11m implemented, 4m finance-validated (`FACT` for validated). The pack describes only the 4m as achieved.

## Failure modes and hard gates

- **Status without criteria.** Hard gate: RAG set by written criteria.
- **No decisions page** or decisions buried at the end.
- **Benefits claimed before validation.**
- **Silent re-baselining.**
- **Watermelon reporting.** Hard gate: the watermelon check appears in every pack.
- **Activity reported as progress.**
- **Dropped blockers** from earlier analyses.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] RAG criteria are written and applied.
- [ ] Decisions come first.
- [ ] Benefits are shown by validation stage.
- [ ] Re-baselining is explicit.
- [ ] The watermelon check is recorded.
- [ ] Inherited blockers are listed.
- [ ] Actions have owners and dates.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `SC`. Emit the standard block from `references/skill-chain-and-handoffs.md` with status criteria, benefit validation stages, open decisions and blockers. Prohibited interpretations: a green status is valid only under the stated criteria; identified or implemented benefits are not realised.

## Related skills

- Upstream: `transformation-roadmapper`, `kpi-architect`, `business-case-builder`, `pmi-planner`.
- Next: `decision-memo-writer` for decisions that need a full paper, `hostile-qa-simulator` before contentious meetings, `exhibit-designer` for charts.
