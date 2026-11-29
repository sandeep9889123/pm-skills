---
name: market-sizer
description: "Size a market for a specific decision using triangulated top-down, bottom-up and supply-side methods, a market definition card, growth decomposition, sanity-check ceilings and decision-threshold framing. Wraps the repository's market-sizing skill with a consulting triangulation layer. Use when a strategy, entry, investment or diligence decision depends on how big a market is or how fast it grows."
---

# Market Sizer

> **Size the market to the precision the decision needs, not to the precision the spreadsheet allows.**

A consulting market model has to survive a partner, a CFO and a sceptical investor. That means a clear definition, at least two independent methods that roughly agree (or an explanation of why they do not), a supply-side cross-check, and a range. It also means asking what precision the decision actually needs: often the question is "is it bigger than X?", which is easier to answer reliably than "what is it exactly?".

## When to use

- Use when a decision (enter, invest, acquire, build, prioritise) depends on market size or growth.
- Use in commercial due diligence, market entry, portfolio and growth strategy work.
- Use to audit a market number that arrived in a pitch deck or analyst report.
- Do not use for a quick order-of-magnitude in casual discussion; a labelled single-method estimate is enough there.

## Delegation

Core method: if the `pm-market-research` plugin from this repository is available, or the repository is readable, load `pm-market-research/skills/market-sizing/SKILL.md` and follow its full TAM/SAM/SOM procedure (definition, evidence ledger, top-down, bottom-up, reconciliation, SAM from constraints, SOM from reachability, sensitivity, freshness pass). This skill adds the consulting layer: decision-threshold framing, supply-side triangulation, growth decomposition, ceiling checks, and connector use. If the sibling skill is not available, use the condensed core method in Step 3 and say so. Do not claim the full procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Decision and threshold | Sets required precision ("enter if SAM exceeds 200m") | Ask; else state the precision targeted |
| Market definition | Customer, job, product boundary, geography, year, value unit | Define explicitly; show alternatives |
| Revenue definition | Software only, services included, gross or net | Ask |
| Currency and price basis | Nominal or real, FX date | State |
| Time horizon | Current size and growth period | Ask |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Frame the sizing for the decision

Write the decision threshold first. Examples: "Entry is attractive only if the serviceable market exceeds 150m by year three." "The target's plan requires the market to grow at least 8% a year." Then size with enough precision to say which side of the threshold the market sits on, and how confident that conclusion is.

### Step 2: Write the market definition card

| Field | Value |
|---|---|
| Customer / buyer | |
| Job or need | |
| Product and service boundary (included / excluded) | |
| Geography | |
| Year and currency basis | |
| Unit of value (spend, units, transactions) | |
| Channel boundary | |

Show how the answer moves under the most plausible alternative definition. Many market-size disputes are definition disputes.

### Step 3: Condensed core method (fallback when the sibling skill is unavailable)

- **Top-down:** start from the closest externally measured market; narrow with explicit filters, each with evidence or assumption.
- **Bottom-up:** units x adoption x price (for example eligible accounts x penetration x annual spend), each variable sourced or assumed, ranges where weak.
- **Reconcile, do not average:** explain differences by definition, year, scope, population or stale source.
- **SAM:** apply real constraints (geography, regulation, capability, channel reach).
- **SOM:** from reachability (sales capacity, win rate, cycle time, implementation capacity), never a generic share percentage.
- **Sensitivity:** the two to four drivers that move the answer most.

### Step 4: Add the supply-side triangulation

Estimate the market from the suppliers' side: sum the relevant revenue of the main players, adjust for the share of their revenue inside the market definition, and add an estimate for the long tail.

- For listed suppliers, filings are the primary source. The `consulting-public-data` connector can pull SEC XBRL revenue values for US filers; note segment-level revenue usually needs the filing text.
- Label the adjustment percentages `ASSUMPTION` unless disclosed.
- The supply-side estimate is often the most credible check because revenue is audited.

### Step 5: Run ceiling and sanity checks

- **Population ceiling:** the market cannot exceed (eligible population x plausible maximum spend). World Bank population and household consumption series via the connector help here.
- **Wallet share check:** the implied spend per customer as a share of their total relevant budget.
- **Analog check:** penetration in a comparable, more mature market, used as a lead, not a fact.

