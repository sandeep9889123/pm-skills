---
name: issue-tree-architect
description: "Decompose a key question into a MECE issue tree, driver tree or hypothesis tree with explicit MECE tests, an honest residual branch, prioritised leaves and a leaf-to-analysis workplan. Use when structuring a consulting problem, building a profit or value driver tree, or checking whether an existing structure double counts or leaves gaps."
---

# Issue Tree Architect

> **A tree is MECE when it can be proven, not when it looks tidy.**

An issue tree breaks one key question into smaller questions until each leaf can be answered by a specific analysis. Done well, it tells the team what to analyse, what to ignore, and how the answers add back up to a decision. Done badly, it double counts, hides gaps, and quietly encodes the sponsor's preferred answer.

## When to use

- Use after `problem-framer` has produced an agreed key question.
- Use to build a mathematical driver tree (profit, revenue, cost, cash, return on capital) for diagnosis or target setting.
- Use to audit an existing tree or workplan for double counting and gaps.
- Do not use to generate hypotheses about the answer. That is `hypothesis-builder`, which works best on top of a tree.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Key question | The root of the tree | Run `problem-framer` first or mark the tree `DRAFT` |
| Tree type needed | Diagnostic (why), solution (how) or driver (math) | Infer from the question; state the choice |
| Unit of analysis | Business unit, product, region, customer | Ask; mixing units breaks MECE |
| Available data granularity | Determines how deep a driver tree can go | Note leaves that cannot be measured as `UNKNOWN` |
| Time box | Determines pruning depth | Assume and state |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Choose the tree type

| Type | Root form | Branch logic | Best for |
|---|---|---|---|
| Diagnostic | "Why is X happening?" | Possible causes | Performance problems |
| Solution | "How can we achieve X?" | Levers or options | Improvement and growth questions |
| Driver | "What drives X?" (a number) | Mathematical identity | Profit, cost, cash, ROIC, unit economics |
| Hypothesis | "Should we do X?" | Conditions that must be true | Go / no-go decisions (hand to `hypothesis-builder`) |

State which type you chose and why. Mixing types at the same level is the most common structural error.

### Step 2: Pick a split rule for each level

Every split must use one of three MECE tests, and the test must be written next to the split:

1. **Mathematical identity:** children combine arithmetically into the parent (Profit = Revenue minus Cost; Revenue = Volume x Price). Test: the children reconcile to the parent number within rounding.
2. **Definitional partition:** children are non-overlapping categories that cover the whole (customers by segment where every customer has exactly one segment). Test: the category rule is explicit and every unit falls in exactly one bucket.
3. **Process sequence:** children are consecutive stages (awareness, consideration, purchase, repeat). Test: stages do not overlap in time and the sequence is complete.

Lists of "things that seem important" are not a split rule.

### Step 3: Add the residual honestly

When completeness cannot be proven (common in diagnostic and solution trees), add an explicit `Other / residual` branch. Estimate its size where possible. If the residual is large, the tree is not ready. Never delete the residual to make the tree look clean.

### Step 4: Keep levels consistent

- Each level answers the same kind of question.
- Siblings are at the same altitude ("pricing" and "discount approval workflow" are not siblings).
- Aim for three to five children per node and three to four levels. Deeper is fine for driver trees where data exists.

### Step 5: Quantify where you can

For driver trees, attach the current value, the change over the period and the data source to each node. Label each value with its evidence state. A node with no data is `UNKNOWN`, not zero.

For diagnostic and solution trees, attach an indicative size of prize or impact where evidence allows, as `ESTIMATE` with method, otherwise leave it `UNKNOWN`.

### Step 6: Prune with a coverage statement

Prioritise leaves by:

- **Materiality:** share of the gap or the prize.
- **Uncertainty:** how much the answer depends on it.
- **Controllability:** whether the decision-maker can act on it.
- **Cost to analyse.**

Prune low-priority leaves, but list them in a "not analysed" table with the reason and whether the omission could change the answer. This is the 80/20 rule with an audit trail.

### Step 7: Map leaves to analyses and owners

Each surviving leaf gets: the question in plain words, the analysis that answers it, the data needed, the owner, the due date, and the hypothesis it tests (if `hypothesis-builder` has run). This becomes the workplan.

### Step 8: Check against the sponsor's answer

