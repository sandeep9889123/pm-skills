---
name: engagement-scoper
description: "Turn a client ask into a scoped engagement: objectives and key question, in and out of scope, deliverables, a hypothesis-driven week-by-week workplan, team and client-side roles, governance cadence, data and access requirements, risks, assumptions and commercial structure options, without overpromising outcomes. Use when preparing a proposal, statement of work, internal project charter or kick-off plan for strategy work."
---

# Engagement Scoper

> **Most engagement problems are scoping problems that surfaced late.**

A strategy engagement succeeds or fails largely on what was agreed before it started: the question, the boundary, the deliverables, the client's own commitments, and what "done" means. This skill produces a scope and plan that a client sponsor can sign, a team can execute, and a reviewer can hold everyone to.

## When to use

- Use when a client, internal sponsor or leadership team asks for strategy help and a proposal, statement of work or project charter is needed.
- Use at kick-off to convert a signed proposal into a working plan.
- Use mid-engagement when scope is drifting and needs to be re-baselined.
- Do not use to price the work. Fees depend on firm-specific rates and policies; this skill describes commercial structures, not prices.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| The ask, verbatim, and who made it | Starting point for framing | Capture exactly |
| Sponsor and decision-maker | Who signs and who decides | Ask; they may differ |
| Deadline and why | Drives the plan | Ask; distinguish hard and soft deadlines |
| Budget envelope or resource limit | Bounds scope | Ask; mark `UNKNOWN` |
| Client team availability | Engagements stall without client time | Ask for named roles and hours |
| Data and access | Determines feasibility of analyses | Ask early |
| Prior work | Avoid redoing what exists | Request |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Frame the problem

Run `problem-framer` (or its core steps): situation, complication, key question, decision-maker, success criteria, constraints and the sponsor's hypothesis H0. The key question becomes the engagement objective.

### Step 2: Define scope precisely

- **In scope:** business units, geographies, products, functions, time horizon, types of analysis.
- **Out of scope:** the items most likely to be assumed in scope by someone (implementation, detailed IT design, legal advice, individual people decisions, tax, audit).
- **Assumptions the scope depends on:** data availability, client participation, access to stakeholders, decisions by certain dates.

### Step 3: Define deliverables as decisions and artifacts

For each deliverable: what it is, the decision it supports, its format, the acceptance criteria, and the date. Prefer deliverables that are decisions ("agreed target operating model") over activity descriptions ("conduct interviews"). Interviews and analyses are means, not deliverables.

### Step 4: Build a hypothesis-driven workplan

1. Draft a high-level issue tree and day-one hypotheses (`issue-tree-architect`, `hypothesis-builder`).
2. Map priority branches to analyses and modules.
3. Sequence by week: diagnostic phase, solution phase, synthesis and recommendation, with interim checkpoints.
4. Put the riskiest hypotheses and slowest data requests first.
5. Plan synthesis time explicitly; it is the most commonly squeezed activity.

### Step 5: Define team and client roles

- Consulting team roles and time.
- Client counterparts: sponsor, day-to-day lead, data owners, subject experts, with expected hours per week.
- Who reviews and approves deliverables.

Client time is a scoping input, not an afterthought. Without it, the plan is fiction.

### Step 6: Define governance

Steering committee members, cadence and decision rights; weekly working sessions; how scope changes are requested, assessed and approved; escalation path.

### Step 7: Specify data and access requirements

A first data request (feeds `fact-base-builder`), interview list by role, system access, confidentiality arrangements, and any clean-team or data-protection requirements. Mark items that gate the plan.

### Step 8: Record risks and assumptions

Typical risks: late data, unavailable stakeholders, sponsor change, scope creep, political sensitivity, a hypothesis that turns out to be the wrong question. Each with mitigation and owner.

### Step 9: Describe commercial structure options

Describe structures without setting prices: fixed fee for defined deliverables; time and materials with a cap; phased fees with go or no-go gates; outcome-linked components. For outcome-linked options, note the measurement and attribution problems and avoid committing to outcomes the team does not control. Prices, rates and contract terms are for the firm's own policies and legal review.

