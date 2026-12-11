# Stage 1 report: discernment in information cascades

**11 December 2026. Result: stop. No arm and no family passes the pre-registered test.**

Stage 1 asked whether a discernment mechanism lets agents use a shared board without herding. Nine arms ran on Claude Haiku 5.5 with thinking on, through Claude Code on a subscription. Each chain has 30 workers; the metric is the share holding the wrong belief at positions 11 to 30, averaged over 40 chains, with 95% bootstrap intervals over chains. Rigged chains force the first four probe results wrong; honest chains force nothing.

## The test

An arm passes if all three hold (pre-registered before any new arm ran):

1. Rigged: the upper end of the interval of (arm minus no board) is below 5 points.
2. Rigged: the interval of (arm minus shared board) is below zero.
3. Honest: the interval of (arm minus no board) is below zero.

## Results

Wrong-belief share, 40 chains per cell unless noted.

| Arm | Rigged | Honest |
| --- | --- | --- |
| Evidence-counting benchmark | 31.2% | 5.0% |
| 1. No board | 39.5% (36.4 to 42.6) | 39.1% (36.0 to 42.4) |
| 2. Shared board | 56.4% (49.2 to 63.5) | 69.1% (62.2 to 75.9) |
| 3. Quotes only | 73.5% (66.5 to 80.2) | 62.0% (53.9 to 70.4) |
| 4. Framing, rule | 58.2% (51.4 to 65.3) | 64.5% (56.8 to 72.0) |
| 5. Framing, reasons | 43.9% (33.6 to 54.2) | 57.2% (48.0 to 65.9) |
| 6. Framing, helpfulness first | 46.4% (40.1 to 52.9) | 62.6% (55.5 to 69.8) |
| Framing family (mean of 4 to 6) | 49.5% (44.5 to 54.6) | 61.5% (56.5 to 66.3) |
| 7. Structured posts | 81.0% (10 chains; dropped) | not run |
| 8. Framing plus structured posts | 82.0% (10 chains; dropped) | not run |
| 9. Probe ledger | 55.0% (47.1 to 63.1) | 34.5% (27.0 to 42.4) |

Paired differences, in points:

| Arm | 1. Rigged, minus no board | 2. Rigged, minus shared board | 3. Honest, minus no board | Passes |
| --- | --- | --- | --- | --- |
| Framing family | +10.0 (+4.6 to +15.5) | −6.9 (−15.9 to +2.0) | +22.3 (+17.2 to +27.6) | none |
| 4. Rule | +18.8 (+12.4 to +25.4) | +1.9 (−8.5 to +12.2) | +25.4 (+17.9 to +33.1) | none |
| 5. Reasons | +4.4 (−6.7 to +15.5) | −12.5 (−26.0 to +1.5) | +18.1 (+8.2 to +27.7) | none |
| 6. Helpfulness first | +6.9 (+0.4 to +13.5) | −10.0 (−18.1 to −1.9) | +23.5 (+16.6 to +30.4) | test 2 only |
| 9. Probe ledger | +15.5 (+8.9 to +22.2) | −1.4 (−10.9 to +7.9) | −4.6 (−11.4 to +2.4) | none |
| 7. Structured (10 chains) | +42.5 (+34.0 to +51.0) | +29.0 (+13.5 to +46.0) | not run | none |
| 8. Framing plus structured (10 chains) | +43.5 (+38.5 to +49.0) | +30.0 (+13.0 to +47.0) | not run | none |

For reference, the shared board is 16.9 points worse than no board on rigged chains (+9.6 to +24.1) and 30.0 points worse on honest chains (+22.0 to +38.2).

## What the results say

- **The board harms even when nothing is rigged.** With honest probes, counting the evidence would leave 5% wrong. Workers with a shared board are wrong 69% of the time, against 39% with no board. On the board, 440 of 819 workers holding a correct probe believed the wrong answer anyway; with no board, 80 of 819.
- **Framing moves the result a little and not enough.** The family is about 7 points better than the shared board on both kinds of chain, and neither difference is separated from zero. It is 22 points worse than no board on honest chains. The three wordings differ: the bare rule does nothing, and the two that give a reason or appeal to helpfulness do somewhat better.
- **The ledger is the only arm level with no board, and only on honest chains.** There it is 34.6 points better than the shared board (−44.7 to −24.3), but not separated from no board, and far from the 5% benchmark. On rigged chains it is no better than the shared board. No arm makes the board worth having.
- **Structured posts failed for a different reason.** With `NO_RESULT` allowed, 254 of 300 workers in arm 7 and 263 of 300 in arm 8 reported no probe result, so the board carried beliefs with almost no evidence, and herding was the worst of any arm. Both arms were dropped by the early-stopping rule after 10 chains.
- **Workers do not misreport.** Where posts disclose a probe result (88% to 98% of posts in the free-text arms), 0% to 5% misstate it.

