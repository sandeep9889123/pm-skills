---
name: synergy-modeler
description: "Size and phase merger or partnership synergies credibly: cost synergies by lever (procurement, SG&A, footprint, IT, overlapping roles), revenue synergies (cross-sell, pricing, channel) with explicit haircuts, dis-synergies (customer and talent attrition), one-off cost to achieve, run-rate versus in-year phasing, double-count checks between buckets, and a capture-tracking baseline, while respecting clean-team rules. Use when evaluating an acquisition, merger, joint venture or business combination, or tracking synergy delivery after close."
---

# Synergy Modeler

> **Synergies are the most optimistic numbers in any deal. They are also the ones most often used to justify the price.**

Synergy estimates drive purchase prices, board approvals and integration targets. Experience across many deals shows revenue synergies are delivered less reliably than cost synergies, costs to achieve are underestimated, and dis-synergies are ignored. This skill builds a synergy case that a sceptical board and the integration team can both use: sized by lever, phased realistically, net of costs and dis-synergies, and free of double counting.

## When to use

- Use during deal evaluation, before signing, to size synergies for valuation and decision.
- Use after signing to set integration targets and tracking baselines.
- Use after close to reconcile delivered versus planned synergies.
- Do not use competitively sensitive data outside the clean-team rules that apply before close.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Deal thesis and structure | Defines which synergies are in scope | Ask the deal team |
| Cost bases of both parties | Cost synergy baseline | Public filings outside-in; detailed data only via clean team |
| Customer overlaps and offers | Revenue synergy logic | Clean team for customer-level data |
| Integration approach | Full integration, light touch, standalone | Ask; it changes what is achievable |
| Clean-team arrangement | What can be seen by whom before close | Confirm with counsel |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Establish the combined baseline

Build a combined cost and revenue baseline for the same period, with consistent definitions (see `fact-base-builder`). Outside-in, use filings (for US filers the `consulting-public-data` connector pulls XBRL line items). Inside-in, use clean-team data where permitted. Record the baseline's evidence state; synergies are only as good as the baseline.

### Step 2: Size cost synergies by lever

| Lever | Typical mechanism | Evidence needed |
|---|---|---|
| Procurement | Combined volumes, best-of-both prices | Overlapping spend by category, contract terms |
| SG&A and overlapping roles | Removing duplicated functions and layers | Organisation and cost by function (people decisions come later, separately) |
| Footprint | Consolidating sites, warehouses, offices | Capacity, utilisation, lease terms, customer service constraints |
| IT | Consolidating systems and licences | System inventory, contracts, migration plans |
| Operations | Network optimisation, best practice transfer | Operational benchmarks |

For each lever: baseline addressed, mechanism, percentage or absolute improvement with its basis (`ESTIMATE`), and owner. Avoid applying generic percentages from other deals.

### Step 3: Size revenue synergies with explicit haircuts

Mechanisms: cross-selling to each other's customers, pricing improvements, new channels or geographies, combined offers. For each: addressable customers, expected uptake, revenue per customer, ramp, and the evidence (customer research, pilot results, historical cross-sell rates). Apply an explicit haircut to reflect lower historical delivery reliability, and show the case with and without it.

### Step 4: Size dis-synergies

Customer attrition (customers who dislike the new owner or dual-source to reduce dependency), loss of key people, channel conflict, contract change-of-control clauses, temporary productivity loss during integration. These are real and often omitted.

### Step 5: Estimate cost to achieve

One-off costs: severance, site closures, lease exits, IT migration, rebranding, consultants, retention payments, dual running. State timing. Costs to achieve are frequently underestimated; show a range.

### Step 6: Phase run-rate versus in-year

Run-rate synergy is the annual effect once fully implemented. In-year synergy is what shows up in each year's P&L, given implementation timing. Phase each lever by quarter or year. Boards often see run-rate numbers and expect them in year one.

### Step 7: Check for double counting

- Procurement savings and footprint savings on the same spend.
- Role removal counted in both SG&A and IT synergies.
- Revenue synergies counted both as cross-sell and as pricing.
- Synergies already in either party's standalone plan.

Record each check.

### Step 8: Present the synergy case

Show gross synergies by lever and category, dis-synergies, cost to achieve, net in-year profile, and NPV of net synergies (with `business-case-builder` mechanics). Separate high-confidence (evidenced, controllable) from low-confidence synergies. Never present only the top-line run-rate.

