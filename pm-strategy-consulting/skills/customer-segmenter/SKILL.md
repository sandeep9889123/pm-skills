---
name: customer-segmenter
description: "Build a decision-grade customer segmentation: needs and behaviour based segments that pass an actionability test, sized, profiled for profitability and cost-to-serve, and placed on an attractiveness versus ability-to-win matrix to choose priority segments. Wraps the repository's market-segments and user-segmentation skills with a consulting segment-economics layer. Use when deciding which customers to target, how to tailor offers, or where profit and growth concentrate."
---

# Customer Segmenter

> **A segmentation is only useful if a different segment would lead you to do something different.**

Consultants segment customers to answer "who should we win, and how?". A segmentation that describes customers in interesting ways but does not change targeting, offer, channel or price is decoration. This skill builds segments that pass an actionability test, attaches economics to each, and chooses priorities.

## When to use

- Use when choosing target customers for a strategy, entry, growth or pricing decision.
- Use when profitability differs sharply across customers and nobody knows why.
- Use in diligence to understand where a target's growth comes from.
- Do not use to create user personas for product design. The repository's user-personas skill fits better.

## Delegation

Two sibling skills in this repository provide evidence discipline for segment discovery:

- `pm-market-research/skills/market-segments/SKILL.md`: evidence-supported market segments without forced counts or invented sizes.
- `pm-market-research/skills/user-segmentation/SKILL.md`: behavioural, JTBD and economic segmentation of users or accounts.

If the `pm-market-research` plugin is installed or the repository is readable, use them for segment discovery and validation. This skill adds the consulting layer: segment economics (revenue, margin, cost-to-serve), actionability tests, attractiveness versus ability-to-win prioritisation, and the link to where-to-play choices.

If the sibling skills are not available, use the condensed method in Steps 2 and 3 and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Decision the segmentation serves | Targeting, offer, pricing, channel, service model | Ask |
| Unit | Account, household, user, site | Decide and state |
| Data | Transactions, CRM, survey, interviews, external firmographics | List with states |
| Profitability data | Gross margin and cost-to-serve by customer | Request; segments without economics are half done |
| Market scope | Current customers only, or the whole market | State; they answer different questions |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Choose the segmentation basis for the decision

| Basis | Good for | Weakness |
|---|---|---|
| Firmographic / demographic | Sales coverage, sizing | Often weak predictor of needs |
| Needs / jobs-to-be-done | Offer and value proposition | Needs research to observe |
| Behavioural (usage, purchase) | Pricing, retention, service | Only covers current customers |
| Value (profit, potential) | Resource allocation | Backward-looking unless potential is modelled |

Many good segmentations combine a needs or behaviour basis with firmographic descriptors so sales teams can find the segments.

### Step 2: Form candidate segments (condensed method)

- From data: cluster or rule-based grouping on the chosen variables. State the method, variables and why the number of segments was chosen. Do not force a count.
- From research: group customers whose observed needs or behaviours are similar; require evidence from more than a handful of interviews before calling a segment real.
- Label each segment `FACT`-based (observed in data), `INFERENCE`, or `HYPOTHESIS` (from limited qualitative evidence).

### Step 3: Run the actionability test

Each segment must be:

- **Identifiable:** a salesperson or system can tell which segment a customer belongs to.
- **Substantial:** large enough to justify a distinct approach (state the threshold).
- **Distinct in response:** reacts differently to offer, price, channel or service.
- **Reachable:** can be targeted through channels the company can use.
- **Stable:** membership does not churn every quarter.

Merge or drop segments that fail. A segmentation of three actionable segments beats eight interesting ones.

### Step 4: Attach segment economics

For each segment: number of customers, revenue, growth, gross margin, cost-to-serve (sales, service, logistics, discounts, returns), resulting contribution, retention, and share of wallet if known. Cost-to-serve often reverses the picture: large customers can be the least profitable once discounts and service are included. Mark gaps `UNKNOWN`.

#### Cost-to-serve allocation, briefly

Allocate each cost pool with the driver that actually causes it, and document the choice:

| Cost pool | Typical driver |
|---|---|
| Sales coverage | Visits or account-manager time |
| Order handling | Number of orders and order lines |
| Logistics | Drops, distance, order size |
| Customer service | Tickets or calls |
| Discounts and rebates | Actual contract terms |
| Returns and credit | Actual returns and bad debt |