### Step 10: Check for overpromising

Read the scope as the most sceptical client stakeholder would, months later. Remove guarantees of results the engagement cannot control (revenue growth, savings realised, regulatory approval). Replace with deliverables and the evidence they will contain.

A scope is a living document only through change control: every change gets a version number, a reason and an approver.

### First-week kick-off checklist

- Key question and success criteria re-confirmed with the decision-maker, version recorded.
- Day-one hypotheses written and shared with the client lead (as hypotheses, not findings).
- Priority 1 data request issued with owners and dates.
- Interview programme scheduled, including at least one sceptic of the sponsor's view.
- Steering committee dates in calendars for the whole engagement.
- Ways of working agreed: weekly check-in, document repository, version naming, confidentiality rules.
- Risks reviewed and owners confirmed.
- The out-of-scope list read aloud to the client team, so it is heard, not just signed.

## Output template

```markdown
## Engagement Scope: [Client], [engagement name]

### Objective and key question
### Context (SCQ)
### Scope
- In scope:
- Out of scope:
- Scope assumptions:

### Deliverables
| Deliverable | Decision supported | Format | Acceptance criteria | Date |

### Workplan
| Week | Module | Hypotheses tested | Key analyses | Checkpoint |

### Team and client roles
| Role | Side | Name or role | Time commitment |

### Governance
| Forum | Members (roles) | Cadence | Decisions |

### Data and access requirements
| Item | Owner | Needed by | Gates plan? |

### Risks and mitigations
| Risk | Likelihood | Impact | Mitigation | Owner |

### Commercial structure options (no prices)
### Change-control process
### What would change the scope
```

## Worked example (ILLUSTRATIVE)

Fictional client "Pendle Building Products". Invented content.

**Ask:** "Help us decide whether to enter the modular housing market."

**Key question:** "Should Pendle enter modular housing components within three years, and if so, through which entry mode and with what investment envelope?"

**Out of scope:** factory engineering design, site selection negotiations, M&A target valuation (a separate engagement if acquisition is chosen), individual people decisions.

**Workplan (eight weeks):** weeks 1 to 2 market sizing and customer interviews (riskiest hypothesis first: will large housebuilders buy modular components from a non-specialist?); weeks 3 to 4 competitor and profit-pool analysis; weeks 5 to 6 entry options and economics; week 7 synthesis; week 8 board recommendation. Steering committee at weeks 2, 5 and 8.

**Client commitments:** a day-to-day lead at 50% time and access to five housebuilder customers for interviews by week 2. If customer access slips, the riskiest hypothesis cannot be tested and the plan shifts.

**Overpromising check:** removed "identify a 50m revenue opportunity" from the draft objective; the market size is unknown and the phrase prejudged the answer.

## Failure modes and hard gates

- **Activities as deliverables.**
- **Missing out-of-scope list.** Hard gate: out of scope is explicit.
- **Outcome guarantees** the team does not control.
- **No client time commitments.**
- **Synthesis squeezed into the last two days.**
- **Data requests discovered in week 3.**
- **Objective that contains the answer** (the sponsor's H0 as the objective).
- **Setting fees** without the firm's rates and policies. Out of scope for this skill.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The objective is the agreed key question, not H0.
- [ ] Out of scope is explicit.
- [ ] Deliverables are decisions or artifacts with acceptance criteria.
- [ ] The workplan tests the riskiest hypotheses first.
- [ ] Client time commitments are recorded.
- [ ] Commercial options carry no prices or outcome guarantees.
- [ ] The change-control process is stated.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `ES`. Emit the standard block from `references/skill-chain-and-handoffs.md` with scope assumptions, client commitments, and gating data items as unresolved where not yet confirmed. Prohibited interpretations: a scope is not a promise of findings; planned analyses are not completed evidence.

## Related skills

- Next: `problem-framer`, `issue-tree-architect`, `hypothesis-builder`, `fact-base-builder`, `steerco-pack-builder`.
- In this repository, if installed: `pm-prospect-discovery` for pre-RFP discovery before a proposal exists.