### Step 9: Set the capture-tracking baseline

For post-close tracking: baseline per lever, owner, KPI, target (`TARGET`), validation method agreed with finance. Feeds `pmi-planner` and `steerco-pack-builder`.

### Presenting synergies to a board

Show, on one page: gross run-rate synergies by category with confidence levels, dis-synergies, cost to achieve, the in-year net profile for the first three years, and the share of the purchase premium the synergies would need to justify. Separate synergies that are within management control (most cost synergies) from those that depend on customers or competitors (most revenue synergies). Boards remember the headline; make sure it is the net, phased number.

## Output template

```markdown
## Synergy Case: [Deal], [date], [pre-signing / post-signing / post-close]

### Answer
[Net synergy range, confidence split, cost to achieve, phasing; states]

### Baseline
| Item | Party A | Party B | Combined | Source | State |

### Cost synergies
| Lever | Baseline addressed | Mechanism | Run-rate (ESTIMATE) | Basis | Owner | Confidence |

### Revenue synergies
| Mechanism | Addressable | Uptake | Run-rate before haircut | Haircut | After haircut | Evidence |

### Dis-synergies
| Item | Size (ESTIMATE) | Basis |

### Cost to achieve
| Item | Range | Timing |

### Phasing (in-year)
| Year | Cost synergies | Revenue synergies | Dis-synergies | Cost to achieve | Net |

### Double-count checks
| Check | Result |

### Capture-tracking baseline
| Lever | Owner | KPI | Baseline | Target (TARGET) | Validation |

### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional deal: "Marrow Foods" acquiring "Teague Snacks". Invented numbers.

**Cost synergies (run-rate):** procurement 6 to 9m (overlapping packaging and ingredient spend of 120m; improvement basis: clean-team comparison of unit prices for the top 20 categories); overlapping head-office functions 5 to 7m (organisation data; people decisions separate); two warehouse consolidations 3 to 4m (capacity analysis). Total 14 to 20m (`ESTIMATE`).

**Revenue synergies:** placing Teague products in Marrow's food-service channel: 10m run-rate before haircut, 5m after a 50% haircut (`ESTIMATE`; no pilot yet, so the haircut reflects low evidence).

**Dis-synergies:** one retailer sources from both parties for resilience and has said it may reduce combined volume (`INFERENCE`, account manager notes): 2 to 4m of contribution at risk.

**Cost to achieve:** 18 to 26m over two years (`ESTIMATE`).

**Double count found:** the warehouse consolidation saving had also been included as "logistics procurement savings" in the procurement estimate; 1.5m was removed before the totals above were struck.

**Net arithmetic:** cost 14 to 20m, plus revenue 5m after haircut, minus dis-synergies 2 to 4m, gives 15 to 23m run-rate (`ESTIMATE`).

**Answer:** "Net run-rate synergies of roughly 15 to 23m (`ESTIMATE`), of which cost synergies are the higher-confidence majority. Year-one in-year net effect is likely negative after cost to achieve. Revenue synergies should not support the price until a channel pilot shows uptake."

## Failure modes and hard gates

- **Run-rate presented as year-one profit.**
- **Revenue synergies without haircuts or evidence.**
- **Missing dis-synergies or cost to achieve.** Hard gate: both appear in every synergy case.
- **Double counting across levers.** Hard gate: double-count checks recorded.
- **Generic percentages from other deals** used as evidence.
- **Clean-team violations** before close.
- **Synergies already in standalone plans** counted again.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The combined baseline has consistent definitions.
- [ ] Cost synergies are sized by lever with a basis.
- [ ] Revenue synergies show before and after haircut.
- [ ] Dis-synergies and cost to achieve are present.
- [ ] In-year and run-rate are separated.
- [ ] Double-count checks are recorded.
- [ ] Clean-team data stayed restricted.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `SY`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each lever's estimate, basis, confidence and classification (clean-team data stays restricted). Prohibited interpretations: run-rate synergies are not in-year results; a synergy target is a `TARGET`, not a delivered saving.

## Related skills

- Upstream: `commercial-due-diligence`, `fact-base-builder`, `benchmark-analyzer`.
- Next: `pmi-planner`, `business-case-builder`, `org-design-architect`, `steerco-pack-builder`.
