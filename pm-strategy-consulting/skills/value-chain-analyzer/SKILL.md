---
name: value-chain-analyzer
description: "Decompose a company's value chain into primary and support activities, allocate costs to activities with stated drivers, identify cost and differentiation drivers, compare activity costs with peers or internal units, and flag make-versus-buy and outsourcing candidates with their risks. Use when diagnosing a cost position, deciding what to keep in-house, or finding where a company creates or loses value."
---

# Value Chain Analyzer

> **Costs live in activities, not in accounts. To change a cost position you have to see which activities cause it.**

A company's general ledger shows costs by nature (salaries, rent, materials). Strategy decisions need costs by activity (procurement, production, outbound logistics, sales, service) and the drivers behind them. This skill rebuilds the cost structure along the value chain, shows where cost and differentiation come from, and identifies activities that could be done differently, including by someone else.

## When to use

- Use to diagnose a cost disadvantage or an unexpectedly strong cost position.
- Use when deciding what to keep in-house, outsource or partner for.
- Use as input to profit-pool, operating-model and cost-transformation work.
- Do not use for a single process's efficiency; `operational-diagnostic` is more detailed for that.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Cost data by account and cost centre | Raw material for allocation | Request from finance |
| Headcount by function and activity | Labour is often the largest activity cost | Request from HR |
| Activity definitions | Shared language | Draft and agree |
| Volume drivers | Orders, units, customers, shipments | Request operational data |
| Peer or internal comparisons | Context for activity costs | Use `benchmark-analyzer` |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Define the activities

Start from a generic chain and tailor it:

- **Primary activities:** inbound logistics, operations or production, outbound logistics, marketing and sales, service.
- **Support activities:** procurement, technology and development, human resources, firm infrastructure (finance, legal, management).

Activities must be mutually exclusive and cover all costs; include a residual for what cannot be allocated, and report its size.

### Step 2: Allocate costs to activities

Allocate each cost pool with the driver that causes it: time surveys or headcount for labour, floor space for facilities, system usage for IT, actual spend for third-party services. Document each allocation rule. Activity costs are `ESTIMATE` where allocation involves judgement; state which ones.

Reconcile: total activity costs must equal total costs in scope.

### Step 3: Compute unit activity costs

Divide each activity's cost by its main volume driver (cost per order processed, per unit produced, per shipment, per customer served, per service visit). Unit costs make comparison and diagnosis possible.

### Step 4: Identify cost drivers

For each major activity, identify the structural drivers of its cost: scale, capacity utilisation, learning, linkages between activities, location, degree of integration, timing, policy choices (service levels, product variety), and institutional factors (regulation, labour agreements). Evidence for each driver comes from data or interviews.

### Step 5: Identify differentiation drivers

Some activities create value customers pay for (fast delivery, technical service, product quality). Mark activities where the company spends more than peers deliberately to differentiate, and test whether customers value it (from `customer-segmenter` or research). Cutting differentiating cost can destroy more value than it saves.

### Step 6: Compare

Compare unit activity costs with peers (`benchmark-analyzer`), with internal units or sites, or over time. Test structural explanations before calling a gap inefficiency.

### Step 7: Flag make-versus-buy candidates

For each activity, assess:

| Question | Keep in-house if | Consider outsourcing if |
|---|---|---|
| Strategic importance | Source of differentiation or control point | Necessary but undifferentiated |
| Capability | We are as good as or better than specialists | Specialists are clearly better or cheaper |
| Scale | We have scale | Specialists aggregate volume we cannot |
| Risk | Supply, quality or data risk unacceptable outside | Risks manageable through contracts and SLAs |
| Flexibility | Volumes stable | Volumes volatile |

Outsourcing candidates are hypotheses requiring a business case (including transition cost, contract management cost, and the cost of exit if it fails).

### Step 8: Summarise

Answer-first: where the cost sits, which activities explain the cost gap, which activities differentiate, and which activities are candidates for redesign or outsourcing.

### Linkages between activities

