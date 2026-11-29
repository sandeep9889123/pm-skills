---
name: benchmark-analyzer
description: "Benchmark a company or unit against peers properly: justified peer-set selection, metric definitions and normalisation (accounting, fiscal year, currency, one-offs, business mix), quartile positioning, gap-to-median and gap-to-top-quartile value at stake, and structural-difference checks before any gap becomes a target. Uses the free public-data connector for SEC XBRL peer data. Use for cost, margin, productivity or capital-efficiency comparisons in diagnostics, target setting and diligence."
---

# Benchmark Analyzer

> **A benchmark gap is a question, not a target. "Why are they different?" comes before "close the gap".**

Benchmarks are among the most persuasive exhibits in consulting and among the most misused. Comparing a company with peers that have different business mixes, accounting policies, scale or customer bases produces gaps that look like opportunities and are actually structural. This skill builds peer sets carefully, normalises definitions, positions the client, and checks whether a gap is closable before it becomes a target.

## When to use

- Use in diagnostics to see where performance is unusual.
- Use in cost transformation, operating model and KPI target setting.
- Use in diligence to compare a target with peers.
- Do not use a benchmark as the sole basis for a headcount or cost target.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Metrics to compare | Cost to revenue, margin, productivity, working capital | Agree with the sponsor |
| Purpose | Diagnosis, target setting, diligence | Ask; targets need more rigour |
| Client data with definitions | The client side of the comparison | From `fact-base-builder` |
| Candidate peers | Public companies, survey participants, internal units | Propose with rationale |
| Period | Same fiscal periods | State; align |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Select the peer set with a rationale

Criteria: similar business model, product and customer mix, scale band, geography, channel structure. Write the reason each peer is in and the main difference each has from the client. Include enough peers for quartiles to mean something; with very few peers, show individual values rather than quartiles. Avoid selecting peers because they make the client look good or bad.

### Step 2: Define metrics precisely

Each metric gets a formula and inclusions. "SG&A as % of revenue" depends on whether distribution, R&D or depreciation sit in SG&A for each company. Where definitions differ across peers, either adjust (with stated method) or note the difference and treat the comparison as indicative.

### Step 3: Gather data

