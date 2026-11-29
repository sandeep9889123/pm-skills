---
name: commercial-due-diligence
description: "Run commercial due diligence on an acquisition or investment target: market attractiveness and growth drivers, competitive position, customer evidence (retention, concentration, satisfaction, reference-call bias), and a bridge that tests the management plan against market growth, share, price and new initiatives, producing red, amber and green findings with evidence states and value-creation ideas. Use when a buyer, investor or board needs an outside-in and inside-out view of whether a target's plan is credible."
---

# Commercial Due Diligence

> **The management plan is the target's sales document. Diligence exists to rebuild it from evidence and see where it bends.**

Commercial due diligence (CDD) answers four questions for a buyer: is the market attractive, is the target well positioned in it, do customers value it, and is the plan credible? It runs under time pressure, with selective data from a data room and management narratives designed to sell. This skill structures CDD so that the plan is tested, not paraphrased, and the findings carry their evidence states into the investment decision.

## When to use

- Use when evaluating an acquisition, investment or joint-venture partner.
- Use for vendor due diligence (preparing a sale) with the same evidence discipline.
- Use to pressure-test an internal plan with outsider rigour.
- Do not use to give investment advice to individuals or to value the business; valuation and financial and legal diligence are separate workstreams.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Investment thesis | The claims to test | Ask the deal team |
| Management plan and data room access | The inside-out view | Request; note what was withheld |
| Timeline and phase | Phase 1 (outside-in) or confirmatory | Ask; scope accordingly |
| Confidentiality and clean-team rules | Limits what can be shared and with whom | Confirm before receiving data |
| Customer contact permissions | Reference calls vs independent calls | Ask |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Turn the investment thesis into testable claims

List the claims the deal depends on ("the market grows 8% a year", "the target gains share because of product X", "customers rarely switch", "pricing power supports 3% annual increases"). Each becomes a hypothesis with a kill test (`hypothesis-builder`). Management's statements are the H0 for each.

### Step 2: Market

Size and growth (`market-sizer`, triangulated, with a supply-side check), growth drivers decomposed into volume, price and mix, cyclicality, regulatory and technology risks, and the profit pool (`profit-pool-mapper`). Compare management's market growth assumption with independent evidence. Use macro data from the `consulting-public-data` connector where relevant, and filings of listed competitors.

### Step 3: Competitive position

Share and its trend in a defined market, competitors and substitutes (with discovery discipline: zero results are not absence), differentiation evidence, cost position, and likely competitor responses to the buyer's plans (`competitor-war-gamer`).

### Step 4: Customers

- **Data room analysis:** revenue by customer, cohorts, retention and churn, concentration (top 10 share), price realisation over time, contract terms and renewal dates.
- **Customer calls:** a mix of management-provided references and independently sourced customers (current and lost). Reference customers are selected by management and are biased positive; weight them accordingly and say so.
- **Satisfaction metrics:** treat survey scores with care (sample, method, who administered).

### Step 5: Bridge the management plan

Decompose plan revenue growth:

```text
Plan growth = market growth + share gain + price above market + new products or geographies + acquisitions
```

For each component, compare the plan's implied value with independent evidence and historical performance. Then rebuild an outside-in case using evidence-based assumptions, and show the gap between management's plan and the diligence case. Common findings: share gains above anything achieved historically; price increases above market without evidence of pricing power; new-product revenue with no pipeline evidence; margin expansion that assumes cost savings not yet identified.

### Step 6: Classify findings

| Rating | Meaning |
|---|---|
| Green | Evidence supports the thesis claim |
| Amber | Partial support, material uncertainty, or achievable only with conditions |
| Red | Evidence contradicts the claim, or a material risk is not reflected in the plan |

Each rating carries the evidence and its state. "Not enough data" is `UNKNOWN`, rated amber or red depending on materiality, never green.

### Step 7: Identify value-creation ideas

Opportunities the buyer could pursue after acquisition (pricing, cross-sell, cost, channel), clearly separated from the base case and labelled `PROPOSAL`. They must not be used to justify the purchase price unless the deal team chooses to and documents it.

