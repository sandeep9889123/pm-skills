# Skill Chain and Hand-offs

How the 36 skills connect, and how evidence moves between them without inflating. Plugins install independently; every skill also works alone.

## Engagement arc

```text
Scope -> Frame -> Structure -> Hypothesise -> Fact base -> Analyse -> Decide -> Design -> Execute -> Communicate
```

| Stage | Skills |
|---|---|
| Scope | `engagement-scoper` |
| Frame | `problem-framer`, `situation-assessor` |
| Structure | `issue-tree-architect` |
| Hypothesise | `hypothesis-builder` |
| Fact base | `fact-base-builder`, `expert-call-guide`, `benchmark-analyzer` |
| Analyse | `market-sizer`, `profit-pool-mapper`, `customer-segmenter`, `competitor-war-gamer`, `value-chain-analyzer`, `scenario-planner`, `operational-diagnostic`, `commercial-due-diligence` |
| Decide | `strategic-options-grid`, `market-entry-strategist`, `pricing-strategist`, `business-case-builder`, `portfolio-reviewer`, `synergy-modeler` |
| Design | `operating-model-designer`, `org-design-architect`, `cost-transformation-planner` |
| Execute | `initiative-prioritizer`, `transformation-roadmapper`, `kpi-architect`, `pmi-planner`, `change-adoption-planner`, `steerco-pack-builder` |
| Communicate | `pyramid-story-builder`, `exhibit-designer`, `decision-memo-writer`, `hostile-qa-simulator`, `executive-deck-packager` |

## Claim ID prefixes

Each skill mints claim IDs with its own prefix and a three-digit sequence, for example `MS-004`. Derived claims cite parent IDs.

| Skill | Prefix | Skill | Prefix |
|---|---|---|---|
| problem-framer | PF | engagement-scoper | ES |
| situation-assessor | SA | fact-base-builder | FB |
| hypothesis-builder | HB | expert-call-guide | EX |
| issue-tree-architect | IT | benchmark-analyzer | BM |
| market-sizer | MS | market-entry-strategist | ME |
| profit-pool-mapper | PP | scenario-planner | SP |
| competitor-war-gamer | WG | value-chain-analyzer | VC |
| customer-segmenter | CS | commercial-due-diligence | CDD |
| strategic-options-grid | SO | synergy-modeler | SY |
| pricing-strategist | PR | pmi-planner | PMI |
| business-case-builder | BC | cost-transformation-planner | CT |
| portfolio-reviewer | PO | org-design-architect | OD |
| operating-model-designer | OM | steerco-pack-builder | SC |
| initiative-prioritizer | IP | exhibit-designer | EXH |
| transformation-roadmapper | TR | change-adoption-planner | CA |
| kpi-architect | KP | operational-diagnostic | OPS |
| pyramid-story-builder | PY | decision-memo-writer | DM |
| hostile-qa-simulator | QA | executive-deck-packager | DK |

## Reliability Handoff block

Every skill ends with this block when its output feeds another skill, a client document or a decision.

```text
## Reliability Handoff
Coverage: COMPLETE FOR DECLARED SCOPE | PARTIAL | BLOCKED

### Material Claims
| Claim ID | Claim | State | Scope | Source/Evidence | Freshness | Publishability | Downstream Restrictions |

### Derived Claims
| Claim ID | Parent IDs | Derivation | State | Caveats |

### Unresolved P0
[claim IDs + evidence needed + owner]

### Decision Status
[RECOMMEND | RECOMMEND WITH CONDITIONS | TEST FIRST | HOLD | REFRAME | NOT READY + inherited blockers]

### Prohibited Interpretations
[what a downstream reader must not infer]
```

## Consumer rules

1. Inherit before interpreting: read states, scope, coverage and blockers first.
2. Keep the claim ID when restating; mint a new ID with parents when deriving.
3. No silent promotion: a state only strengthens with named new evidence.
4. No silent scope expansion across geography, segment, time period or product.
5. Contradictions stay visible until evidence resolves them.
6. `PARTIAL` or `BLOCKED` coverage never becomes "complete" in a summary.
7. Communication skills (`pyramid-story-builder`, `decision-memo-writer`, `executive-deck-packager`, `steerco-pack-builder`) may shorten words but must carry every inherited P0 blocker into the final artifact.

## Delegation to sibling plugins

Twelve skills wrap a deeper procedure that lives in a sibling plugin of this repository. Each wrapper names the delegate skill and its repository path in plain language, and contains a condensed core method so it still works when the sibling plugin is not installed.

| Wrapper | Delegate skill(s) in this repository |
|---|---|
| market-sizer | `pm-market-research/skills/market-sizing` |
| pricing-strategist | `pm-product-strategy/skills/pricing-strategy`, `pm-product-strategy/skills/monetization-strategy` |
| business-case-builder | `pm-business-case/skills/business-case-orchestrator` and its five specialist skills |
| customer-segmenter | `pm-market-research/skills/market-segments`, `pm-market-research/skills/user-segmentation` |
| kpi-architect | `pm-product-discovery/skills/metrics-dashboard`, `pm-marketing-growth/skills/north-star-metric` |
| initiative-prioritizer | `pm-product-discovery/skills/prioritize-features`, `pm-execution/skills/prioritization-frameworks` |
| competitor-war-gamer | `pm-market-research/skills/competitor-analysis`, `pm-go-to-market/skills/competitive-battlecard` |
| hostile-qa-simulator | `pm-business-case/skills/investment-red-team`, `pm-execution/skills/strategy-red-team` |
| transformation-roadmapper | `pm-execution/skills/outcome-roadmap` |
| situation-assessor | `pm-product-strategy/skills/swot-analysis`, `pm-product-strategy/skills/pestle-analysis`, `pm-product-strategy/skills/porters-five-forces` |
| strategic-options-grid | `pm-product-strategy/skills/product-strategy` |
| decision-memo-writer | `pm-business-case/commands/business-case-decision.md` (workflow) and `pm-business-case/skills/investment-red-team` |
