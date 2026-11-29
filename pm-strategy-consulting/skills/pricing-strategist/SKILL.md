---
name: pricing-strategist
description: "Diagnose and design pricing like a consulting pricing practice: price waterfall and pocket-price leakage, pocket-price band dispersion, economic value to the customer, packaging and value metric, profit sensitivity computed from the client's own margins, and competitive response risk. Wraps the repository's pricing-strategy and monetization-strategy skills with a transaction-pricing layer. Use when margins leak through discounts, when setting or changing prices, or when a pricing move could trigger competitor reaction."
---

# Pricing Strategist

> **Most pricing value is lost between the list price and the cash collected, not in the list price itself.**

Pricing work in consulting runs on three levels: industry price level (supply, demand, competitor behaviour), product and market strategy (value to the customer, positioning, packaging), and transaction pricing (what each customer actually pays after discounts, rebates and terms). The third level is where the fastest, most defensible gains usually sit, and where the data is internal and checkable.

## When to use

- Use when margins are leaking through discounts, rebates, payment terms or free services.
- Use when setting a price for a new offer, or changing list prices.
- Use when packaging or the value metric (per seat, per unit, per outcome) is in question.
- Do not use for a market-wide price forecast; that needs industry economics work beyond this skill.

## Delegation

If the `pm-product-strategy` plugin is installed or the repository is readable, load:

- `pm-product-strategy/skills/pricing-strategy/SKILL.md` for pricing models, willingness-to-pay evidence and elasticity discipline;
- `pm-product-strategy/skills/monetization-strategy/SKILL.md` for payer and value-metric fit.

This skill adds the consulting layer: price waterfall, pocket-price band, economic value to the customer, profit sensitivity from the client's own cost structure, and competitive response. Mark willingness-to-pay claims `UNKNOWN` unless evidence exists.

If the sibling skills are not available, apply the method below in full and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Transaction data | Waterfall and band need invoice-level data | Request; without it, transaction analysis is `UNKNOWN` |
| Cost structure | Profit sensitivity depends on contribution margin | Request variable and fixed costs |
| Discount policy and approval rights | Leakage often comes from process | Request |
| Customer value evidence | Value-based pricing needs it | Interviews, usage data, win/loss |
| Competitor prices | Reference points | Gather with dates; mark `STALE` when old |
| Decision | New price, change, packaging, discount governance | Ask |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Build the price waterfall

From list price to pocket price, itemise every element that reduces realised revenue:

```text
List price
- on-invoice discounts (volume, promotional, negotiated)
= invoice price
- off-invoice items (annual rebates, payment-term cost, cooperative marketing, free freight, free services, returns allowances)
= pocket price
```

Compute each element as a percentage of list for the total business and for each segment. Off-invoice items are often invisible to the people who grant them. Payment terms convert to cost using the client's cost of capital (`ASSUMPTION`, owner: finance).

### Step 2: Plot the pocket-price band

For one product or a comparable basket, plot the distribution of pocket prices across customers against their volume. Wide dispersion that is not explained by volume, cost-to-serve or value suggests discounting driven by negotiation skill rather than policy. Identify the customers far below the band for their volume.

### Step 3: Diagnose the causes of leakage

Common causes: discount authority without guardrails, rebates paid regardless of targets, legacy contracts, free services nobody tracks, sales incentives tied to volume not margin. Each cause needs evidence (policy documents, approval logs, interviews).

### Step 4: Estimate economic value to the customer

For value-based pricing, estimate what the offer is worth to the customer relative to their next-best alternative:

```text
Economic value = price of next-best alternative
               + value of positive differentiation (savings, revenue gains, risk reduced)
               - value of negative differentiation (switching cost, missing features)
```

Each component is `ESTIMATE` with inputs from customer evidence. The price is usually set between the alternative's price and the economic value, sharing the surplus. If customer evidence is absent, the value estimate is a hypothesis to test, not a price recommendation.

### Step 5: Review packaging and value metric

Check whether the unit of pricing (per seat, per unit, per transaction, per outcome) scales with the value the customer receives, whether good-better-best tiers separate segments with different willingness to pay, and whether add-ons and bundles hide or reveal value.

### Step 6: Compute profit sensitivity from the client's numbers

