---
description: Run a strategy sprint from market analysis to a recommended option - market sizing, profit pools, segments, competitor war-gaming, scenarios, options with what-would-have-to-be-true tests, pricing or entry choices, business case and portfolio implications
argument-hint: "<company, key strategic question, horizon and constraints>"
---

# /strategy-sprint - Where to Play, How to Win, and the Case for It

Run a strategy sprint on: **$ARGUMENTS**

Plain-language equivalent for runtimes without slash commands: "Use the pm-strategy-consulting skills market-sizer, profit-pool-mapper, customer-segmenter, competitor-war-gamer, scenario-planner, strategic-options-grid and business-case-builder (plus market-entry-strategist, pricing-strategist or portfolio-reviewer where relevant) to answer this strategic question."

## Reliability Contract

- Follow `references/consulting-reliability-contract.md` (plugin root).
- Answer-first never upgrades evidence; the recommendation is calibrated to its weakest load-bearing support.
- The do-nothing option is always on the grid; the sponsor's favourite option goes through the same tests as every other option.
- Market sizes, profit pools and NPVs are `ESTIMATE`s with method and inputs.
- Competitor responses are modelled from evidence; passive competitors are never assumed.
- Tool or search failure means `coverage incomplete / UNKNOWN`.

## Workflow

### Step 1: Confirm the frame

Confirm the key question, decision-maker, criteria owner and constraints. If unframed, run the core steps of the **problem-framer** skill first.

### Step 2: Size the arena

Apply the **market-sizer** skill against a stated decision threshold, triangulating top-down, bottom-up and supply-side methods.

### Step 3: Find where the profit is

Apply the **profit-pool-mapper** skill: revenue versus profit share by value-chain stage, margin methods per stage, migration over time and right-to-win questions.

### Step 4: Choose whom to serve

Apply the **customer-segmenter** skill: actionable segments with economics and cost-to-serve, attractiveness versus ability to win.

### Step 5: Anticipate competitors

Apply the **competitor-war-gamer** skill to the leading options: response profiles, likely and damaging responses, payoffs, contingent moves and signposts.

### Step 6: Test against uncertainty

Apply the **scenario-planner** skill when critical uncertainties dominate: scenarios, robustness of each option, no-regret moves, options and triggers.

### Step 7: Compare strategic options

Apply the **strategic-options-grid** skill: distinct options including momentum, what would have to be true for each, client-weighted evaluation with weight sensitivity, staging and reversibility, recommendation with its counter-case.

### Step 8: Specialise where needed

- New market or segment: apply the **market-entry-strategist** skill.
- Pricing is central: apply the **pricing-strategist** skill.
- Multi-business implications: apply the **portfolio-reviewer** skill.

### Step 9: Build the case

Apply the **business-case-builder** skill to the recommended option and the runner-up: cash flows, NPV with formulas, scenarios including the damaging competitor response, sensitivity, break-even values and benefit owners.

### Step 10: Emit the recommendation

```text
## Strategy Recommendation: [Key question]

### Recommendation (status, evidence state, decisive conditions)
### Market, profit pool and segment facts that matter
### Options and what would have to be true
### Competitor responses and scenario robustness
### Business case summary (NPV range, break-even, downside)
### Strongest case for the runner-up
### Tests to run before irreversible commitments
### What would change the recommendation

## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED
[Material claims, derived claims, unresolved P0, decision status, prohibited interpretations]
```

## Hard Failures

- strawman options or a missing do-nothing option
- a business case that only models passive competitors
- market size from a borrowed analyst label
- profit pools without margin methods
- a recommendation stronger than its weakest load-bearing evidence

## Follow-ups

Next: `/build-storyline` to package the recommendation, `/plan-transformation` to plan execution. The repository's business-case plugin offers a fuller evidence engine, if installed.
