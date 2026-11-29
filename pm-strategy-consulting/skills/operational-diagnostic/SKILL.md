---
name: operational-diagnostic
description: "Diagnose an operation's performance: map the process (SIPOC, value stream), measure capacity, utilisation, throughput, lead time versus touch time, first-pass yield and variability, find the bottleneck, classify waste, size improvement opportunities with honest sampling, and separate quick wins from structural fixes. Use for service, back-office, manufacturing, logistics or field operations where cost, speed or quality is a problem."
---

# Operational Diagnostic

> **Averages hide operations problems. The bottleneck, the variability and the rework are where the answer usually is.**

An operational diagnostic finds why an operation is slow, costly or error-prone, and how much better it could be. It relies on direct observation and data: process maps, time measurements, volumes and quality records. The common mistakes are measuring on unrepresentative days, treating utilisation as productivity, and trusting averages.

## When to use

- Use when an operation's cost, speed, capacity or quality needs improvement.
- Use as the evidence base for process redesign, automation, footprint and cost programmes.
- Use to test whether a capacity investment is needed or whether existing capacity is poorly used.
- Do not use for strategy-level questions about which businesses to be in.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Scope | Which process, sites, products, period | Agree |
| Volumes and mix | Demand profile, including peaks | System data |
| Time data | Cycle times, waiting times | System logs, time studies, sampling |
| Quality data | Errors, rework, complaints, defects | Quality systems, audits |
| Resources | Staff, shifts, equipment | Rosters, asset lists |
| Service standards | What "good" means to customers | Contracts, policies |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Map the process

Start with a SIPOC (suppliers, inputs, process, outputs, customers) to fix scope. Then map the value stream: each step, who does it, hand-offs, queues, systems, and decision points. Walk the process physically or virtually; documented processes often differ from real ones.

### Step 2: Measure with representative sampling

Collect volumes, cycle times, waiting times and error rates. Sampling rules:

- Cover normal and peak periods, different shifts, sites and product mixes.
- Prefer system timestamps over self-reported times; use observation where systems are silent.
- State sample sizes, periods and any known bias (people often work differently when observed).
- Report distributions (median, percentiles), not just averages.

### Step 3: Compute the core metrics

| Metric | Formula | What it reveals |
|---|---|---|
| Throughput | Units completed per period | Actual output |
| Capacity | Maximum sustainable output per period | Headroom |
| Utilisation | Busy time / available time | Load, not productivity |
| Lead time | Time from request to completion | Customer experience |
| Touch time | Time actually spent working on the unit | Value-adding effort |
| Flow efficiency | Touch time / lead time | Share of time a unit is actually worked on |
| First-pass yield | Units right first time / units processed | Quality and rework |
| Variability | Spread of arrivals and processing times | Queue risk |

Little's law helps check consistency: average work in progress = throughput x average lead time (in a stable system).

### Step 4: Find the bottleneck

The bottleneck is the step with the least capacity relative to demand. It sets the system's throughput. Signs: queues before it, idle time after it, overtime concentrated there. Improving non-bottleneck steps rarely increases output. Exploit the bottleneck (no idle time, no low-priority work), subordinate other steps to it, then elevate its capacity if still needed.

### Step 5: Classify waste

Use a lean waste lens: overproduction, waiting, transport, over-processing, inventory, motion, defects and rework, and unused skills. For each, quantify where possible (hours, cost, lead time). Service operations show the same wastes in different forms (duplicate data entry, approvals that never reject anything, chasing missing information).

### Step 6: Analyse variability and its causes

High utilisation plus high variability produces long queues. Identify causes: demand peaks, mix changes, rework loops, unreliable upstream inputs, absenteeism. Reducing variability can cut lead times more than adding capacity.

### Step 7: Size improvement opportunities

For each opportunity: the mechanism, the affected volume, the expected effect (time, cost, quality) as an `ESTIMATE` range, the evidence (pilot, observed best performer, benchmark), and the implementation effort. Distinguish:

- **Quick wins:** low effort, low risk, within current systems (standard work, scheduling, removing approvals).
- **Structural fixes:** process redesign, automation, layout, system changes, organisation changes.