### Step 8: Report answer-first

Lead with the overall view (does the thesis hold?), the diligence case versus the management plan, the red flags, and what would need to be true for the plan to be achieved.

### Phase 1 versus confirmatory diligence

- **Phase 1 (outside-in, often before data-room access):** market, competitors, public customer signals, initial view on plan assumptions. Findings are mostly `INFERENCE` and `ESTIMATE`; say so.
- **Confirmatory (data room, management sessions, customer calls):** tests the plan with company data. Claims can reach `FACT` where data supports them.

Do not carry phase 1 conclusions into the final report at a stronger state without the confirmatory evidence.

## Output template

```markdown
## Commercial Due Diligence: [Target], [phase], [date]

### Answer
[Does the thesis hold; diligence case vs plan; red flags; states]

### Thesis claims and ratings
| Claim | Management view (H0) | Evidence | State | Rating |

### Market
### Competitive position
### Customers
| Metric | Value | Source | State | Note |

### Customer call programme
| Source (reference / independent) | Number | Key themes | Bias note |

### Plan bridge
| Component | Management plan | Diligence case | Evidence |

### Value-creation ideas (PROPOSAL, outside base case)
### Data gaps and withheld information
### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional target "Kestrel Lab Services", a laboratory equipment maintenance company. Invented numbers.

**Plan:** revenue growth of 12% a year for five years.

**Bridge:** market growth 4 to 5% (`ESTIMATE`, triangulated; management says 7%, based on a report covering a broader market); share gain 3 points a year in the plan versus about 1 point a year historically (`FACT`, three years of data room revenue against market estimates); price increases of 3% a year in the plan versus 1.5% realised (`FACT`, invoice analysis); new service line 2 points of growth with no signed contracts (`UNKNOWN`).

**Diligence case:** about 5 to 7.5% a year (`ESTIMATE`: market 4 to 5%, share gain about 1 point, price above market 0 to 0.5 points, new service line 0 to 1 point, each from the evidence above).

**Customers:** top-10 concentration 41% (`FACT`); two of the top ten have contracts expiring within 12 months (`FACT`); independent customer calls describe service quality favourably but cite a competitor's new remote-monitoring offer as a reason to retender (`INFERENCE`, 4 of 9 independent calls). Reference calls (5) were uniformly positive; weighted down.

**Ratings:** market growth amber; share gains red; pricing amber; customer concentration red; service quality green.

**Answer:** "The thesis partly holds: Kestrel is a well-regarded operator in a modestly growing market (`INFERENCE`), but the plan's 12% growth needs share and price gains well above its record. A diligence case of about 5 to 7.5% a year (`ESTIMATE`) is better supported. Red flags: concentration and two near-term renewals, and a competitor's remote-monitoring offer."

## Failure modes and hard gates

- **Management plan restated as the base case.** Hard gate: an independent bridge is built.
- **Reference calls treated as representative.**
- **Market report label mismatch** accepted without checking definitions.
- **Unknowns rated green.**
- **Value-creation ideas blended into the base case.**
- **Clean-team breaches:** competitively sensitive data shared outside permitted people. Hard gate: follow clean-team rules.
- **Deal-timeline pressure** shortening the contradiction pass.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Thesis claims each have a kill test.
- [ ] Market evidence is independent of management.
- [ ] Reference and independent calls are separated and weighted.
- [ ] The plan bridge covers every growth component.
- [ ] Unknowns are amber or red.
- [ ] Value-creation ideas sit outside the base case.
- [ ] Clean-team rules were followed.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `CDD`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each thesis claim's rating, evidence state and source, the plan bridge, and data withheld. Classification: data-room content is `CLIENT_CONFIDENTIAL` and may be clean-team restricted. Prohibited interpretations: CDD is not a valuation or a recommendation to individuals to invest; a green rating covers only the scope tested.

## Related skills

- Upstream: `market-sizer`, `profit-pool-mapper`, `competitor-war-gamer`, `customer-segmenter`, `expert-call-guide`.
- Next: `synergy-modeler`, `pmi-planner`, `business-case-builder`, `decision-memo-writer`.
