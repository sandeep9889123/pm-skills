---
name: market-entry-strategist
description: "Decide where and how to enter a new market: a staged country or segment attractiveness screen (size, growth, profitability, competitive intensity, regulation, ease of operating) using free World Bank and IMF data, right-to-win assessment, entry-mode comparison (organic, partnership or joint venture, licensing or franchise, acquisition) on economics, control, speed and risk, sequencing, a pilot design and kill criteria. Use when a company is considering a new geography, customer segment or adjacent category."
---

# Market Entry Strategist

> **Most failed entries chose an attractive market. Fewer chose one where they could win, by a route they could afford to exit.**

Market entry has two questions: where to play (which market, segment or geography) and how to enter (build, partner, license or buy). The consulting job is to screen widely with consistent criteria, test the right to win honestly, compare entry modes on economics and risk, and design a path that learns before it commits.

## When to use

- Use when considering a new country, region, customer segment or adjacent category.
- Use when a sponsor has a favourite market and the choice needs testing against alternatives.
- Use after market sizing and before the business case.
- Do not use for minor channel extensions within an existing market; `customer-segmenter` and `pricing-strategist` cover those.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Entry objective | Growth, diversification, following customers, scale | Ask |
| Candidate markets | The long list | Build from data; include the sponsor's favourite as one candidate |
| Offer to be taken | What exactly enters | Define |
| Capabilities and constraints | Capital, management bandwidth, risk appetite | Ask |
| Time horizon | Payback expectations | Ask |
| Exit tolerance | How much can be lost if it fails | Ask; this shapes entry mode |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Screen the long list in stages

**Stage 1, macro screen (many markets, cheap data):** population, GDP and growth, GDP per capita, inflation, relevant consumption or industry indicators, digital or infrastructure indicators where relevant. The `consulting-public-data` connector provides World Bank indicators and IMF World Economic Outlook series with source and date; use the same indicator definitions and year for all candidates.

**Stage 2, market screen (shortlist):** market size and growth for the specific offer (`market-sizer`), profit pool health (`profit-pool-mapper`), competitive intensity (`competitor-war-gamer` discovery), regulatory barriers, channel access.

**Stage 3, deep dive (two or three markets):** customer research, partner landscape, cost to serve, detailed economics.

Weights for criteria come from the decision-maker; show results under at least one alternative weighting.

### Step 2: Assess the right to win in each finalist

What advantage travels with the company into this market (brand, technology, cost position, relationships, a customer following it), and what does not (local distribution, regulatory licences, language, local brand)? Name local competitors' advantages. A market where the company has no transferable advantage needs a partner or an acquisition, or a different market.

### Step 3: Compare entry modes

| Mode | Speed | Control | Capital | Risk if it fails | Typical fit |
|---|---|---|---|---|---|
| Organic / greenfield | Slow | Full | Medium to high | Sunk cost, slow exit | Strong transferable advantage, patient capital |
| Partnership / distribution | Fast | Low | Low | Partner dependence | Testing demand, channel access needed |
| Joint venture | Medium | Shared | Medium | Governance conflict, unwind cost | Local licence or relationships essential |
| Licensing / franchising | Fast | Low | Low | Brand and quality risk | Replicable model, IP protectable |
| Acquisition | Fast | Full | High | Overpayment, integration failure | Need scale or capability quickly; targets available |

For each finalist, compare the realistic modes on economics (`ESTIMATE` NPV or payback ranges), control, speed, risk and reversibility. Note legal and regulatory constraints on ownership as `UNKNOWN` until advisers confirm.

### Step 4: Sequence and stage

Design a staged path: for example partner-led test, then organic build or acquisition once demand and economics are proven. Define what each stage must prove before the next commitment.

### Step 5: Design the pilot

Scope, duration, budget, success metrics with thresholds agreed in advance, and the decision at the end. A pilot that cannot fail is not a test.

### Step 6: Set kill criteria

Write the conditions under which the company exits or pauses (customer acquisition cost above X after N months, share below Y, regulatory change). Owner-approved thresholds are `DECISION_THRESHOLD`; proposed ones are `PROPOSAL`.

