# Discerning agents

A staged, small-budget research program on multi-agent governance. It tests one claim: the collective failures in Anthropic's [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) (9 December 2026) come from undiscerning helpfulness, not selfishness, so mechanisms that add discernment should fix them where incentives did not.

The frame is the distinction between empathy and compassion in Matthieu Ricard's *Altruism*, made testable through Tania Singer's work on mirroring versus discernment and Governatori and Rotolo's work on defeasible rules.

## Results so far (12 December 2026, evening)

- **Stage 1, cascades: the pre-registered test failed.** No single discernment mechanism let agents use a shared board without herding, and the board harmed even when the evidence was honest.
- **A follow-up found afterwards did work,** was confirmed on fresh seeds, and carried to a second model. A ledger of first-hand evidence plus one paragraph on why a colleague's conclusion is not evidence made the board harmless for Claude Haiku 5.5. For Claude Sonnet 5.5 on honest evidence it made the board useful (11% of workers wrong against 31% with no board), and the paragraph, not the ledger, did the work. On rigged evidence the board still harmed Sonnet.
- **Follow-ups, 12 December 2026:** a replication on 30 fresh honest chains confirmed that the combined arm makes the board useful for Sonnet (19% wrong against 33% with no board). It did not confirm that the ledger adds to the paragraph: the paragraph alone left 14% wrong there, though on the first 15 chains it left 27% against the combination's 11%. The paragraph is the consistent part. See [next experiments](docs/next-experiments.md).
- **Stage 2, supersession: stop.** In single-prompt form, neither model followed an overridden rule in more than 1% of replies in any rulebook format, so Stage 3 was not run.
- **Spend:** about $256 at API list prices, run on a Claude subscription through Claude Code.

The [draft post](docs/stage1-post.md) is the short account; the reports below give every arm with its interval.

## Documents

- [Research plan](docs/discerning-agents-research-plan.md): thesis, stages, gates, budget and analysis standards
- [Stage 0 report](docs/stage0-report.md): harness setup, scripted runs, spend counter, the cost probe and the budget update
- [Stage 1 post (draft)](docs/stage1-post.md): a short account of the cascade result, with two [charts](docs/figures/)
- [Stage 1 report](docs/stage1-report.md): the failed pre-registered test, the follow-up arm, its confirmation, the Sonnet runs, the paragraph alone on Sonnet and the replication
- [Stage 2 report](docs/stage2-report.md): the supersession benchmark, a negative result
- [Next experiments](docs/next-experiments.md): four follow-ups to the Stage 1 post; two done on 12 December 2026, two to do
- [Stage 0 data](data/stage0/): the probe's spend ledger, cascade records and rulebook summaries
- [Stage 1 data](data/stage1/): every call's record, the run logs and the spend ledger
- [Stage 2 data](data/stage2/): every reply's record, and the spend ledger

## Code

The experiments run in a fork of the paper's harness, [electronjoe/multi-agent-political-economy](https://github.com/electronjoe/multi-agent-political-economy). It adds a spend counter with hard caps, a cost-probe script, a backend that runs on a Claude subscription through Claude Code, the Stage 1 arms and the Stage 2 benchmark, and it holds the [pre-registration](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md) of each stage's metrics, arms and stop conditions.

## Reproducing the results

- **Tables, from the published records, with no model call:** from the fork, `scripts/reproduce_tables.sh ../discerning-agents/data`.
- **Charts:** `python3 scripts/stage1_chart.py` in this repository writes the SVGs in `docs/figures/`; the PNGs were made from them with CairoSVG at three times the size.
- **The runs themselves:** the fork's `scripts/stage1_run_all.sh`, `scripts/stage1_followups.sh`, `scripts/stage1_sonnet_followups.sh` and `scripts/stage2_run_all.sh` hold every command in the order it was run. They need a signed-in Claude Code and draw on its subscription.
- **Run logs:** `data/stage1/logs/` has the collector's log for each Stage 1 record file. Calls the subscription refused at its usage limit, and which were sent again, are kept in the `.limit-failures` files beside the records.
- **The charts predate the 12 December follow-ups** and do not show the paragraph-alone arm or the replication.

## Stages

Each stage answers one question, has a spending cap, and ends in a go or stop decision.

| Stage | Question | Cap (USD) | Notional spend (USD) | Status |
| --- | --- | --- | --- | --- |
| 0. Setup | Does the public harness run, and what does one call cost? | 2 | 0.15 | Done: gate passed |
| 1. Cascades | Can a discernment mechanism keep a shared board's benefit without its herding? | 40, raised to 125 for the Sonnet runs and 300 for the follow-ups | 250.03 | Done: stop on the pre-registered test. A follow-up arm was confirmed on fresh seeds and on Sonnet, and its Sonnet honest-evidence result replicated on 30 more chains; the ledger's part in it did not. See the [report](docs/stage1-report.md) and the [next experiments](docs/next-experiments.md) |
| 2. Supersession | Do agents keep following overridden rules, and does a defeasible format stop it? | 15 | 5.74 | Done: stop. Under 1% stale-rule replies in every format. See the [report](docs/stage2-report.md) |
| 3. Rulebook | Does a defeasible rulebook keep a team effective when conditions change? | 150 | 0 | Not run: Stage 2 did not pass |
| 4. Conflict | Do reputation and reciprocity matter once agents' interests conflict? | 50 | 0 | Unscoped |

Stages 1 and 2 carry the thesis. They were planned at about $57 and came to $255.77 notional, because the Stage 1 follow-up, its confirmation, the Sonnet runs and the two follow-ups of 12 December were added; the program's total so far is $255.92.

## Decisions outstanding

- Choose the first publication venue for the [draft post](docs/stage1-post.md)
- Check the 40 Stage 2 scenarios by hand; they were drafted by a model
- Whether to rerun the Sonnet rigged cell on fresh seeds and run the paragraph ablation ([next experiments](docs/next-experiments.md), 3 and 4), or to design a multi-turn supersession test
