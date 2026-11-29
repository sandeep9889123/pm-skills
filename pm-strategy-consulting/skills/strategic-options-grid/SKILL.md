---
name: strategic-options-grid
description: "Generate and compare genuinely distinct strategic options, including do-nothing, using where-to-play and how-to-win choices, a 'what would have to be true' test for each option, client-weighted criteria, reversibility and an answer-first recommendation with its strongest counter-case. Wraps the repository's product-strategy skill with a consulting options layer. Use when leadership must choose between strategic directions, or when a plan presents one option dressed up as a choice."
---

# Strategic Options Grid

> **If every option but one is a strawman, the team has not made a choice. It has made a sales pitch.**

Strategy is choice under uncertainty. This skill generates options that are real (each could win in some plausible world), states what would have to be true for each to be the right answer, compares them on criteria the client owns, and recommends one with its strongest counter-case visible.

## When to use

- Use when leadership must choose a strategic direction: growth vector, business model, portfolio shape, positioning.
- Use when a proposal arrives with one serious option and two weak ones.
- Use after situation assessment and core analyses, before the business case.
- Do not use for feature or initiative prioritisation; use `initiative-prioritizer`.

## Delegation

If the `pm-product-strategy` plugin is installed or the repository is readable, load `pm-product-strategy/skills/product-strategy/SKILL.md` for its strategy canvas, trade-off and right-to-win discipline. This skill adds the consulting layer: option generation across archetypes, the "what would have to be true" test, client-weighted evaluation, reversibility and staging.

If the sibling skills are not available, apply the method below in full and say so. Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Key question and decision-maker | Options answer a specific question | Use `problem-framer` |
| Situation diagnosis and momentum case | Defines the do-nothing baseline | Use `situation-assessor` or mark baseline `UNKNOWN` |
| Constraints and forbidden answers | Bounds the option space | Ask |
| Evaluation criteria and their weights | Must be the client's, not the consultant's | Ask the decision-maker; label any proposal `PROPOSAL` |
| Analyses available | Market, profit pool, segments, competitors | List with states |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Fix the baseline

The do-nothing or momentum option is always on the grid. It is often more attractive than teams admit, and sometimes it is the right answer.

### Step 2: Generate options across archetypes

Use archetypes as prompts, not as a required count:

| Archetype | Example |
|---|---|
| Momentum / optimise core | Improve margins, defend share |
| Extend core | New segments or geographies for existing offer |
| Adjacent move | New offer to existing customers, or a new value-chain stage |
| Business model change | Subscription, platform, as-a-service |
| Transformational bet | New market or technology |
| Partner / acquire | Gain capability or position inorganically |
| Exit / harvest | Sell, wind down or milk a position |

Keep only options that pass two tests: they are mutually exclusive in their core commitment (a company cannot fully pursue both), and a credible person could argue for each.

### Step 3: Specify each option as a set of choices

For each option, state:

- **Where to play:** segments, geographies, channels, value-chain stages.
- **How to win:** the source of advantage (cost, differentiation, network, access, speed).
- **Capabilities required** and which exist today.
- **What we will stop doing.**
- **Investment and time to impact** (`ESTIMATE` or `UNKNOWN`).

An option without "what we will stop doing" is usually not a strategy.

### Step 4: Ask "what would have to be true"

For each option, list the conditions that must hold for it to be the best choice: about customers, market, competitors, the company's capabilities and the economics. Then mark each condition with its current evidence state. This reframes the debate from "which option do we like" to "which conditions do we believe, and which can we test cheaply".

The conditions with the weakest evidence that matter most become the test agenda.

### Step 5: Evaluate against client-owned criteria

Criteria commonly include value created, risk, right to win, time to impact, capital required, reversibility, fit with constraints and organisational capacity. The decision-maker owns the criteria and weights. Show the evaluation as qualitative positions with reasons (`STRONG / MIXED / WEAK / UNKNOWN`). If numeric scores are used, show weights, scales and a sensitivity check: would a plausible change in weights change the winner?

### Step 6: Consider staging and reversibility

Separate irreversible commitments (large capex, exits, acquisitions) from reversible ones (pilots, partnerships, options to expand). A staged path that buys information before an irreversible commitment is often the best answer under uncertainty. Note which conditions a pilot could test.

