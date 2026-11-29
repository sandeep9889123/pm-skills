---
name: decision-memo-writer
description: "Write a decision memo that gets a clear decision from an executive or committee: the decision required, the recommendation answer-first, options considered including do nothing, criteria, evidence with states, risks, the strongest case against, what would change the recommendation, the ask, owner and deadline, in one-page and full versions. Wraps the repository's business-case decision workflow and investment red team with a consulting memo layer. Use when a recommendation must become a documented decision."
---

# Decision Memo Writer

> **A decision memo succeeds when the reader can decide after reading it, and can later see exactly what they decided and why.**

Many recommendations die in "let's discuss further". A decision memo prevents that by stating the decision required up front, giving the recommendation answer-first, showing the options and the evidence honestly, naming what would change the answer, and ending with a specific ask, owner and deadline. It also becomes the record of what was known when the decision was made.

## When to use

- Use when a recommendation needs a formal decision from an executive, committee or board.
- Use to pre-read a steering committee or investment committee meeting.
- Use to record a decision and its rationale for later review.
- Do not use for status updates (use `steerco-pack-builder`) or for open-ended discussion papers.

## Delegation

The repository's `pm-business-case` plugin contains a gated decision workflow (`pm-business-case/commands/business-case-decision.md`) and an investment red-team skill (`pm-business-case/skills/investment-red-team/SKILL.md`). If that plugin is installed or the repository is readable, run the red team on the recommendation before writing, and follow the decision workflow's gate rules for investment decisions. This skill adds the consulting memo layer: structure, one-page compression, the ask and the decision record. If the sibling plugin is not available, run the counter-case step below yourself and say so. Do not claim the red team ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Decision-maker(s) and forum | The memo is written for them | Ask |
| Exact decision required | "Approve 4m for phase 1", not "discuss strategy" | Draft and confirm |
| Recommendation and its evidence | Core content | Upstream handoffs |
| Options considered | Shows the choice is real | From `strategic-options-grid` |
| Deadline and cost of delay | Creates honest urgency | Ask; do not invent urgency |
| Inherited blockers | Must be visible | Upstream handoffs |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Write the decision line first

The first line states the decision required in one sentence, with amount, scope and deadline: "Decision required: approve 4.2m and a 12-week pilot of automated claims triage in two regions, by 15 March." If you cannot write this line, the memo is not ready.

### Step 2: Write the recommendation answer-first

One to three sentences: what we recommend, the decision status (`RECOMMEND | RECOMMEND WITH CONDITIONS | TEST FIRST | HOLD | REFRAME | NOT READY`), the main reason, and the evidence state of that reason. Conditions are explicit.

### Step 3: Present the options fairly

Include do nothing and at least one credible alternative. For each: what it is, its main benefit, its main cost or risk, and why it was not recommended. Write the alternatives so their advocates would accept the description.

### Step 4: Show criteria and evidence

State the criteria used (owned by the decision-maker) and the evidence for the recommendation against each, with claim IDs and states. Keep numbers to those that matter for the decision; the rest go to an appendix.

### Step 5: Write the strongest case against

Run the red team (sibling skill if available, or `hostile-qa-simulator`). Put the strongest argument against the recommendation in the memo, in a form its proponent would recognise, and the response to it. If there is no good response, the recommendation should change, not the memo.

### Step 6: State risks, conditions and what would change the answer

- Main risks with mitigation and owner.
- Inherited P0 blockers, each with what would resolve it and by when.
- The specific evidence that would change the recommendation.
- Review date: when the decision will be revisited and against what results.

### Step 7: Make the ask and record

End with the ask: approve, reject, or approve with changes, by whom, by when. After the meeting, record the decision taken, any conditions, dissent if any, and the date, in the memo's decision record.

### Step 8: Produce two lengths

- **One-page version:** decision line, recommendation, three reasons, options table, the strongest objection and response, risks and blockers, the ask.
- **Full version:** adds the evidence detail and appendices.

