---
name: exhibit-designer
description: "Design consulting exhibits in Markdown specifications: choose the chart for the message (comparison, composition, change over time, distribution, relationship, flow), write the action title and so-what callout, set honest scales and baselines, label units, sources, sample sizes and estimates, and avoid distortions such as truncated bar axes, misleading dual axes and unlabelled estimates. Use when a finding needs a chart or table for a deck, memo or report."
---

# Exhibit Designer

> **Every exhibit should make one point that a reader gets in five seconds, and that point must be true at a glance and on close inspection.**

Consulting exhibits do a specific job: prove the action title above them. The right chart type depends on the message, not on the data. Honest design means the reader's first impression matches the numbers. This skill produces exhibit specifications in Markdown that any tool or designer can render, with the message, chart type, data, annotations, source line and evidence markers defined.

## When to use

- Use for any chart or table destined for a deck, memo or report.
- Use to review an existing exhibit that is cluttered, misleading or makes several points.
- Use with `executive-deck-packager` and `pyramid-story-builder`.
- Do not use to render images; this skill produces specifications. Rendering happens in the user's chosen tool.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| The message | The chart proves one point | Write the action title first |
| Data with units, periods and states | Content | From analysis handoffs |
| Audience and medium | Presented, pre-read, printed | Ask |
| House style | Colours, fonts | Ask; not imposed here |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Write the action title

A full sentence stating the takeaway. If you cannot write it, the analysis is not finished or the exhibit has no point.

### Step 2: Identify the comparison type

| Message type | Example takeaway | Usual chart |
|---|---|---|
| Ranking / item comparison | "Region B has the lowest margin" | Horizontal bar, sorted |
| Change over time | "Costs rose faster than revenue since 2022" | Line (continuous) or column (few periods) |
| Composition | "Three categories make up 70% of spend" | Stacked bar, 100% bar; pie only for two or three parts |
| Bridge / build-up | "Price and mix offset volume loss" | Waterfall |
| Distribution | "Most customers pay within a narrow band; a few far below" | Histogram, dot plot, box plot |
| Relationship | "Larger accounts get deeper discounts, but not consistently" | Scatter |
| Two-dimension share | "Two segments hold most of the profit" | Variable-width column (Marimekko-style) |
| Flow | "Most leads drop out at qualification" | Funnel or flow diagram |
| Before / after | "The gap closed in two of five sites" | Slope chart or dumbbell |

Choose the simplest chart that proves the title. Tables beat charts when readers need exact values.

### Step 3: Set honest scales

- Bar and column charts start at zero. Truncated bar axes exaggerate differences.
- Line charts may use a non-zero baseline when the change is the point, but label the axis clearly.
- Avoid dual axes unless both series share a meaningful relationship and the scaling does not imply a false correlation; otherwise use two panels.
- Keep consistent scales across panels meant to be compared.
- Use per-capita, per-unit or indexed values when absolute sizes mislead.

### Step 4: Show uncertainty and evidence states

- Estimates visually distinguished (hatched, lighter shade, dashed line) with a legend note.
- Ranges shown as ranges or error bands, not midpoints only.
- Sample sizes shown for survey or interview data (n = ...).
- Targets labelled as targets, forecasts as forecasts.

### Step 5: Annotate the so-what

Use one or two callouts that point to the evidence for the title (a highlighted bar, a bracket showing a gap, a label on the key line). Grey out what is context, colour what is the point. If every element is highlighted, nothing is.

### Step 6: Label completely

Title (action title), subtitle (metric, unit, period, scope), axis labels with units, data labels where they help, legend only if needed, source line (source, date, definitions), footnotes for estimates, exclusions and methods.

### Step 7: Check integrity

- Does the first impression match the numbers?
- Do totals add up (stacked charts, waterfalls)?
- Do numbers match the same numbers elsewhere in the document?
- Is any data cherry-picked by period or scope to strengthen the title? If the title only holds for a chosen period, say so or change the title.

