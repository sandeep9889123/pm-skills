---
name: pyramid-story-builder
description: "Build an answer-first storyline using the Pyramid Principle: SCQA introduction, a governing thought, a MECE key line of supporting arguments, inductive or deductive grouping, vertical question-and-answer logic, and a ghost-deck sequence of action titles, while carrying each argument's evidence state and inherited blockers into the story. Use when turning analysis into a recommendation for executives, structuring a deck, memo or presentation, or fixing a storyline that buries the answer."
---

# Pyramid Story Builder

> **Lead with the answer. Then prove it. And never let the leading sentence claim more than the proof supports.**

Executives read the top of the page and stop. The Pyramid Principle puts the governing thought first, groups the supporting arguments beneath it, and places evidence at the bottom, so a reader gets the answer in one sentence and the reasoning in three to five more. This skill builds that structure and adds one rule the classic method does not state: answer-first is an ordering rule, and it never upgrades evidence.

## When to use

- Use when analysis is done (or substantially done) and must become a recommendation.
- Use to structure a deck, memo, email to a CEO, board paper or talk.
- Use to repair a storyline that walks through the analysis chronologically and reveals the answer on page 40.
- Do not use before hypotheses have been tested; a polished story on untested hypotheses is the most dangerous artifact in consulting.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Audience and their question | The pyramid answers their question, not ours | Use the key question from `problem-framer` |
| What the audience already knows and believes | Sets the Situation and the tone | Ask |
| Findings with evidence states | The material for the pyramid | Gather upstream Reliability Handoffs |
| Decision required from the audience | The story must end in an ask | Ask |
| Format and length | Deck, memo, 5-minute verbal | Ask |
| Inherited blockers | Must survive into the story | From upstream handoffs |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Inherit before writing

Collect the Reliability Handoffs from upstream skills. List every material claim you intend to use with its claim ID and state, and every unresolved P0 blocker. The story is built from this list, not from memory of the analysis.

### Step 2: Write the SCQA introduction

- **Situation:** what the audience already accepts as true. Short, factual.
- **Complication:** what changed or what creates tension. Its evidence state must be visible if it is anything less than `FACT`.
- **Question:** the question the complication raises in the audience's mind.
- **Answer:** the governing thought.

Variants exist (starting with the complication for an urgent audience, starting with the answer for a sponsor who knows the context). Choose deliberately.

### Step 3: Write the governing thought

One sentence that answers the audience's question and implies an action. Then calibrate it: the governing thought may not be stronger than its weakest load-bearing argument. If the weakest support is an `ESTIMATE` with low confidence, the sentence says so ("Our best estimate is ...", "Subject to the pilot ..."), or the recommendation becomes conditional.

### Step 4: Build the key line

Three to five arguments directly beneath the governing thought, grouped one of two ways:

- **Inductive grouping:** parallel reasons of the same kind (three reasons the market is attractive). Test: each is a distinct reason, and together they are sufficient; the group is MECE.
- **Deductive chain:** a logical sequence (the market is shifting; we are positioned to benefit; therefore we should invest). Test: each step follows; a broken step breaks the chain. Use sparingly at the top level; deductive chains make readers wait for the conclusion.

Each argument is itself a full-sentence claim, not a topic label ("Pricing" is a label; "Price realisation can recover two points of margin" is an argument).

### Step 5: Check vertical logic

Read the pyramid as a dialogue: the governing thought raises the question "why?" or "how?", and the key line answers it; each argument raises the next question, and the level below answers it. If a level answers a different question, restructure.

### Step 6: Check horizontal logic

Within each group: same kind of idea, logical order (time, structure, importance), no overlaps, no gaps that a sceptical reader would spot. Use `issue-tree-architect`'s MECE tests.

### Step 7: Attach evidence and states to every argument

Under each argument list the supporting evidence with claim IDs and states. Mark the weakest support for each argument. If an argument rests mainly on `ASSUMPTION` or `UNKNOWN`, either drop it, soften it, or turn it into a condition of the recommendation.

### Step 8: Carry blockers and counter-arguments

