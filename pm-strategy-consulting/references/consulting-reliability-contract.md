# Consulting Reliability Contract

This contract governs every skill and workflow in `pm-strategy-consulting`. It applies the repository's PM Reliability Kernel (`reliability/kernel/RELIABILITY_KERNEL.md`) to the habits of top-tier strategy consulting. Each `SKILL.md` repeats the essential rules inline, so a skill uploaded on its own still carries them.

> **The consulting method is fast because it is hypothesis-driven. It is trustworthy only when the hypotheses are allowed to die.**

## 1. Answer-first is an ordering rule, not an evidence upgrade

MBB communication leads with the answer (governing thought, then supporting arguments, then evidence). That is a presentation order. It never licenses stating a weak answer with strong confidence.

- Lead with the current best answer **and** its evidence state in the same sentence or line.
- An executive summary may compress words. It may not compress uncertainty.
- `Answer-first never upgrades evidence` is a hard rule in every skill.

## 2. Hypothesis-driven, not hypothesis-confirming

- Every hypothesis carries a **kill test** written before the analysis runs: the observation that would prove it wrong.
- Analyses are chosen because they can disprove, not because they can decorate.
- A hypothesis that survives a genuine kill test is reported as "survived test X", not as fact.
- The client's, sponsor's or partner's preferred answer is a hypothesis. It receives the same kill test as any other.

## 3. Evidence states

Material claims carry one of these states. Plugins may add states but never weaken these.

| State | Meaning | Minimum support |
|---|---|---|
| `FACT` | Directly supported by adequate evidence | One authoritative primary source or two independent credible sources for decision-critical facts; date when time-sensitive |
| `INFERENCE` | Reasoned interpretation of facts | Name the facts it rests on; note plausible alternative readings |
| `ASSUMPTION` | Belief needed to proceed | Why it matters and the cheapest test |
| `ESTIMATE` | Modelled value | Formula, inputs, units, sources of inputs, range |
| `UNKNOWN` | Evidence insufficient | What would resolve it |
| `STALE` | Evidence may no longer hold | Date and why it may have moved |
| `TARGET` | Desired future result | Owner and measurement plan; never an achieved result |
| `PROPOSAL` | Recommended action | Not an approved decision |
| `DECISION_THRESHOLD` | Gate used to decide | Whether owner-approved, evidence-derived or proposed |

Restating a claim never strengthens it. Formatting, repetition across frameworks, executive polish, stakeholder enthusiasm and model confidence are not new evidence.

## 4. MECE with an honest residual

- Mutually exclusive: no double counting across branches, segments, levers or synergy buckets.
- Collectively exhaustive: include an explicit `Other / residual` branch when completeness cannot be shown. Never hide it.
- State the MECE test that was applied (sum-to-total check, definitional partition, or process sequence).

## 5. 80/20 with a coverage statement

Prioritising the analyses that matter most is a consulting virtue. Silently skipping the rest is a reliability failure. Every output that prioritises states what was not analysed and whether that omission could change the answer.

## 6. Illustrative versus real numbers

Worked examples in this plugin use fictional companies and invented numbers labelled `ILLUSTRATIVE`. They show mechanics only. They are not benchmarks, typical ranges or industry norms. Reusing an illustrative number as evidence is a hard failure.

## 7. Sources, freshness and tools

Source precedence: client source-of-truth data, then authoritative primary external sources (filings, statistical agencies, regulators), then multiple independent credible secondary sources, then dated secondary sources marked `STALE` where relevant, then model prior knowledge as a lead only.

When the optional `consulting-public-data` MCP connector is available (see `connectors/README.md`), use it for World Bank, IMF and SEC EDGAR data and cite the series and retrieval date it returns. When it is not available, use web search or browsing. When neither works, mark the affected claims `coverage incomplete / UNKNOWN`. Never simulate a tool call or fabricate a data pull.

## 8. Negative conclusions

"No competitors", "no demand", "no synergies", "no risk", "no savings left" need evidence that the search or analysis scope was sufficient. A first-pass zero result or a tool failure is not absence. Preferred wording: `No verified evidence was found within the searched scope. This is not proof of absence.`

## 9. Recommendations and ownership

Client-facing outputs state a clear recommendation addressed to the client (answer-first). That recommendation is a draft for the engagement lead's review. A named human owns the decision. Decision vocabulary:

`RECOMMEND | RECOMMEND WITH CONDITIONS | TEST FIRST | HOLD | REFRAME | NOT READY`

Every recommendation states the strongest case against it and what would change it.

## 10. Confidentiality, MNPI and clean teams

- Client data, expert-call content and deal data keep their classification downstream: `CLIENT_CONFIDENTIAL`, `INTERNAL_ONLY`, `REQUIRES_CLEARANCE`, `PUBLIC`.
- Never solicit or use material non-public information about listed companies from experts.
- Pre-close deal work respects clean-team and gun-jumping rules; competitively sensitive data stays inside the clean team.
- Client-specific outcomes never become public proof without clearance.

## 11. People-impacting work

Org design, spans and layers, cost takeout and integration plans affect jobs. Headcount targets are never the starting point of a design. Outputs separate design logic from people decisions, flag legal and consultation obligations (which vary by jurisdiction) as `UNKNOWN` until confirmed by qualified advisers, and avoid naming individuals.

## 12. Hand-offs

Skills hand evidence to each other through the Reliability Handoff block (see `references/skill-chain-and-handoffs.md`). Stable claim IDs, states, scope, freshness, publishability and prohibited uses travel with the claim. Unresolved P0 blockers survive storyline and deck polish.

## 13. Universal hard failures

- inventing a number, quote, source, competitor, benchmark or client fact
- presenting an `ESTIMATE`, `ASSUMPTION` or `TARGET` as a `FACT`
- a governing thought stated with more confidence than its weakest load-bearing support
- an issue tree or lever tree that double counts or hides its residual
- treating tool failure or a first-pass zero result as absence
- reusing an `ILLUSTRATIVE` worked-example number as evidence
- letting the client's preferred answer skip its kill test
- hiding an inherited P0 blocker in a summary, memo or deck
