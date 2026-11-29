---
name: expert-call-guide
description: "Plan, run and synthesise expert interviews the way strategy consultants use expert networks: perspective-balanced expert selection, compliance screening (no material non-public information, no current-employer confidential data), hypothesis-linked call guides with calibration and quantification questions, non-leading phrasing, quote verification, and triangulated synthesis that weights experts by proximity to the fact. Use when an analysis needs industry insight that public data and client data cannot provide."
---

# Expert Call Guide

> **One expert is an anecdote. Three experts from different vantage points who agree, for reasons you can check, are evidence.**

Expert calls fill the gaps between public data and client data: how buyers decide, what competitors are doing, what margins look like in a segment nobody discloses. They are also the easiest source to misuse: a confident former executive can become "the market view", leading questions produce agreement, and compliance lines can be crossed without noticing. This skill designs calls that test hypotheses and synthesises them honestly.

## When to use

- Use when a hypothesis depends on industry practice, buyer behaviour, competitor behaviour or undisclosed economics.
- Use in commercial due diligence, market entry, profit-pool and competitive work.
- Use to prepare a call guide for an expert-network call or a customer reference call.
- Do not use to obtain confidential information about a specific company from its current employees, or material non-public information about listed companies. Ever.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Hypotheses to test | Calls exist to test them | From `hypothesis-builder` |
| Perspectives needed | Customer, supplier, competitor alumni, channel, regulator | Decide before sourcing |
| Compliance rules | Firm policy, network policy, client constraints | Ask; default to the strictest |
| Number of calls and budget | Shapes triangulation | Ask |
| Confidentiality of the client's interest | What can be revealed to experts | Agree a neutral framing |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Design the expert mix

Plan perspectives before names. A balanced mix for most questions includes:

- **Customers or buyers** (current and lost), closest to purchase behaviour.
- **Former employees of competitors** (left long enough ago to comply with policy), for practices and economics in general terms.
- **Suppliers and channel partners**, who see several competitors.
- **Industry observers** (analysts, association staff), for structure and trends.

Aim for at least three experts per critical hypothesis, from at least two perspectives.

### Step 2: Screen for compliance

Before any call:

- The expert must not be a current employee of a company the questions concern in a way that would elicit its confidential information.
- No material non-public information about listed companies; stop the call if it arises.
- No information the expert is contractually bound to protect.
- Respect any cooling-off period required by policy for former employees.
- Do not reveal the client's identity or confidential interest unless agreed.
- Follow the expert network's and the firm's compliance procedures; record the screening.

If in doubt, do not ask the question.

### Step 3: Write the call guide

A typical 45-to-60-minute structure:

1. **Introduction and compliance reminder** (2 minutes): purpose in neutral terms; the expert should not share confidential or non-public information.
2. **Calibration** (5 to 8 minutes): role, years, scope, what they saw directly versus heard. This sets how much weight their answers get.
3. **Core hypothesis tests** (25 to 35 minutes): open questions first, then specific probes, then quantification.
4. **Quantification** (5 to 10 minutes): ranges and reasoning ("roughly what share", "how would you estimate it"), never a single number without the reasoning.
5. **Disconfirmation** (5 minutes): "What would make this view wrong?" "Who would disagree with you, and why?"
6. **Close**: anything missed; referrals to other perspectives (subject to compliance).

### Step 4: Phrase questions without leading

| Leading | Neutral |
|---|---|
| "Customers are switching to cheaper suppliers, right?" | "How have purchasing decisions changed in the last two years?" |
| "Isn't Competitor A's service poor?" | "How would you compare service levels across suppliers you have used?" |
| "Would you pay more for faster delivery?" | "Tell me about the last time delivery speed affected a purchase decision." |

Ask about past behaviour before opinions or hypotheticals. Hypothetical willingness to pay is weak evidence.

### Step 5: Take notes that separate observation from opinion

Record per answer: what the expert directly observed, what they infer, what they heard second-hand. Capture verbatim quotes only when the wording matters, and mark them for verification against the recording or notes.

### Step 6: Verify quotes