Unresolved P0 blockers appear in the story, usually in the recommendation's conditions or a "what we still need to know" section. The strongest counter-argument gets a slot (often in the final section or an appendix) so the audience sees it was considered.

### Step 9: Convert to a ghost deck or memo outline

Turn the pyramid into a sequence of action titles (full-sentence takeaways), one per page or paragraph. Reading only the titles in order must tell the whole story. This sequence feeds `executive-deck-packager` and `decision-memo-writer`.

## Output template

```markdown
## Storyline: [Audience], [decision]

### SCQA
- Situation:
- Complication: (state)
- Question:
- Governing thought: (calibrated; state of weakest support)

### Pyramid
- Governing thought
  - Argument 1 (grouping: inductive / deductive)
    - Evidence 1.1 [claim ID, state]
    - Evidence 1.2 [claim ID, state]
    - Weakest support:
  - Argument 2 ...
  - Argument 3 ...

### Logic checks
| Check | Result |
| Vertical Q&A logic | |
| Key line MECE | |
| Governing thought no stronger than weakest support | |

### Conditions and inherited blockers
### Strongest counter-argument and response
### Ghost sequence (action titles)
1.
2.
3.

### What would change the governing thought
```

## Worked example (ILLUSTRATIVE)

Fictional client "Arlen Medical Devices", deciding whether to build a direct sales force in one fictional country. Invented content.

**SCQA:**
- Situation: Arlen sells through a distributor that has delivered 8% annual growth (`FACT`, sales data).
- Complication: the distributor's contract expires in 14 months, and two competitors have moved to direct sales in the past year (`FACT`, public announcements).
- Question: should Arlen go direct when the contract ends?
- Governing thought (first draft): "Arlen should go direct." Calibrated version: "Arlen should prepare to go direct, subject to a hospital-buyer test in the next three months, because direct sales likely raise margin and protect access, while the main risk, hospital switching cost, is still unknown."

**Key line (inductive):**
1. Direct sales would raise contribution margin by about 6 to 9 points (`ESTIMATE`, BC-004).
2. Competitors going direct put Arlen's hospital access at risk if it stays with a distributor (`INFERENCE`, WG-002).
3. Arlen can build a team of the required size within 12 months (`ESTIMATE`, recruiting market data, OD-003).

**Weakest support:** whether hospitals will switch ordering to Arlen without disruption (`UNKNOWN`, blocker carried from CS-006). This became the condition in the governing thought instead of being omitted.

**Ghost sequence:** 1. "Arlen's distributor contract ends in 14 months, forcing a channel decision." 2. "Going direct likely adds 6 to 9 margin points." 3. "Competitors' moves make staying indirect riskier for hospital access." 4. "Arlen can staff a direct team within a year." 5. "Hospital switching behaviour is the open risk; a three-month buyer test resolves it." 6. "We recommend preparing to go direct, with a go or no-go after the test."

## Failure modes and hard gates

- **Answer buried at the end.**
- **Governing thought stronger than its evidence.** Hard gate: weakest support is identified and the governing thought is calibrated to it.
- **Topic labels instead of arguments.**
- **Non-MECE key line:** overlapping or missing arguments.
- **Deductive chains at the top** that make the reader wait.
- **Dropped blockers:** unresolved P0 items vanish in the story. Hard gate: every inherited P0 blocker appears.
- **Counter-argument omitted.**
- **Titles that do not tell the story when read alone.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Upstream handoffs were read before writing.
- [ ] The governing thought is calibrated to its weakest support.
- [ ] The key line is MECE and made of arguments, not labels.
- [ ] Vertical and horizontal logic checks pass.
- [ ] Every inherited P0 blocker appears.
- [ ] The strongest counter-argument has a slot.
- [ ] The ghost sequence tells the story on its own.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `PY`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Restated claims keep their upstream IDs and states; the governing thought is a new `DERIVED` claim citing its parents. Prohibited interpretations: a storyline does not add evidence; a calibrated governing thought must not be shortened later into an unconditional one.

## Related skills

- Upstream: any analysis skill with a Reliability Handoff; `hypothesis-builder` for tested hypotheses.
- Next: `executive-deck-packager`, `decision-memo-writer`, `exhibit-designer`, `hostile-qa-simulator`.
