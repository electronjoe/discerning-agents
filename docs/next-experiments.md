# Next experiments

*12 December 2026. Follow-ups to the [Stage 1 post](stage1-post.md), chosen to close gaps in what it claims. Each is pre-registered in the fork's [PREREGISTRATION.md](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md) before its first run.*

| # | Experiment | Status |
| --- | --- | --- |
| 1 | The paragraph alone on Sonnet | Done 12 December 2026: the ledger adds something on both kinds of chain |
| 2 | Replication of the Sonnet honest cell on fresh seeds | Done 12 December 2026: the useful board replicates; the ledger's contribution does not |
| 3 | Placebo and ablation of the paragraph | To do |
| 4 | Replication of the Sonnet rigged cell on fresh seeds | To do, proposed |

## 1. The paragraph alone on Sonnet (done)

- **Gap:** the post says neither part did it alone. On Sonnet only the ledger alone was run, and the post also says the paragraph does the work there, so the ledger may not be needed.
- **Design:** `framing_reasons` on Claude Sonnet 5.5, runs 80 to 94, rigged and honest, 900 calls. These are the seeds of the other four Sonnet arms.
- **Test:** for each kind of chain, the 95% interval of (combined minus paragraph alone), paired by run. The ledger adds something where it is below zero.
- **Cap:** $30, on its own ledger.
- **Result:** the paragraph alone left 65.3% wrong on rigged chains and 27.0% on honest ones. Combined minus paragraph alone is −12.7 points (−19.0 to −6.3) and −16.0 (−25.0 to −8.0), so the test passes on both and neither part works alone on Sonnet. Cost $24.96. The [Stage 1 report](stage1-report.md) has the table.

## 2. Replication of the Sonnet honest cell (done)

- **Gap:** the headline result (11% wrong against 31% with no board) rests on 15 chains, and the ledger-alone arm was added after the other arms had been read.
- **Design:** five arms named together in advance (`no_board`, `baseline`, `outcome_tallies`, `framing_reasons`, `tallies_reasons`) on Sonnet 5.5, honest chains, runs 95 to 124: 30 fresh chains per arm, 4,500 calls. A cost check on run 95 comes first; if 30 chains project over the cap, the number is cut equally across arms before any result is read.
- **Primary test:** the 95% interval of (combined minus no board) is below zero.
- **Secondary tests:** combined minus shared board, minus ledger alone, and minus paragraph alone, each below zero.
- **Cap:** $150, on its own ledger.
- **Result:** wrong-belief share: no board 33.2%, shared board 24.3%, ledger alone 29.7%, paragraph alone 13.8%, combined 18.7%. The primary test passes: combined minus no board is −14.5 points (−22.0 to −5.7). Combined minus shared board (−5.7) and minus ledger alone (−11.0) pass. Combined minus paragraph alone fails: +4.8 (+0.7 to +8.5), the opposite sign from experiment 1's honest result. Cost $106.99. The [Stage 1 report](stage1-report.md) has the tables.

Stage 1's cap is raised from $125 to $300 for experiments 1 and 2.

## 3. Placebo and ablation of the paragraph (to do)

- **Gap:** the paragraph has three parts: a conclusion is not evidence; count only first-hand results; disagreeing helps the team. Nothing shows which part matters, or whether any extra paragraph that licenses dissent would do the same.
- **Design, to be pre-registered:** on Sonnet 5.5 with the ledger, each part alone and a neutral paragraph of the same length, against the full paragraph, on rigged and honest chains.
- **Estimated cost:** about $60 at 15 chains per cell.
- **With or without the ledger:** experiments 1 and 2 disagree on whether the ledger adds to the paragraph on honest evidence, and the paragraph alone was the best arm in experiment 2. Run this without the ledger unless experiment 4 shows the ledger is needed on rigged evidence.

## 4. Replication of the Sonnet rigged cell (to do, proposed)

- **Gap:** every Sonnet figure for rigged chains rests on 15 chains (runs 80 to 94), including the claims that the board still harms there and that the ledger adds 13 points to the paragraph. Experiment 2 showed that two sets of honest chains can disagree by more than their intervals suggest.
- **Design, to be pre-registered:** the same five arms on rigged chains, runs 95 to 124, the seeds of experiment 2.
- **Estimated cost:** about $110, which needs the cap raised from $300 (Stage 1 stands at $250.03), and about three of the subscription's 5-hour windows.

## How experiments 1 and 2 were run

Both ran through `scripts/stage1_sonnet_followups.sh` in the fork, which waits out the subscription's usage limit by itself: calls the subscription refused are moved to `FILE.limit-failures.jsonl` and sent again (the rule is in PREREGISTRATION.md). Experiment 2 met the limit nine times between 06:09 and 13:35 UTC on 12 December.
