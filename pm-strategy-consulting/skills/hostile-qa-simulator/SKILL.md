---
name: hostile-qa-simulator
description: "Prepare for a tough executive, board or investment-committee session by simulating the hardest grounded questions each stakeholder persona is likely to ask, classifying them (data, logic, alternatives, implementation, politics), rating answer readiness, drafting answers and backup material, and separating genuine weaknesses from presentation issues. Wraps the repository's investment and strategy red-team skills with a consulting Q&A-rehearsal layer. Use before presenting a recommendation to sceptical decision-makers."
---

# Hostile Q&A Simulator

> **The question that sinks a recommendation is usually one the team privately knew about and hoped nobody would ask.**

Partners rehearse teams before big meetings by playing the hardest people in the room. This skill does that systematically: it builds personas from the actual stakeholders, generates the questions each is most likely to ask about this specific material, rates whether the team can answer, and tells the team which questions reveal a real weakness that should change the recommendation, not just the script.

## When to use

- Use before a board, steering committee, investment committee or CEO presentation.
- Use after the storyline or memo is drafted and before it is final.
- Use to stress-test a recommendation from the perspectives of different stakeholders.
- Do not use to generate generic objections. Every question must be grounded in the material or in a stakeholder's known position.

## Delegation

If the sibling plugins are installed or the repository is readable, load:

- `pm-business-case/skills/investment-red-team/SKILL.md` for investment-committee objections across CEO, CTO, CFO, Sales, Delivery, Customer and competitor views;
- `pm-execution/skills/strategy-red-team/SKILL.md` for testing load-bearing assumptions without manufacturing objections.

Run those first on the substance. This skill adds the rehearsal layer: stakeholder personas, question classification, answer readiness, answer drafting and backup planning.

If the sibling skills are not available, run Step 3 here in full and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| The material | Questions target it | Deck, memo or storyline |
| Audience list and their stakes | Personas | From `problem-framer` stakeholder map |
| Known positions and history | What each person cares about and has said | Ask the engagement lead |
| Upstream handoffs | Weak claims and blockers are where questions land | Collect |
| Meeting format and time | Number of questions realistically asked | Ask |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Build personas from real stakeholders

For each attendee (by role, not name in shared material): what they are accountable for, what they fear, what they have said about this topic, what evidence persuades them, and how the recommendation affects their area. Typical roles include CEO, CFO, COO, business-unit head, CIO or CTO, chief risk officer, HR, non-executive director, and the sponsor's internal rival.

### Step 2: Map the weak points in the material

From the handoffs and the material, list: claims marked `ASSUMPTION`, `ESTIMATE` with wide ranges, `UNKNOWN` and `STALE`; inherited P0 blockers; numbers that do not reconcile across pages; options dismissed quickly; implementation dependencies; people impacts. Questions concentrate on these.

### Step 3: Generate questions by persona and type

| Type | Examples |
|---|---|
| Data | "Where does this number come from? How old is it?" |
| Logic | "Why does A imply B? Could something else explain it?" |
| Alternatives | "Why not do nothing? Why not buy instead of build?" |
| Implementation | "Who will do this? With what capacity? What breaks first?" |
| Economics | "What if benefits are half? What is the payback if we slip a year?" |
| Risk and control | "What could go wrong that we cannot reverse?" |
| Politics and people | "What happens to my team? Who loses?" |

Generate the questions each persona would most plausibly ask, in their own voice, grounded in the weak points. Rank by likelihood and damage. Do not invent concerns a stakeholder has never shown and the material does not provoke.

Aim for a manageable bank: in most meetings only a handful of questions get asked, so depth on the likeliest and most damaging questions matters more than a long list.

### Step 4: Rate answer readiness

For each question:

- `READY`: a short, evidenced answer exists.
- `PARTIAL`: an answer exists but relies on weak evidence or needs backup.
- `NOT READY`: no good answer.

### Step 5: Classify the gap

For each `PARTIAL` or `NOT READY` question, decide:

- **Presentation issue:** the answer exists but the material does not show it. Fix the material or prepare backup.
- **Evidence gap:** the answer needs analysis not yet done. Do it if time allows, or acknowledge it as a condition.
- **Genuine weakness:** a good answer does not exist because the recommendation has a flaw. Escalate to the engagement lead; the recommendation may need to change.

The third category is the most valuable output. Do not script around it.

### Step 6: Draft answers

Answers lead with the direct answer, state the evidence and its state, acknowledge uncertainty honestly, and bridge back to the decision. Never draft an answer that claims more certainty than the evidence. "We do not know yet; here is how and when we will know" is a strong answer when true.

### Step 7: Plan backup material

For the top questions, specify backup pages or appendix items: what each shows, its source, and its evidence states. Feed these into `executive-deck-packager`.

### Step 8: Rehearse

Run a timed rehearsal order: the three most likely questions first, then the three most damaging. Note who on the team answers each.

## Output template

```markdown
## Q&A Preparation: [Meeting], [date]

### Headline
[Number of questions by readiness; genuine weaknesses found; recommended changes]

### Personas
| Role | Accountable for | Concerns | Known position | Persuaded by |

### Weak points in the material
| Item | Claim ID / page | State | Why it attracts questions |

### Question bank
| # | Persona | Type | Question (in their voice) | Likelihood | Damage | Readiness | Gap class |

### Draft answers (top questions)
| # | Answer | Evidence (claim IDs, states) | Owner on team |

### Genuine weaknesses for the engagement lead
### Backup material plan
### Rehearsal order
### What would change the recommendation
```

## Worked example (ILLUSTRATIVE)

Fictional client "Lomond Retail Bank", presenting a recommendation to close 30 branches to the board. Invented content.

**Weak points:** the customer attrition assumption after closures (`ASSUMPTION`, from one competitor's press statement); digital adoption among customers over 70 (`UNKNOWN`); savings estimate excludes lease exit costs for 8 branches (`FACT`, gap found in review).

**Questions:**
1. CFO (economics): "Your savings exclude lease exit costs for eight branches. What is the net figure?" Readiness: NOT READY. Gap class: evidence gap. Action: add lease exit costs before the board.
2. Non-executive director (risk and people): "What happens to older customers in towns where we close the last branch?" Readiness: PARTIAL. Gap class: genuine weakness, because adoption data for this group is `UNKNOWN` and regulatory expectations on access may apply. Escalated: the recommendation should separate last-branch-in-town closures into a second phase pending an access assessment.
3. CEO (alternatives): "Why not shared branches with other banks?" Readiness: READY (option assessed, evidence in appendix).

**Headline:** "11 questions prepared: 4 ready, 5 partial, 2 not ready. One genuine weakness changes the recommendation: last-branch-in-town closures move to phase two."

## Failure modes and hard gates

- **Generic objections** not grounded in the material or the people.
- **Manufactured hostility** that wastes preparation time.
- **Scripting around a genuine weakness.** Hard gate: genuine weaknesses go to the engagement lead and are listed in the output.
- **Answers more confident than the evidence.**
- **Naming individuals' private views** in material that may circulate. Use roles.
- **Ignoring people impacts** because they are uncomfortable.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Personas come from the real audience, by role.
- [ ] Questions are grounded in the material's weak points.
- [ ] Each question has a readiness rating and gap class.
- [ ] Genuine weaknesses are escalated, not scripted around.
- [ ] Draft answers claim no more than the evidence.
- [ ] Backup material is specified for top questions.
- [ ] A rehearsal order exists.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `QA`. Emit the standard block from `references/skill-chain-and-handoffs.md` listing genuine weaknesses and evidence gaps as unresolved items with owners. Prohibited interpretations: a `READY` answer means the team can respond, not that the underlying claim is a `FACT`.

## Related skills

- Upstream: `pyramid-story-builder`, `decision-memo-writer`, `executive-deck-packager`, `problem-framer` (stakeholder map).
- Next: back to the upstream analysis skill when a genuine weakness is found.
- In this repository, if installed: `pm-business-case` investment-red-team and `pm-execution` strategy-red-team.