- **Public peers:** filings are primary. For US filers, the `consulting-public-data` connector pulls XBRL values (revenue, operating income, specific expense lines where tagged) by company and period, and can list all filers reporting a concept for a period. Record the concept, form, period and filing date.
- **Survey or database benchmarks:** record the provider, sample, year and definitions; treat as secondary.
- **Internal benchmarks** (across the client's own sites or units): often the most comparable, because definitions match.

### Step 4: Normalise

Adjust for: fiscal year misalignment, currency (state rates and dates), one-off items, acquisitions and disposals within the period, accounting policy differences (leases, capitalised development), and business-mix differences (segment data where available). Record every adjustment. Show both raw and normalised values when adjustments are material.

### Step 5: Position the client

Show the client's value against peer minimum, quartiles, median and maximum, or individual peers when the set is small. Use several years where possible; one year can mislead because of cycles and one-offs.

### Step 6: Size the gap as value at stake

```text
Value at stake (to median) = (client metric - peer median) x client base
Value at stake (to top quartile) = (client metric - top-quartile threshold) x client base
```

For example, with a cost-to-revenue metric, the base is client revenue. Label results `ESTIMATE` and present them as the size of the question, not a target.

### Step 7: Test structural explanations

For each material gap, ask whether it can be explained by: scale, mix, geography and labour costs, service level, vertical integration, outsourcing (costs moved to another line), regulatory requirements, or strategy (deliberate investment). Investigate with data or interviews. The remaining unexplained gap is the improvement opportunity hypothesis.

### Step 8: Translate into hypotheses or targets carefully

Unexplained gaps become hypotheses for `operational-diagnostic`, `cost-transformation-planner` or `kpi-architect`. Targets derived from benchmarks are labelled `PROPOSAL` and stated with the structural adjustments applied.

### Timing and survivorship

Peers report on different fiscal calendars and at different points in their cycles; align periods or note the misalignment. Peer sets drawn from today's listed companies exclude those that failed or were acquired, which can make historical averages look better than the industry really performed. Note this when using multi-year peer histories.

### Internal benchmarking

Comparing a company's own sites, regions or teams is often more useful than external benchmarks: definitions match, data is granular and the best performer proves the level is achievable in the same context. Use the same normalisation discipline (mix, scale, local conditions), and interview the best performer to understand how, not just how much.

### Presenting benchmarks

- Show the client in a contrasting colour against named or anonymised peers, sorted.
- Show several years or a trend marker.
- State the peer set rationale and the definition on the page.
- Show the structural adjustment as a separate bar or bracket, so readers see raw and adjusted gaps.
- Never present quartile thresholds from a handful of peers as industry norms.

## Output template

```markdown
## Benchmark: [Client] vs peers, [metric set], [period]

### Answer
[Where the client is unusual, value at stake ranges, and how much is structural vs unexplained]

### Peer set
| Peer | Why included | Main difference from client | Data source |

### Metric definitions
| Metric | Formula | Inclusions / exclusions | Comparability notes |

### Normalisation log
| Peer | Adjustment | Reason | Size |

### Positioning
| Metric | Client | Min | Q1 | Median | Q3 | Max | Years |

### Value at stake (ESTIMATE)
| Metric | To median | To top quartile | Base used |

### Structural explanations
| Gap | Explanation tested | Evidence | Share explained |

### Hypotheses and proposed targets
### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Ardent Software", comparing sales and marketing cost as a share of revenue with eight listed peers. Invented numbers.

**Peers:** eight business-software companies with similar size and subscription models; two excluded because they sell mainly through resellers, which moves cost out of sales and marketing into revenue share.

**Positioning:** Ardent spends 42% of revenue on sales and marketing; peer median 34%, top quartile 29% (`FACT` for peer values from filings, same fiscal year; Ardent from audited accounts).

**Value at stake:** to median, 8 points of revenue (about 16m on 200m revenue, `ESTIMATE`).

**Structural check:** Ardent grew 35% last year against a peer median of 18% (`FACT`). Fast-growing subscription companies typically spend more on acquisition, so part of the gap is likely strategic investment (`INFERENCE`). Adjusting with a simple growth-spend relationship across peers (method and fit shown) explains roughly half the gap.

**Answer:** "Ardent's sales and marketing spend is 8 points above the peer median (`FACT`), of which roughly half looks explained by faster growth (`INFERENCE`). The unexplained 3 to 5 points (`ESTIMATE`) is the hypothesis to investigate, starting with sales productivity per rep. It is not yet a target."

## Failure modes and hard gates

- **Apples-to-oranges peers.**
- **Undefined metrics.**
- **One-year snapshots.**
- **Raw gaps as targets.** Hard gate: structural explanations are tested before any target is proposed.
- **Cherry-picked peer sets.**
- **Ignoring cost shifted between lines** (outsourcing, capitalisation).
- **Quartiles from tiny samples.**
- **Survey benchmarks with unknown samples treated as facts.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The peer set has a rationale per peer.
- [ ] Every metric has a formula and comparability note.
- [ ] Normalisation adjustments are logged.
- [ ] Several years are shown where possible.
- [ ] Value at stake is labelled ESTIMATE.
- [ ] Structural explanations were tested.
- [ ] Targets, if any, are PROPOSAL with adjustments stated.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `BM`. Emit the standard block from `references/skill-chain-and-handoffs.md` with peer values, definitions, normalisation adjustments, value-at-stake method, and the explained versus unexplained split. Prohibited interpretations: value at stake is not achievable savings; a peer median is not best practice.

## Related skills

- Upstream: `fact-base-builder`, `situation-assessor`.
- Next: `cost-transformation-planner`, `operational-diagnostic`, `kpi-architect`, `org-design-architect`.
- Connector: `connectors/README.md` at the plugin root.
