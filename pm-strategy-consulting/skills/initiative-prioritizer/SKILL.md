---
name: initiative-prioritizer
description: "Prioritise a long list of strategic or transformation initiatives using value at stake, ease and risk with defined scales, dependency and capacity constraints, portfolio balance, and an explicit kill list, producing quick wins, must-dos, strategic bets and a sequenced shortlist. Wraps the repository's prioritize-features and prioritization-frameworks skills with a consulting initiative-portfolio layer. Use when a programme has more initiatives than capacity, or when every initiative is labelled priority one."
---

# Initiative Prioritizer

> **Prioritisation is deciding what not to do. A list where everything is priority one is not a priority list.**

Transformations and strategy plans generate long lists of initiatives. The consulting job is to rank them on value and feasibility with defined scales, respect dependencies and capacity, balance the portfolio, and produce both a sequenced shortlist and a kill list. Most organisations are better at starting initiatives than stopping them.

## When to use

- Use when a programme, strategy or transformation has more initiatives than capacity.
- Use to sequence initiatives into waves.
- Use to audit an existing portfolio for zombie initiatives.
- Do not use for product backlog prioritisation within a team; the repository's product-discovery skills fit better.

## Delegation

If the repository's sibling plugins are installed or the repository is readable, load:

- `pm-product-discovery/skills/prioritize-features/SKILL.md` for impact, confidence, effort, risk and claim-lineage discipline;
- `pm-execution/skills/prioritization-frameworks/SKILL.md` for framework selection (RICE, ICE, Kano, MoSCoW, opportunity scoring and others).

This skill adds the consulting layer: value at stake in money, ease defined by scales, dependency and capacity constraints, portfolio balance and the kill list.

If the sibling skills are not available, apply the method below in full and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Long list with descriptions | The items to rank | Collect; merge duplicates |
| Objective and value measure | Value must be in one currency (money, KPI) | Agree with the sponsor |
| Capacity | People, budget, change load by function | Request; else rank without sequencing and say so |
| Dependencies | Technical, data, organisational | Map with initiative owners |
| Committed work | Regulatory and contractual must-dos | List separately |
| Scoring owners | Who rates value and ease | Name them |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Clean the long list

Merge duplicates and overlapping initiatives (overlap is a double-counting risk for value). Split initiatives that bundle unrelated things. Write each as an outcome plus scope, with an owner.

### Step 2: Separate must-dos

Regulatory, contractual, safety and committed items go in a separate must-do category. They consume capacity but are not ranked against discretionary work. Check each must-do's evidence: "regulatory" claims sometimes are not.

### Step 3: Estimate value at stake

For each initiative estimate annual run-rate value (and one-off value where relevant) in the agreed measure, as a range, with mechanism and inputs. Mark `UNKNOWN` rather than guess. Check for overlap: two initiatives claiming the same savings pool are double counting.

Where an initiative's value depends on another initiative (for example analytics value that requires a data platform), record the dependency and count the shared value once, against the initiative that unlocks it, with a note on the other.

### Step 4: Rate ease and risk on defined scales

Define scales before rating, for example:

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Cost to implement | Above X | Between Y and X | Below Y |
| Time to first value | Over 12 months | 6 to 12 months | Under 6 months |
| Capability available | Must be built or bought | Partly available | Fully available |
| Change load | Many roles change significantly | Some roles | Few roles |
| Delivery risk | Novel, many dependencies | Some precedent | Proven, few dependencies |

Fill X and Y with client-relevant thresholds. Ratings come from initiative owners and are reviewed by someone without a stake in the initiative.

### Step 5: Plot value versus ease and classify

- **Quick wins:** high ease, meaningful value. Start now.
- **Strategic bets:** high value, low ease. Plan carefully, often staged.
- **Fill-ins:** low value, high ease. Do only with spare capacity.
- **Kill candidates:** low value, low ease. Stop or never start.

### Step 6: Apply dependencies and capacity

