---
name: org-design-architect
description: "Design the organisation structure that implements an operating model: design criteria, structure options (functional, divisional, matrix, front-back), spans and layers analysis from HR data, decision rights using RAPID or RACI for critical decisions, role definitions and interfaces, sizing logic, and a transition approach, keeping design logic separate from decisions about individuals. Use when an agreed operating model needs a structure, or when spans, layers or decision rights are slowing the organisation down."
---

# Org Design Architect

> **Structure follows strategy, decision rights make structure real, and people decisions come last and separately.**

Organisation design translates an operating model into units, roles, reporting lines, spans and layers, and decision rights. Done well, it speeds decisions and removes duplication. Done badly, it moves boxes, starts from a headcount target, and leaves decision-making as slow as before. This skill keeps the design logical, evidence-based and separate from decisions about individuals.

## When to use

- Use after `operating-model-designer` has produced an agreed model.
- Use when spans are narrow, layers many, or decisions slow, and leadership wants a structural fix.
- Use in integrations to combine two structures.
- Do not use to select, rate or exit individuals. Those are leadership and HR decisions with legal processes.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Operating model and design criteria | The structure must serve them | From `operating-model-designer` |
| HR extract | Positions, reporting lines, grades, locations, FTE, cost (no need for names) | Request an anonymised extract |
| Critical decisions | Decision-rights design | List with leaders |
| Work volumes by unit | Sizing logic | From operations data |
| Constraints | Legal entities, labour agreements, regulatory roles | Record; legal obligations `UNKNOWN` until advisers confirm |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Restate the design criteria

Carry the ranked criteria from the operating model. Add organisation-specific criteria where needed (clear accountability for P&L, single point of contact for key customers, career paths for scarce skills).

### Step 2: Analyse spans and layers

From the HR extract:

- **Span of control:** direct reports per manager. Compute the distribution, not just the average. Identify managers with one or two direct reports.
- **Layers:** number of levels from the top to the front line, by unit.
- **Manager-to-staff ratio** and its trend.

Appropriate spans depend on the work: standardised, co-located work supports wide spans; complex, varied or geographically dispersed work needs narrower ones. Classify managerial roles by work archetype before judging spans; a universal span target is not evidence. Results are `FACT` for counts and `INFERENCE` for judgements about what is appropriate.

### Step 3: Generate structure options

Typical options follow the operating model's primary axis:

| Structure | Strength | Watch-out |
|---|---|---|
| Functional | Expertise, efficiency | Silos, slow cross-functional decisions |
| Divisional (product, market, region) | Accountability, market focus | Duplication |
| Matrix | Balances two axes | Unclear accountability unless decision rights are explicit |
| Front-back | Customer focus with product scale | Complex interfaces, internal pricing |

Develop two or three options at the level of units and leadership roles. Test each against the criteria and with day-in-the-life walkthroughs.

### Step 4: Design decision rights

For the 10 to 20 critical decisions, assign roles using a RAPID style (Recommend, Agree, Perform, Input, Decide) or RACI (Responsible, Accountable, Consulted, Informed). One "Decide" per decision. Limit "Agree" roles; each one is a veto. Check that the structure and the decision rights tell the same story.

### Step 5: Define roles and interfaces

For each unit and leadership role: purpose, accountabilities, key decisions, main interfaces and the forums that connect units. Interfaces are where matrix and front-back designs succeed or fail; specify them.

### Step 6: Size the organisation logically

Size units from work drivers (volumes, complexity, service levels) and productivity assumptions, not from a target number. Where benchmarks inform productivity assumptions, label them and test structural differences (`benchmark-analyzer`). Present sizing as ranges with assumptions. If leadership has a cost target, show whether the design meets it and what would have to change if not, rather than reverse-engineering the design.

### Step 7: Plan the transition

Sequence: leadership roles first, then the next levels; communication approach; consultation and legal steps per jurisdiction (`UNKNOWN` until advisers confirm); interim arrangements; risks to business continuity and to critical talent. People selection processes are owned by leadership and HR, follow fair and lawful procedures, and are outside this skill.

