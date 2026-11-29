---
name: operating-model-designer
description: "Design a target operating model from strategy: derive design criteria, assess the current model across structure, processes, decision rights and governance, people and capabilities, technology and data, footprint, performance management and culture, generate and evaluate model options (centralised, decentralised, hybrid, centres of excellence, shared services), and test them with day-in-the-life walkthroughs. Use when a new strategy, merger, growth stage or cost programme requires changing how the organisation works."
---

# Operating Model Designer

> **An operating model is how strategy becomes daily work. Start with what the work needs, not with boxes on an org chart.**

Operating model redesigns fail most often for two reasons: the team draws an org chart before agreeing what the model must achieve, and decision rights are left vague so the new structure behaves like the old one. This skill starts from strategy-derived design criteria, works through all the components of the model, and tests options with concrete walkthroughs before anyone redraws a box.

## When to use

- Use when a strategy change requires different capabilities, speed, cost or control.
- Use after a merger, when two operating models must become one.
- Use when growth has outgrown an informal model, or when a cost programme needs structural change.
- Do not use for detailed spans-and-layers or role sizing; that is `org-design-architect`, which follows this skill.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Strategy and its implications | Design criteria derive from it | Use `strategic-options-grid` or leadership statements |
| Scope | Whole company, function, business unit, region | Agree explicitly |
| Current-state documentation | Org charts, process maps, governance forums, cost by function | Request; interviews fill gaps |
| Pain points | Where the current model fails | Interviews and data |
| Constraints | Regulation, labour agreements, legal entities, budget, timeline | Record; legal items `UNKNOWN` until advisers confirm |
| Ambition on cost | Some redesigns carry a cost target | Record as `TARGET`, never as the starting point |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Translate strategy into design criteria

Write five to eight design criteria, each traceable to the strategy. Examples: "Launch new products in under six months" (from a growth strategy); "One view of the customer across brands" (from a cross-sell strategy); "Cost per transaction 20% lower" (`TARGET`, from a margin strategy). Prioritise them; criteria conflict, and the ranking resolves the conflicts later.

### Step 2: Assess the current model across eight components

| Component | Questions |
|---|---|
| Structure | How are units organised (function, product, customer, geography)? Where are the hand-offs? |
| Processes | Which end-to-end processes matter most to the criteria? Where do they break? |
| Decision rights and governance | Who decides what? Which forums exist, and do they decide or only inform? |
| People and capabilities | Which capabilities are scarce, where do they sit, how are they developed? |
| Technology and data | Do systems and data support the processes and decisions? |
| Footprint and sourcing | Where is work done, in-house or outsourced, onshore or offshore? |
| Performance management | What is measured and rewarded, and does it match the criteria? |
| Culture and ways of working | Which behaviours help or block the criteria? |

Rate each component against each design criterion (`SUPPORTS`, `PARTIAL`, `BLOCKS`, `UNKNOWN`) with evidence from interviews, data and documents. The result shows where the model must change and where it can stay.

### Step 3: Choose the primary organising axis

The primary axis (function, product or business unit, customer segment, geography) should follow the highest-ranked criteria. Secondary axes are handled through matrix roles, centres of excellence, shared services or governance forums. State the trade-off: every axis optimises some criteria at the expense of others.

### Step 4: Generate model options

Develop two to four distinct options. Common patterns:

| Pattern | Strength | Risk |
|---|---|---|
| Centralised | Scale, consistency, control | Slow, distant from markets |
| Decentralised | Speed, local fit | Duplication, inconsistency |
| Hybrid with centres of excellence | Shares expertise, keeps local ownership | Unclear accountability if decision rights are vague |
| Shared services / global business services | Cost and quality for transactional work | Service-level friction, loss of business context |
| Front-back (customer-facing front, product back) | Customer focus with scale | Complex interfaces and transfer pricing |
| Platform or product teams | Speed and ownership | Requires strong architecture and funding model |

For each option, describe all eight components, not just structure.

### Step 5: Define decision rights for the critical decisions

List the ten to fifteen decisions that matter most to the criteria (pricing, capital allocation, hiring, product launch, customer exceptions). For each, specify who recommends, who must agree, who decides, who performs and who is consulted (a RAPID or RACI style assignment). Many redesigns change the chart and leave these unchanged, so nothing really changes.

