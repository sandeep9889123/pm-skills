---
description: Diagnose where a business stands and why - situation assessment, fact base, peer benchmarks, value chain and operational diagnostics, with expert calls where data is thin
argument-hint: "<company or unit, scope, period and the complication to test>"
---

# /diagnose-business - Evidence-Led Current-State Diagnosis

Diagnose: **$ARGUMENTS**

Plain-language equivalent for runtimes without slash commands: "Use the pm-strategy-consulting skills situation-assessor, fact-base-builder, benchmark-analyzer, value-chain-analyzer, operational-diagnostic and expert-call-guide to diagnose this business."

## Reliability Contract

- Follow `references/consulting-reliability-contract.md` (plugin root). Every material claim carries an evidence state.
- Answer-first never upgrades evidence.
- The stated complication is a hypothesis until tested; a diagnosis may conclude there is no burning platform.
- Performance is always relative: peers, market or history, with consistent definitions.
- A benchmark gap is a question, not a target.
- Tool or search failure means `coverage incomplete / UNKNOWN`; never fabricate a data pull.

## Workflow

### Step 1: Build the fact base first

Apply the **fact-base-builder** skill: data request, definitions, quality checks and reconciliation to audited figures, external facts via the `consulting-public-data` connector or web search, gaps log. Analyses below cite fact-base versions.

### Step 2: Assess the situation

Apply the **situation-assessor** skill: performance trajectory versus peers, growth decomposed into market and share, the do-nothing momentum case as `ESTIMATE`, material external forces, industry structure, capability position and TOWS implications.

### Step 3: Benchmark where performance looks unusual

Apply the **benchmark-analyzer** skill on the metrics the situation assessment flagged: justified peer set, normalisation log, quartile positioning, value at stake, and structural explanations tested before any gap is called an opportunity.

### Step 4: Decompose cost and value

Apply the **value-chain-analyzer** skill when cost position matters: activity costs with allocation rules, reconciliation, cost and differentiation drivers, linkages, make-versus-buy flags.

### Step 5: Diagnose operations where the issue is operational

Apply the **operational-diagnostic** skill for processes with cost, speed or quality problems: representative sampling, distributions, bottleneck, waste, variability and opportunity ranges.

### Step 6: Fill qualitative gaps with experts

Apply the **expert-call-guide** skill where data cannot answer a hypothesis: balanced perspectives, compliance screening, non-leading guides, synthesis weighted by proximity.

### Step 7: Synthesise the diagnosis

```text
## Business Diagnosis: [Entity], [date]

### Diagnosis (answer-first, with states)
### Performance vs peers and momentum case
### Root causes ranked by contribution (with evidence)
### Structural vs addressable gaps
### Opportunity ranges (ESTIMATE) and their evidence
### What we did not analyse and whether it could matter
### What would change the diagnosis

## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED
[Material claims, derived claims, unresolved P0, decision status, prohibited interpretations]
```

## Hard Failures

- frameworks listed without a diagnosis
- unreconciled data used in analysis
- raw benchmark gaps presented as targets
- averages only for operational metrics
- expert opinion presented as market fact
- a momentum case presented as a forecast

## Follow-ups

Next: `/strategy-sprint` if the diagnosis points to a strategic choice, `/plan-transformation` if it points to an operating or cost programme.
