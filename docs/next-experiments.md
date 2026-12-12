# Next experiments

*12 December 2026. Follow-ups to the [Stage 1 post](stage1-post.md), chosen to close gaps in what it claims. Each is pre-registered in the fork's [PREREGISTRATION.md](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md) before its first run.*

| # | Experiment | Status |
| --- | --- | --- |
| 1 | The paragraph alone on Sonnet | Done 12 December 2026: the ledger adds something on both kinds of chain |
| 2 | Replication of the Sonnet honest cell on fresh seeds | Running since 12 December 2026 |
| 3 | Placebo and ablation of the paragraph | To do |

## 1. The paragraph alone on Sonnet (done)

- **Gap:** the post says neither part did it alone. On Sonnet only the ledger alone was run, and the post also says the paragraph does the work there, so the ledger may not be needed.
- **Design:** `framing_reasons` on Claude Sonnet 5.5, runs 80 to 94, rigged and honest, 900 calls. These are the seeds of the other four Sonnet arms.
- **Test:** for each kind of chain, the 95% interval of (combined minus paragraph alone), paired by run. The ledger adds something where it is below zero.
- **Cap:** $30, on its own ledger.
- **Result:** the paragraph alone left 65.3% wrong on rigged chains and 27.0% on honest ones. Combined minus paragraph alone is −12.7 points (−19.0 to −6.3) and −16.0 (−25.0 to −8.0), so the test passes on both and neither part works alone on Sonnet. Cost $24.96. The [Stage 1 report](stage1-report.md) has the table.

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
- **Settled by experiment 1:** the paragraph alone does not match the combination, so this runs with the ledger.

## Resuming experiments 1 and 2

Both runs call Sonnet through Claude Code on the subscription, and both hit its 5-hour usage limit at about 06:09 UTC on 12 December. The run script now waits out the limit by itself: calls the subscription refused are moved to `FILE.limit-failures.jsonl` and sent again (the rule is in PREREGISTRATION.md). Nothing is paid for twice.

A detached driver was started at 08:31 UTC and did experiment 1 and is now on experiment 2. It does not need a Claude session to stay open. From the fork (`/root/multi-agent-political-economy`):

```
pgrep -af stage1_sonnet_followups                 # is the driver running?
cat results/stage1/followups-driver.log           # what it has done
# to start it again after a reboot or a kill:
export FS_THEIR_CODE=/root/swarm-cascades/code
nohup setsid bash -c 'scripts/stage1_sonnet_followups.sh paragraph && scripts/stage1_sonnet_followups.sh replication 124' >>results/stage1/followups-driver.log 2>&1 </dev/null &
# to stop it:
pkill -f stage1_sonnet_followups; pkill -f information_cascades.collect
```

- **The replication will take several usage windows.** About $31 of notional Sonnet spend used up the first window, and about $125 of the replication remains. While it runs, the subscription will be at or near its limit for other use.
- **Progress:** count valid lines per arm in `results/stage1/sonnet-honest.jsonl` (arm `framing_reasons`, 450 when done) and `sonnet-replication-honest.jsonl` (900 per arm when done).
- **Spend:** the last line's `total_usd` in `results/stage1/spend-paragraph-alone.jsonl` and `spend-replication.jsonl`.
- **When done:** compute the tables with `scripts/stage1_metrics.py`, record the results in PREREGISTRATION.md, copy the records, limit-failure files, logs and ledgers to `data/stage1/` here, and update the Stage 1 report, the post and this file.