Any quote used in client material must be checked word for word against the recording or contemporaneous notes, attributed by role (never by name unless agreed), and approved for use under the network's terms. Unverified quotes are paraphrased and labelled as paraphrase.

### Step 7: Synthesise by hypothesis

Build a grid: hypotheses as rows, experts as columns, each cell holding the expert's position, their proximity to the fact (direct, indirect, hearsay), and key reasoning. Then for each hypothesis:

- Count agreement weighted by proximity, not raw votes.
- Note disagreements and explain them (different segments, regions, time periods).
- Assign an evidence state: usually `INFERENCE` when multiple proximate experts agree with checkable reasoning; `ASSUMPTION` or `UNKNOWN` when evidence is thin or conflicting.

Expert views rarely become `FACT` on their own; they gain strength when they agree with data.

### Step 8: Feed the hypothesis log

Update `hypothesis-builder` statuses with the call evidence, and list new questions the calls raised.

### How many calls, and when to stop

Stop adding calls for a hypothesis when new calls stop changing the weighted view and each relevant perspective has at least two proximate voices. Continue when experts disagree for reasons that are not yet explained, or when the disagreement maps to segments the decision cares about.

## Output template

```markdown
## Expert Programme: [Topic]

### Expert mix plan
| Perspective | Hypotheses served | Number planned | Compliance notes |

### Compliance screening log
| Expert (role, not name) | Screen result | Restrictions |

### Call guide
1. Introduction and compliance reminder
2. Calibration questions
3. Hypothesis questions (open, probe, quantify)
4. Disconfirmation questions
5. Close

### Synthesis grid
| Hypothesis | Expert 1 (proximity) | Expert 2 | Expert 3 | ... | Weighted view | State |

### Verified quotes (if any)
| Quote | Role | Verified against | Approved for use |

### Disagreements and explanations
### Updates to the hypothesis log
### What would change the synthesis
```

## Worked example (ILLUSTRATIVE)

Fictional topic: how hospital procurement teams choose suppliers of surgical consumables in one fictional country. Invented content.

**Mix:** three hospital procurement managers (direct buyers), two former regional sales managers of consumables makers (left over a year ago), one group-purchasing organisation analyst.

**Hypothesis HB-004:** "Hospitals switch consumables suppliers mainly on price in tenders." Neutral question used: "Walk me through your last tender for surgical consumables. What decided the outcome?"

**Synthesis:** two of three procurement managers described clinical-staff preference as decisive when price differences were under about 5% (direct observation). The third described a price-only process in a smaller hospital. Both former sales managers echoed the clinical-preference pattern for large hospitals (indirect). Weighted view: price decides in small hospitals, clinician preference within a narrow price band in large ones (`INFERENCE`, Medium confidence, two segments). HB-004 is REFRAMED by segment.

**Compliance:** one former sales manager began describing his last employer's current pricing plans; the interviewer stopped that line, and nothing from it was recorded.

## Failure modes and hard gates

- **MNPI or confidential information.** Hard gate: stop the line of questioning; do not record or use it.
- **Single-expert conclusions.**
- **Raw vote counting** instead of weighting by proximity.
- **Leading questions.**
- **Hypothetical answers treated as behaviour.**
- **Unverified quotes** in client material.
- **Naming experts** without permission.
- **Revealing the client's confidential interest.**

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The expert mix covers at least two perspectives per critical hypothesis.
- [ ] Compliance screening is logged.
- [ ] Questions are non-leading and behaviour-first.
- [ ] Notes separate observation, inference and hearsay.
- [ ] Quotes used are verified and attributed by role.
- [ ] Synthesis weights experts by proximity.
- [ ] Hypothesis statuses are updated.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `EX`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each synthesised view, its supporting experts by role and proximity, state and disagreements. Classification: expert content defaults to `INTERNAL_ONLY` unless network terms allow more. Prohibited interpretations: expert consensus is not market data; quotes are not representative samples.

## Related skills

- Upstream: `hypothesis-builder`, `fact-base-builder`.
- Next: `market-sizer`, `profit-pool-mapper`, `competitor-war-gamer`, `commercial-due-diligence`.
- In this repository, if installed: `pm-product-discovery` interview-script and summarize-interview for customer research with quote verification.
