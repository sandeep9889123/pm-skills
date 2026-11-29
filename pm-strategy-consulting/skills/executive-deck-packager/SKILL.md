---
name: executive-deck-packager
description: "Package a storyline into an executive deck specification in Markdown: deck architecture (executive summary, sections, appendix), one message per slide with full-sentence action titles, exhibit and source line for every slide, evidence-state markers, number reconciliation across slides, a titles-only read test and a page budget. Use when converting analysis or a Pyramid storyline into a board, steering committee or client presentation."
---

# Executive Deck Packager

> **If the action titles alone do not tell the story, the deck is not finished. If a number on page 4 disagrees with page 17, the deck is not trustworthy.**

A consulting deck is a structured argument, not a scrapbook of analyses. This skill turns a storyline into a slide-by-slide specification in Markdown: what each slide says (its action title), what it shows (the exhibit), where the data comes from, and how confident it is. The output is tool-neutral: any deck tool or designer can build from it.

## When to use

- Use after `pyramid-story-builder` (or an equivalent storyline) exists.
- Use to restructure an existing deck that is too long, chronological or inconsistent.
- Use to prepare a board pack, steering-committee deck or final client presentation.
- Do not use to render slides. This skill produces a Markdown specification; rendering happens in the user's chosen tool.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Storyline with action titles | The spine of the deck | Run `pyramid-story-builder` |
| Audience and setting | Pre-read or presented; time available | Ask |
| Page budget | Forces prioritisation | Ask; default to a short main deck plus appendix |
| Exhibits and data | Content of slides | Upstream analyses and handoffs |
| House style | Fonts, colours, logos, templates | Ask; this skill does not impose a visual style |
| Inherited blockers | Must appear | From handoffs |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Set the architecture

A typical structure:

1. Title and decision required
2. Executive summary (one page; the whole pyramid in prose or bullets)
3. Context and complication (one to two pages)
4. One section per key-line argument (two to four pages each)
5. Recommendation, conditions, risks and next steps
6. Decisions required today
7. Appendix: methodology, data sources, sensitivity, backup for anticipated questions

Fit the main deck to the page budget. Everything else goes to the appendix.

### Step 2: Write one action title per slide

An action title is a full sentence stating the takeaway, ideally under two lines. "Revenue by region" is a label. "Two regions generate 80% of the margin decline" is an action title. The title must be supported by the exhibit below it, and must not be stronger than the exhibit's evidence.

### Step 3: Specify the exhibit for each slide

For each slide specify: exhibit type (see `exhibit-designer`), data series, units, period, source line, evidence state markers (estimates visually distinguished), and any annotation that points the eye to the takeaway. One message per slide; if a slide needs two messages, it is two slides.

### Step 4: Mark evidence states on slides

Executives skim. Make uncertainty visible without clutter:

- Footnote or tag on estimates: "Estimate; method in appendix A3".
- Ranges shown as ranges, not midpoints.
- Unknowns stated explicitly ("Data not yet available; expected [date]").
- Targets labelled as targets.

### Step 5: Reconcile numbers across the deck

List every number that appears more than once (market size, savings, NPV, headcount, dates). Check each instance matches, including units, period and rounding. Record the source claim ID for each. Inconsistent numbers are the fastest way to lose a board's trust.

### Step 6: Run the titles-only test

Read only the action titles in order. They should tell the complete story: complication, answer, reasons, recommendation, ask. If the sequence has gaps, add or rewrite titles. Then read the executive summary against the titles: they must say the same thing.

### Step 7: Carry conditions, blockers and the counter-case

The recommendation slide states conditions and inherited P0 blockers. An "what we still need to know" or "risks and how we will manage them" slide sits in the main deck, not only in the appendix, when blockers are material. The strongest counter-argument appears in the main deck or as a prepared backup slide.

### Step 8: Build the appendix from the Q&A plan

Use `hostile-qa-simulator` output to plan backup slides for the most likely and most damaging questions, plus methodology and source pages.

### Page-budget heuristics