Capacity freed is not cost saved until it is removed or redeployed; state which.

### Step 8: Present answer-first

The main constraint, the largest waste and variability sources, the opportunities with ranges, and the measurement plan to confirm results.

Ask the people doing the work what the data misses; they often know where the hidden queues are.

### Quick sampling designs

- **Work sampling:** observe randomly timed moments across shifts and record the activity; good for estimating time split without stopwatch studies.
- **Timestamp mining:** use system events (created, assigned, completed) to compute queues and touch times at scale.
- **Day-in-the-life shadowing:** a few full shifts across roles to understand context and hidden work.
- **Tracer items:** follow a sample of units end to end, recording each wait and hand-off.

Combine at least two methods for any figure that will size an opportunity, and state the sample.

## Output template

```markdown
## Operational Diagnostic: [Process / site], [period]

### Answer
[Bottleneck, main waste and variability sources, opportunity ranges; states]

### Process map summary
| Step | Owner | Systems | Hand-off | Queue observed |

### Sampling
| Data | Source | Period | Sample size | Known bias |

### Core metrics
| Metric | Median | P90 | Period | Source | State |

### Bottleneck analysis
| Step | Capacity | Demand | Load | Evidence of constraint |

### Waste
| Type | Where | Size (hours / cost / time) | Evidence |

### Variability causes
### Opportunities
| Opportunity | Type (quick win / structural) | Mechanism | Effect range (ESTIMATE) | Evidence | Effort | Capacity freed vs cost saved |

### Measurement plan
### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Haverleigh Mortgages", application processing. Invented numbers.

**Metrics (system timestamps, 8 weeks including a month-end peak, n = 6,400 applications):** median lead time 19 days, P90 34 days; median touch time 3.1 hours; flow efficiency under 3% (`FACT`). First-pass yield at underwriting 58%: 42% of files return to processors for missing documents (`FACT`).

**Bottleneck:** underwriting, loaded at 96% of available hours in peak weeks while processing sits at 70% (`FACT`, rosters and logs). Rework from missing documents consumes about a fifth of underwriting hours (`ESTIMATE`, sampled 300 files).

**Little's law check:** 1,100 applications in progress / about 57 completed per day gives about 19 days, consistent with measured median lead time.

**Opportunities:** a document checklist enforced at intake (quick win; expected to raise first-pass yield, effect range `ESTIMATE` based on the best-performing processing team, which achieves 78%); moving two processors' worth of capacity to underwriting support at peaks (quick win); automated document validation (structural, needs vendor evaluation).

**Answer:** "Underwriting is the bottleneck, and rework from incomplete files consumes roughly a fifth of its capacity (`ESTIMATE`). Fixing intake quality is the fastest way to cut lead time; hiring underwriters first would add cost while the rework continues."

## Failure modes and hard gates

- **Averages only.** Hard gate: distributions (median and a high percentile) reported.
- **Unrepresentative samples** (one quiet week).
- **Utilisation treated as productivity.**
- **Improving non-bottleneck steps** and expecting more output.
- **Freed capacity counted as cost saved.**
- **Observation effects ignored.**
- **Documented process taken as the real process.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The process map reflects the real process.
- [ ] Samples cover peaks, shifts and sites, with sizes stated.
- [ ] Distributions, not only averages, are reported.
- [ ] The bottleneck is evidenced.
- [ ] Little's law or another consistency check was run.
- [ ] Waste and variability are quantified where possible.
- [ ] Freed capacity is not counted as saved cost.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `OPS`. Emit the standard block from `references/skill-chain-and-handoffs.md` with metric definitions, sample descriptions, bottleneck evidence and opportunity estimates. Prohibited interpretations: an opportunity range is not a commitment; capacity freed is not a cost reduction until acted on.

## Related skills

- Upstream: `fact-base-builder`, `issue-tree-architect`, `value-chain-analyzer`, `benchmark-analyzer`.
- Next: `cost-transformation-planner`, `operating-model-designer`, `initiative-prioritizer`, `kpi-architect`.