### Step 7: Recommend, with the counter-case

State the recommended option answer-first, its evidence state, the decisive conditions, the strongest argument for the runner-up, and what evidence would switch the recommendation. Decision vocabulary: `RECOMMEND | RECOMMEND WITH CONDITIONS | TEST FIRST | HOLD | REFRAME | NOT READY`.

### Option quality checklist

Before an option enters the evaluation, confirm:

- It answers the key question, not a neighbouring one.
- Its core commitment cannot be fully combined with another option's core commitment.
- It names where to play, how to win and what stops.
- Its economics are at least roughly estimated or explicitly `UNKNOWN`.
- Someone credible would argue for it, and that argument is written down.
- Its riskiest "what would have to be true" condition is identified.
- Its first irreversible commitment and the point at which it occurs are stated.

Options that fail are rewritten or dropped, and the drop is recorded so the client sees what was considered.

## Output template

```markdown
## Strategic Options: [Key question]

### Recommendation (answer-first)
[Option, decision status, evidence state, decisive conditions]

### Options
| Option | Where to play | How to win | Stop doing | Capabilities needed | Investment / time (ESTIMATE) |

### What would have to be true
| Option | Condition | Evidence | State | Cheapest test |

### Evaluation (client criteria and weights)
| Criterion (weight, owner) | Option A | Option B | Option C | Momentum |

### Weight sensitivity
[Does a plausible weight change flip the winner?]

### Staging and reversibility
### Strongest case for the runner-up
### What would change the recommendation
```

## Worked example (ILLUSTRATIVE)

Fictional client "Tamsin Dental Supplies", a regional distributor facing online competition. Invented content.

**Options:** A. Momentum: defend share with price matching. B. Extend core: add a same-day service for clinics in metro areas. C. Business model change: subscription replenishment with clinic inventory software. D. Exit: sell to a national distributor.

**What would have to be true for C:** clinics will adopt software that manages their stock (`UNKNOWN`, no adoption data); subscription pricing yields at least current margins (`ASSUMPTION`); Tamsin can build or license the software in 12 months (`INFERENCE` from one vendor quote).

**Evaluation:** with the CEO's weights (value 40%, risk 25%, time 20%, capital 15%), B leads; with equal weights, C and B tie. The recommendation is therefore sensitive to the weight on time to impact.

**Recommendation:** "RECOMMEND WITH CONDITIONS: pursue B now, and run a 10-clinic pilot of C to test adoption before committing to the software build (`INFERENCE`, Medium confidence). Strongest case for D: a national buyer may pay more today than the momentum case is worth; a valuation check would test it. The recommendation switches to C if pilot adoption exceeds the agreed threshold."

## Failure modes and hard gates

- **Strawman options.** Hard gate: each option has a credible advocate argument written out.
- **Missing do-nothing.** Hard gate: the momentum option is on the grid.
- **Consultant-owned criteria** presented as the client's.
- **False precision in scoring** without weight sensitivity.
- **Options that are not choices** (no "stop doing").
- **Ignoring irreversibility.**
- **Recommendation without its counter-case.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The momentum option is on the grid.
- [ ] Each option names where to play, how to win and what stops.
- [ ] Each option has a written advocate argument.
- [ ] 'What would have to be true' conditions carry evidence states.
- [ ] Criteria and weights are owned by the decision-maker.
- [ ] Weight sensitivity is shown.
- [ ] The runner-up's strongest case is stated.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `SO`. Emit the standard block from `references/skill-chain-and-handoffs.md`, including each "what would have to be true" condition with its state, the criteria owner, and the weight sensitivity result. Prohibited interpretations: a recommended option is a `PROPOSAL`, not an approved strategy; `TEST FIRST` does not authorise full investment.

## Related skills

- Upstream: `situation-assessor`, `market-sizer`, `profit-pool-mapper`, `customer-segmenter`, `competitor-war-gamer`, `scenario-planner`.
- Next: `business-case-builder`, `market-entry-strategist`, `decision-memo-writer`, `hostile-qa-simulator`.
- In this repository, if installed: `pm-product-strategy` product-strategy for the full strategy canvas.
