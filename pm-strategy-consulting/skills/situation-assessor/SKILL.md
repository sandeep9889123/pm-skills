---
name: situation-assessor
description: "Diagnose where a business stands and why: performance trajectory versus peers, a do-nothing momentum case, macro (PESTLE) and industry-structure (Five Forces) drivers, internal capabilities, and a SWOT synthesised into implications. Wraps the repository's SWOT, PESTLE and Five Forces skills with a consulting situation-assessment layer. Use when opening a strategy engagement, testing whether a burning platform is real, or preparing a fact-based current-state view."
---

# Situation Assessor

> **A situation assessment earns the right to recommend. It answers "where are we, why, and what happens if we do nothing?"**

Most strategy decks open with a current-state section that is a pile of frameworks: a SWOT, a PESTLE, a Five Forces chart. This skill turns those frameworks into a diagnosis: a quantified performance trajectory, the forces behind it, and a momentum case that shows what happens if nothing changes.

## When to use

- Use at the start of a strategy, turnaround or transformation engagement.
- Use when a complication ("we are losing share", "margins are collapsing") needs testing before the team designs solutions.
- Use when a leadership team needs a shared, evidence-labelled view of the current state.
- Do not use for a single framework request. If the user only wants a SWOT, use the SWOT skill directly.

## Delegation

This skill wraps three framework skills in this repository:

- `pm-product-strategy/skills/swot-analysis/SKILL.md`
- `pm-product-strategy/skills/pestle-analysis/SKILL.md`
- `pm-product-strategy/skills/porters-five-forces/SKILL.md` (evidence-backed Five Forces with explicit market boundaries)

If the `pm-product-strategy` plugin is installed, or the repository is readable, load those skills and follow their full procedures for each framework. This skill adds the consulting layer: performance diagnosis against peers, the momentum case, materiality filtering, and synthesis into implications. If the sibling skills are not available, use the condensed method in Step 4 and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Entity and boundary | Group, business unit, product line | Ask; boundaries change every number |
| Decision the assessment supports | Determines materiality | Use the key question from `problem-framer` |
| Financial history, 3 to 5 years | Trajectory needs time | Request; mark trend claims `UNKNOWN` if absent |
| Peer set | Performance is relative | Propose one with rationale; label `PROPOSAL` |
| Market definition | Share and growth depend on it | Define explicitly |
| Geography | Macro forces vary | Ask |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Diagnose the performance trajectory

Build a compact performance table for the entity and its peers over the same periods:

- Revenue growth, split where possible into **market growth** and **share change** (growth = market growth + share gain or loss, as `ESTIMATE` with method).
- Margin trend (gross and operating), with a bridge for the largest movement.
- Return on capital (ROIC or ROCE with a stated definition) and cash conversion.
- Any operational KPIs central to the business model.

Rules: same definitions across companies, same fiscal periods (or stated misalignment), one-off items identified. For listed peers, filings are the primary source; the `consulting-public-data` connector can pull SEC XBRL values for US filers.

### Step 2: Build the momentum case

Project the do-nothing trajectory over the decision horizon:

- Hold current strategy and initiatives already funded.
- Roll forward market growth, share trend, price and cost trends using stated assumptions.
- Show the resulting revenue, margin and cash, as a range.

Label the whole momentum case `ESTIMATE`. Its purpose is to show the size of the gap the strategy must close, not to forecast. If the momentum case is benign, say so: there may be no burning platform, and that is a finding.

### Step 3: Identify external forces

Run PESTLE for the specific market and geography (via the sibling skill if available). Keep only forces that pass a materiality test: a credible mechanism by which the force changes revenue, cost, capital or risk for this entity within the horizon. Discard generic forces.

Run Five Forces for the defined market (via the sibling skill if available). Rate force intensity only with evidence; otherwise mark `UNKNOWN`. Note the direction of change, which usually matters more than the level.

### Step 4: Condensed framework method (fallback only)

If the sibling skills are unavailable:

- PESTLE: for each of Political, Economic, Social, Technological, Legal, Environmental, list at most three forces with mechanism, direction, timing, evidence state and source date.
- Five Forces: define the market; for rivalry, entrants, substitutes, buyer power, supplier power, list the evidence, direction of change and an intensity rating only where evidence supports it.
- SWOT: strengths and weaknesses must be internal and relative to competitors; opportunities and threats external. Each item needs evidence.

### Step 5: Assess internal capabilities

Identify the three to five capabilities that most determine success in this market, then rate the entity relative to peers on each, with evidence. Capabilities include things like cost position, distribution access, brand, technology, talent, data and regulatory licences. "We are customer-centric" is not a capability rating without evidence.

