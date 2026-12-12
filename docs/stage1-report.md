# Stage 1 report: discernment in information cascades

**11 December 2026, with additions to 12 December. Result: stop. No arm and no family passes the pre-registered test.** A follow-up arm, found afterwards and then confirmed on fresh seeds, makes the board harmless on Haiku 5.5; on Sonnet 5.5 it makes the board useful on honest evidence, which replicated on 30 fresh chains, and less harmful on rigged evidence. On Sonnet the paragraph is the consistent part; whether the ledger adds to it is not settled.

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

## Confirmation of the combined arm

The exploratory result was then tested as pre-registered, on 40 fresh rigged and 40 fresh honest chains (runs 40 to 79) with four arms. **The claim that the combined arm makes the board harmless is confirmed.**

| Arm | Rigged | Honest |
| --- | --- | --- |
| Evidence-counting benchmark | 25.1% | 1.2% |
| No board | 38.1% (35.6 to 40.8) | 37.9% (34.8 to 41.2) |
| Shared board | 61.0% (53.2 to 68.6) | 70.4% (64.1 to 76.4) |
| Ledger alone | 53.5% (46.2 to 60.8) | 31.4% (25.1 to 38.1) |
| Ledger plus reasons | 39.5% (32.5 to 47.1) | 37.9% (30.1 to 46.5) |

| Test | Rigged | Honest | Holds |
| --- | --- | --- | --- |
| Combined minus shared board, interval below zero | −21.5 (−31.8 to −11.5) | −32.5 (−42.2 to −22.6) | Yes, both |
| Combined minus no board, upper end below 8.5 points | +1.4 (−4.8 to +7.9) | +0.0 (−7.6 to +8.4) | Yes, both |

- **The margin matters.** The 8.5-point margin was set before the run, as half of the shared board's smaller harm. At Stage 1's 5-point margin the second test fails on both kinds of chain, and on honest chains it passes the 8.5 margin by 0.1 points.
- **The wording adds to the ledger on rigged chains:** combined minus ledger alone is −14.0 points (−22.1 to −5.5), replicating the exploratory −15.6. With the ledger, 210 of 728 workers holding a correct probe went wrong with the wording and 347 of 728 without it.
- **On honest chains the ledger alone is the better arm.** It is 6.5 points better than no board (−12.3 to −0.5), the only case in the program where a board beat no board. The combined arm is level with no board there; the difference between the two is +6.5 (−3.2 to +17.0), not separated.
- **Neither arm makes the board useful in general.** The ledger alone helps on honest evidence and harms on rigged; the combined arm is safe on both and helps on neither. All are far from the counting benchmark.

The confirmation supports a narrow form of the thesis on Haiku 5.5: a reason to discount bare conclusions changes behaviour when the evidence is laid out to be counted, and does little without that. The Sonnet run below is the only check on another model.

## Sonnet 5.5

The confirmed arm was then run on Claude Sonnet 5.5 as pre-registered: three arms, 15 fresh chains each on rigged and honest evidence (runs 80 to 94), 2,700 calls. **Both pre-registered tests pass, so the result holds on Sonnet, and on honest evidence the combined arm makes the board useful.**

| Arm | Rigged | Honest |
| --- | --- | --- |
| Evidence-counting benchmark | 39.7% | 8.3% |
| No board | 31.0% (26.3 to 35.3) | 31.0% (26.3 to 35.7) |
| Shared board | 63.3% (47.3 to 78.0) | 45.0% (30.0 to 60.3) |
| Ledger plus reasons | 52.7% (35.7 to 70.0) | 11.0% (1.3 to 25.3) |

| Comparison | Rigged | Honest |
| --- | --- | --- |
| Combined minus shared board (the tests) | −10.7 (−18.7 to −3.7) | −34.0 (−48.7 to −20.3) |
| Combined minus no board | +21.7 (+6.3 to +36.7) | −20.0 (−30.3 to −6.3) |
| Shared board minus no board | +32.3 (+18.0 to +45.3) | +14.0 (−1.0 to +30.0) |

