---
name: pmi-planner
description: "Plan post-merger integration: integration thesis and approach, integration management office, pre-close clean-team and gun-jumping guardrails, Day 1 readiness (legal, people, customers, IT access, communications), a 100-day plan by workstream, synergy capture tracking, culture and talent retention, and transition service agreements for carve-outs. Use from deal signing through the first year after close, or when an integration is drifting."
---

# PMI Planner

> **Deals are won at signing and lost in integration. The first hundred days set the pattern.**

Post-merger integration (PMI) turns a deal thesis into an operating company. It requires a clear integration approach (absorb, merge, preserve, or a mix), a disciplined management office, a flawless Day 1, a focused 100-day plan, and early attention to the things that destroy value silently: talent loss, customer anxiety and culture clashes. Before close, it requires respecting the legal line on what the parties may do together.

## When to use

- Use after signing to plan integration through close and beyond.
- Use for carve-outs that need transition service agreements and separation planning.
- Use to rescue an integration that is drifting on synergies or culture.
- Do not use to give legal advice on competition or employment law; mark those items `UNKNOWN` until counsel confirms.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Deal thesis and synergy case | Integration exists to deliver it | From `synergy-modeler` and the deal team |
| Integration approach | Determines depth and speed | Decide with leadership |
| Close date and regulatory conditions | Constrains pre-close activity | From counsel |
| Clean-team rules | What can be shared before close | From counsel |
| Leadership appointments | Ownership of workstreams | Ask; people decisions belong to leadership |
| Jurisdictions | Employment, consultation and data rules vary | List; obligations `UNKNOWN` until advisers confirm |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Write the integration thesis and approach

State how the combination creates value (from the deal thesis) and choose the integration approach per area:

| Approach | When | Example |
|---|---|---|
| Preserve | Value depends on the target's autonomy | Keep brand, product team and culture |
| Absorb | Value depends on scale and standardisation | Move target into acquirer's systems and processes |
| Best of both | Both have strengths to keep | Choose systems and practices area by area |
| Transform | The combination becomes something new | New operating model for both |

Different areas can take different approaches. Over-integrating a business whose value lies in its autonomy is a common way to destroy what was bought.

Revisit the approach at the first 100-day review: evidence from early integration (attrition, customer reaction, synergy progress) may show an area needs a different approach.

### Step 2: Set up the integration management office

An IMO with a small dedicated team, a cadence (weekly workstream reviews, fortnightly steering committee), a single plan and risk register, an interdependency map, synergy tracking, and clear escalation. Workstream leads come from both organisations where possible.

### Step 3: Respect the pre-close line

Until close (and regulatory clearance), the parties remain independent competitors:

