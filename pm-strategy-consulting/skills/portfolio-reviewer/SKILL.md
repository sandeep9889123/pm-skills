---
name: portfolio-reviewer
description: "Review a portfolio of business units, product lines or investments: value creation (return on capital versus cost of capital, growth), market attractiveness versus competitive position, strategic fit and best-owner tests, then assign roles (grow, maintain, fix, harvest, divest) and reallocate resources, including stranded-cost and dis-synergy effects of exits. Use for corporate strategy, capital allocation, annual portfolio reviews and divestment screening."
---

# Portfolio Reviewer

> **Most companies allocate next year's resources the way they allocated last year's. A portfolio review exists to break that inertia with evidence.**

A portfolio review asks of each unit: does it create value, is it in an attractive market, can it win, are we the best owner, and what role should it play? The answer drives capital allocation, management attention and, sometimes, exits. The reliability risks are cartoon matrices, inconsistent return measures and ignoring what an exit leaves behind.

## When to use

- Use for corporate or group strategy, annual capital allocation and divestment screening.
- Use for product-line or investment portfolios where resources are spread too thin.
- Use in post-merger portfolio rationalisation.
- Do not use to evaluate one investment in isolation; use `business-case-builder`.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Units and boundaries | What is being compared | Agree the list and boundaries |
| Segment P&L, 3 to 5 years | Growth and margin | Request; mark gaps `UNKNOWN` |
| Capital employed by unit | Return on capital | Request with a consistent definition |
| Cost of capital by unit (or group) | Value creation test | Finance owns; label `ASSUMPTION` until confirmed |
| Market data per unit | Attractiveness | Use `market-sizer`, `profit-pool-mapper` |
| Shared costs and allocations | Stranded costs on exit | Request allocation keys |
| Strategic intent | Fit test | From leadership |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Make the numbers comparable

Define return on capital once (for example operating profit after tax divided by average capital employed) and apply it to every unit. Normalise for one-offs, transfer pricing and allocation quirks. Document every adjustment. Inconsistent definitions make every later chart misleading.

### Step 2: Test value creation

For each unit, compare return on capital with the cost of capital, and look at growth. Units earning above their cost of capital while growing create the most value; units below it destroy value as they grow. Economic profit (capital employed x (return - cost of capital)) gives a size-weighted view. Show trends, not one year.

### Step 3: Assess market attractiveness and competitive position

- **Market attractiveness:** size, growth, profit pool health, cyclicality, regulatory risk, structural trends. Evidence per factor.
- **Competitive position:** relative share in a defined market, relative cost position, differentiation, capability strength.

Plot units on an attractiveness versus position grid. Relative market share matrices (share versus growth) are useful as one lens, but only when the market is defined carefully; a unit can look dominant in a narrowly drawn market and marginal in the real one. State market definitions next to the chart.

### Step 4: Test strategic fit and best ownership

- **Fit:** does the unit share customers, technology, channels or capabilities with the core? Evidence, not assertion.
- **Best owner:** would the unit create more value under a different owner (a competitor with scale, a specialist, a financial owner)? What does the group add (capital access, capabilities, synergies) and what does it cost the unit (overhead, slow decisions, conflicting priorities)?

### Step 5: Assign roles

| Role | Typical evidence pattern | Resource stance |
|---|---|---|
| Grow / invest | Attractive market, strong position, returns above cost of capital | Fund ahead of plan |
| Maintain | Solid returns, mature market | Fund to sustain |
| Fix | Attractive market, weak position or returns | Fund a turnaround with milestones |
| Harvest | Unattractive market, decent cash | Minimise investment, maximise cash |
| Divest / exit | Weak fit, better owner exists, or persistent value destruction | Prepare exit |

Roles are `PROPOSAL` until leadership decides. Each role needs a stated condition for review.

### Step 6: Quantify exit effects

For any divest or exit proposal estimate:

- **Stranded costs:** shared costs that remain after the unit leaves (IT, finance, facilities) and how long they take to remove.
- **Dis-synergies:** lost purchasing scale, shared customers, cross-selling.
- **Transition services** needed by a buyer.
- **Separation costs and timing.**