- A presented deck usually needs fewer pages than the time slot in minutes suggests; leave at least a third of the time for discussion.
- A pre-read can carry more detail, but the executive summary must still stand alone on one page.
- Each key-line argument earns its pages by changing the decision. Analyses that only prove the team worked hard go to the appendix.
- Repeating the same chart with different cuts usually means one chart with a clearer annotation is needed.
- When cutting, cut slides, not evidence markers or conditions.

## Output template

```markdown
## Deck Specification: [Title], [audience], [date]

### Page budget
Main deck: [n] pages. Appendix: [m] pages.

### Titles-only read
1. [Action title]
2. ...

### Slide specifications
#### Slide [n]: [Action title]
- Purpose in the storyline: [which argument]
- Exhibit: [type]; series; units; period
- Annotation: [what the eye should see]
- Source line: [source, date]
- Evidence markers: [states; footnotes]
- Claim IDs: [...]

### Number reconciliation
| Number | Pages | Value on each | Source claim ID | Consistent? |

### Conditions and blockers placement
| Blocker / condition | Slide where shown |

### Appendix plan
| Slide | Purpose (method / source / backup for Q#) |

### What would change the deck
```

## Worked example (ILLUSTRATIVE)

Fictional client "Corvane Chemicals" (see `issue-tree-architect`), a 12-page main deck for the executive committee. Invented content.

**Titles-only read:**
1. "Operating profit fell 11m in two years; we need a recovery plan the board can approve in March."
2. "Rising unit costs, not price competition, explain most of the decline."
3. "Three supplier contracts and inbound freight account for about two-thirds of the unit-cost increase."
4. "Renegotiating the three contracts could recover 3 to 5m a year (estimate)."
5. "Freight consolidation could recover a further 1 to 2m, subject to a carrier tender."
6. "Price is not the problem: realised prices rose 3.5m over the period."
7. "Together, the levers could restore roughly 35 to 65% of the decline within 18 months (estimate)."
8. "The main risk is supplier retaliation in two single-source categories."
9. "We recommend launching the renegotiation and tender now, with a review at month 6."
10. "Decisions needed today: approve the negotiation mandate and the tender budget."

**Number reconciliation:** the 11m decline appears on pages 1, 2 and 7 (consistent, IT-001). The first draft of page 7 said "60 to 90%". The ranges on pages 4 and 5 add to 4 to 7m, which is only about 36 to 64% of 11m; the draft had added a working-capital release that is not part of operating profit. Page 7 was corrected to "roughly 35 to 65%" before release. This is the kind of error the reconciliation step exists to catch.

**Executive summary check:** the summary's recovery figure was updated in the same pass, so summary and titles say the same thing.

**Blocker placement:** supplier single-source risk (`UNKNOWN` substitution options) is shown on page 8 in the main deck, not only in the appendix.

## Failure modes and hard gates

- **Labels instead of action titles.**
- **Titles stronger than exhibits.**
- **Unreconciled numbers.** Hard gate: the reconciliation table is complete before release.
- **Estimates shown as point facts** without markers.
- **Blockers hidden in the appendix** when material.
- **Chronological analysis order** instead of answer-first order.
- **Two messages per slide.**
- **No source lines.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The titles-only read tells the whole story.
- [ ] Each slide has one message, an exhibit spec and a source line.
- [ ] Estimates are marked on slides.
- [ ] The number reconciliation table is complete.
- [ ] Material blockers sit in the main deck.
- [ ] The executive summary matches the titles.
- [ ] The appendix covers the top anticipated questions.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `DK`. Emit the standard block from `references/skill-chain-and-handoffs.md` with every claim ID used in the deck and its state, the reconciliation result, and the placement of blockers. Prohibited interpretations: a polished deck is not additional evidence; executive-summary wording must not drop conditions present on the recommendation slide.

## Related skills

- Upstream: `pyramid-story-builder`, `exhibit-designer`, `hostile-qa-simulator`.
- Next: `decision-memo-writer` (pre-read version), `steerco-pack-builder` for recurring packs.