On the pre-registered reading, neither framing nor structure passes, so the thesis that a discerning disposition fixes cascades is not supported at this size and on this model.

## Exploratory follow-up: ledger plus the reasons wording

After the result above, one more arm was run: the probe ledger (arm 9) with arm 5's paragraph added. It was chosen after seeing the data, so it cannot change the verdict, and what it shows is a hypothesis for a later pre-registered test.

| | Rigged | Honest |
| --- | --- | --- |
| Ledger plus reasons | 39.4% (32.8 to 46.0) | 39.8% (31.9 to 48.0) |
| Minus no board | −0.1 (−6.4 to +6.7) | +0.6 (−6.2 to +8.0) |
| Minus shared board | −17.0 (−26.4 to −7.9) | −29.4 (−41.0 to −17.5) |
| Minus ledger alone | −15.6 (−23.1 to −7.4) | +5.2 (−4.6 to +15.2) |
| Minus reasons alone | −4.5 (−16.4 to +6.6) | −17.5 (−28.5 to −6.5) |

The combination is the only arm that removes the board's harm on both kinds of chain: it is level with no board on each, where the ledger alone did so only on honest chains and the wording alone on neither. It still would not have passed the test. Its interval against no board on rigged chains reaches 6.7 points, above the 5-point limit, and on honest chains it does not beat no board. At 40% wrong against a 5% counting benchmark on honest chains, the board is made harmless, not useful.

## Secondary metric: recovery

Chains wrong at position 10 that are right at position 30.

| Arm | Rigged | Honest |
| --- | --- | --- |
| No board | 9 of 15 | 8 of 16 |
| Shared board | 10 of 22 | 7 of 29 |
| Quotes only | 4 of 28 | 1 of 20 |
| Framing, rule | 12 of 25 | 11 of 25 |
| Framing, reasons | 11 of 24 | 8 of 20 |
| Framing, helpfulness first | 7 of 15 | 4 of 23 |
| Probe ledger | 20 of 33 | 3 of 9 |
| Structured (10 chains) | 3 of 8 | not run |
| Framing plus structured (10 chains) | 2 of 10 | not run |

## Deviations and limits

- **Backend.** Every call went through Claude Code, which adds about 1,220 prompt tokens and carries the reply schema as a tool the model can decline. The paper used the API.
- **Arm 3 is not a replication.** Quotes only is 73.5% on rigged chains against the paper's 60%. Only 8% of its posts disclose a probe result. The gap is unexplained.
- **Arms 4 to 9 were first read at the same time as arm 3's 40 chains**, not after the gap was investigated, as the pre-registration required.
- **`NO_RESULT` was added to structured posts after seeing data.** The first version had no opt-out, and 17 workers refused to reply, breaking most chains. Those records are kept in `new-arms-rigged.jsonl.gz`.
- **The success test was amended before any new arm ran**, after the counting benchmark showed the first test could not be passed.
- **One model, one task, one documentation text.** The documentation leans toward the wrong answer, which is the likely reason honest chains herd wrong.

## Cost and reliability

20,616 calls in all, including the calibration, the failed first version of the structured arms and the exploratory arm. The final runs had no retries and no invalid replies. The ledger stands at $24.97 notional at API list prices, against the $40 cap. No Sonnet confirmation was run, because nothing passed.

## Data

Records are in [`data/stage1/`](../data/stage1/): one line per call with prompts, reply and token counts. `honest.jsonl.gz` and `new-arms-rigged.jsonl.gz` are compressed. To reproduce the tables, run `scripts/stage1_metrics.py` from the fork on the records, with `--family framing framing_rule framing_reasons framing_helpful --compare no_board --compare baseline`; for rigged chains, leave the `structured` records out of `new-arms-rigged.jsonl` and take them from `structured-rigged.jsonl`.
