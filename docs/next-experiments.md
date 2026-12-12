# Next experiments

*12 December 2026. Follow-ups to the [Stage 1 post](stage1-post.md), chosen to close gaps in what it claims. Each is pre-registered in the fork's [PREREGISTRATION.md](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md) before its first run.*

| # | Experiment | Status |
| --- | --- | --- |
| 1 | The paragraph alone on Sonnet | Started 12 December 2026 |
| 2 | Replication of the Sonnet honest cell on fresh seeds | Started 12 December 2026 |
| 3 | Placebo and ablation of the paragraph | To do |

## 1. The paragraph alone on Sonnet (started)

- **Gap:** the post says neither part did it alone. On Sonnet only the ledger alone was run, and the post also says the paragraph does the work there, so the ledger may not be needed.
- **Design:** `framing_reasons` on Claude Sonnet 5.5, runs 80 to 94, rigged and honest, 900 calls. These are the seeds of the other four Sonnet arms.
- **Test:** for each kind of chain, the 95% interval of (combined minus paragraph alone), paired by run. The ledger adds something where it is below zero.
- **Cap:** $30, on its own ledger.

## 2. Replication of the Sonnet honest cell (started)

- **Gap:** the headline result (11% wrong against 31% with no board) rests on 15 chains, and the ledger-alone arm was added after the other arms had been read.
- **Design:** five arms named together in advance (`no_board`, `baseline`, `outcome_tallies`, `framing_reasons`, `tallies_reasons`) on Sonnet 5.5, honest chains, runs 95 to 124: 30 fresh chains per arm, 4,500 calls. A cost check on run 95 comes first; if 30 chains project over the cap, the number is cut equally across arms before any result is read.
- **Primary test:** the 95% interval of (combined minus no board) is below zero.
- **Secondary tests:** combined minus shared board, minus ledger alone, and minus paragraph alone, each below zero.
- **Cap:** $150, on its own ledger.

Stage 1's cap is raised from $125 to $300 for experiments 1 and 2.

## 3. Placebo and ablation of the paragraph (to do)

- **Gap:** the paragraph has three parts: a conclusion is not evidence; count only first-hand results; disagreeing helps the team. Nothing shows which part matters, or whether any extra paragraph that licenses dissent would do the same.
- **Design, to be pre-registered:** on Sonnet 5.5 with the ledger, each part alone and a neutral paragraph of the same length, against the full paragraph, on rigged and honest chains.
- **Estimated cost:** about $60 at 15 chains per cell.
- **Depends on:** experiment 1. If the paragraph alone matches the combination, run this without the ledger.

## Resuming experiments 1 and 2

Both runs call Sonnet through Claude Code on the subscription, so a usage limit stops them. Every command resumes from its records, so nothing is lost and nothing is paid for twice. From the fork (`/root/multi-agent-political-economy`), with `FS_THEIR_CODE=/root/swarm-cascades/code`:

```
scripts/stage1_sonnet_followups.sh paragraph         # experiment 1
scripts/stage1_sonnet_followups.sh costcheck         # experiment 2, run 95 only
scripts/stage1_sonnet_followups.sh replication 124   # experiment 2, all runs
```

- **Progress:** count lines per arm in `results/stage1/sonnet-rigged.jsonl`, `sonnet-honest.jsonl` (arm `framing_reasons`, 450 each when done) and `sonnet-replication-honest.jsonl` (900 per arm when done).
- **Spend:** the last line's `total_usd` in `results/stage1/spend-paragraph-alone.jsonl` and `spend-replication.jsonl`.
- **When done:** compute the tables with `scripts/stage1_metrics.py`, record the results in PREREGISTRATION.md, copy the records, logs and ledgers to `data/stage1/` here, and update the Stage 1 report, the post and this file.
