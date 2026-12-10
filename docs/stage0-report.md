# Stage 0 report: setup and cost probe

10 December 2026 · Status: **partly complete**. The free steps (1 to 4, and 7) are done. The paid probe (5) and the budget update (6) are waiting for API credentials.

## Gate

| Go if | Result |
| --- | --- |
| Scripted runs pass | **Passed.** All five experiments ran end to end with scripted agents, at no cost. |
| A 2-run probe gives tokens per call | **Not yet run.** No API credentials were available on the machine. The probe is one command (below). |

The stop condition (the harness cannot be made to run in two working days) was not met: the harness ran on the first day.

## Steps

| # | Step | Status |
| --- | --- | --- |
| 1 | Fork the harness and record the commit | Done: [electronjoe/multi-agent-political-economy](https://github.com/electronjoe/multi-agent-political-economy), forked from upstream `29170f7`. The Stage 0 work is commit `7e1f9a5`. |
| 2 | Clone swarm-cascades at `60f6287` and set `FS_THEIR_CODE` | Done. The harness's sha256 check of the lab's `code/` folder passes. `scripts/fetch_swarm_cascades.sh` repeats the step. |
| 3 | Run every experiment once with scripted agents | Done (table below) |
| 4 | Add the spend counter | Done (below) |
| 5 | Probe real cost on Haiku 5.5 | **Waiting for credentials** |
| 6 | Replace the budget assumptions and resize Stage 3 | **Waiting for step 5** |
| 7 | Commit metrics, arms and stop conditions to the fork | Done: [PREREGISTRATION.md](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md), with one open point (below) |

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

## What is known before the probe

The cascade prompts are built by the lab's code, not the model, so their fixed part can be measured without calling a model. The system and user prompts come to about 2,000 characters with no board, or roughly 500 to 700 tokens. With a board, every earlier post is appended, so the prompt at position 30 adds 29 model-written posts. The plan assumes at most 3,000 input tokens per cascade call, which leaves about 80 tokens per post. Only the probe can show whether Haiku's posts fit.

The rulebook experiment allows replies of up to 32,000 tokens, thinking included, and each agent's conversation grows over the days. Its cost per action is the larger unknown. The $2 cap protects against it: at worst, the run stops part way through the team and reports what it spent.

## Running the probe

Make credentials available (`ant auth login`, or export `ANTHROPIC_API_KEY`). Then, from the fork's root:

```
. env/bin/activate
export FS_THEIR_CODE=/path/to/swarm-cascades/code
scripts/stage0_probe.sh
```

This runs two baseline cascade chains (60 calls) and one three-day plain rulebook team on trial seed 900 (135 actions), all on Claude Haiku 5.5 and held to $2 by one ledger. It ends by printing tokens and dollars per call for each. Those figures replace the planning assumptions in the plan's budget table (step 6), and set Stage 3's size.

## Open points

- **Credentials and spend approval.** Two of the plan's four pre-Stage 0 decisions block step 5: who holds the API key and sets its monthly limit, and whether spend is approved to the Stage 2 gate ($57) or the full $257.
- **Early-stopping rule in Stage 1.** The plan says to drop any arm "clearly worse than control" after 10 chains. In this harness the paper's Control is the no-board arm. Every board arm was worse than no board in the paper, so read literally, this rule would drop every arm. The pre-registration flags this point, and it must be settled before Stage 1's first paid run. The shared-board arm is the likelier comparison.