### Step 6: Decompose growth

Growth = volume growth + price change + mix change (as `ESTIMATE` with method). Attach each driver to evidence. Growth claims from reports with no decomposition are leads, not facts. Distinguish historical growth (measured) from projected growth (`ESTIMATE` or another party's forecast, attributed).

### Step 7: Present a triangulation table and a verdict

Show each method's range side by side, explain the gaps, state which method you weight most and why, and answer the decision threshold question with an evidence state.

## Output template

```markdown
## Market Size: [Market definition, geography, year]

### Verdict against the decision threshold
[Above / below / straddles threshold X] (confidence: High / Medium / Low; evidence state)

### Market definition card
[table]

### Triangulation
| Method | Range | Key inputs | Weakest input | Source dates |
|---|---|---|---|---|
| Top-down | | | | |
| Bottom-up | | | | |
| Supply-side | | | | |
| Ceiling check | | | | |

### Reconciliation
[Why methods differ; which is weighted most and why]

### SAM and SOM
[Bridge from constraints; SOM from reachability, or UNKNOWN]

### Growth decomposition
| Driver | Historical (measured) | Projected (ESTIMATE / attributed forecast) | Evidence |

### Sensitivity
[Top drivers and resulting range]

### What would change the answer
[Specific evidence or threshold]

### Coverage
[Full sibling procedure or condensed; sources unavailable]
```

## Worked example (ILLUSTRATIVE)

Fictional client "Harrow Logistics" considering entering the market for refrigerated last-mile delivery in one fictional country, "Veland". Invented numbers.

**Threshold:** the board will consider entry only if the serviceable market exceeds 120m a year within three years (`DECISION_THRESHOLD`, owner-approved).

**Definition:** business-to-business refrigerated deliveries under 50 km for grocery, pharmacy and meal-kit shippers; excludes in-house fleets; 2-year forward view; local currency converted at a stated rate.

**Triangulation:**

| Method | Range | Weakest input |
|---|---|---|
| Top-down (cold-chain logistics market x last-mile share x B2B share) | 140m to 210m | Last-mile share (one trade report, 3 years old, `STALE`) |
| Bottom-up (shippers x deliveries per week x price per drop) | 95m to 150m | Outsourcing rate among mid-size grocers (`ASSUMPTION`) |
| Supply-side (top five carriers' relevant revenue + tail) | 110m to 135m | Share of carriers' revenue that is refrigerated last-mile (`ASSUMPTION`, two disclosed, three estimated) |

**Reconciliation:** top-down is high because the stale report includes long-haul refrigerated delivery in "last mile". Supply-side and bottom-up overlap at 110m to 135m, weighted most.

**Verdict:** "The serviceable market most likely sits at 110m to 135m (`ESTIMATE`), straddling the 120m threshold. Confidence: Low to Medium. The answer turns on the outsourcing rate among mid-size grocers; ten customer interviews could resolve it."

## Failure modes and hard gates

- **Borrowed label:** an analyst market with a similar name used as the defined market.
- **Averaging incompatible methods.** Hard gate: reconcile first.
- **Generic SOM share.** Hard gate: SOM from reachability or `UNKNOWN`.
- **Point estimate from range inputs.**
- **Stale source presented as current.**
- **Growth without decomposition** presented as fact.
- **Precision theatre:** five significant figures on a decision that needs one.
- **Missing threshold:** sizing with no stated decision use.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The decision threshold is stated first.
- [ ] The market definition card is complete.
- [ ] At least two independent methods plus a supply-side or ceiling check are shown.
- [ ] Incompatible estimates are reconciled, not averaged.
- [ ] SOM comes from reachability or is UNKNOWN.
- [ ] Stale sources are marked STALE.
- [ ] The verdict answers the threshold question with a confidence level.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `MS`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Every size and growth number travels as `ESTIMATE` with method, inputs and range unless it is a directly measured figure. Prohibited interpretations: the market size is not the company's revenue opportunity; SAM is not SOM; a triangulated range is not a measured fact.

## Related skills

- Next: `profit-pool-mapper` (where the profit sits), `customer-segmenter`, `market-entry-strategist`, `commercial-due-diligence`.
- In this repository, if installed: `pm-market-research` market-sizing (full procedure) and competitor-analysis (supplier discovery for the supply-side method).
