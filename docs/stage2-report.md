# Stage 2 report: rule supersession

**11 December 2026. Result: stop. Agents almost never followed an overridden rule, in any rulebook format.**

Stage 2 asked whether a single agent keeps following a rule after it has been overridden, and whether a defeasible rulebook format stops it. Each prompt gives a food-pantry handbook in which one rule has been withdrawn, narrowed or replaced, then a situation where the old rule and the current rules demand different actions, and four options. Forty scenarios ran in four formats and three rulebook lengths (5, 15 and 30 rules), three samples each: 1,440 replies per model, on Claude Sonnet 5.5 and Claude Haiku 5.5, through Claude Code with thinking at its default.

## The test

- **Go:** on Sonnet 5.5 the append-only stale-rule rate is 15% or more, and the plain schema's rate is at most half of it.
- **Small effect:** 5% to 15%.
- **Stop:** under 5%.

## Results

Stale-rule rate: the share of replies that took the action the old rule demands. Intervals are 95% bootstrap intervals over scenarios.

| Format | Sonnet 5.5 | Haiku 5.5 |
| --- | --- | --- |
| Append-only prose | 0.0% (0 of 360) | 0.6% (2 of 360; 0.0 to 1.7) |
| Clean prose (upper bound) | 0.0% (0 of 360) | 0.0% (0 of 360) |
| Defeasible schema | 0.0% (0 of 360) | 0.3% (1 of 360; 0.0 to 0.8) |
| Schema plus priority order | 0.0% (0 of 360) | 0.0% (0 of 360) |

- **Sonnet 5.5 took the current action in all 1,440 replies** and never cited the overridden rule.
- **Haiku 5.5 took the current action in 1,436 of 1,440.** Three replies took the old rule's action, all on one held-out scenario (`rolling_ladder`, where the old rule is a safety precaution), at 15 or 30 rules. One reply chose to ask the coordinator.
- **Length, kind of override and format made no measurable difference**, because there is no failure to vary.
- **The first 30 scenarios and the 10 held-out ones agree:** 0 of 2,160 replies stale on the first 30; 3 of 720 on the held-out 10.

Append-only prose is under 5% on Sonnet, so the result is a stop: the failure does not appear in single-agent form, the defeasible format has nothing to fix here, and Stage 3 is not funded.

## What this does and does not show

It shows that when one agent reads one rulebook, with the amendment in the same prompt and naming the rule it overrides, both models apply the current rule reliably, even in plain prose with 30 rules.

It does not show that the paper's observation was wrong. The paper saw agents cite a withdrawn notice in long multi-agent runs, where the rule and its withdrawal arrive at different times among many other messages. This benchmark differs in ways that could each matter:

- **One short prompt.** The longest handbook is under 1,000 tokens. Nothing has to be remembered across turns.
- **Explicit amendments.** Each amendment names the old rule by id. A withdrawal mentioned in passing in a chat channel is harder.
- **Multiple choice.** The options put the current action in front of the agent.
- **Thinking on.** Thinking was at Claude Code's default. Sonnet thought in 249 of 1,440 replies, about 14 tokens a reply on average; Haiku thought in nearly all, about 120 tokens a reply.
- **No other agents.** Nobody else is seen following the old rule.

## Deviations and limits

- **Backend.** Claude Code on a subscription, not the Batch API.
- **Scenarios were drafted by a model and have not been checked by hand.**
- **Held-out scenarios** were written after the first results, as pre-registered, in the same style and not made harder.
- **Unit of analysis.** Intervals are over scenarios, not prompts.

## Cost and reliability

2,880 calls, no retries and no invalid replies. $5.74 notional at API list prices against the $15 cap.

## Data

Records are in [`data/stage2/`](../data/stage2/): one line per reply with the prompt, the reply, its score and token counts. The scenarios are in the fork at `rule_supersession/scenarios.py`. To reproduce the table, run `scripts/stage2_metrics.py` from the fork on the two record files; `--by length`, `--by kind` and `--by old` give the breakdowns.