### Step 8: Write the specification

Produce a Markdown spec for each exhibit (see template). For simple tables, produce the Markdown table itself.

Accessibility matters for printed and projected exhibits alike: do not rely on colour alone to carry meaning, and keep text large enough to read at the back of the room.

### Tables done well

Use a table when readers need exact values or when comparing several attributes at once.

- Order rows by the message (largest to smallest, or the logical sequence), not alphabetically.
- Right-align numbers, use consistent decimals and show units in headers.
- Highlight the row or cell that carries the point.
- Mark estimates with a consistent symbol and footnote.
- Keep to the columns that support the title; move the rest to an appendix table.

## Output template

```markdown
### Exhibit [n]: [Action title]
- Subtitle: [metric, unit, period, scope]
- Chart type: [type] (why: [message type])
- Data:
  | Category | Series 1 | Series 2 | State |
- Axes: [x: ..., y: ..., baseline: zero / stated]
- Highlight: [element and reason]
- Callouts: [text and anchor]
- Uncertainty display: [hatching / band / range labels]
- Source line: [source, date]
- Footnotes: [estimates, exclusions, methods]
- Integrity checks: [first impression matches / totals reconcile / cross-document consistency]
- What would change the title: [new data, period or scope that would alter the takeaway]
```

## Worked example (ILLUSTRATIVE)

Fictional finding from `issue-tree-architect`: Corvane Chemicals' operating profit bridge. Invented numbers.

### Exhibit 3: Rising unit costs, not price, explain most of the 11m profit decline
- Subtitle: operating profit bridge, FY1 to FY2, m
- Chart type: waterfall (message type: bridge)
- Data:
  | Step | Value | State |
  |---|---|---|
  | FY1 operating profit | 42.0 | FACT |
  | Volume | -2.0 | ESTIMATE |
  | Price | +3.5 | ESTIMATE |
  | Mix | -1.5 | ESTIMATE |
  | Unit cost | -8.5 | ESTIMATE |
  | Operating expenses | -2.5 | FACT |
  | FY2 operating profit | 31.0 | FACT |
- Axes: y from zero; bars for start and end values in neutral colour.
- Highlight: unit-cost bar in accent colour; price bar labelled to show it is positive.
- Callout: "Unit cost explains about three-quarters of the decline" anchored to the unit-cost bar (8.5 of 11.0).
- Uncertainty display: estimated steps hatched; footnote explains the price-volume-mix method and calculation order.
- Source line: client audited accounts (FY1, FY2); SKU-level sales and cost extract dated [extract date]; team analysis.
- Integrity checks: steps sum to the change (42.0 - 2.0 + 3.5 - 1.5 - 8.5 - 2.5 = 31.0); same values as the issue tree and deck page 2.

## Failure modes and hard gates

- **Exhibit without an action title.**
- **Truncated bar axes.** Hard gate: bars start at zero.
- **Misleading dual axes.**
- **Estimates drawn like measured values.** Hard gate: estimates visually distinguished and footnoted.
- **Missing source line.**
- **Several messages in one exhibit.**
- **Cherry-picked periods** supporting a title that does not hold generally.
- **Pie charts with many slices.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The action title states one takeaway.
- [ ] The chart type fits the message type.
- [ ] Bars start at zero; dual axes are justified or split.
- [ ] Estimates are visually distinguished and footnoted.
- [ ] Units, period, source and sample sizes are labelled.
- [ ] Totals reconcile and match other pages.
- [ ] The first impression matches the numbers.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `EXH`. Emit the standard block from `references/skill-chain-and-handoffs.md` listing each exhibit's data claims with upstream IDs and states, and the integrity-check results. Prohibited interpretations: visual emphasis is not evidence; a highlighted bar does not change its evidence state.

## Related skills

- Upstream: any analysis skill.
- Next: `executive-deck-packager`, `pyramid-story-builder`, `steerco-pack-builder`, `decision-memo-writer`.