### Step 6: Synthesise SWOT into implications (TOWS)

A SWOT list is not a conclusion. Cross the quadrants:

- Strengths x Opportunities: where to press.
- Strengths x Threats: what to defend.
- Weaknesses x Opportunities: what to fix or partner for.
- Weaknesses x Threats: where the entity is exposed.

Each implication cites the items it combines.

### Step 7: Write the diagnosis

Three to five sentences, answer-first: where the entity stands, the two or three causes that explain most of it, the momentum case gap, and the evidence state of each claim. End with what would change the diagnosis.

## Output template

```markdown
## Situation Assessment: [Entity], [date]

### Diagnosis (answer-first, with evidence states)
[3 to 5 sentences]

### Performance vs peers
| Metric (definition) | Entity | Peer 1 | Peer 2 | Peer median | Period | Source | State |

### Growth decomposition
| Period | Market growth | Share change | Entity growth | Method |

### Momentum case (ESTIMATE)
| Year | Revenue range | Margin range | Cash range | Key assumptions |

### Material external forces
| Force | Framework | Mechanism | Direction | Timing | Evidence | Date | State |

### Industry structure
| Force | Evidence | Direction of change | Intensity (or UNKNOWN) |

### Capability position
| Capability | Why it matters here | Entity vs peers | Evidence |

### Implications (TOWS)
| Combination | Implication | Items combined |

### What would change the diagnosis
[Specific evidence]

### Coverage
[Frameworks run in full via sibling skills, or condensed; data gaps]
```

## Worked example (ILLUSTRATIVE)

Fictional company "Brightwell Appliances", a mid-size home appliance maker. Invented numbers.

**Performance:** revenue grew 2% a year for three years while the defined market grew about 6% (`ESTIMATE`, market data from two trade associations that disagree by 1.5 points; both shown). Implied share loss of roughly 4 points a year (`ESTIMATE`). Operating margin fell from 9% to 6% (`FACT`, audited). Peer median operating margin 8% (`FACT`, filings of four listed peers, same fiscal year basis).

**Momentum case:** if share loss and cost trends continue, operating margin reaches 3% to 5% within three years (`ESTIMATE`; assumptions listed). The gap to the board's 10% ambition (`TARGET`) is therefore 5 to 7 points.

**Material forces:** energy-efficiency regulation tightening in two core markets (`FACT`, published regulation, effective date stated). Direct-to-consumer brands entering via online marketplaces (`INFERENCE` from marketplace listings; share impact `UNKNOWN`). PESTLE items such as "demographic change" were discarded as non-material within the horizon.

**Diagnosis:** "Brightwell is losing roughly four share points a year in a growing market (`ESTIMATE`), mainly in online channels where it is under-represented (`INFERENCE`), while regulation raises its compliance cost (`FACT`). If nothing changes, margin falls further (`ESTIMATE`). The diagnosis would change if channel-level share data shows the loss is in retail, not online."

## Failure modes and hard gates

- **Framework wallpaper:** frameworks with no diagnosis. Hard gate: the output starts with a diagnosis.
- **Absolute, not relative:** performance without peers or market context.
- **Generic forces:** PESTLE items with no mechanism for this entity.
- **Momentum case as forecast:** presenting the do-nothing case as a prediction.
- **Manufactured burning platform:** a gap inflated to justify a preferred programme. The momentum case states its assumptions so this can be checked.
- **Unsupported force ratings:** "High" buyer power without evidence.
- **Internal claims as strengths without comparison.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Every performance metric has a definition, period and peer comparison.
- [ ] Growth is split into market growth and share change, with method.
- [ ] The momentum case is labelled ESTIMATE and its assumptions are listed.
- [ ] Each external force kept has a mechanism for this entity.
- [ ] Force ratings without evidence are UNKNOWN.
- [ ] The diagnosis leads, in three to five sentences.
- [ ] Coverage states which frameworks ran in full via sibling skills.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `SA`. Emit the standard block from `references/skill-chain-and-handoffs.md` with the diagnosis claims, peer metrics with definitions and periods, momentum-case assumptions, and any force ratings marked `UNKNOWN`. Prohibited interpretations: the momentum case is not a forecast; a framework rating is not a measurement.

## Related skills

- Next: `problem-framer` (reframe if the complication changed), `issue-tree-architect`, `benchmark-analyzer` (deeper peer comparison), `scenario-planner` (when external uncertainty dominates).
- In this repository, if installed: `pm-product-strategy` (SWOT, PESTLE, Five Forces full procedures), `pm-market-research` (market sizing and competitor discovery).