### Step 7: Recommend

Answer-first: where, how, sequence, investment envelope by stage, kill criteria, and the strongest counter-case (often the sponsor's favourite market if it did not win, or doing nothing).

### Common entry traps

- **Following a competitor** into a market without the advantage that made it work for them.
- **Population-led choice:** large markets with low willingness or ability to pay for the specific offer.
- **Underestimated localisation:** product, regulation, payments, language and service expectations.
- **Partner lock-in:** a distribution or joint-venture agreement that blocks later organic entry or acquisition.
- **Management bandwidth:** the core business suffers while leaders focus on the new market.
- **Sunk-cost persistence:** continuing after kill criteria are met because of what has been spent.

Each trap is checked explicitly for the recommended path.

## Output template

```markdown
## Market Entry: [Offer], [candidate markets]

### Answer
[Where, how, staged path, investment by stage, kill criteria; states]

### Screening
| Market | Stage 1 indicators (source, year) | Stage 2 attractiveness | Passed to stage 3? |

### Weighting sensitivity
### Right to win
| Market | Transferable advantages | Missing advantages | Local competitor strengths |

### Entry-mode comparison (finalists)
| Market | Mode | Economics (ESTIMATE) | Control | Speed | Risk | Reversibility |

### Staged path
| Stage | Commitment | Must prove | Decision point |

### Pilot design
### Kill criteria
### Strongest counter-case
### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Halvard Water Filters", a consumer water-filter brand considering entry into one of four fictional countries. Invented content and numbers.

**Stage 1:** all four candidates screened on the same World Bank indicators for the same year (population, GDP per capita, urban share, access to safely managed drinking water). Two candidates pass the minimum thresholds the CEO set (`DECISION_THRESHOLD`).

**Sponsor favourite:** the CEO preferred the country with the largest population. It passed stage 1 but failed stage 2: two local brands with strong retail relationships hold most of the shelf space (`INFERENCE` from store audits in three cities), and Halvard's advantage (filter technology) is matched locally at a lower price (`FACT`, product tests).

**Finalist:** the smaller country, where an e-commerce channel reaches most urban households and no local brand dominates (`INFERENCE`, marketplace data).

**Mode:** partner with a large online retailer for 12 months (low capital, fast learning), then decide on organic investment.

**Answer:** "Enter the smaller market through an online retail partnership, with a 12-month pilot budget and a kill criterion of customer acquisition cost above the agreed level after nine months (`PROPOSAL`). Strongest counter-case: the large market's size could justify acquiring a local brand; that option is not ruled out but requires a separate valuation."

## Failure modes and hard gates

- **Attractiveness without right to win.**
- **Sponsor favourite exempt from screening.** Hard gate: the favourite goes through the same screens and is reported either way.
- **Inconsistent indicators** across markets (different years, definitions).
- **One entry mode considered.**
- **Pilot without thresholds.**
- **No kill criteria.**
- **Legal and ownership constraints assumed.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] All candidates used the same indicators and year.
- [ ] The sponsor's favourite went through the same screens.
- [ ] Weighting sensitivity is shown.
- [ ] Right to win names transferable and missing advantages.
- [ ] Entry modes are compared on economics, control, speed, risk and reversibility.
- [ ] The pilot has thresholds.
- [ ] Kill criteria exist with status.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `ME`. Emit the standard block from `references/skill-chain-and-handoffs.md` with screening indicators (series code, source, year), right-to-win evidence, mode economics as `ESTIMATE`, and kill criteria with their status. Prohibited interpretations: passing a macro screen is not market attractiveness; a pilot plan is not an approved investment.

## Related skills

- Upstream: `market-sizer`, `profit-pool-mapper`, `customer-segmenter`, `competitor-war-gamer`, `scenario-planner`.
- Next: `business-case-builder`, `decision-memo-writer`, `commercial-due-diligence` if acquisition is chosen.
- Connector: `connectors/README.md` at the plugin root.