### Step 8: Recommend

Answer-first: the recommended structure, the decision rights that make it work, the spans-and-layers changes, the sizing range and its basis, and the transition risks.

Where the design changes many roles at once, plan interim arrangements so that critical decisions always have a clear owner during the transition.

Document the rationale for every structural choice so later reviews can test it against results.

### Design principles to test

These principles often help but must be tested against the context, not applied by rule:

- Put decision rights as close as possible to the information needed to decide.
- Give each P&L or customer one clear accountable owner.
- Minimise hand-offs on the critical customer journeys.
- Separate standardised transactional work (scale) from judgement-heavy work (expertise).
- Design for the strategy's next three years, not for current incumbents.
- Keep the number of matrix interfaces any single role manages small enough to be workable.

Record which principles were applied, which were set aside, and why.

## Output template

```markdown
## Organisation Design: [Scope]

### Answer
[Recommended structure, key decision rights, spans/layers changes, sizing range; states]

### Design criteria
### Spans and layers (current)
| Unit | Managers | Median span | Managers with 1 to 2 reports | Layers | Work archetype |

### Structure options
| Option | Description | Criteria fit | Walkthrough findings |

### Decision rights (critical decisions)
| Decision | Recommend | Agree | Perform | Input | Decide |

### Roles and interfaces
| Unit / role | Purpose | Accountabilities | Interfaces |

### Sizing logic
| Unit | Work driver | Volume | Productivity assumption (source) | Size range |

### Transition approach and risks
### What would change the design
```

## Worked example (ILLUSTRATIVE)

Fictional client "Fallow Engineering Services", 2,400 employees. Invented numbers from an anonymised HR extract.

**Spans and layers:** 9 layers from CEO to front line in field services, 6 in engineering design; median span 4; 31% of managers have one or two direct reports (`FACT`). In field services, where work is standardised and teams co-located at depots, wider spans are plausible (`INFERENCE`); in engineering design, complex project work supports narrower spans.

**Options:** A. regional divisions; B. front-back (regional client-facing units, national engineering centres); C. current functional structure with delayering only.

**Decision rights:** under option B, "accept a non-standard client contract" had three "Agree" roles in the current model; the design reduces it to one Decide (regional head) with engineering as Input.

**Sizing:** field supervision sized from crews per supervisor by depot type, giving a range for supervisor roles; this replaced a draft that started from a target headcount reduction.

**Answer:** "Recommend option B with field services reduced from nine to six layers and explicit decision rights for contract exceptions (`PROPOSAL`). Engineering design keeps narrower spans. Consultation requirements in two countries are `UNKNOWN` pending legal advice and gate the timeline."

## Failure modes and hard gates

- **Headcount target as the design input.** Hard gate: sizing shows work drivers.
- **Universal span targets** applied to all work.
- **Structure without decision rights.**
- **Too many "Agree" roles.**
- **People decisions mixed into design documents.** Hard gate: no individuals named or assessed.
- **Legal and consultation obligations assumed.**
- **Interfaces left undefined** in matrix or front-back designs.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Design criteria come from the operating model.
- [ ] Spans are judged by work archetype.
- [ ] Options were tested with walkthroughs.
- [ ] Each critical decision has one Decide role.
- [ ] Sizing shows work drivers and assumptions.
- [ ] No individuals are named or assessed.
- [ ] Legal and consultation items are UNKNOWN until advisers confirm.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `OD`. Emit the standard block from `references/skill-chain-and-handoffs.md` with span and layer facts, sizing assumptions, decision-rights tables and legal `UNKNOWN`s. Classification: HR data is `CLIENT_CONFIDENTIAL`. Prohibited interpretations: a role count is not a decision about individuals; a design is a `PROPOSAL` until leadership approves it.

## Related skills

- Upstream: `operating-model-designer`, `benchmark-analyzer`, `cost-transformation-planner`.
- Next: `change-adoption-planner`, `transformation-roadmapper`, `pmi-planner`, `kpi-architect`.