Allocations by revenue share hide exactly the differences the segmentation is meant to find. Show the sensitivity of segment contribution to the two largest allocation choices.

### Step 5: Assess attractiveness and ability to win

- **Attractiveness:** size, growth, profitability, willingness to pay, strategic value. Use evidence; weights agreed with the client.
- **Ability to win:** fit of the client's offer to the segment's needs, current share, brand position, channel access, cost to serve relative to competitors.

Place segments on a 2x2 or 3x3 matrix, with the evidence behind each position. Avoid numeric scoring unless the scale and weights are explicit; qualitative positions with reasons are often more honest.

### Step 6: Choose priorities and implications

Typical roles: win (invest), defend (protect profitable core), serve efficiently (lower cost-to-serve), reprice or exit (unprofitable at current terms). For each priority segment, state the implication for offer, price, channel and service model, and the economics expected (`ESTIMATE`).

### Step 7: Plan validation

List the assumptions that most affect the priority choice and the cheapest way to test them (pilot offer, price test, sales coverage trial, interviews).

## Output template

```markdown
## Customer Segmentation: [Business], [decision supported]

### Answer
[Priority segments and the implication; with evidence states]

### Basis and method
[Variables, method, number of segments and why]

### Segments
| Segment | Definition (identifiable rule) | Customers | Revenue | Growth | Gross margin | Cost-to-serve | Contribution | Evidence state |

### Actionability test
| Segment | Identifiable | Substantial | Distinct response | Reachable | Stable | Keep / merge / drop |

### Attractiveness vs ability to win
| Segment | Attractiveness (evidence) | Ability to win (evidence) | Role |

### Implications by priority segment
| Segment | Offer | Price | Channel | Service model | Expected economics (ESTIMATE) |

### Validation plan
### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Ostrel Office Supplies", a B2B distributor. Invented numbers.

**Basis:** behaviour (order frequency, basket, channel) plus firmographics (company size).

| Segment | Revenue | Gross margin | Cost-to-serve | Contribution |
|---|---|---|---|---|
| Large contract accounts | 48% | 18% | 12% | 6% |
| Mid-size frequent online buyers | 27% | 24% | 7% | 17% |
| Small occasional phone buyers | 17% | 26% | 19% | 7% |
| Public sector tenders | 8% | 11% | 6% | 5% |

All percentages of revenue, from client ERP and an activity-based cost-to-serve model (`ESTIMATE`, method documented). The sales team's view that large accounts are the most valuable (H0) did not survive: they generate the most revenue but contribution margin is roughly a third of the mid-size online segment.

**Answer:** "Prioritise mid-size frequent online buyers (largest contribution, `ESTIMATE`, Medium confidence), migrate small phone buyers to online ordering to cut cost-to-serve, and renegotiate rebate tiers in large contracts. The answer would change if the cost-to-serve allocation for large accounts overstates their logistics cost; a two-week activity sample would test it."

## Failure modes and hard gates

- **Descriptive but not actionable segments.** Hard gate: the actionability test is shown.
- **Revenue without cost-to-serve** used to rank segments.
- **Forced segment counts** or segments from a handful of interviews presented as fact.
- **Invented segment sizes.**
- **Ignoring non-customers** when the decision is about growth.
- **Matrix positions without evidence.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The segmentation basis fits the decision.
- [ ] Segment count was not forced.
- [ ] The actionability test is shown for every segment.
- [ ] Contribution includes cost-to-serve with documented drivers.
- [ ] Matrix positions cite evidence.
- [ ] Hypothesis segments are labelled as such.
- [ ] A validation plan names the cheapest tests.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `CS`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Segment economics travel with their allocation method; hypothesis segments stay labelled. Prohibited interpretations: current-customer segments are not the whole market; an allocated cost-to-serve is an estimate, not a measured fact.

## Related skills

- Upstream: `market-sizer`, `fact-base-builder`.
- Next: `pricing-strategist`, `strategic-options-grid`, `market-entry-strategist`, `kpi-architect`.
- In this repository, if installed: `pm-market-research` market-segments, user-segmentation and user-personas.
