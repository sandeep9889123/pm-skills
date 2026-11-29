---
name: problem-framer
description: "Turn a vague client ask into a sharp, decision-linked key question using Situation-Complication-Question, decision-maker mapping, success criteria, scope boundaries and alternative framings. Use when starting an engagement, when the stated problem may be a symptom, or when stakeholders disagree on what is being solved."
---

# Problem Framer

> **A well-framed problem is half solved. A badly framed one gets solved perfectly and still fails.**

The first deliverable of any strategy engagement is not an analysis. It is a single key question that the decision-maker agrees is worth answering, bounded tightly enough to answer in the time available, and phrased so that it does not smuggle in the answer.

## When to use

- Use at the start of an engagement, project, or internal strategy effort, before any issue tree or analysis.
- Use when the ask arrives as a solution ("we need an AI strategy", "cut 10% of cost") rather than as a problem.
- Use when stakeholders describe different problems with the same words.
- Use when an engagement is drifting and the team needs to re-anchor on what decision the work supports.
- Do not use for an already agreed, well-scoped analytical task. Go straight to `issue-tree-architect` or the analysis skill.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Decision-maker(s) | A question without an owner produces a report, not a decision | Ask. Mark `UNKNOWN`; the frame is provisional |
| The triggering event | Distinguishes symptom from cause | Ask what changed and when |
| What the sponsor believes the answer is | Must be recorded as hypothesis H0, not hidden | Ask directly; it always exists |
| Decision deadline and engagement time box | Bounds the question | Ask; do not assume a quarter |
| Constraints and non-negotiables | Defines the solution space | Record as stated; challenge only if they kill every option |
| Success measure | Makes "solved" observable | Draft one and label it `PROPOSAL` |
| Evidence already available | Avoids reframing on rumour | List with evidence states |

Infer low-risk context, state it as an assumption, and ask only about gaps that would change the frame.

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Capture the ask verbatim

Write down exactly what was asked, by whom, and in what words. Do not paraphrase yet. The wording often reveals the embedded answer ("How do we launch X" assumes X should launch).

### Step 2: Separate symptom, problem and solution

Sort every element of the ask into one of three bins:

| Bin | Test | Example |
|---|---|---|
| Symptom | An observable signal that something is wrong | "Margins fell three points" |
| Problem | The gap between current and desired state that matters to the decision-maker | "We cannot fund the growth plan at current returns" |
| Solution | A proposed action | "Close the northern plant" |

A solution in the ask becomes hypothesis H0. It does not become the key question.

### Step 3: Build the Situation-Complication-Question

- **Situation:** the stable context the audience already accepts. Facts only, labelled.
- **Complication:** what changed, or what makes the situation untenable. This is where evidence states matter most; a complication built on rumour produces a fake burning platform.
- **Question:** the single question the complication raises for this decision-maker.

If the complication is `UNKNOWN` or `ASSUMPTION`, say so. A framing exercise can legitimately conclude "first establish whether the complication is real".

### Step 4: Climb and descend the why/how ladder

Generate alternative framings at different altitudes:

- Ask "why does that matter?" two or three times to move up toward the real objective.
- Ask "how might we?" to move down toward actionable scope.

Pick the altitude where the decision-maker has authority and the team can answer in the time available. A question above the decision-maker's authority cannot be acted on. A question below it solves a fragment.

### Step 5: Write three to five candidate key questions

Each candidate must be:

- **Specific:** names the business, unit, geography and decision.
- **Measurable:** contains or implies a success measure.
- **Action-oriented:** answerable with a choice, not a description.
- **Relevant:** matters to the named decision-maker.
- **Time-bound:** names the horizon.
- **Answer-neutral:** does not contain H0 in its wording.

Then add at least one deliberately different framing (for example, a growth framing when the ask was a cost framing) so the decision-maker chooses consciously.

### Step 6: Define success, scope and constraints

- Success criteria: how the decision-maker will judge the answer. Label any target as `TARGET` or `PROPOSAL` until the owner approves it.
- In scope and out of scope: explicit lists. "Out of scope" protects the team and is the most negotiated line in a real engagement.
- Constraints: budget, capital, people, regulation, timing, brand, contractual. Mark which are hard and which are preferences.
- Forbidden answers: options the decision-maker has ruled out. Record them, and record the cost of ruling them out if evidence suggests it is material.

### Step 7: Map stakeholders to the question

For each key stakeholder record: their stake, their likely preferred answer (as a hypothesis), their influence on the decision, and what evidence would move them. This list feeds `hostile-qa-simulator` later.

### Step 8: Run the "so what would you do differently" test

For the chosen key question, ask: if the answer came back A, what would the decision-maker do? If B? If both answers lead to the same action, the question is not decision-relevant. Reframe.

### Step 9: Agree and freeze

Present the frame to the decision-maker for explicit agreement. Record the version and date. Any later change to the key question is a scope change, not a refinement.