Do not quote generic statistics about how much profit a 1% price change creates. Compute it:

```text
Operating profit impact of a 1% realised price increase, volume held
= 1% x revenue
Percentage change in operating profit = (0.01 x revenue) / operating profit

Break-even volume change for a price change p, with contribution margin c (as a share of price):
volume change at break-even = -p / (c + p)
```

Show the client's own results. Then show the volume loss that would erase the gain, and compare it with the elasticity evidence (or mark elasticity `UNKNOWN`).

### Step 7: Assess competitive response

For list price changes, estimate the likely competitor reaction. Use `competitor-war-gamer` when a reaction could change the economics. Transaction pricing fixes (discount discipline) usually carry lower response risk than list price moves because they are less visible.

### Step 8: Design the pricing actions and governance

Typical actions: tighten discount authority with a deal desk, link rebates to performance, price free services, clean up outlier customers over time, adjust list price or packaging, change sales incentives toward margin. Each action has an owner, a measurement plan and a test (pilot region or segment) where risk is material.

## Output template

```markdown
## Pricing Review: [Business / product]

### Answer
[Where the value is and the recommended actions; evidence states]

### Price waterfall (by segment)
| Element | % of list | Evidence | Notes |

### Pocket-price band
[Description: dispersion, outliers, explanation by volume / cost-to-serve / value]

### Leakage causes
| Cause | Evidence | Size (ESTIMATE) |

### Economic value to customer
| Component | Value | Inputs | State |

### Profit sensitivity (client numbers)
| Price change | Profit impact (volume held) | Break-even volume change | Elasticity evidence |

### Competitive response risk
### Actions, owners, tests
| Action | Owner | Expected impact (ESTIMATE) | Test design | Guardrail metric |

### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Garrow Fasteners", an industrial fastener manufacturer. Invented numbers.

**Waterfall (average across all customers):** list 100, on-invoice discounts 14, invoice price 86, annual rebates 5, extended payment terms 1.5 (`ESTIMATE` at 8% cost of capital, `ASSUMPTION`), free expedited freight 2.5, pocket price 77.

**Band:** for customers of similar volume, pocket price ranges from 68 to 88. Volume explains only part of it (`INFERENCE` from a simple regression on client data; method and fit reported).

**Sensitivity:** operating margin is 7%. A 1% realised price gain with volume held raises operating profit by about 14% (0.01 / 0.07). With contribution margin of 30%, a 2% price gain breaks even if volume falls about 6.3% (`ESTIMATE`).

**Answer:** "Garrow's fastest lever is transaction pricing: charging for expedited freight and linking rebates to growth targets could recover 2 to 3 points of pocket price (`ESTIMATE`, Medium confidence), with low visibility to competitors. List price increases carry higher response risk and depend on elasticity, which is `UNKNOWN`."

## Failure modes and hard gates

- **List price obsession** while ignoring off-invoice leakage.
- **Generic profit-impact statistics** instead of the client's numbers. Hard gate: sensitivity is computed from stated client inputs.
- **Value-based price without customer evidence.**
- **Elasticity assumed** without data or marked `UNKNOWN`.
- **Ignoring competitor response** for visible price moves.
- **Pricing advice that implies coordination** with competitors. Never.
- **Averages hiding dispersion.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The waterfall runs from list to pocket price with every element.
- [ ] Payment-term cost uses a stated cost of capital.
- [ ] Dispersion is explained or flagged.
- [ ] Economic value components each have inputs and states.
- [ ] Profit sensitivity uses the client's own margins.
- [ ] Elasticity evidence is shown or marked UNKNOWN.
- [ ] Visible price moves have a competitor-response view.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `PR`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Waterfall elements from client data are `FACT` with the extract date; recovery opportunities are `ESTIMATE`. Prohibited interpretations: leakage recovered on paper is not realised margin until measured; an economic value estimate is not willingness to pay.

## Related skills

- Upstream: `customer-segmenter`, `competitor-war-gamer`, `fact-base-builder`.
- Next: `business-case-builder`, `initiative-prioritizer`, `kpi-architect` (price realisation KPIs).
- In this repository, if installed: `pm-product-strategy` pricing-strategy and monetization-strategy.
