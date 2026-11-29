---
description: Package analysis into executive communication - Pyramid storyline, exhibit specifications, an executive deck specification in Markdown, a decision memo, and hostile Q&A preparation, while carrying evidence states and inherited blockers
argument-hint: "<audience, decision required, and the analysis or handoffs to package>"
---

# /build-storyline - Answer-First Story, Deck, Memo and Q&A

Build the storyline for: **$ARGUMENTS**

Plain-language equivalent for runtimes without slash commands: "Use the pm-strategy-consulting skills pyramid-story-builder, exhibit-designer, executive-deck-packager, decision-memo-writer and hostile-qa-simulator to package this analysis."

## Reliability Contract

- Follow `references/consulting-reliability-contract.md` (plugin root).
- Answer-first never upgrades evidence: the governing thought is calibrated to its weakest load-bearing support.
- Inherit before writing: read upstream Reliability Handoffs first; restated claims keep their IDs and states.
- Every inherited P0 blocker appears in the final artifacts, including one-page versions.
- Estimates, targets and proposals stay labelled on slides and in memos.
- Genuine weaknesses found in Q&A preparation go back to the analysis, not into a script.
- Output is Markdown specifications; no rendering tool is assumed.

## Workflow

### Step 1: Inherit the evidence

Collect upstream handoffs. List the claims to be used (ID, state, scope) and every unresolved P0 blocker. If no handoffs exist, extract claims from the analysis and label them before writing.

### Step 2: Build the pyramid

Apply the **pyramid-story-builder** skill: SCQA, calibrated governing thought, MECE key line, vertical and horizontal logic checks, evidence under each argument, conditions, counter-argument and a ghost sequence of action titles.

### Step 3: Design the exhibits

Apply the **exhibit-designer** skill to each argument's proof: chart type by message, honest scales, estimates visually distinguished, source lines, integrity checks.

### Step 4: Prepare for hostile questions

Apply the **hostile-qa-simulator** skill: personas from the real audience, grounded questions, readiness ratings, gap classification, draft answers and backup plan. If a genuine weakness appears, return to the relevant analysis and adjust the governing thought before continuing.

### Step 5: Specify the deck

Apply the **executive-deck-packager** skill: architecture, action titles, slide specifications with evidence markers, number reconciliation, titles-only test, blocker placement and appendix from the Q&A plan.

### Step 6: Write the decision memo

Apply the **decision-memo-writer** skill: decision line, recommendation with status, options including do nothing, criteria and evidence, strongest case against, risks and blockers, the ask, and a decision record, in one-page and full versions.

### Step 7: Final consistency pass

Check that the governing thought, executive summary, recommendation slide and memo recommendation say the same thing at the same evidence strength, and that all numbers reconcile.

```text
## Communication Pack: [Audience], [decision]

### Governing thought (calibrated) and key line
### Ghost sequence (action titles)
### Exhibit specifications
### Deck specification and number reconciliation
### Decision memo (one-page and full)
### Q&A bank, readiness and genuine weaknesses
### Consistency check result
### What would change the governing thought

## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED
[Material claims, derived claims, unresolved P0, decision status, prohibited interpretations]
```

## Hard Failures

- a governing thought stronger than its evidence
- blockers dropped in the summary, deck or one-page memo
- unreconciled numbers across artifacts
- estimates shown as facts on slides
- scripting around a genuine weakness

## Follow-ups

Next: `/prep-steerco` for recurring governance after approval.
