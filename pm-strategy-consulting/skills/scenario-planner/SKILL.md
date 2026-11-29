---
name: scenario-planner
description: "Plan under deep uncertainty with scenarios: define the focal question and horizon, map driving forces, separate predetermined elements from critical uncertainties, build a 2x2 or small scenario set with distinct, plausible narratives, test strategies for robustness across scenarios, and define no-regret moves, options, big bets, signposts and triggers. Use when the future environment is too uncertain for a single forecast, such as technology shifts, regulation, macro shocks or new entrants."
---

# Scenario Planner

> **Scenarios are not forecasts. They are a way to make decisions that work in more than one future.**

When the outcome of a strategy depends on things nobody can predict (a regulation, a technology's adoption speed, a macro shock), a single forecast gives false comfort. Scenario planning builds a small set of distinct, plausible futures, tests strategies against all of them, and identifies moves that make sense regardless, options that keep doors open, and signposts that tell the company which future is arriving.

## When to use

- Use when key drivers are genuinely uncertain and a base-case forecast would hide that.
- Use for long-horizon strategy, capital-intensive bets, market entry under regulatory uncertainty, or technology transitions.
- Use to stress-test a strategy that assumes one future.
- Do not use when the uncertainty is resolvable with research in the time available. Do the research.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Focal question | Scenarios serve a decision | Use the key question |
| Horizon | Determines which forces matter | Ask; scenarios beyond the decision horizon add little |
| Strategies or options to test | The point of the exercise | From `strategic-options-grid` |
| Participants' views | Expose assumptions | Interviews or workshop |
| External evidence | Trends, regulation, technology data | Research; connector for macro series |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Fix the focal question and horizon

Example: "Should we invest in a second plant by 2028, given uncertainty in demand for low-carbon steel through 2035?" The horizon should match the life of the decision.

### Step 2: List driving forces

Brainstorm forces across social, technological, economic, environmental, political and regulatory domains, plus industry-specific forces (customer behaviour, competitor moves, input costs). Use evidence where it exists; macro series (GDP growth, inflation projections) can come from the `consulting-public-data` connector with source and date.

### Step 3: Separate predetermined elements from critical uncertainties

- **Predetermined elements:** forces whose direction is known within the horizon (demographics already in place, signed regulations, contracted capacity). They appear in every scenario.
- **Critical uncertainties:** forces with high impact on the focal question and high uncertainty in direction or magnitude.

Rank uncertainties on impact and uncertainty. Choose the two most important that are reasonably independent of each other for the axes of a 2x2, or select a small set of combinations if more than two matter.

### Step 4: Define the scenario space

For each axis, define the two end states clearly and plausibly (for example "carbon price above X by 2030" versus "carbon price remains below Y"). Each quadrant is a scenario. Check that all four are plausible; drop or redesign implausible combinations rather than keeping them for symmetry.

### Step 5: Write narratives

For each scenario: a memorable name, a short story of how the world gets there, what it looks like at the horizon, and the implications for customers, competitors and the company. Include the predetermined elements. Quantify key variables as ranges (`ESTIMATE`) where possible. Avoid naming one scenario "base case"; it invites everyone to ignore the others.

### Step 6: Do not assign false probabilities

Scenario probabilities are usually unknowable. If the client insists, use broad qualitative judgements with stated reasons, and show that the strategy recommendation does not depend on precise numbers.

### Step 7: Test strategies against scenarios

For each strategy or option, assess performance in each scenario (`ESTIMATE` ranges where modelled). Identify:

- **Robust strategies:** acceptable in all scenarios.
- **Fragile strategies:** excellent in one, disastrous in another.
- **No-regret moves:** actions worth taking in every scenario.
- **Options:** small investments that preserve the right to act later (pilots, land options, partnerships).
- **Big bets:** large commitments justified only in some scenarios; defer until signposts point there, unless waiting is costly.

### Step 8: Define signposts and triggers

For each scenario, list observable early indicators (policy announcements, cost curves, adoption rates, competitor investments) and the threshold that would trigger a decision ("if two major customers sign offtake agreements for low-carbon product above volume X, approve the plant"). Assign monitoring owners.

### Quantifying scenarios

Where a decision needs numbers, give each scenario a small set of consistent variable ranges (demand, price, cost, adoption), derived from the narrative and from evidence. Keep the variables internally consistent: a scenario with strict regulation and cheap compliance needs an explanation. Use these ranges in `business-case-builder`, one case per scenario, rather than a single blended forecast.

### Running the scenario workshop

- Invite people with different views, including sceptics and people close to customers, not only the leadership team.
- Collect driving forces individually before discussing them, to avoid anchoring on the most senior voice.
- Vote on impact and uncertainty separately, then discuss the largest disagreements.
- Draft narratives in small groups, one per scenario, then challenge each for plausibility.
- Close by testing the current strategy against each scenario and listing the signposts people will monitor.
- Record dissent; it often points to the uncertainty that matters most.

## Output template

```markdown
## Scenarios: [Focal question], horizon [year]

### Answer
[Robust strategy, no-regret moves, options, deferred bets, key triggers]

### Driving forces
| Force | Domain | Evidence | Predetermined or uncertain | Impact | Uncertainty |

### Axes
| Axis | End state A | End state B | Why chosen |

### Scenarios
| Name | Narrative summary | Key variables (ranges) | Implications |

### Strategy performance across scenarios (ESTIMATE)
| Strategy | Scenario 1 | Scenario 2 | Scenario 3 | Scenario 4 | Robust / fragile |

### No-regret moves, options, big bets
### Signposts and triggers
| Signpost | Indicates scenario | Threshold | Decision triggered | Owner |

### What would change the answer
```

## Worked example (ILLUSTRATIVE)

Fictional client "Oakmere Logistics", deciding whether to convert its van fleet to electric over the next eight years. Invented content.

**Critical uncertainties:** (1) public charging infrastructure density in its delivery regions (sparse versus dense); (2) urban access regulation (lenient versus strict low-emission zones). Predetermined: vehicle replacement cycles (`FACT`, fleet data) and a signed regional emissions-reporting rule (`FACT`).

**Scenarios:** "Stuck at the plug" (strict zones, sparse charging); "Electric highway" (strict zones, dense charging); "Diesel drift" (lenient zones, sparse charging); "Choice without pressure" (lenient zones, dense charging).

**Strategy test:** full early conversion is excellent in "Electric highway" and very costly in "Diesel drift" (fragile). Depot charging plus phased conversion of urban routes performs acceptably in all four (robust).

**No-regret moves:** install depot charging at the two urban depots; convert routes entering existing low-emission zones. **Option:** reserve grid connection capacity at three more depots. **Deferred bet:** full fleet conversion. **Trigger:** if two more cities announce strict zones with dates, accelerate conversion.

**Answer:** "Adopt a phased conversion starting with urban routes and depot charging (robust across all four scenarios, `INFERENCE` from scenario test), defer full conversion, and monitor zone announcements and public charging rollout quarterly."

## Failure modes and hard gates

- **Scenarios as forecasts.** Hard gate: no scenario is labelled "base case" or "most likely" without stated reasoning.
- **Invented probabilities.**
- **Correlated axes** producing two near-identical quadrants.
- **Implausible quadrants** kept for symmetry.
- **No strategy test:** scenarios that do not inform a decision.
- **No signposts.**
- **Predetermined elements treated as uncertain** or the reverse.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The focal question and horizon match the decision.
- [ ] Predetermined elements and critical uncertainties are separated.
- [ ] Axes are reasonably independent.
- [ ] Every scenario is plausible and named without 'base case'.
- [ ] Strategies are tested across all scenarios.
- [ ] No-regret moves, options and deferred bets are listed.
- [ ] Signposts have thresholds and owners.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `SP`. Emit the standard block from `references/skill-chain-and-handoffs.md` with forces and their evidence, axis definitions, scenario variable ranges as `ESTIMATE`, strategy-test results and triggers. Prohibited interpretations: a scenario is not a prediction; robustness across four scenarios is not robustness across all futures.

## Related skills

- Upstream: `situation-assessor`, `market-sizer`.
- Next: `strategic-options-grid`, `business-case-builder` (scenario cases), `market-entry-strategist`, `transformation-roadmapper` (triggers as decision points).
