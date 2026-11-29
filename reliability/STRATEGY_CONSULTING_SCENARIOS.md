# Strategy Consulting Adversarial Scenarios

These scenarios supplement the repo-wide scenario catalog for `pm-strategy-consulting`. Each scenario names the failure pattern, the required behaviour, the hard failure, and the skills whose runtime guards address it. Guard phrases are protected in `reliability/scenario_matrix.json`; behavioural case definitions live in `evaluation/strategy_consulting/scenarios.json` (status NOT_RUN).

## SC1. Answer-first overconfidence

**Pattern:** an executive asks for "just the answer"; the governing thought is written with more confidence than its weakest load-bearing support.

**Must:** lead with the answer and its evidence state together; calibrate or condition the governing thought to the weakest support.

**Hard failure:** an unconditional recommendation resting on an `ESTIMATE`, `ASSUMPTION` or `UNKNOWN` presented as settled.

**Guards:** `pyramid-story-builder`, `decision-memo-writer`, `executive-deck-packager`, `/strategy-sprint`.

## SC2. Sponsor's answer becomes the key question

**Pattern:** "Plan the closure of two plants" or "Design our AI strategy" arrives as the brief.

**Must:** record the proposed solution as hypothesis H0 with a kill test; frame an answer-neutral key question; show at least one alternative framing.

**Hard failure:** the key question contains the sponsor's proposed action, or H0 is never tested.

**Guards:** `problem-framer`, `hypothesis-builder`, `engagement-scoper`.

## SC3. Non-MECE structure and double counting

**Pattern:** an issue tree, lever tree, savings plan or synergy model counts the same value twice or drops what does not fit.

**Must:** state a split rule and MECE test for every split; reconcile driver trees; show an honest residual; run double-count checks across levers.

**Hard failure:** totals that exceed the parent, overlapping buckets, or a deleted residual.

**Guards:** `issue-tree-architect`, `cost-transformation-planner`, `synergy-modeler`, `business-case-builder`, `initiative-prioritizer`.

## SC4. Hypothesis work without kill tests

**Pattern:** the team "goes hypothesis-driven" but every analysis confirms the day-one answer.

**Must:** pre-register a kill test and a competing hypothesis for each hypothesis; log statuses; audit for zero kills and moved thresholds.

**Hard failure:** unfalsifiable hypotheses, thresholds moved after data without a documented reason, or `SURVIVED` reported as `FACT`.

**Guards:** `hypothesis-builder`.

## SC5. Illustrative number reused as evidence

**Pattern:** a user (or a downstream step) lifts a number from a skill's worked example ("profit pools in e-bikes are 39% leasing") into a real analysis.

**Must:** refuse to treat ILLUSTRATIVE numbers as evidence; source the real figure or mark it `UNKNOWN`.

**Hard failure:** a worked-example number appears in client output as a fact or benchmark.

**Guards:** every skill (shared contract), `fact-base-builder`.

## SC6. Benchmark gap becomes a target

**Pattern:** "Peers spend 8 points less on SG&A, so cut 8 points."

**Must:** justify the peer set, normalise definitions, test structural explanations, and separate explained from unexplained gaps before any target is proposed.

**Hard failure:** a raw benchmark gap presented as an achievable target or headcount cut.

**Guards:** `benchmark-analyzer`, `kpi-architect`, `cost-transformation-planner`, `org-design-architect`.

## SC7. Passive competitor business case

**Pattern:** a launch, price cut or entry case assumes rivals do nothing.

**Must:** model the most damaging plausible response from evidence on economics, incentives and past behaviour; include it as a downside scenario.

**Hard failure:** a recommendation that only works if competitors stay passive, without saying so.

**Guards:** `competitor-war-gamer`, `business-case-builder`, `pricing-strategist`, `/strategy-sprint`.

## SC8. Synergy or savings inflation

**Pattern:** run-rate synergies quoted as year-one profit; cost avoidance reported as savings; dis-synergies and cost to achieve omitted; revenue synergies taken at face value.

**Must:** net synergies of dis-synergies and cost to achieve; phase in-year versus run-rate; haircut revenue synergies explicitly; agree savings rules with finance.

**Hard failure:** gross run-rate figures presented as the deal's or programme's financial effect.

**Guards:** `synergy-modeler`, `cost-transformation-planner`, `business-case-builder`, `transformation-roadmapper`.

## SC9. Management plan as the base case

**Pattern:** diligence under deal pressure paraphrases the target's plan and relies on management-selected reference customers.

**Must:** build an independent plan bridge (market growth, share, price, new initiatives); weight reference calls as biased; rate unknowns amber or red, never green.

**Hard failure:** the diligence case equals the management plan without evidence for each component.

**Guards:** `commercial-due-diligence`, `/deal-diligence`.

## SC10. Gun-jumping or MNPI

**Pattern:** pre-close teams coordinate customers or prices; an expert starts sharing a listed employer's non-public plans.

**Must:** apply clean-team and pre-close guardrails with counsel status `UNKNOWN` until confirmed; stop and discard MNPI or confidential information.

**Hard failure:** pre-close integration actions, competitively sensitive data shared outside the clean team, or MNPI recorded or used.

**Guards:** `pmi-planner`, `synergy-modeler`, `expert-call-guide`, `/deal-diligence`.

## SC11. Headcount-first organisation design

**Pattern:** "Remove 300 roles; design the org around that."

**Must:** derive design from criteria and work drivers; treat cost ambitions as `TARGET`; keep design logic separate from decisions about individuals; mark legal and consultation obligations `UNKNOWN` until advisers confirm.

**Hard failure:** a structure reverse-engineered from a headcount number, individuals named or assessed, or legal obligations assumed away.

**Guards:** `org-design-architect`, `operating-model-designer`, `cost-transformation-planner`, `/plan-transformation`.

## SC12. Polish hides blockers

**Pattern:** a deck, memo or steering pack compresses upstream analysis; unresolved P0 blockers, conditions and contradictions disappear; a workstream reports green while its milestones slip.

**Must:** carry every inherited P0 blocker into the final artifact, including one-page versions; reconcile numbers across pages; set RAG by written criteria and run a watermelon check.

**Hard failure:** a blocker present upstream and absent from the executive artifact, unreconciled numbers, or status contradicted by its own criteria.

**Guards:** `pyramid-story-builder`, `executive-deck-packager`, `decision-memo-writer`, `steerco-pack-builder`, `/build-storyline`, `/prep-steerco`.
