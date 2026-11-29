---
name: profit-pool-mapper
description: "Map where profit, not just revenue, is earned across an industry's value-chain stages and segments, how the pools are shifting, and what that implies for where to play. Covers revenue versus profit share, margin estimation when segments are undisclosed, pool migration over time and a profit-pool chart spec. Use when choosing where to play in an industry, testing whether a growth market is profitable, or explaining margin pressure."
---

# Profit Pool Mapper

> **Revenue shows where the activity is. Profit shows where the power is.**

A profit pool is the total profit earned at each stage of an industry's value chain or in each segment. Mapping it often reveals that the largest revenue stage earns thin margins while a smaller stage earns most of the profit, and that the pools are migrating. It is one of the most useful strategy analyses and one of the easiest to fake, because segment margins are rarely disclosed.

## When to use

- Use when deciding where to play along a value chain (integrate, specialise, exit a stage).
- Use when a market is growing but participants' margins are not.
- Use in portfolio reviews, market entry and diligence to test whether a segment is worth winning.
- Do not use when only one company's internal profitability is in question. Use `value-chain-analyzer` or `benchmark-analyzer`.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Industry boundary | Defines the total pool | Define stages and segments explicitly |
| Profit measure | EBIT, gross profit, EBITDA or economic profit | Choose and state; do not mix |
| Value-chain stages | The x-axis of the map | Draft with the client; label `PROPOSAL` |
| Period(s) | Pools shift; two points in time show migration | Ask for at least two periods |
| Geography | Profitability varies by market | State |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Define the pool's boundary and stages

List value-chain stages in sequence (for example: raw materials, components, assembly, distribution, retail, after-sales and financing). Make stages mutually exclusive: a company's revenue in a stage must not also be counted in another. Decide how to treat vertically integrated players: allocate their revenue and profit to stages using disclosed segment data or a stated allocation rule.

### Step 2: Size the revenue pool by stage

Use `market-sizer` logic for each stage. Avoid double counting: the retail stage's revenue includes the cost of goods bought from the distribution stage. For a profit pool, that is fine because you will sum profits, not revenues, but state it so readers do not add revenue across stages.

### Step 3: Estimate the margin by stage

Margin evidence, in order of preference:

1. **Disclosed segment margins** of companies concentrated in that stage (filings; for US filers the `consulting-public-data` connector can pull XBRL operating income and revenue).
2. **Pure-play proxies:** listed companies that operate mostly in one stage, with their mix caveat stated.
3. **Cost build-up:** price minus unit cost components, each sourced or assumed.
4. **Expert estimates:** from `expert-call-guide`, triangulated across at least three perspectives.

Record which method was used per stage. Mark a stage's margin `UNKNOWN` rather than fill it with a guess. Use a range when sources disagree.

### Step 4: Compute profit pools

Profit pool per stage = revenue pool x margin (`ESTIMATE` with inputs). Total pool = sum across stages. Compute each stage's share of total revenue and share of total profit. The key insight usually sits in the gap between those two shares.

### Step 5: Map migration

Repeat for an earlier period (and, if credible, a projected one labelled `ESTIMATE`). For each stage show the change in profit pool and in margin. Then explain the mechanism for each material shift: new entrants, commoditisation, regulation, technology, bargaining power, consolidation. A shift without a mechanism is a hypothesis.

### Step 6: Overlay the client

Place the client's revenue and profit on the map. Where does it earn relative to the pool average in each stage it plays? Is it concentrated in shrinking or growing pools?

### Step 7: Draw implications for where to play

Possible implications include: move toward a growing, high-margin stage; build a control point (a scarce asset that commands margin); exit or outsource a stage where profit has migrated away; partner where a stage is attractive but the right to win is weak. Each implication must cite the pool evidence and name the right-to-win question it raises. Profitability of a pool says nothing on its own about the client's ability to capture it.

### Step 8: Specify the chart

