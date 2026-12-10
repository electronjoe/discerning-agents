# Discerning agents

A staged, small-budget research program on multi-agent governance. It tests one claim: the collective failures in Anthropic's [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) (9 December 2026) come from undiscerning helpfulness, not selfishness, so mechanisms that add discernment should fix them where incentives did not.

The frame is the distinction between empathy and compassion in Matthieu Ricard's *Altruism*, made testable through Tania Singer's work on mirroring versus discernment and Governatori and Rotolo's work on defeasible rules.

## Documents

- [Research plan](docs/discerning-agents-research-plan.md): thesis, stages, gates, budget and analysis standards
- [Stage 0 report](docs/stage0-report.md): harness setup, scripted runs, spend counter, and the cost probe

## Code

The experiments run in a fork of the paper's harness, [electronjoe/multi-agent-political-economy](https://github.com/electronjoe/multi-agent-political-economy). It adds a spend counter with hard caps and a cost-probe script, and it holds the [pre-registration](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md) of each stage's metrics, arms and stop conditions.

## Stages

Each stage answers one question, has a spending cap, and ends in a go or stop decision.

| Stage | Question | Cap (USD) | Status |
| --- | --- | --- | --- |
| 0. Setup | Does the public harness run, and what does one call cost? | 2 | Partly done: harness runs; paid probe waiting for credentials |
| 1. Cascades | Can a discernment mechanism make a shared board better than no board? | 40 | Pre-registered; not started |
| 2. Supersession | Do agents keep following overridden rules, and does a defeasible format stop it? | 15 | Pre-registered; not started |
| 3. Rulebook | Does a defeasible rulebook keep a team effective when conditions change? | 150 | Runs only if Stage 2 passes |
| 4. Conflict | Do reputation and reciprocity matter once agents' interests conflict? | 50 | Unscoped |

Stages 1 and 2 carry the thesis and together cost about $57. The full program is capped at $257.

## Decisions outstanding

- Approve spend to the Stage 2 gate ($57) only, or the full $257 in advance
- Name who holds the API key and sets its monthly limit (blocks the Stage 0 probe)
- Pick the local open-weight model for the mixed-provider arm, or drop that arm
- Choose the first publication venue
- Fix the comparison arm for Stage 1's early-stopping rule (see the Stage 0 report)