The one-page version must not drop conditions or blockers that appear in the full version.

### Writing rules

- Short sentences, plain words, no jargon the decision-maker would not use.
- Numbers with units, periods and evidence states; ranges where inputs are ranges.
- Every claim traceable to a claim ID or an appendix item.
- No adjectives doing the work of evidence ("significant", "massive", "best-in-class") unless quantified.
- Tables for comparisons, prose for reasoning.
- The memo reads correctly if only the bold lines and the first sentence of each section are read.
- Neutral description of options the recommendation rejects; their advocates may be in the room.
- If a fact will be out of date by the meeting date, say when it was measured.

## Output template

```markdown
# Decision Memo: [Title]

**Decision required:** [one sentence with amount, scope, deadline]
**Decision-maker / forum:** **Date:** **Author:**

## Recommendation
[Status; one to three sentences; evidence state]

## Why (three reasons)
1. [Reason, claim ID, state]
2.
3.

## Options considered
| Option | Benefit | Cost / risk | Why not recommended |

## Criteria and evidence
| Criterion (owner) | Evidence | State |

## Strongest case against, and response

## Risks and conditions
| Risk / blocker | Mitigation or resolution | Owner | By when |

## What would change this recommendation

## The ask
[Approve / reject / amend; by whom; by when]

## Decision record (completed after the meeting)
| Decision taken | Conditions | Dissent | Date | Review date |
```

## Worked example (ILLUSTRATIVE)

Fictional client "Wrenfield Councils Shared Services" deciding whether to consolidate three payroll teams. Invented content.

**Decision required:** "Approve consolidation of three payroll teams into one shared service, a 1.1m one-off budget and an 18-month transition, by the 30 June board."

**Recommendation:** "RECOMMEND WITH CONDITIONS. Consolidation likely reduces payroll cost per payslip by 20 to 30% (`ESTIMATE`, benchmark of four comparable shared services, BM-002) and reduces error rates through one process (`INFERENCE`). Condition: proceed past month 6 only if the payroll system upgrade passes its parallel-run test."

**Options:** do nothing (no transition risk, but cost and error gaps persist); outsource payroll (lowest unit cost in two vendor quotes, but exit flexibility and data residency terms are `UNKNOWN`); consolidate in-house (recommended).

**Strongest case against:** "Two of the three teams sit in different employment frameworks; harmonising terms may cost more and take longer than the estimate." Response: legal advice on harmonisation is pending (`UNKNOWN`, blocker), so the recommendation is conditional and the one-off budget includes a stated contingency.

**What would change it:** if legal advice shows harmonisation costs above the contingency, outsourcing moves ahead on the criteria.

## Failure modes and hard gates

- **No decision line.** Hard gate: the memo opens with the exact decision required.
- **Recommendation without status or evidence state.**
- **Strawman options.**
- **Missing strongest case against.**
- **One-pager drops conditions.** Hard gate: conditions and P0 blockers appear in every version.
- **Invented urgency** to force a decision.
- **No record of what was decided.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The first line is the exact decision required.
- [ ] The recommendation carries a status and evidence state.
- [ ] Options include do nothing, described fairly.
- [ ] The strongest case against appears with a response.
- [ ] Conditions and blockers appear in both versions.
- [ ] The ask names who decides and by when.
- [ ] The decision record is ready to complete after the meeting.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `DM`. Emit the standard block from `references/skill-chain-and-handoffs.md` with restated claim IDs, the recommendation as a `PROPOSAL`, and the decision record once completed. Prohibited interpretations: a memo is not a decision until the decision record is filled; an approved recommendation does not make its estimates facts.

## Related skills

- Upstream: `pyramid-story-builder`, `business-case-builder`, `strategic-options-grid`, `hostile-qa-simulator`.
- Next: `steerco-pack-builder` for tracking, `kpi-architect` for review metrics.
- In this repository, if installed: `pm-business-case` decision workflow and investment red team.