## Output template

```markdown
## Problem Frame: [Engagement / initiative]

### Key question (version, date, status: DRAFT | AGREED)
[One sentence, answer-neutral, specific, time-bound]

### Situation-Complication-Question
- Situation: [facts, each with state]
- Complication: [what changed, with state and source]
- Question: [the key question]

### Decision-maker and deadline
| Decision-maker | Decision | Deadline | Authority limits |

### Success criteria
| Criterion | Measure | Threshold | State (TARGET / PROPOSAL / owner-approved) |

### Scope
- In scope:
- Out of scope:
- Hard constraints:
- Preferences (negotiable):
- Forbidden answers and their possible cost:

### Hypothesis H0 (the answer already in the room)
[Statement, who holds it, kill test that would disprove it]

### Alternative framings considered
| Framing | Altitude | Why chosen / rejected |

### Stakeholder map
| Stakeholder | Stake | Likely preferred answer (hypothesis) | Influence | Evidence that would move them |

### "So what would you do differently" test
| If the answer is | The decision-maker would |

### What would change the answer
[Evidence or events that would force a reframe]

### Open items
| Item | State | Owner | Needed by |
```

## Worked example (ILLUSTRATIVE)

All names and numbers are invented to show the mechanics. They are not benchmarks.

**Ask, verbatim:** "Our CEO wants a plan to close two of our five distribution centres to restore margins." Client: a fictional regional grocery chain, "Northfield Grocers".

**Sorting:** Symptom: EBITDA margin fell from 5.1% to 3.4% over two years (`FACT`, audited accounts provided by client). Problem: the board will not approve the store refurbishment programme at current returns (`FACT`, board minutes cited by CFO). Solution: close two distribution centres (this becomes H0).

**Why ladder:** Why close DCs? To cut logistics cost. Why cut logistics cost? To restore margin. Why restore margin? To fund refurbishment, which management believes drives like-for-like sales (`ASSUMPTION`, no evidence yet).

**Candidate key questions:**

1. "Which two DCs should Northfield close by Q3?" (contains H0, rejected as the key question)
2. "How can Northfield restore EBITDA margin to at least 4.5% within 18 months while protecting service levels?" (answer-neutral, chosen draft)
3. "Is the refurbishment programme the best use of capital, and how should it be funded?" (alternative altitude: questions the capital plan itself)

**Margin bridge check before freezing:** the client's own management accounts show the 1.7 point decline splits roughly 0.4 points logistics, 0.9 points shrink and markdowns, 0.4 points labour (`FACT`, client data, unaudited). This makes H0 a partial answer at best, and the frame is widened from "logistics" to "margin".

**H0 kill test:** if DC consolidation savings net of transition cost and service-level penalties are below 0.3 points of margin, H0 cannot be the primary lever.

**"So what" test:** if margin recovery is mainly shrink, the action is store operations and loss prevention, not network redesign. The question is decision-relevant.

**Status:** DRAFT, pending CEO agreement. Open item: CEO's success threshold of 4.5% is `PROPOSAL` until confirmed.

## Failure modes and hard gates

- **Solving the solution:** adopting H0 as the key question. Hard gate: the key question may not contain the sponsor's proposed action.
- **Topic, not question:** "Digital strategy" is a topic. A key question has a decision and a verb.
- **Boiling the ocean:** a question the team cannot answer in the time box. Narrow the altitude or extend the time box explicitly.
- **Owner-less question:** no named decision-maker. Hard gate: mark the frame `NOT READY` until one exists.
- **Fake complication:** a burning platform built on unverified claims. The complication's evidence state must be visible.
- **Unmeasurable success:** "be more customer-centric". Convert to an observable measure or mark `UNKNOWN`.
- **Silent scope creep:** the key question changes without a version change.
- **Ignoring forbidden answers' cost:** ruling out an option is the decision-maker's right; hiding what it costs is not.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The key question is one sentence, answer-neutral and time-bound.
- [ ] The decision-maker is named by role and has agreed, or the frame is marked DRAFT.
- [ ] H0 is written down with its kill test.
- [ ] The complication's evidence state is visible.
- [ ] In-scope and out-of-scope lists both exist.
- [ ] The 'so what would you do differently' test changes the action between answers.
- [ ] Open items have owners and dates.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `PF`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Minimum content: the key question and its status, the complication with its evidence state, H0 with its kill test, success criteria with their states, and any `UNKNOWN` that could force a reframe. Prohibited interpretation: an agreed frame is not evidence that the complication is true.

## Related skills

- Next in this plugin: `issue-tree-architect` (structure the question), `hypothesis-builder` (day-one answer and kill tests), `engagement-scoper` (turn the frame into a workplan).
- Upstream: `situation-assessor` when the complication itself is disputed.
- In this repository, `pm-prospect-discovery` covers pre-RFP problem hypotheses for sales-led engagements, if installed.