- No coordination of prices, customers, bids or commercial strategy.
- No acting as if the deal has closed (integrating operations, directing the target's business) before it legally has.
- Competitively sensitive information only via the clean team, under counsel's rules.
- Planning is allowed; implementation waits.

Every pre-close activity in the plan is reviewed against these guardrails. Specifics vary by jurisdiction and are confirmed by counsel; mark them `UNKNOWN` until then.

### Step 4: Plan Day 1

Day 1 must be uneventful for customers and employees. Checklist areas:

- **Legal and governance:** entity changes, signatories, delegated authorities, regulatory notifications.
- **People:** payroll continuity, benefits, reporting lines communicated, retention agreements in place.
- **Customers and suppliers:** communication, contact points, contract assignment issues, change-of-control clauses.
- **Finance:** bank accounts, cash management, reporting calendar, controls.
- **IT and access:** email and system access, security, help desk.
- **Communications:** internal and external messages, spokespeople, FAQ.

Each item: owner, status, test date. "Must work on Day 1" items are separated from "can wait".

### Step 5: Build the 100-day plan

By workstream: priorities that protect the base business, secure early synergies, make key organisation decisions, and set up longer-term integration. Each priority has an owner, milestone and dependency. Keep the 100-day list short enough that it actually happens.

### Step 6: Protect talent and customers

- **Talent:** identify critical roles and people by capability (not by name in widely shared documents); retention plans; early clarity on roles. Uncertainty drives departures.
- **Customers:** account plans for top customers, proactive contact, monitoring of churn signals, sales incentive alignment so sales teams do not fight over accounts.

### Step 7: Address culture deliberately

Assess differences that matter for the integration approach (decision-making speed, risk tolerance, customer orientation, ways of working). Use evidence from surveys and interviews, not stereotypes. Define the few behaviours the combined company needs and how leaders will model them.

### Step 8: Track synergies and integration health

Use the capture-tracking baseline from `synergy-modeler`. Track synergies through validation gates (identified, planned, implemented, realised, finance-validated). Track integration health: retention of critical roles, customer churn, employee engagement signals, Day 1 issues closed.

### Step 9: Plan transition services for carve-outs

If the deal is a carve-out, define transition service agreements: which services the seller provides, for how long, at what service levels and price basis, and the exit plan from each TSA. TSAs that run long are expensive and stall integration.

## Output template

```markdown
## Integration Plan: [Deal]

### Answer
[Approach by area, Day 1 readiness, 100-day priorities, top risks]

### Integration thesis and approach
| Area | Approach | Rationale |

### IMO and governance
| Forum | Members (roles) | Cadence | Decisions |

### Pre-close guardrails
| Activity | Allowed pre-close? | Counsel confirmed? |

### Day 1 checklist
| Area | Item | Owner | Status | Test date | Must-have? |

### 100-day plan
| Workstream | Priority | Owner | Milestone | Dependency |

### Talent and customer protection
### Culture plan
### Synergy and integration health tracking
| Metric | Baseline | Target (TARGET) | Current | Status |

### TSAs (carve-outs)
| Service | Provider | Duration | Exit plan |

### Risks
### What would change the plan
```

## Worked example (ILLUSTRATIVE)

Fictional deal: "Corrib Software" (large, process-driven) acquiring "Lark Analytics" (small, fast-moving product company). Invented content.

**Approach:** preserve Lark's product team and release cadence; absorb finance, HR and legal into Corrib; best of both for sales, with Lark's specialists as an overlay to Corrib's account teams.

**Pre-close:** joint planning of the sales overlay is allowed; contacting each other's customers about combined offers is not until close (`UNKNOWN` until counsel confirms timing).

**Day 1 issue found in testing:** Lark employees' expense cards were tied to a bank account in Lark's name that closes at completion; a replacement was set up before Day 1.

**100-day priorities:** retention of the eight critical engineering roles (identified by capability); top-30 customer outreach; finance integration; first cross-sell pilot with five Corrib accounts.

**Answer:** "Integrate the back office quickly, protect Lark's product engine, and test cross-selling with a pilot before setting revenue synergy targets. The biggest risk is engineering attrition; retention agreements and role clarity in the first 30 days are the main mitigation."

## Failure modes and hard gates

- **Gun-jumping:** acting as one company before close. Hard gate: pre-close activities listed with guardrail check and counsel status.
- **Over-integration** destroying the acquired value.
- **Day 1 surprises** in payroll, access or customer contracts.
- **Bloated 100-day plans.**
- **Ignoring talent flight and customer anxiety.**
- **Culture handled with slogans.**
- **Long-running TSAs.**
- **Naming individuals** in widely shared plans; use roles.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The integration approach is set per area.
- [ ] Pre-close activities are checked against guardrails, with counsel status.
- [ ] Day 1 items are tested and owned.
- [ ] The 100-day list is short enough to happen.
- [ ] Critical roles are protected, identified by capability.
- [ ] Synergy tracking uses validation gates.
- [ ] TSAs have exit plans.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `PMI`. Emit the standard block from `references/skill-chain-and-handoffs.md` with Day 1 readiness status, legal items `UNKNOWN` until counsel confirms, synergy tracking states and risks. Prohibited interpretations: a planned integration step is not legal clearance; synergy targets are not delivered results.

## Related skills

- Upstream: `synergy-modeler`, `commercial-due-diligence`, `operating-model-designer`.
- Next: `org-design-architect`, `change-adoption-planner`, `steerco-pack-builder`, `kpi-architect`, `transformation-roadmapper`.