Map dependencies (A requires B's data platform). Sequence so prerequisites come first. Then load initiatives into waves against capacity by function. If capacity is exceeded in a function, push or cut initiatives. A ranking that ignores capacity is a wish list.

### Step 7: Balance the portfolio

Check the selected set for balance across time horizon (near-term value versus longer-term bets), risk, functions and the strategy's priorities. A portfolio of only quick wins does not deliver a strategy; a portfolio of only bets may not survive the next budget round.

### Step 8: Write the kill list and decision

Answer-first: the shortlist by wave, the must-dos, the kill list with reasons, the value of the selected set as a range, and what would change the ranking. Initiatives already in flight that land on the kill list need an explicit stop decision by a named owner.

### Running the prioritisation workshop

Scores produced in a room full of initiative owners drift upward. To reduce that:

- Circulate value estimates and scales a week before, with the mechanism behind each value.
- Have each owner present their initiative's weakest assumption, not its strongest benefit.
- Rate ease and risk independently first, then discuss the largest disagreements only.
- Keep the sponsor's favourite initiatives on the same scales as everything else, and say so explicitly in the session.
- Record every change made in the room and the reason, so the final ranking is auditable.
- End with the kill list read aloud, and owners named for each stop decision.

## Output template

```markdown
## Initiative Prioritisation: [Programme]

### Answer
[Shortlist, waves, kill list headline, value range of selected set]

### Scales used
[Ease and risk scales with thresholds]

### Must-dos
| Initiative | Obligation | Evidence | Capacity required |

### Ranked list
| Initiative | Value (range, mechanism) | Ease | Risk | Class | Dependencies | Owner | State |

### Capacity check by function and wave
| Function | Capacity | Wave 1 load | Wave 2 load | Over / under |

### Portfolio balance
### Kill list
| Initiative | Reason | In flight? | Stop decision owner |

### What would change the ranking
```

## Worked example (ILLUSTRATIVE)

Fictional client "Merrow Water Utility", 34 initiatives in a five-year efficiency programme. Invented numbers.

**Clean-up:** merged "smart meter rollout" and "meter data analytics" (overlapping savings claims), leaving 29 initiatives. Three must-dos (regulatory lead-pipe replacement and two reporting obligations; evidence: published regulator requirements).

**Ranking highlights:** leak detection analytics (value 3 to 5m a year, ease 4) is a quick win; network pressure optimisation (6 to 9m, ease 2, depends on sensor rollout) is a strategic bet in wave 2; a customer app redesign (0.5m, ease 2) is a kill candidate.

**Capacity:** the data team is loaded at 160% in wave 1 if all quick wins start together; two quick wins move to wave 2.

**Answer:** "Start 7 initiatives in wave 1 (selected-set value 9 to 14m a year, `ESTIMATE`), stage pressure optimisation behind the sensor rollout, and stop 6 initiatives including the app redesign. The ranking would change if sensor costs fall enough to make pressure optimisation feasible in wave 1."

## Failure modes and hard gates

- **Everything priority one.** Hard gate: a kill list exists, even if short.
- **Undefined scales.**
- **Double-counted value** across overlapping initiatives.
- **Ignoring capacity and dependencies.**
- **Owner-rated value with no independent review.**
- **Zombie initiatives** left running without an explicit decision.
- **False precision** in scores used to separate near-equal items.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Duplicates are merged and overlapping value is counted once.
- [ ] Must-dos are separated and their obligations checked.
- [ ] Value is a range with a mechanism.
- [ ] Ease and risk scales are defined with thresholds.
- [ ] Capacity by function is checked per wave.
- [ ] A kill list exists with stop-decision owners.
- [ ] Ratings were reviewed by someone without a stake.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `IP`. Emit the standard block from `references/skill-chain-and-handoffs.md` with value ranges and mechanisms, scale definitions, capacity assumptions and the kill list. Prohibited interpretations: value at stake is not committed savings; a quick win is not guaranteed.

## Related skills

- Upstream: `issue-tree-architect`, `cost-transformation-planner`, `operational-diagnostic`, `business-case-builder`.
- Next: `transformation-roadmapper`, `kpi-architect`, `steerco-pack-builder`.
- In this repository, if installed: `pm-product-discovery` prioritize-features and `pm-execution` prioritization-frameworks.