### Step 6: Test options with day-in-the-life walkthroughs

Walk three to five realistic scenarios through each option: a new product launch, a key customer escalation, a monthly planning cycle, a cross-border deal. Who does what, where does work hand off, how long does it take, where does it stall? Walkthroughs expose interface problems that boxes hide.

### Step 7: Evaluate options against the criteria

Score qualitatively against the ranked criteria with reasons. Add feasibility (transition complexity, capability gaps, cost to transition, risk to business continuity). Note the option's dependence on things that are `UNKNOWN` (for example whether a system can support shared services).

### Step 8: Recommend and outline the transition

Answer-first: the recommended model, the trade-offs accepted, the decision rights that make it work, the main transition risks, and the next design steps (organisation detail with `org-design-architect`, roadmap with `transformation-roadmapper`, change with `change-adoption-planner`). Keep people decisions out of this document.

## Output template

```markdown
## Target Operating Model: [Scope]

### Answer
[Recommended model, trade-offs, decision status]

### Design criteria (ranked, traced to strategy)
| Rank | Criterion | Strategy source | State (TARGET / PROPOSAL / agreed) |

### Current-state assessment
| Component | Criterion 1 | Criterion 2 | ... | Evidence |

### Options
| Option | Structure | Processes | Decision rights | People | Technology and data | Footprint | Performance management | Culture |

### Critical decision rights (recommended option)
| Decision | Recommend | Agree | Decide | Perform | Input |

### Day-in-the-life tests
| Scenario | Option A outcome | Option B outcome | Friction points |

### Evaluation
| Criterion | Option A | Option B | Option C |

### Transition risks and next steps
### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Calder Hotels", 40 hotels across three countries, each run almost independently. Invented content.

**Criteria (ranked):** 1. consistent guest experience across brands; 2. revenue management centralised for pricing power; 3. hotel managers own guest operations; 4. back-office cost per room down 15% (`TARGET`).

**Current state:** revenue management decided locally (BLOCKS criterion 2, `FACT` from pricing logs showing inconsistent rates across nearby hotels). Finance and HR duplicated in each country (BLOCKS criterion 4).

**Options:** A. full centralisation; B. hybrid: central revenue management and brand standards centre of excellence, shared services for finance and HR, hotel managers decide guest operations; C. status quo plus a regional coordination forum.

**Walkthrough, "group booking for a conference":** in A, the hotel waits for central approval of any rate exception (slow); in B, the central team sets rate floors and the hotel decides within them (fast, consistent); in C, three hotels quote against each other.

**Answer:** "RECOMMEND option B (`INFERENCE` from walkthroughs and current-state evidence, Medium confidence). The trade-off is reduced local pricing autonomy. The model works only if rate-floor decision rights are explicit; the cost target depends on a shared-services system whose capability is `UNKNOWN`."

## Failure modes and hard gates

- **Org chart first.** Hard gate: design criteria precede structure.
- **Headcount target as the design driver.** Cost ambitions are `TARGET`s tested against the design, never its starting point.
- **Structure-only design:** other seven components unchanged.
- **Vague decision rights.**
- **No walkthroughs:** interfaces untested.
- **Copying a competitor's model** without testing its fit to this strategy.
- **Naming individuals or making people decisions** in the operating model document.
- **Legal and labour obligations assumed away.** Mark `UNKNOWN` until advisers confirm.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Design criteria are ranked and traced to strategy.
- [ ] All eight components are assessed.
- [ ] Options differ in more than structure.
- [ ] Critical decisions have one Decide role each.
- [ ] Walkthroughs were run for each option.
- [ ] Cost ambitions are TARGETs, not inputs.
- [ ] No individuals are named; legal items are UNKNOWN until confirmed.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `OM`. Emit the standard block from `references/skill-chain-and-handoffs.md`, including criteria with their states, current-state ratings with evidence, the decision-rights table, and every `UNKNOWN` that affects feasibility. Prohibited interpretations: a recommended model is a `PROPOSAL`; cost targets are not savings; the model says nothing about specific individuals.

## Related skills

- Upstream: `strategic-options-grid`, `situation-assessor`, `operational-diagnostic`, `value-chain-analyzer`.
- Next: `org-design-architect`, `cost-transformation-planner`, `transformation-roadmapper`, `change-adoption-planner`, `kpi-architect`.