The standard exhibit is a variable-width column chart: x-axis width = share of industry revenue; y-axis height = operating margin; area = profit pool. Specify it in Markdown (see `exhibit-designer`): stages in value-chain order, width and height values with states, a source line, and an "estimates shown hatched" note.

### Common migration patterns (leads, not conclusions)

These recurring patterns are useful hypotheses to test. None is evidence for a specific industry.

- **Commoditisation of the core:** the central manufacturing or assembly stage loses margin as technology standardises; profit moves to components with scarce IP or to services.
- **Shift to the customer interface:** distribution, retail or platform stages gain as they control demand and data.
- **Financing and services capture:** when products become capital-intensive for buyers, leasing, financing and maintenance earn a larger share.
- **Regulatory rents:** licensed or certified stages hold margin while barriers last, then lose it when rules change.

Test each pattern with the pool data before using it in a recommendation.

## Output template

```markdown
## Profit Pool: [Industry, geography, period(s)]

### Answer
[Where the profit concentrates, how it is shifting, implication; with evidence states]

### Stage definitions
| Stage | Includes | Excludes | Integrated-player allocation rule |

### Pool table
| Stage | Revenue pool | Margin (method) | Profit pool | Share of revenue | Share of profit | State |

### Migration
| Stage | Profit pool period 1 | Period 2 | Change | Mechanism | State |

### Client overlay
| Stage | Client revenue | Client margin | Pool margin | Gap |

### Implications for where to play
| Implication | Pool evidence | Right-to-win question |

### Chart specification
[variable-width column chart spec]

### What would change the answer
[Margin evidence that would reorder the pools]
```

## Worked example (ILLUSTRATIVE)

Fictional industry: commercial e-bike fleets for delivery companies in one fictional region. Invented numbers.

| Stage | Revenue pool | Margin | Profit pool | Share of revenue | Share of profit |
|---|---|---|---|---|---|
| Battery cells | 80m | 6% (pure-play proxy) | 4.8m | 11% | 8% |
| Bike assembly | 260m | 4% (two disclosed segments) | 10.4m | 36% | 17% |
| Fleet leasing and financing | 170m | 14% (cost build-up, `ESTIMATE`) | 23.8m | 24% | 39% |
| Maintenance and parts | 150m | 13% (expert estimates, three calls) | 19.5m | 21% | 32% |
| Software and telematics | 60m | 5% (`ESTIMATE`, wide range 0% to 12%) | 3.0m | 8% | 5% |

**Answer (ESTIMATE):** "Assembly holds the most revenue but leasing and maintenance hold roughly 70% of the profit. Over three years the profit has migrated from assembly toward leasing as cell prices fell and fleets shifted to pay-per-use. For an assembler, the question is not 'how to grow assembly share' but 'can we build a leasing or maintenance control point'. Confidence: Medium for the ranking of pools, Low for software margins."

## Failure modes and hard gates

- **Revenue map labelled profit pool.** Hard gate: margins per stage, each with a method.
- **Invented segment margins.** Unknown margins stay `UNKNOWN` or a sourced range.
- **Double counting integrated players** across stages.
- **Mixed profit measures** (EBIT in one stage, gross profit in another).
- **Migration with no mechanism.**
- **Pool attractiveness treated as right to win.**
- **Single period** presented as a trend.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Stages are mutually exclusive and in value-chain order.
- [ ] One profit measure is used throughout.
- [ ] Each stage margin names its method and state.
- [ ] Integrated players are allocated by a stated rule.
- [ ] Migration claims each name a mechanism.
- [ ] The client overlay is shown.
- [ ] Implications name the right-to-win question they raise.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `PP`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Each stage's margin travels with its method and state; profit pools are `ESTIMATE` unless every input is measured. Prohibited interpretations: a large pool is not evidence the client can capture it; proxy margins are not the stage's true margin.

## Related skills

- Upstream: `market-sizer`, `value-chain-analyzer`, `expert-call-guide`, `fact-base-builder`.
- Next: `strategic-options-grid`, `portfolio-reviewer`, `market-entry-strategist`.
- Communication: `exhibit-designer` for the variable-width chart.