Activities affect each other's costs. Better inbound quality inspection can reduce production scrap; more product variety raises procurement, production and logistics costs together; a faster sales quote process can raise service rework. When an activity's cost looks high, check whether it is absorbing a problem created elsewhere, and whether cutting it would push cost into another activity. Record material linkages next to the activity costs, because they change which lever is worth pulling.

A useful test: if this activity's cost fell by a third tomorrow, which other activity's cost or which customer outcome would move, and in which direction?

### When time is short

A full activity-based costing exercise can take weeks. Faster approaches, in order of reliability:

1. Use headcount by activity (from HR and managers' estimates of time split) plus direct third-party spend by activity; this often covers most of the cost base.
2. Interview activity owners with a structured time-split template, then reconcile to totals.
3. Use a short time-sampling study for the largest labour activities.
4. For peers, use segment disclosures and public cost structures as rough comparators, clearly labelled.

Whichever shortcut is used, state it, mark the resulting activity costs `ESTIMATE`, and show which conclusions would survive a different allocation.

## Output template

```markdown
## Value Chain Analysis: [Company / unit], [period]

### Answer
[Where cost and value sit; key gaps; candidates for action; states]

### Activities and allocation rules
| Activity | Includes | Allocation driver | Judgement involved? |

### Activity costs
| Activity | Cost | Share of total | Volume driver | Unit cost | State |

### Reconciliation
[Activity total vs cost total in scope]

### Cost drivers
| Activity | Structural drivers | Evidence |

### Differentiation
| Activity | Deliberate spend? | Customer value evidence |

### Comparison
| Activity | Client unit cost | Comparator | Gap | Structural explanation tested |

### Make vs buy
| Activity | Strategic importance | Capability | Scale | Risk | Flexibility | Candidate? |

### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Brindle Bakeries", an industrial bakery supplying supermarkets. Invented numbers.

**Activity costs (share of total cost):** ingredients procurement 46%, production 24%, outbound logistics 14%, sales and account management 6%, quality and food safety 4%, support functions 6%. Reconciled to total costs within 0.3%.

**Unit costs:** outbound logistics cost per drop is about 30% higher than at the client's best internal site (`ESTIMATE`, allocation by drops and kilometres).

**Drivers:** the high-cost site serves many small convenience stores with daily drops (`FACT`, delivery data); the cost gap is mainly a customer-mix and service-level policy driver, not efficiency.

**Differentiation:** daily fresh delivery to convenience stores is the main reason those customers choose Brindle (`INFERENCE`, five customer interviews).

**Make vs buy:** outbound logistics for large supermarket distribution centres is a candidate for outsourcing (undifferentiated, specialists aggregate volume); convenience-store delivery is not (differentiating, quality-sensitive).

**Answer:** "Brindle's logistics cost gap is mostly a deliberate service choice for convenience stores (`INFERENCE`). The opportunity is to outsource the undifferentiated supermarket DC deliveries and to price daily delivery explicitly, not to cut service where customers value it."

## Failure modes and hard gates

- **Activities that overlap or do not reconcile.** Hard gate: reconciliation shown.
- **Revenue-share allocations** hiding real drivers.
- **Calling differentiation cost inefficiency.**
- **Gaps without structural explanation.**
- **Outsourcing without transition and exit costs.**
- **Judgement-based allocations presented as measured.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Activities are mutually exclusive and reconcile to total cost.
- [ ] Allocation rules are documented.
- [ ] Unit activity costs use the main volume driver.
- [ ] Cost and differentiation drivers have evidence.
- [ ] Linkages are noted.
- [ ] Comparisons test structural explanations.
- [ ] Make-versus-buy flags include transition and exit costs.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `VC`. Emit the standard block from `references/skill-chain-and-handoffs.md` with allocation rules, activity costs and their states, driver evidence and make-versus-buy flags. Prohibited interpretations: allocated activity cost is an estimate; an outsourcing candidate is not a decision.

## Related skills

- Upstream: `fact-base-builder`, `benchmark-analyzer`.
- Next: `profit-pool-mapper`, `operating-model-designer`, `cost-transformation-planner`, `operational-diagnostic`, `business-case-builder`.
