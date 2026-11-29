---
description: Run commercial due diligence and deal planning on an acquisition or investment target - thesis testing, market and competitive position, customer evidence, management-plan bridge, synergies net of dis-synergies and cost to achieve, and an integration outline
argument-hint: "<target, investment thesis, deal stage and data access>"
---

# /deal-diligence - Test the Thesis, Size the Synergies, Plan the Integration

Run diligence on: **$ARGUMENTS**

Plain-language equivalent for runtimes without slash commands: "Use the pm-strategy-consulting skills commercial-due-diligence, market-sizer, customer-segmenter, competitor-war-gamer, expert-call-guide, synergy-modeler and pmi-planner on this deal."

## Reliability Contract

- Follow `references/consulting-reliability-contract.md` (plugin root).
- The management plan is hypothesis H0 for every thesis claim; an independent bridge is mandatory.
- Reference customers chosen by management are biased; weight them accordingly.
- Clean-team and pre-close rules apply: competitively sensitive data stays with permitted people, and no gun-jumping. Legal specifics are `UNKNOWN` until counsel confirms.
- Expert calls never seek material non-public information.
- This workflow supports a client's decision. It is not a valuation or investment advice to individuals.
- Tool or search failure means `coverage incomplete / UNKNOWN`.

## Workflow

### Step 1: Turn the thesis into testable claims

List the claims the deal depends on, each with a kill test. Note the deal stage (phase 1 outside-in or confirmatory) and the data access available; phase 1 findings stay at `INFERENCE` and `ESTIMATE` unless confirmed later.

### Step 2: Market

Apply the **market-sizer** skill with a supply-side check, and decompose growth. Compare with management's market assumptions.

### Step 3: Competitive position

Apply the **competitor-war-gamer** skill for competitor discovery and the likely responses to the buyer's plans.

### Step 4: Customers

Apply the **customer-segmenter** skill to data-room revenue (concentration, cohorts, retention, price realisation by segment), and the **expert-call-guide** skill for independent customer and industry calls with compliance screening.

### Step 5: Diligence synthesis and plan bridge

Apply the **commercial-due-diligence** skill: thesis ratings (green, amber, red with states), the plan bridge (market growth, share, price, new initiatives) against an evidence-based diligence case, red flags, value-creation ideas kept outside the base case, and data withheld.

### Step 6: Synergies

Apply the **synergy-modeler** skill: combined baseline, cost and revenue synergies with haircuts, dis-synergies, cost to achieve, in-year phasing, double-count checks and a capture baseline.

### Step 7: Integration outline

Apply the **pmi-planner** skill for the integration thesis and approach by area, pre-close guardrails, Day 1 critical items and the 100-day priorities.

### Step 8: Emit the diligence pack

```text
## Deal Diligence: [Target], [stage], [date]

### Answer (does the thesis hold; diligence case vs plan; red flags)
### Thesis claims and ratings
### Market, competition, customers
### Plan bridge
### Net synergies (phased, with cost to achieve and dis-synergies)
### Integration approach and Day 1 critical items
### Data gaps and withheld information
### What would change the view

## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED
[Material claims, derived claims, unresolved P0, decision status, prohibited interpretations]
```

## Hard Failures

- restating the management plan as the base case
- unknowns rated green
- revenue synergies without haircuts, or synergies without cost to achieve and dis-synergies
- clean-team or gun-jumping breaches
- MNPI sought or used in expert calls
- value-creation ideas blended into the base case

## Follow-ups

Next: `/build-storyline` for the investment committee paper, `/plan-transformation` after close. The repository's business-case plugin offers an investment red team, if installed.
