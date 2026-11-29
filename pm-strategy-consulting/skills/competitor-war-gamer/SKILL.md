---
name: competitor-war-gamer
description: "Run a structured competitive war game: model how named competitors are likely to respond to a planned move, using their economics, incentives, capabilities and past behaviour, across move and counter-move rounds, with a payoff view, pre-emptive and contingent moves, and signposts. Wraps the repository's competitor-analysis and battlecard skills with a war-gaming layer. Use before a launch, price change, market entry or acquisition where competitor reaction could change the outcome."
---

# Competitor War-Gamer

> **Plans fail less often because the strategy was wrong than because a competitor did something the plan assumed they would not.**

A war game asks: if we make this move, what will each competitor do, why, and what then? The value is not prediction. It is surfacing reactions the plan did not consider and preparing contingent moves in advance. The reliability risk is that the team invents competitor behaviour that conveniently loses.

## When to use

- Use before a material price change, launch, entry, capacity addition, acquisition or channel shift.
- Use when a business case assumes competitors stay passive.
- Use to prepare leadership for scenarios where a competitor's response changes the economics.
- Do not use to discover who the competitors are. Run competitor discovery first (see Delegation).

## Delegation

Two sibling skills in this repository cover the evidence base:

- `pm-market-research/skills/competitor-analysis/SKILL.md`: competitor discovery with search exhaustion, contradiction checks, substitutes, in-house, regional and emerging alternatives.
- `pm-go-to-market/skills/competitive-battlecard/SKILL.md`: verified, sales-ready competitor claims.

If either plugin is installed or the repository is readable, run competitor-analysis first to establish the verified competitor set and facts. This skill adds the war-gaming layer: response modelling, move rounds, payoffs and contingent strategy. If the sibling skills are not available, use the condensed discovery in Step 1 and mark coverage `PARTIAL`. Never conclude "no competitor will respond" from a thin competitor set.

Do not claim a sibling procedure ran when it did not.

## Inputs to resolve first

| Input | Why it matters | If missing |
|---|---|---|
| Our planned move | The trigger for the game | Must be specific: what, where, when, how big |
| Competitor set | Who can respond | Run discovery; include substitutes and potential entrants |
| Market definition | Where the battle happens | Define |
| Our economics | What responses hurt us most | Request margins, capacity, cost position |
| Competitor evidence | Economics, capacity, strategy statements, past reactions | Gather from filings, earnings calls, press, experts |
| Horizon | Response timing | State |

## Reliability contract

Full contract: `references/consulting-reliability-contract.md` at the plugin root. If that file is unavailable, these rules still apply:

- Label material claims `FACT`, `INFERENCE`, `ASSUMPTION`, `ESTIMATE` (with formula and inputs), `UNKNOWN`, `STALE`, `TARGET` or `PROPOSAL`. Restating a claim never strengthens it.
- Answer-first never upgrades evidence. Lead with the current best answer and its evidence state together.
- The client's or sponsor's preferred answer is a hypothesis with a kill test, not a conclusion to support.
- Never invent numbers, quotes, competitors, benchmarks, sources or client facts to complete a template. Numbers in the worked example are ILLUSTRATIVE and must never be reused as evidence.
- Tool or search failure means `coverage incomplete / UNKNOWN`, never absence. Use the `consulting-public-data` connector or web search when available; never simulate a data pull.
- Recommendations are drafts for the engagement lead. A named human owns the decision.

## Method

### Step 1: Establish the field (condensed fallback)

If competitor-analysis has not run: search for direct competitors, adjacent players, substitutes, in-house alternatives, regional players and plausible entrants. Run at least two differently phrased searches per category. Record what was searched. If a category returns nothing, write "No verified player found within the searched scope", not "none exist".

### Step 2: Build a response profile per competitor

For each material competitor, build a profile from evidence:

| Dimension | Questions | Typical evidence |
|---|---|---|
| Economics | Margins, cost position, capacity utilisation, cash | Filings (SEC XBRL via the connector for US filers), annual reports |
| Incentives | What is management paid and judged on? Share, margin, growth? | Proxy statements, earnings calls, investor targets |
| Strategic stance | Stated priorities, where they invest | Investor presentations, hiring, capex |
| Capabilities | Can they respond quickly? Product, channel, capacity | Product releases, channel reach |
| Past behaviour | How did they react to similar moves before? | Press, price history, expert calls |
| Constraints | Debt, regulation, ownership, contracts | Filings, regulators |

Every profile line carries an evidence state. Profiles built mostly on `ASSUMPTION` produce low-confidence games, and the output must say so.

### Step 3: Enumerate plausible responses

For each competitor, list the realistic response options to our move: ignore, match, undercut, differentiate, retaliate in another market, lobby, litigate, acquire, partner, exit. Do not list only weak responses.

### Step 4: Assess likelihood from incentives and capability

For each response, ask: does it fit their incentives, can they execute it within the horizon, what does it cost them, what does it gain them? Rate likelihood qualitatively (`LIKELY`, `PLAUSIBLE`, `UNLIKELY`) with the reason and evidence. Avoid numeric probabilities unless calibrated against observed past behaviour.

### Step 5: Play the rounds

- **Round 1:** our move; each competitor's most likely and most damaging responses.
- **Round 2:** our best counter to the most damaging plausible response; their counter.
- **Round 3 (optional):** stable end states.

