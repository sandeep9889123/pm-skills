---
description: Plan an operating-model, cost or integration transformation - target operating model, organisation design, cost levers, prioritised initiatives, a gated roadmap, KPI system and change and adoption plan
argument-hint: "<organisation or scope, strategy or objective, constraints and timeline>"
---

# /plan-transformation - From Target Model to Gated, Measurable Roadmap

Plan the transformation for: **$ARGUMENTS**

Plain-language equivalent for runtimes without slash commands: "Use the pm-strategy-consulting skills operating-model-designer, org-design-architect, cost-transformation-planner, initiative-prioritizer, transformation-roadmapper, kpi-architect and change-adoption-planner to plan this transformation."

## Reliability Contract

- Follow `references/consulting-reliability-contract.md` (plugin root).
- Design starts from strategy-derived criteria. Headcount or cost targets are `TARGET`s tested against the design, never its starting point.
- Design logic stays separate from decisions about individuals; no individuals are named or assessed.
- Legal, consultation and labour obligations are `UNKNOWN` until qualified advisers confirm.
- Savings definitions are agreed with finance; cost avoidance is not P&L saving; run-rate is not in-year.
- Only finance-validated benefits are reported as realised.
- Tool or search failure means `coverage incomplete / UNKNOWN`.

## Workflow

### Step 1: Confirm the strategy and criteria

Confirm the strategic objective, scope, constraints and any cost ambition (recorded as `TARGET`). If the strategy is unclear, stop and run `/strategy-sprint` or its framing step first.

### Step 2: Design the target operating model

Apply the **operating-model-designer** skill: ranked design criteria, current-state assessment across the eight components, options, critical decision rights, day-in-the-life walkthroughs and a recommended model.

### Step 3: Design the organisation

Apply the **org-design-architect** skill: spans and layers from an anonymised HR extract, structure options, decision rights, roles and interfaces, sizing from work drivers, transition approach.

### Step 4: Plan cost levers

Apply the **cost-transformation-planner** skill where cost is in scope: clean baseline, finance-agreed savings rules, lever library, ZBB packages where useful, double-count and protection checks, net phasing.

### Step 5: Prioritise initiatives

Apply the **initiative-prioritizer** skill to all initiatives from steps 2 to 4 plus must-dos: value ranges, defined ease and risk scales, dependencies, capacity, portfolio balance and the kill list.

### Step 6: Build the roadmap

Apply the **transformation-roadmapper** skill: waves, critical path, stage gates to finance-validated value, benefits ramp, change-load heatmap, governance and decision points.

### Step 7: Define KPIs

Apply the **kpi-architect** skill: value driver tree, KPI cards with baselines, targets and guardrails, cascade by level, data readiness.

### Step 8: Plan change and adoption

Apply the **change-adoption-planner** skill: from/to behaviours, impact by group, resistance root causes, the four-lever influence plan, behavioural adoption metrics and sustainment.

### Step 9: Emit the transformation plan

```text
## Transformation Plan: [Scope]

### Answer (target model, value range by gate, critical path, first decision point)
### Target operating model and decision rights
### Organisation design (structure, spans/layers, sizing logic)
### Cost levers and savings rules
### Prioritised initiatives and kill list
### Roadmap with gates, benefits ramp and change load
### KPI system and guardrails
### Change and adoption plan
### Legal and consultation items (UNKNOWN until confirmed)
### What would change the plan

## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED
[Material claims, derived claims, unresolved P0, decision status, prohibited interpretations]
```

## Hard Failures

- org chart or headcount target before design criteria
- structure without decision rights
- cost avoidance or identified savings reported as realised
- additive levers on the same cost
- a roadmap without gates or decision points
- training attendance used as adoption
- individuals named or people decisions made in the plan

## Follow-ups

Next: `/prep-steerco` to run governance, `/build-storyline` to secure approval.
