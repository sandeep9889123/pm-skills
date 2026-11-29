---
name: fact-base-builder
description: "Build an engagement fact base: a prioritised data request linked to hypotheses, a source map, data-quality checks (completeness, consistency, reconciliation to audited figures), a fact pack with provenance and evidence states, a gaps log and version control, using the free public-data connector where external data is needed. Use at the start of an engagement, when analyses disagree on basic numbers, or when a team needs a single source of truth."
---

# Fact Base Builder

> **If two pages of the deck disagree on revenue, the client stops trusting everything else.**

Every consulting engagement depends on a fact base: the agreed numbers, definitions and sources that every analysis uses. Building it well means asking for the right data early, checking it before using it, reconciling it to audited figures, and recording where every number came from. This is unglamorous work and the foundation of credibility.

## When to use

- Use at the start of an engagement, right after scoping and the first issue tree.
- Use when analyses produce conflicting numbers for the same thing.
- Use to assemble an external fact pack (macro, market, peer data) from public sources.
- Do not use as a substitute for analysis; the fact base supplies inputs, not conclusions.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Issue tree and hypotheses | Data requests must serve them | Run `issue-tree-architect`, `hypothesis-builder` |
| Client data owners | Who supplies what | Ask the sponsor |
| Definitions in use | Revenue, customer, active user, headcount vary | Collect the client's definitions |
| Audited or official anchors | Reconciliation targets | Annual report, management accounts |
| Confidentiality rules | Handling and sharing constraints | Ask; record classification |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Write a prioritised data request

For each item: description, purpose (the hypothesis or analysis it serves), granularity, period, format, owner, due date and priority. Priority 1 items gate the riskiest hypotheses. Keep the first request short enough that the client can actually fulfil it; long requests get partial, late answers.

### Step 2: Map sources

| Data domain | Primary source | Secondary source | Notes |
|---|---|---|---|
| Financials | Audited accounts, ERP | Management accounts | Note restatements |
| Customers | CRM, billing | Surveys | Definitions differ |
| Operations | Operational systems | Time studies | Sampling bias |
| Market and macro | Statistical agencies, regulators | Industry reports | Freshness |
| Peers | Filings | Data vendors, press | Definitions differ |

For external data, prefer authoritative primary sources. The optional `consulting-public-data` connector provides World Bank indicators, IMF World Economic Outlook series and SEC EDGAR filings and XBRL financial data; it returns the source and retrieval date, which go into the provenance record. If the connector is not available, use web search; if neither works, mark the item `coverage incomplete / UNKNOWN`.

### Step 3: Run data-quality checks on arrival

- **Completeness:** expected periods, entities and fields present; row counts plausible.
- **Consistency:** same definitions across files and periods; no unexplained breaks.
- **Reconciliation:** totals tie to audited or official figures within a stated tolerance. If they do not, find out why before use.
- **Outliers:** extreme values investigated, not silently removed.
- **Duplicates:** customers, transactions or products counted twice.

Record each check's result. Data that fails a check is used only with a caveat or not at all.

### Step 4: Agree definitions

Publish a short definitions sheet: revenue (gross or net, which adjustments), customer (account or entity), active, headcount (FTE or heads, contractors in or out), cost categories. Get the client's agreement. Most later disputes are definition disputes.

### Step 5: Build the fact pack

A compact set of core facts every workstream uses: key financials, volumes, customers, headcount, market size anchors, peer metrics. Each fact has a value, unit, period, definition, source, retrieval or extract date, evidence state and the quality checks it passed.

### Step 6: Keep a gaps log

Every requested item not received, received late, or failing checks goes in the log with impact on hypotheses and a plan (chase, proxy, estimate, or drop the analysis). Gaps are reported to the steering committee when they threaten the plan.

### Step 7: Version and govern

Name an owner for the fact base. Version it; record changes and their reasons. Analyses cite the fact-base version they used. When a number changes, find and update every downstream use.

### Step 8: Classify and protect

Tag every data item with its classification (`CLIENT_CONFIDENTIAL`, `INTERNAL_ONLY`, `REQUIRES_CLEARANCE`, `PUBLIC`) and any handling rules (clean team, personal data). Do not mix confidential client data into material intended for wider sharing.