Ask: does this tree only contain branches where the sponsor's preferred answer lives? If the sponsor believes the answer is "cost", is there a revenue branch of equal standing? A tree that cannot surface a different answer is a confirmation device.

## Output template

```markdown
## Issue Tree: [Key question]

### Tree type and rationale
[Diagnostic | Solution | Driver | Hypothesis], because ...

### Tree
- 1. [Branch] (split rule: identity | partition | sequence; value; state)
  - 1.1 [Sub-branch] ...
  - 1.2 ...
  - 1.R Other / residual (size or UNKNOWN)
- 2. ...

### MECE checks
| Node | Split rule | Test applied | Result (PASS / FAIL / PARTIAL) | Note |

### Priority leaves and workplan
| Leaf | Question | Analysis | Data | Owner | Due | Hypothesis tested |

### Not analysed (coverage statement)
| Leaf | Reason | Could it change the answer? |

### What would change the answer
[Leaves whose results would restructure the tree]
```

## Worked example (ILLUSTRATIVE)

Fictional company "Corvane Chemicals", a specialty chemicals distributor. Invented numbers.

**Key question:** "Why did Corvane's operating profit fall from 42m to 31m between FY1 and FY2, and which drivers can be reversed within 12 months?"

**Type:** driver tree, because the root is a number and the client provides SKU-level sales and cost data.

```text
Operating profit change: -11.0m (FACT, audited)
1. Gross profit change: -8.5m (identity)
   1.1 Volume effect: -2.0m (ESTIMATE: price-volume-mix decomposition on SKU data)
   1.2 Price effect: +3.5m (ESTIMATE, same method)
   1.3 Mix effect: -1.5m (ESTIMATE, same method)
   1.4 Unit cost effect: -8.5m (ESTIMATE, same method)
       1.4.1 Supplier price increases (partition by supplier contract)
       1.4.2 Freight-in (partition by inbound lane)
       1.4.3 Inventory write-downs
       1.4.R Residual: -0.6m
2. Operating expense change: -2.5m (identity)
   2.1 Warehouse labour
   2.2 Sales force
   2.3 IT and overheads
   2.R Residual: -0.2m
```

**MECE check:** price, volume, mix and unit-cost effects reconcile to the gross profit change within 0.1m (PASS). The decomposition order changes the split between effects, so the method and order are stated with the numbers.

**Sponsor check:** the commercial director believes the problem is "price competition". The tree shows price was a positive effect; unit cost dominates. This finding is reported as `ESTIMATE` with method, and the director's view is logged as a hypothesis that failed this test, not dismissed.

**Pruned:** 2.3 IT and overheads (0.3m, low controllability in 12 months). Could it change the answer? No.

## Failure modes and hard gates

- **List, not tree:** children without a split rule. Hard gate: every split shows its MECE test.
- **Double counting:** the same euro appears in two branches (for example "procurement savings" and "supplier consolidation"). Hard gate: driver trees must reconcile to the parent.
- **Hidden residual:** gaps removed to make the tree look complete.
- **Level mixing:** strategic and operational items as siblings.
- **Zero for unknown:** an unmeasured node shown as 0 instead of `UNKNOWN`.
- **Order-dependent decomposition presented as unique:** price-volume-mix splits depend on calculation order; state the order.
- **Confirmation tree:** only branches where the sponsor's answer lives.
- **Unactionable leaves:** leaves nobody can analyse or act on.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] Tree type is stated and not mixed within a level.
- [ ] Every split names its rule and MECE test.
- [ ] Driver trees reconcile to the parent number.
- [ ] Residual branches are shown with size or UNKNOWN.
- [ ] Unmeasured nodes are UNKNOWN, not zero.
- [ ] Pruned leaves appear in the coverage statement.
- [ ] Branches exist where the sponsor's answer does not live.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `IT`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Include every quantified node with its state and method, the MECE check table result, the coverage statement, and any FAIL or PARTIAL checks as unresolved items. Prohibited interpretation: a tidy tree is not evidence that its branches are the true causes.

## Related skills

- Upstream: `problem-framer`.
- Next: `hypothesis-builder` (hypotheses per priority branch), `fact-base-builder` (data request from the leaf table), `operational-diagnostic` or `value-chain-analyzer` for deep cost branches.
- Communication: `pyramid-story-builder` reuses the surviving branches as the key line.
