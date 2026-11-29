---
name: hypothesis-builder
description: "Write a day-one answer and a hypothesis tree where every hypothesis has a pre-registered kill test, a competing hypothesis, the analysis that can disprove it, and a status log. Use when running hypothesis-driven consulting work, prioritising analyses, or checking that a team is testing rather than decorating its preferred answer."
---

# Hypothesis Builder

> **Hypothesis-driven means you know what would prove you wrong before you look.**

Consultants move fast by guessing the answer on day one and then trying to break the guess. The speed is real. The risk is that the team spends the engagement decorating the guess. This skill makes the guess explicit, attaches a kill test to every part of it, and keeps a log of what survived and what died.

## When to use

- Use after the key question is framed, ideally on top of an issue tree.
- Use to decide which analyses to run first.
- Use mid-engagement to audit whether the work is testing or confirming.
- Do not use when the team has no basis for any guess at all. Run `fact-base-builder` or `situation-assessor` first, then return.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Key question | Hypotheses answer it | Run `problem-framer` |
| Issue tree or driver tree | Hypotheses attach to branches | Build a quick one or use `issue-tree-architect` |
| Sponsor's preferred answer (H0) | Must be tested like everything else | Ask; record it |
| Existing evidence | Determines starting confidence | List with states |
| Time box and team capacity | Limits how many tests can run | Assume and state |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Write the day-one answer

One sentence that answers the key question, written as if you had to present it tomorrow. Label it `HYPOTHESIS`, never `FINDING`. Record the date and who wrote it.

### Step 2: Decompose into supporting hypotheses

The day-one answer is true only if several things are true. Write those as three to five supporting hypotheses, each a testable declarative statement:

- Good: "At least 60% of the margin decline comes from unit cost, not price."
- Bad: "Cost is an issue." (not falsifiable)
- Bad: "We should cut cost." (a recommendation, not a hypothesis)

Supporting hypotheses should be MECE with respect to the day-one answer: if all are true, the answer follows; if any is false, the answer is at risk.

### Step 3: Pre-register a kill test for each

For every hypothesis write, before any analysis:

- **Kill test:** the specific observation that would make it false. Include a threshold where the hypothesis is quantitative.
- **Analysis:** what will be run to produce that observation.
- **Data:** what is needed and where it comes from.
- **Kill threshold owner:** who agreed the threshold (team, client, both).

A hypothesis with no possible disconfirming observation is removed or rewritten.

### Step 4: Write the competing hypothesis

For each supporting hypothesis, write the most plausible alternative that would explain the same symptoms. Choose analyses that discriminate between the two, not analyses that both would pass.

| Hypothesis | Competing hypothesis | Discriminating analysis |
|---|---|---|

### Step 5: Prioritise tests

Score each hypothesis qualitatively on:

- **Answer sensitivity:** if this flips, does the overall answer flip?
- **Current uncertainty:** how close is the evidence to 50/50?
- **Cost and time to test.**

Run the high-sensitivity, high-uncertainty, cheap tests first. Avoid numeric scores unless the scale and weights are defined and agreed.

### Step 6: Run tests and log outcomes

Maintain a status log. Allowed statuses:

- `OPEN`: not yet tested
- `SURVIVED`: kill test run and not met; state which test
- `KILLED`: kill test met
- `REFRAMED`: evidence suggests a different hypothesis; link the new one
- `INCONCLUSIVE`: test ran but could not discriminate; state why

`SURVIVED` is not `FACT`. It means "not disproven by test X". The underlying claims keep their own evidence states.

### Step 7: Update the day-one answer

After each test cycle, rewrite the answer if needed and keep the history. Killing your own day-one answer early is a success, not a failure.

### Step 8: Run the confirmation audit

Every week, or before any steering committee:

- How many hypotheses have been killed? If zero after substantial work, check whether the tests were capable of killing anything.
- Has the sponsor's H0 been tested with the same rigour as the others?
- Were any kill thresholds moved after data arrived? If so, record why. Moving the goalposts is a reliability failure unless the reason is documented and agreed.

### Hypothesis quality checklist

Before a hypothesis enters the plan, it should pass all of these:

- It is a declarative statement that can be true or false.
- It names the population, period and metric it is about.
- It has a kill threshold someone agreed before the data arrived.
- At least one available analysis could falsify it within the time box.
- It matters: if it were false, the day-one answer or the recommendation would change.
- It is not a restatement of another hypothesis in different words.

## Output template

```markdown
## Hypothesis Plan: [Key question]

### Day-one answer (HYPOTHESIS, v[n], date)
[One sentence]

### Supporting hypotheses
| ID | Hypothesis | Kill test (pre-registered) | Analysis | Data | Competing hypothesis | Priority | Status |

### Sponsor H0
| Statement | Holder | Kill test | Status |

### Test log
| Date | ID | Test run | Result | New status | Evidence state of result |

### Answer history
| Version | Date | Answer | What changed |

### Confirmation audit
- Hypotheses killed so far:
- Thresholds changed after data (with reason):
- H0 tested with equal rigour: YES / NO

### What would change the answer
[The hypotheses whose failure would flip the day-one answer]
```

## Worked example (ILLUSTRATIVE)

Fictional company "Lumio Software", a B2B scheduling software vendor. Invented numbers.

**Key question:** "Why has gross revenue retention fallen from 92% to 84% in four quarters, and what should Lumio do in the next two quarters?"

**Day-one answer (HYPOTHESIS, v1):** "Retention fell because small customers churn after the price increase; a small-customer tier would recover most of the loss."

**Supporting hypotheses:**

| ID | Hypothesis | Kill test | Competing hypothesis | Discriminating analysis |
|---|---|---|---|---|
| HB-001 | Churned revenue is concentrated in accounts under 50 seats | Fewer than 50% of churned ARR from accounts under 50 seats | Churn is spread across sizes | Churned ARR by seat band |
| HB-002 | Churn rose after the price increase date | No step change in monthly churn within 90 days of the increase | Churn rose with a product release that broke integrations | Churn timing vs both dates, cohort by integration usage |
| HB-003 | Churned accounts cite price | Under 30% of exit reasons cite price | Exit reasons cite reliability | Exit survey and support tickets, coded by two people |

**Results:** HB-001 SURVIVED (62% of churned ARR from small accounts, `FACT`, billing data). HB-002 KILLED: churn rose six weeks before the price change, aligned with the integration release (`FACT`, billing and release dates). HB-003 INCONCLUSIVE: exit survey response rate 11%, too low to discriminate.

**Day-one answer v2:** "Retention fell mainly because small accounts lost a key integration; pricing is a secondary hypothesis still open." The original answer was killed in week two.

## Failure modes and hard gates

- **Unfalsifiable hypotheses:** no observation could disprove them. Hard gate: no kill test, no hypothesis.
- **Post-hoc thresholds:** kill thresholds set or moved after seeing data without documented reason.
- **Decorating analyses:** running analyses both hypotheses would pass.
- **Sponsor exemption:** H0 not tested. Hard gate: H0 appears in the plan with a kill test.
- **SURVIVED treated as FACT.**
- **Zero kills after weeks of work** with no audit of test power.
- **Hypotheses as recommendations:** "we should" is not a hypothesis.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The day-one answer is labelled HYPOTHESIS and dated.
- [ ] Every hypothesis has a kill test written before analysis.
- [ ] Every hypothesis has a competing hypothesis and a discriminating analysis.
- [ ] H0 appears with the same rigour.
- [ ] Statuses use OPEN, SURVIVED, KILLED, REFRAMED or INCONCLUSIVE.
- [ ] Any threshold change has a documented reason.
- [ ] The answer history shows versions.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `HB`. Emit the standard block from `references/skill-chain-and-handoffs.md` with each hypothesis, its status, the test that produced the status, and the evidence state of the underlying data. Prohibited interpretations: `SURVIVED` does not mean proven; the day-one answer is not a finding until its supporting hypotheses survive their tests and the claims beneath them are evidenced.

## Related skills

- Upstream: `problem-framer`, `issue-tree-architect`.
- Next: `fact-base-builder` (data for the tests), `expert-call-guide` (qualitative tests), `pyramid-story-builder` (once hypotheses have survived).
- In this repository, `pm-product-discovery` holds assumption-mapping and experiment-design skills for product-level hypotheses, if installed.
