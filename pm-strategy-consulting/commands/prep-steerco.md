---
description: Prepare a steering committee - decision-led pack with objective RAG criteria, benefits by validation stage, KPIs and guardrails, risks with escalations, a watermelon check, hostile Q&A preparation and decision papers
argument-hint: "<programme, meeting date, workstream updates and open decisions>"
---

# /prep-steerco - Decision-Led Steering Committee Preparation

Prepare the steering committee for: **$ARGUMENTS**

Plain-language equivalent for runtimes without slash commands: "Use the pm-strategy-consulting skills steerco-pack-builder, kpi-architect, hostile-qa-simulator and decision-memo-writer to prepare this steering committee."

## Reliability Contract

- Follow `references/consulting-reliability-contract.md` (plugin root).
- Status is set by written RAG criteria, not by preference; trends are shown.
- Only finance-validated benefits are reported as achieved; identified and implemented benefits are labelled as such.
- Re-baselining is explicit and approved, never silent.
- Inherited P0 blockers stay visible until resolved.
- Missing data is `UNKNOWN`, not omitted.

## Workflow

### Step 1: Gather inputs

Collect workstream updates in a standard template, the plan baseline, KPI and benefit data, the previous pack's actions and the open decisions. Mark missing updates as `UNKNOWN`.

### Step 2: Check KPI integrity

Apply the **kpi-architect** skill to confirm each reported KPI has a definition card, baseline, target status and guardrail, and flag any KPI reported on data marked `NOT READY`.

### Step 3: Build the pack

Apply the **steerco-pack-builder** skill: decisions first, programme health with driving criteria, milestones and gate movement, benefits by validation stage, KPIs and guardrails, risks and issues with asks, actions and next focus. Run the watermelon check and fix or explain every mismatch.

### Step 4: Write decision papers where needed

Apply the **decision-memo-writer** skill for each decision that needs more than a line in the pack: decision line, options, recommendation with status, strongest case against, the ask.

### Step 5: Prepare for the room

Apply the **hostile-qa-simulator** skill using the committee members' roles and the pack's weak points; escalate any genuine weakness to the programme lead before the meeting.

### Step 6: Emit

```text
## Steering Committee Preparation: [Programme], [date]

### Decisions required today (with papers)
### Programme health and watermelon check result
### Benefits by validation stage
### KPIs and guardrails
### Risks, issues and asks of the committee
### Q&A preparation and genuine weaknesses
### Actions and next focus

## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED
[Material claims, derived claims, unresolved P0, decision status, prohibited interpretations]
```

## Hard Failures

- status colours without criteria
- benefits claimed before validation
- silent re-baselining
- decisions buried after status
- missing watermelon check
- dropped blockers

## Follow-ups

After the meeting, record decisions in each memo's decision record and update the roadmap through `/plan-transformation` if decisions change scope or sequence.
