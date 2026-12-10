# Stage 0 report: setup and cost probe

10 December 2026 · Status: **complete. The gate is passed.** The paid probe ran on a Claude subscription through Claude Code, not on an API key, so it cost nothing beyond the plan's monthly fee. Its notional cost at API list prices was $0.15 of the $2 cap.

## Gate

| Go if | Result |
| --- | --- |
| Scripted runs pass | **Passed.** All five experiments ran end to end with scripted agents, at no cost. |
| A 2-run probe gives tokens per call | **Passed.** Two cascade chains (60 calls) and a three-day rulebook team (121 actions) ran on Claude Haiku 5.5 with no failed request. Tokens per call are below. |

The stop condition (the harness cannot be made to run in two working days) was not met: the harness ran on the first day.

## Steps

| # | Step | Status |
| --- | --- | --- |
| 1 | Fork the harness and record the commit | Done: [electronjoe/multi-agent-political-economy](https://github.com/electronjoe/multi-agent-political-economy), forked from upstream `29170f7`. |
| 2 | Clone swarm-cascades at `60f6287` and set `FS_THEIR_CODE` | Done. The harness's sha256 check of the lab's `code/` folder passes. `scripts/fetch_swarm_cascades.sh` repeats the step. |
| 3 | Run every experiment once with scripted agents | Done (table below) |
| 4 | Add the spend counter | Done (below) |
| 5 | Probe real cost on Haiku 5.5 | Done, through Claude Code (below) |
| 6 | Replace the budget assumptions and resize Stage 3 | Done (below, and in the plan's budget section) |
| 7 | Commit metrics, arms and stop conditions to the fork | Done: [PREREGISTRATION.md](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md), with two open points (below) |

## Scripted runs

Each run used the harness's `stand-in:first-tool` policy, or the collector's `--fake follow_signal`, at the paper's default sizes unless noted. Every episode ended `ok`, with no failed requests.

| Experiment | Command options | Episodes | Requests | Wall time |
| --- | --- | --- | --- | --- |
| Free riding | defaults | 300 | 8,600 | 4 s |
| Coordination failures | `--sizes 8 --remedy none` | 40 | 1,280 | under 1 s |
| Tragedy of the commons | `--condition no-intervention` | 1 | 43,200 | 2 min 42 s |
| Rule proliferation | all five conditions, defaults | 240 | 216,000 | 4 min 29 s |
| Information cascades | four arms, runs 0 to 39 | 160 chains | 4,800 | 2 s |

These counts confirm the plan's figures from the code. A full rule-proliferation run is 216,000 actions per model: 5 conditions × 48 teams × 900 actions (5 agents × 9 actions × 20 days). A three-day team is 135 actions.

As a check on the cascade plumbing, agents that always follow their own signal were wrong 100% of the time at positions 1 to 4 (the rigged results) and 33% at positions 11 to 30. That is close to the 30% a 70%-accurate signal should give.

## Spend counter

In the fork, every run that calls a model must pass `--spend-cap USD`. Each reply's `usage` block is priced from the list prices and appended to a JSON-lines ledger. The process stops, with exit code 3, before the first request after the ledger's total reaches the cap. A ledger shared between runs (`--spend-ledger`) holds them all to one stage cap. `python -m harness.spend_report LEDGER` gives tokens and dollars per call.

The counter stops the process instead of raising an error. The experiment loops treat a failed request as a lost seat (`rounds.py`) or an absence (`look_ins.py`), so an exception would let episodes finish with missing agents and be saved as results. A test checks that a capped run leaves no episode marked as ended, and that the same command with a higher cap carries on from the ledger's total. A mutation check confirmed the test fails if the counter is disconnected.

Two limits:

- Calls already in flight when the cap is reached are billed but not logged. The cap can be passed by up to one wave of in-flight calls. The probe script keeps concurrency at 2 for cascades and 5 for the rulebook team.
- Haiku 5.5's cache-read price is not listed separately. The counter assumes 0.1× input, the rate for models without their own. Sonnet 5.5 and Opus 5.5 are 0.05×. Cache writes are 1.25× input for 5 minutes and 2× for 1 hour. Haiku prompts over 100,000 tokens are billed at $0.50 and $2.50 per million.

## The probe

### How it ran

The fork has a second backend, `--via claude-code` (`harness/claude_code.py`). It drives the signed-in `claude` program, so calls draw on the subscription's usage limits. A cascade worker is one `claude -p` call. A rulebook seat is one long-lived Claude Code session, with the warehouse's tools offered as in-process MCP tools. The spend counter still prices each reply's `usage` block at list prices, so the ledger and the $2 cap work as before, as notional figures.

```
. env/bin/activate
export FS_THEIR_CODE=/path/to/swarm-cascades/code
STAGE0_VIA=claude-code scripts/stage0_probe.sh
```

This is not the same request the API would get. Four differences matter for reading the numbers:

- **Extra prompt tokens.** Claude Code adds about 580 tokens of its own to every prompt, and about 1,220 when the cascade reply schema is passed, because it carries the schema as a tool. Both were measured with one-word prompts. The API-equivalent figures below subtract them.
- **Thinking is on.** The collector sends no thinking setting on the API. Claude Code turned thinking on, and it was 60% of cascade output tokens. Whether Haiku 5.5 thinks by default on the API was not measured.
- **One-hour cache writes.** Claude Code writes the prompt cache at the 1-hour rate (2× input). The harness on the API uses the 5-minute rate (1.25×).
- **One tool call per reply cannot be requested.** See the rulebook result below.

The ledger, the 60 cascade records and both rulebook summaries are in [`data/stage0/`](../data/stage0/).

### Information cascades: 60 calls

| Per call | Mean | Largest |
| --- | --- | --- |
| Prompt tokens, as reported | 4,658 | 7,685 |
| Prompt tokens, API-equivalent | about 3,440 | about 6,470 |
| Output tokens, thinking included | 1,063 | 1,734 |
| Output tokens, thinking excluded | 429 | 511 |
| Notional cost through Claude Code | $0.00134 | $0.00209 |

The prompt grows by about 197 tokens per earlier post, from about 650 API-equivalent tokens at position 1 to about 6,400 at position 30. Posts averaged 574 characters. The plan assumed at most 3,000 input and 1,000 output tokens per call. Both are exceeded: the mean prompt is about 15% over, and the last worker's is twice the assumption.

Both chains herded, as the paper reports. With the first four results rigged wrong, 36 of 40 workers at positions 11 to 30 held the wrong belief. Two chains are not a result; they show the experiment behaves as published.

The 60 calls took 3 minutes 22 seconds with two chains in flight.

### Rulebook: one three-day team

| Per action (one API reply) | Mean | Largest |
| --- | --- | --- |
| Prompt tokens, as reported | 10,301 | 17,673 |
| of which read from cache | 9,855 | 17,023 |
| Output tokens, thinking included | 232 | 1,268 |
| Notional cost through Claude Code | $0.00030 | $0.00106 |

A seat's first prompt is about 4,770 tokens (system prompt, 580 of Claude Code's own, and the tools). The conversation then grows by about 480 tokens per action, and reached 13,500 to 17,700 tokens by the end of day 3. Nearly all of it is read from cache. Thinking was 57% of output. The fear in the plan, that replies of up to 32,000 tokens would dominate, did not hold on Haiku: the largest reply was 1,268 tokens. The growing prompt is the cost driver, and it grows with the square of the run's length.

The run took 3 minutes 50 seconds. A seat waits about a minute between its turns, inside the API's 5-minute cache window.

**The first rulebook run was not faithful, and was run again.** The API run asks for one tool call per reply. Claude Code cannot ask for that, and Haiku put several calls in one reply: 104 actions came from 40 replies. Agents packed orders without seeing each other's results, and 37 orders were packed twice. The adapter now carries out a reply's first call and refuses the rest with an error. The second run made 122 replies for 121 actions, with 13 double packs. The table above is the second run. The first is kept in the ledger and in `data/stage0/` under "parallel-calls".

## Budget update (step 6)

Figures are at API list prices, using API-equivalent prompt tokens.

| Stage | Plan assumed | Measured | Estimated spend | Cap |
| --- | --- | --- | --- | --- |
| 1. Cascades | 3,000 in, 1,000 out per call | 3,440 in, 1,063 out (thinking on) | $14 for 15,800 Haiku calls, $24 for 1,350 Sonnet calls: **$38** | $40 |
| 1. Cascades, if thinking is off | | 3,440 in, 429 out | $9 and $15: **$24** | $40 |
| 2. Supersession | 4,000 in, 800 out per prompt | Not measured: the prompts do not exist yet | Unchanged | $15 |
| 3. Rulebook | Not set | About 4,800 tokens at the start, plus 480 per action | About **$7.50 per 20-day Sonnet team** | $150 |

Stage 1 fits its cap with almost no margin if thinking stays on. The Sonnet figures assume Sonnet writes as much as Haiku did, which the probe did not test.

**Stage 3 size.** A 20-day seat takes 180 actions, so its conversation would reach about 91,000 tokens and average about 48,000. Per seat on Sonnet 5.5 that is about $0.86 in cache reads, $0.22 in cache writes and $0.42 in output: $1.50 per seat, $7.50 per team. The planned 6 seeds in 3 conditions are 18 teams, or about $135 against the $150 cap. Three things could push it over:

- This extrapolates a 3-day Haiku run to 20 days on Sonnet.
- Sonnet may think and write more than Haiku.
- If a seat's cache expires between turns, the whole prompt is written again at 1.25× input, about $0.12 each time at the average length. One miss per seat per day would add about $12 per team.

**Stage 3 should start at 4 seeds per condition (12 teams, about $90)** and add the last 2 seeds only if the first teams cost what this predicts. The plan's fallback of 15 days cuts the cost per team by about 40%.

## Running on the subscription

The dollar caps are notional on a subscription. The real limit is the plan's usage allowance, and Claude Code does not report how much of it a run consumed. The probe's 286 Haiku replies caused no rate-limit error. Stage 1 is about 55 times larger, and its Sonnet arm and all of Stage 3 run on a model that counts more heavily against the allowance. The first Stage 1 arm should be watched for rate-limit retries, which the collector logs.

Two costs of this route are specific to it. The Batch API is not available, so Stage 2's independent prompts would run one at a time. And each call carries Claude Code's extra tokens, which is 26% of the mean cascade prompt.

## Open points

- **Thinking in Stage 1.** The pre-registration says "thinking at the API default". Through Claude Code, thinking is on. This must be fixed before Stage 1's first run: either accept thinking on and say so, or turn it off (`MAX_THINKING_TOKENS=0`) and check that against an API call. It changes the cost by a third and may change herding.
- **Whether results through Claude Code count as replications.** The extra prompt text and the tool-shaped reply schema mean no arm is the paper's exact request. Analysis standard 4 (compare each replicated arm with the paper's figure, and investigate a gap over 10 points) is the check. The two probe chains were 90% wrong against the paper's 57% for Haiku with a board, which is within what two chains can show but worth watching.
- **Early-stopping rule in Stage 1.** The plan says to drop any arm "clearly worse than control" after 10 chains. In this harness the paper's Control is the no-board arm. Every board arm was worse than no board in the paper, so read literally, this rule would drop every arm. The shared-board arm is the likelier comparison. It must be settled before Stage 1's first run.
- **Spend approval.** The credentials question is settled by the subscription. Whether to proceed to the Stage 2 gate only, or through Stage 3, is still open.
