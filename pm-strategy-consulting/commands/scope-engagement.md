---
description: Scope a strategy engagement end to end - frame the key question, build the issue tree and day-one hypotheses with kill tests, draft the workplan, and issue the first data request
argument-hint: "<client ask, context, decision-maker and deadline>"
---

# /scope-engagement - From Client Ask to Hypothesis-Driven Workplan

Scope the engagement described in: **$ARGUMENTS**

Plain-language equivalent for runtimes without slash commands: "Use the pm-strategy-consulting skills engagement-scoper, problem-framer, issue-tree-architect, hypothesis-builder and fact-base-builder to scope this engagement."

## Reliability Contract

- Follow `references/consulting-reliability-contract.md` (plugin root). Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE`, `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`.
- Answer-first never upgrades evidence.
- The sponsor's preferred answer is recorded as hypothesis H0 with a kill test. It never becomes the key question.
- Never invent client facts, data availability, stakeholder positions or deadlines. Ask, or mark `UNKNOWN`.
- Tool or search failure means `coverage incomplete / UNKNOWN`.
- The output is a draft for the engagement lead; the client sponsor approves scope.

## Workflow

### Step 1: Resolve context

Capture the ask verbatim, the decision-maker, the deadline, constraints, client team availability and data access. Ask only for gaps that would change the frame. If the decision-maker is unknown, the scope status is `NOT READY`.

### Step 2: Frame the problem

Apply the **problem-framer** skill: Situation-Complication-Question, symptom versus problem versus solution, three to five candidate key questions, success criteria, scope boundaries, forbidden answers, stakeholder map and the "so what would you do differently" test. Record H0.

### Step 3: Structure the question

Apply the **issue-tree-architect** skill to the chosen key question. Show the split rule and MECE test for each level, an honest residual branch, prioritised leaves and a coverage statement for what will not be analysed.

### Step 4: Write day-one hypotheses

Apply the **hypothesis-builder** skill: a day-one answer labelled `HYPOTHESIS`, supporting hypotheses with pre-registered kill tests, competing hypotheses, and test priorities. H0 receives the same treatment.

### Step 5: Build the scope and workplan

Apply the **engagement-scoper** skill: in and out of scope, deliverables as decisions, a week-by-week workplan with the riskiest hypotheses first, team and client roles with time commitments, governance cadence, risks, commercial structure options without prices, and an overpromising check.

### Step 6: Issue the first data request

Apply the **fact-base-builder** skill to produce a prioritised data request linked to hypotheses, a source map, the definitions to agree, and the external data plan (using the `consulting-public-data` connector where available).

### Step 7: Emit the scope pack and handoff

```text
## Engagement Scope Pack: [Client], [engagement]

### Key question (DRAFT | AGREED) and success criteria
### SCQ and H0 with kill test
### Issue tree with MECE checks and coverage statement
### Day-one answer (HYPOTHESIS) and supporting hypotheses
### Scope (in / out / assumptions) and deliverables
### Workplan by week
### Governance and client commitments
### Priority 1 data request
### Risks
### What would change the scope

## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED
[Material claims, derived claims, unresolved P0, decision status, prohibited interpretations]
```

## Hard Failures

- the key question contains the sponsor's proposed solution
- an issue tree without split rules or without a residual
- hypotheses without kill tests
- deliverables that are activities ("conduct interviews")
- outcome guarantees the engagement cannot control
- invented client data, availability or stakeholder views

## Follow-ups

Next workflows in this plugin: `/diagnose-business` for the current-state diagnosis, `/strategy-sprint` for where-to-play and how-to-win work. For pre-RFP prospect discovery, the repository's prospect-discovery plugin may help if installed.
