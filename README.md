# Discerning agents

A staged, small-budget research program on multi-agent governance. It tests one claim: the collective failures in Anthropic's [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) (9 December 2026) come from undiscerning helpfulness, not selfishness, so mechanisms that add discernment should fix them where incentives did not.

The frame is the distinction between empathy and compassion in Matthieu Ricard's *Altruism*, made testable through Tania Singer's work on mirroring versus discernment and Governatori and Rotolo's work on defeasible rules.

## Documents

- [Research plan](docs/discerning-agents-research-plan.md): thesis, stages, gates, budget and analysis standards
- [Stage 0 report](docs/stage0-report.md): harness setup, scripted runs, spend counter, the cost probe and the budget update
- [Stage 1 post (draft)](docs/stage1-post.md): a short account of the cascade result, with charts
- [Stage 1 report](docs/stage1-report.md): the result, a negative finding
- [Stage 2 report](docs/stage2-report.md): the result, also negative
- [Stage 2 data](data/stage2/): every reply's record, and the spend ledger
- [Stage 1 data](data/stage1/): every call's record, and the spend ledger
- [Stage 0 data](data/stage0/): the probe's spend ledger, cascade records and rulebook summaries

## Code

The experiments run in a fork of the paper's harness, [electronjoe/multi-agent-political-economy](https://github.com/electronjoe/multi-agent-political-economy). It adds a spend counter with hard caps, a cost-probe script and a backend that runs on a Claude subscription through Claude Code, and it holds the [pre-registration](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md) of each stage's metrics, arms and stop conditions.

## Reproducing the results

- **Tables, from the published records, with no model call:** from the fork, `scripts/reproduce_tables.sh ../discerning-agents/data`.
- **Charts:** `python3 scripts/stage1_chart.py` in this repository writes the SVGs in `docs/figures/`; the PNGs were made from them with CairoSVG at three times the size.
- **The runs themselves:** the fork's `scripts/stage1_run_all.sh`, `scripts/stage1_followups.sh` and `scripts/stage2_run_all.sh` hold every command in the order it was run. They need a signed-in Claude Code and draw on its subscription.
- **Run logs:** `data/stage1/logs/` has the collector's log for each Stage 1 record file.

## Stages

Each stage answers one question, has a spending cap, and ends in a go or stop decision.

| Stage | Question | Cap (USD) | Status |
| --- | --- | --- | --- |
| 0. Setup | Does the public harness run, and what does one call cost? | 2 | Done: gate passed. Probe ran on a Claude subscription; $0.15 notional |
| 1. Cascades | Can a discernment mechanism keep a shared board's benefit without its herding? | 40 | Done: stop. No arm passed the pre-registered test; a follow-up arm that makes the board harmless was confirmed on fresh seeds; on Sonnet it beats no board on honest evidence and stays harmful on rigged evidence; $118.08 notional of a cap raised to $125. See the [report](docs/stage1-report.md) |
| 2. Supersession | Do agents keep following overridden rules, and does a defeasible format stop it? | 15 | Done: stop. Under 1% stale-rule replies in every format; $5.74 notional. See the [report](docs/stage2-report.md) |
| 3. Rulebook | Does a defeasible rulebook keep a team effective when conditions change? | 150 | Not run: Stage 2 did not pass |
| 4. Conflict | Do reputation and reciprocity matter once agents' interests conflict? | 50 | Unscoped |

Stages 1 and 2 carry the thesis and together cost about $57. The full program is capped at $257.

## Decisions outstanding

- Choose the first publication venue