An exit that looks value-creating before stranded costs can look destructive after them.

### Step 7: Reallocate resources

Compare current allocation of capital and opex with what the roles imply. Show the shift explicitly, including the share of capital moving between units. Small reallocations year after year are a common outcome of reviews that did not decide anything; say so if it applies.

### Step 8: Recommend

Answer-first: the portfolio moves, the reallocation, the evidence state of each, the strongest counter-case (often for the unit proposed for exit), and review triggers.

### Biases to check before recommending

- **Sunk-cost attachment:** a unit is kept because of past investment, not future value.
- **Founder or flagship loyalty:** the historic core is exempt from the same tests.
- **Allocation inertia:** next year's budget is last year's plus or minus a few percent.
- **Optimistic turnaround plans:** "fix" units that have missed their turnaround milestones before. Check the record of past plans against actuals.
- **Hockey-stick growth units:** high projected growth with no evidence of the mechanism.

Name the bias where the evidence suggests it, and show the data that tests it.

## Output template

```markdown
## Portfolio Review: [Group], [period]

### Answer
[Moves and reallocation; evidence states]

### Comparable metrics (definitions stated)
| Unit | Revenue | Growth | Margin | Capital employed | Return on capital | Cost of capital | Economic profit | State |

### Attractiveness vs position
| Unit | Market definition | Attractiveness (evidence) | Position (evidence) |

### Fit and best owner
| Unit | Fit evidence | Group adds | Group costs | Better owner? |

### Roles (PROPOSAL)
| Unit | Role | Condition for review |

### Exit effects (for divest candidates)
| Unit | Stranded costs | Dis-synergies | Separation cost | Timing |

### Resource reallocation
| Unit | Current capital share | Proposed share | Change |

### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional group "Halden Industries" with four units. Invented numbers.

| Unit | Growth | Return on capital | Cost of capital (ASSUMPTION) |
|---|---|---|---|
| Industrial pumps | 4% | 15% | 9% |
| Water metering | 11% | 12% | 9% |
| Building controls | 1% | 6% | 9% |
| Spare parts and service | 6% | 24% | 9% |

**Proposed roles:** spare parts and service: grow; water metering: grow (attractive, position medium, needs software capability); industrial pumps: maintain; building controls: divest candidate (below cost of capital for four years, weak fit, two specialist competitors are plausible better owners, `INFERENCE`).

**Exit effects:** stranded group costs of about 4m a year for two years after exit (`ESTIMATE` from allocation keys), which reduce the value of the divestment but do not reverse it under current assumptions.

**Answer:** "Shift growth capital toward service and metering, and prepare building controls for sale (`PROPOSAL`, Medium confidence). The strongest counter-case: controls shares customers with metering in commercial buildings; if bundled sales data shows more cross-selling than the CRM suggests, a fix role may be better."

## Failure modes and hard gates

- **Inconsistent return definitions** across units. Hard gate: one stated definition.
- **Cartoon matrices** without market definitions.
- **Single-year snapshots** treated as trends.
- **Ignoring stranded costs and dis-synergies** in exit cases.
- **Roles presented as decisions.**
- **Peanut-butter allocation** presented as a strategic outcome.
- **Naming individuals** or making people decisions in a portfolio document.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Return on capital uses one stated definition for all units.
- [ ] Several years are shown, not one.
- [ ] Market definitions sit next to matrix positions.
- [ ] Best-owner reasoning is explicit.
- [ ] Roles are labelled PROPOSAL with review conditions.
- [ ] Exit candidates show stranded costs and dis-synergies.
- [ ] The reallocation shows current versus proposed shares.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `PO`. Emit the standard block from `references/skill-chain-and-handoffs.md`, including return definitions, cost-of-capital status, market definitions and exit-effect estimates. Prohibited interpretations: a divest candidate is not a decision to sell; a matrix position is not a valuation.

## Related skills

- Upstream: `market-sizer`, `profit-pool-mapper`, `benchmark-analyzer`, `situation-assessor`.
- Next: `business-case-builder`, `synergy-modeler` (for acquisitions that reshape the portfolio), `decision-memo-writer`.