- **On honest evidence the combined arm beats no board by 20 points** and comes close to the counting benchmark (11.0% against 8.3%). Of 141 workers whose own probe was wrong, 94 reached the right answer from the board; of 309 whose probe was right, 29 were led wrong. This is the one cell in the program where a team did clearly better together than apart.
- **On rigged evidence it helps but stays harmful:** 10.7 points better than the shared board and 21.7 points worse than no board. When the first four results are forced wrong, a board that workers trust carries the error forward.
- **The pattern differs from Haiku's.** On Haiku the combined arm was level with no board on both kinds of chain. On Sonnet it is much better on honest evidence and worse on rigged: Sonnet uses the ledger more, for good and ill.
- **Every post disclosed its probe result** in both board arms, and none misreported.

### What the wording adds on Sonnet

The ledger alone was then run on the same seeds, as a pre-registered addition made after the three arms above had been read.

| | Rigged | Honest |
| --- | --- | --- |
| Ledger alone | 94.7% (89.0 to 99.0) | 49.7% (32.3 to 67.0) |
| Ledger plus reasons | 52.7% | 11.0% |
| Combined minus ledger alone | −42.0 (−57.3 to −26.7) | −38.7 (−52.3 to −25.3) |
| Ledger alone minus no board | +63.7 (+59.3 to +67.7) | +18.7 (+3.3 to +34.3) |
| Ledger alone minus shared board | +31.3 (+18.0 to +46.0) | +4.7 (−10.7 to +20.7) |

- **On Sonnet the wording does the work.** Without it the ledger is the worst arm run on Sonnet: nearly every late worker on rigged chains is wrong. With it, about 40 points fewer are wrong on both kinds of chain.
- **Sonnet's failure is not a failure to count.** In the ledger-alone records, workers report their own probe truthfully, state the tally and what it implies ("14–10 for output_only, about 97% by counts alone"), and then set it aside: an argument passed down the board holds that rejections are diagnostic and acceptances are not, and that the probing should stop. On rigged chains 252 of 266 workers holding a correct probe concluded against it. The cascade is of an argument, not of bare conclusions.
- **This is the opposite of Haiku on honest chains,** where the ledger alone was the best arm and the wording added nothing.

Limits: 15 chains per cell give wide intervals, and the ledger-alone arm was added after the other three arms' results on these seeds were known. The reading of the records above is from inspection, not a pre-registered measure. The cost check put the run at about $64.50 notional, more than double the estimate, and the cap was raised from $40 in three steps to $125 for the Sonnet runs.

### The paragraph alone on Sonnet

The paragraph without the ledger (`framing_reasons`) was run on the same seeds on 12 December 2026, pre-registered after the four arms above had been read. It tests whether the ledger is needed on Sonnet at all.

| | Rigged | Honest |
| --- | --- | --- |
| Paragraph alone | 65.3% (50.3 to 79.3) | 27.0% (14.7 to 41.0) |
| Combined minus paragraph alone (the test) | −12.7 (−19.0 to −6.3) | −16.0 (−25.0 to −8.0) |
| Paragraph alone minus no board | +34.3 (+21.0 to +46.3) | −4.0 (−14.3 to +8.0) |
| Paragraph alone minus shared board | +2.0 (−6.0 to +9.0) | −18.0 (−31.0 to −5.7) |
| Paragraph alone minus ledger alone | −29.3 (−42.3 to −17.0) | −22.7 (−33.0 to −13.7) |

- **On these seeds the ledger adds to the paragraph.** The combined arm beats the paragraph alone on both kinds of chain, and the pre-registered test passes on both. The replication below does not bear this out on honest evidence.
- **On honest evidence the paragraph alone makes the board harmless, not useful:** level with no board, 18 points better than the shared board, and 16 points short of the combination. Of 141 workers whose own probe was wrong, 61 reached the right answer, against 94 with the ledger added.
- **On rigged evidence the paragraph alone does nothing:** it is level with the shared board.
- **The ledger helps only with the paragraph and harms without it.** Alone it is the worst arm; added to the paragraph it removes 13 to 16 points of error.

The run hit the subscription's usage limit part-way through the honest chains. The 15 calls it refused are kept in `sonnet-honest.jsonl.limit-failures.jsonl` and were sent again under a rule recorded in the pre-registration before the honest figures were computed. The run cost $24.96 notional on its own ledger, `spend-paragraph-alone.jsonl`.