Where possible, run roles separately (one pass per competitor perspective, arguing from their interest) to reduce the tendency to make rivals behave conveniently.

### Step 6: Assess payoffs

For the main paths, compare outcomes for us and for each competitor on the measure that matters (contribution margin, share, cash). Use simple payoff tables with `ESTIMATE` values and stated inputs. Look for:

- moves that only work if competitors stay passive (fragile),
- responses that are irrational for the competitor (unlikely unless they have a non-financial motive),
- price wars where everyone loses (avoid triggers),
- signals that could make a cooperative outcome likely without coordination. Never recommend or facilitate coordination with competitors; that is a legal line.

### Step 7: Design pre-emptive and contingent moves

- **Pre-emptive:** change the move's design to reduce the incentive to retaliate (target a segment the incumbent cares less about, sequence launches, avoid triggering their core).
- **Contingent:** prepared responses with explicit triggers ("if Competitor A cuts list price more than 5% in our core segment within 60 days, then ...").
- **Signposts:** observable early indicators of each response.

### Step 8: Update the business case

Feed the most damaging plausible response into `business-case-builder` as a downside scenario. A business case that only models passive competitors is fragile, and the war game must say so.

## Output template

```markdown
## War Game: [Our move], [market], [horizon]

### Answer
[Most likely and most damaging responses; whether the move survives them; with states]

### Field and coverage
| Player | Type (direct, adjacent, substitute, in-house, entrant) | Evidence | Coverage note |

### Response profiles
| Competitor | Economics | Incentives | Capabilities | Past behaviour | Constraints | Overall evidence strength |

### Response options and likelihood
| Competitor | Response | Likelihood | Why (incentive, capability, cost) | Evidence | Damage to us |

### Rounds
| Round | Our move | Competitor responses | Outcome |

### Payoffs (ESTIMATE)
| Path | Our outcome | Competitor outcome | Inputs |

### Pre-emptive design changes
### Contingent moves and triggers
| Trigger (observable) | Our response | Owner | Pre-approved? |

### Signposts
### What would change the answer
### Downside scenario for the business case
```

## Worked example (ILLUSTRATIVE)

Fictional client "Pellmore Paints" plans to launch a premium low-odour interior paint at a 10% discount to the category leader, "Aster Coatings", in one fictional region. Invented facts.

**Profiles:** Aster earns most of its regional operating profit from premium interior paint (`INFERENCE` from segment disclosure plus two expert calls). Its management bonus is tied to regional margin (`FACT`, proxy statement). It cut price twice in the past when entrants attacked its premium line (`FACT`, retailer price history, two episodes).

**Responses:** Aster matching the price in the premium segment is `LIKELY` (core profit pool, prior behaviour). A retailer exclusivity push is `PLAUSIBLE` (strong retailer relationships, legal constraints `UNKNOWN`). Ignoring the launch is `UNLIKELY`.

**Payoff (ESTIMATE):** if Aster matches within three months, Pellmore's launch contribution turns negative in year one under current cost assumptions.

**Answer:** "As designed, the launch is fragile: it only pays back if Aster does not respond, and the evidence says it will (`INFERENCE`, Medium confidence). A launch focused on the trade-painter channel, where Aster is weaker and less exposed, reduces the incentive to retaliate. Contingent trigger: if Aster's shelf price drops more than 5% in the launch region, shift spend to trade channels within two weeks."

## Failure modes and hard gates

- **Passive competitor assumption.** Hard gate: at least one damaging plausible response per material competitor is modelled.
- **Mirror-imaging:** assuming competitors share our economics and incentives.
- **Invented intelligence:** competitor plans presented as fact without evidence.
- **Thin field:** concluding no response from a one-search competitor list.
- **Numeric probabilities without calibration.**
- **Coordination advice.** Never suggest signalling or agreements that could amount to collusion; flag legal review where pricing signals are discussed.
- **Using confidential competitor data** obtained improperly. Do not request or use it.

## Pre-release checklist

Before this output is shared or handed to another skill, confirm:

- [ ] The competitor field covers substitutes, in-house options and entrants, with search coverage noted.
- [ ] Each profile line has an evidence state.
- [ ] At least one damaging plausible response per material competitor is modelled.
- [ ] Likelihoods are qualitative with reasons.
- [ ] Payoffs are labelled ESTIMATE with inputs.
- [ ] Contingent moves have observable triggers.
- [ ] Nothing suggests coordination with competitors.

If any item fails, fix it or state the gap in the output and in the Reliability Handoff.

## Reliability Handoff

Claim prefix: `WG`. Emit the standard block from `references/skill-chain-and-handoffs.md`. Response likelihoods travel as `INFERENCE` with the evidence basis; payoffs as `ESTIMATE`. Prohibited interpretations: the war game is not a forecast of competitor behaviour; `UNLIKELY` is not impossible; a contingent plan is not an approved decision.

## Related skills

- Upstream: `situation-assessor`, `fact-base-builder`, `expert-call-guide`.
- Next: `business-case-builder` (downside scenario), `pricing-strategist`, `market-entry-strategist`, `scenario-planner`.
- In this repository, if installed: `pm-market-research` competitor-analysis and `pm-go-to-market` competitive-battlecard.