### External data playbook (connector tools)

When the `consulting-public-data` connector is available, these tools cover common fact-base needs:

| Need | Tool | Notes |
|---|---|---|
| Population, GDP, consumption, sector shares | `worldbank_indicator` | Use one indicator code and year for all countries compared |
| Finding an indicator code | `worldbank_search_indicators` | Keyword search over World Development Indicators |
| Growth, inflation, fiscal projections | `imf_weo_indicator` | Projections are another party's forecast; attribute them |
| Listed company identifiers | `sec_find_company` | Ticker or name to CIK |
| Company financial line items over time | `sec_company_concept` | XBRL values with form, period and filing date |
| One metric across all US filers for a period | `sec_frame` | Peer screens and supply-side sizing |
| Recent filings list | `sec_recent_filings` | Links to 10-K, 10-Q, 8-K documents |

Record the tool, parameters, series code and retrieval date for each fact. If a tool returns an error or nothing, log it in the gaps log; do not substitute a remembered number.

## Output template

```markdown
## Fact Base: [Engagement], version [n], [date]

### Data request
| # | Item | Purpose (hypothesis) | Granularity / period | Owner | Due | Priority | Status |

### Source map
| Domain | Primary | Secondary | Notes |

### Quality checks
| Dataset | Completeness | Consistency | Reconciliation (to what, tolerance) | Outliers | Duplicates | Usable? |

### Definitions (client-agreed)
| Term | Definition | Agreed by | Date |

### Fact pack
| Fact | Value | Unit | Period | Definition | Source | Date | State | Classification |

### Gaps log
| Item | Issue | Impact | Plan | Owner |

### Change log
| Version | Date | Change | Reason | Downstream updates |

### What would change the fact base
[Restatements, new extracts, definition changes or reconciliation failures that would alter agreed facts]
```

## Worked example (ILLUSTRATIVE)

Fictional client "Tolland Pharma Distribution". Invented numbers.

**Request (priority 1):** SKU-level sales and cost for three years (serves the margin-decline hypothesis); customer master with segment codes (serves segmentation); warehouse labour hours by site (serves the productivity hypothesis).

**Quality check:** SKU-level sales total 812m for the last year; audited revenue is 798m. The 14m gap (1.7%) traced to intercompany sales to a sister company included in the SKU file (`FACT`, confirmed by the finance controller). Intercompany rows removed; reconciliation now within 0.2%.

**Definition dispute:** sales counts a "customer" as each delivery point; finance counts legal entities. Agreed: legal entity for segmentation, delivery point for logistics analyses, both labelled.

**External facts via the connector:** population and health expenditure series for the three countries served (World Bank indicators with series codes and retrieval date), recorded as `FACT` with source and date.

**Gap:** warehouse labour hours missing for one site; the productivity hypothesis is tested on four of five sites and the coverage limitation is stated.

## Failure modes and hard gates

- **Unreconciled data used in analysis.** Hard gate: reconciliation result recorded before use.
- **Silent definition differences.**
- **Numbers without provenance.**
- **Gaps filled with guesses** instead of logged.
- **Outliers deleted** without investigation.
- **Mixing confidential and shareable data.**
- **Fabricated data pulls** when a tool is unavailable. Hard gate: no connector or search output, no external fact.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Every request item links to a hypothesis.
- [ ] Quality checks are recorded before data is used.
- [ ] Totals reconcile to audited or official figures within tolerance.
- [ ] Definitions are agreed and dated.
- [ ] Every fact has source, date, state and classification.
- [ ] Gaps are logged with plans, never filled with guesses.
- [ ] The fact base has a version and owner.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `FB`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each fact's state, source, date, classification and quality-check status. Prohibited interpretations: a fact-base number is valid only for its stated definition and period; a reconciled total does not validate every sub-total.

## Related skills

- Upstream: `engagement-scoper`, `issue-tree-architect`, `hypothesis-builder`.
- Next: every analysis skill; `benchmark-analyzer` for peer metrics; `expert-call-guide` to fill qualitative gaps.
- Connector: see `connectors/README.md` at the plugin root.