### Replication of the honest cell on fresh seeds

The honest-evidence result was then rerun on 30 fresh chains (runs 95 to 124) with five arms, all named in the pre-registration before any ran. **The primary test passes: the combined arm beats no board. One secondary test fails: the ledger does not add to the paragraph.**

| Arm | Honest, runs 95 to 124 | Minus no board |
| --- | --- | --- |
| Evidence-counting benchmark | 5.0% | |
| No board | 33.2% (29.3 to 37.0) | |
| Shared board | 24.3% (14.8 to 35.2) | −8.8 (−17.3 to +0.8) |
| Ledger alone | 29.7% (20.2 to 40.5) | −3.5 (−13.5 to +7.2) |
| Paragraph alone | 13.8% (6.0 to 23.0) | −19.3 (−26.7 to −10.7) |
| Ledger plus paragraph | 18.7% (10.2 to 28.7) | −14.5 (−22.0 to −5.7) |

| Test | Difference | Holds |
| --- | --- | --- |
| Primary: combined minus no board | −14.5 (−22.0 to −5.7) | Yes |
| Combined minus shared board | −5.7 (−10.5 to −1.3) | Yes |
| Combined minus ledger alone | −11.0 (−17.5 to −5.2) | Yes |
| Combined minus paragraph alone | +4.8 (+0.7 to +8.5) | No: the paragraph alone is better |

- **The useful-board result replicates.** With the paragraph, with or without the ledger, Sonnet teams on honest evidence do 14 to 19 points better than workers alone.
- **The ledger's contribution does not replicate.** On runs 80 to 94 the combination beat the paragraph alone by 16 points; here the paragraph alone is ahead by 5. The two seed sets disagree in sign, each with an interval clear of zero, so on honest evidence the ledger cannot be said to add anything. On rigged evidence its 13-point contribution rests on 15 chains and has not been rerun.
- **The shared board does not harm here.** It is 9 points better than no board, not separated, where on runs 80 to 94 it was 14 points worse, also not separated. For Sonnet on honest evidence the board's harm is not established.
- **Seed sets differ by more than their intervals suggest.** The shared board went from 45% to 24% wrong and the ledger alone from 50% to 30% between the two sets. Cells of 15 chains should be read with that in mind, including every rigged figure for Sonnet.
- **The paragraph is the consistent part.** Both arms that carry it beat both arms that do not, on both seed sets.
- **One unexplained difference:** with no board, 42 of 648 workers holding a correct probe concluded against it; on runs 80 to 94 none of 309 did.

The run met the subscription's usage limit nine times. The 1,514 calls it refused are kept in `sonnet-replication-honest.jsonl.limit-failures.jsonl.gz` and were sent again under the rule in the pre-registration, which was recorded before any figure of this run was computed. A board chain interrupted this way went on from the same position with the same board. The run cost $106.99 notional on its own ledger, taking Stage 1 to $250.03 against a cap of $300.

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

33,816 calls up to the ledger-alone run on Sonnet, including the calibration, the failed first version of the structured arms, the exploratory arm, its confirmation and the Sonnet runs. Those runs had no retries and no invalid replies, and their ledger stands at $118.08 notional at API list prices. The two additions of 12 December made 5,400 more calls with a valid reply, on their own ledgers: $24.96 for the paragraph alone and $106.99 for the replication. Both met the subscription's usage limit; 1,529 refused calls were set aside and sent again. Stage 1 stands at $250.03 against a cap raised from $40 to $300.

## Data

Records are in [`data/stage1/`](../data/stage1/): one line per call with prompts, reply and token counts. `honest.jsonl.gz`, `new-arms-rigged.jsonl.gz`, the confirmation files and the replication's files are compressed. To reproduce the tables, run `scripts/stage1_metrics.py` from the fork on the records, with `--family framing framing_rule framing_reasons framing_helpful --compare no_board --compare baseline`; for rigged chains, leave the `structured` records out of `new-arms-rigged.jsonl` and take them from `structured-rigged.jsonl`.
