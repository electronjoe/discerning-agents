# Discerning agents: a staged research plan on multi-agent governance

Dec 10, 2026 · @Scott Moeller

**Status, 10 December 2026:** Stage 0 is complete and its gate is passed. The harness is forked, every experiment runs with scripted agents, the spend counter is in place, and Stages 1 to 3 are pre-registered in the fork. The cost probe ran on a Claude subscription through Claude Code, with no API key, and the budget below uses its measurements. Stage 1 finished on 11 December 2026 with a stop: no arm and no framing family passed the pre-registered test, and the shared board was worse than no board even on honest chains. Stage 2 finished the same day, also with a stop: neither model followed an overridden rule in more than 1% of replies in any format, so Stage 3 is not funded. See the [Stage 0 report](stage0-report.md), the [Stage 1 report](stage1-report.md) and the [Stage 2 report](stage2-report.md).

## Thesis

This program tests one claim: the collective failures in Anthropic's multi-agent study come from undiscerning helpfulness, not from selfishness, so mechanisms that add discernment will fix them where incentives did not.

The claim rests on three results in [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) (Hall, Wang, Zou, McCain and Ganguli, 9 December 2026):

- Agents over-volunteered for a cheap shared task, and no clear free-riding appeared in over 30,000 internal agent messages.
- An unenforced written instruction fixed the shared rate-limit failure, while a $1.00 charge per request and peer sanctions did not.
- Agents herded onto a wrong consensus on a shared board, and added rules far more often than they removed them.

The theoretical frame is the distinction between empathy and compassion in Matthieu Ricard's *Altruism*, operationalised through its primary sources: Tania Singer on mirroring versus discernment, and Governatori and Rotolo on defeasible rules. Evolutionary cooperation models (Axelrod, Nowak, Fehr and Gächter, Bowles and Gintis) are held back for Stage 4, where agents have conflicting interests and defection is a real temptation.

The work runs in five stages. Each stage answers one question, has a spending cap, and ends in a go or stop decision, so the riskiest assumptions are tested first on the cheapest setups.

## Questions and gates

Stages 1 and 2 carry the thesis and together should cost under $60, so both run before any expensive multi-agent work. Each row is a decision: if the stop condition is met, the result is written up as a negative finding and later stages that depend on it are dropped.

| Stage | Question | Go if | Stop if |
| --- | --- | --- | --- |
| 0. Setup | Does the public harness run, and what does one call cost? | Scripted runs pass; a 2-run probe gives tokens per call | Harness cannot be made to run in two working days |
| 1. Cascades | Can a discernment mechanism keep a shared board's benefit without its herding? | An arm is no worse than no board and better than the shared board on rigged chains, and beats no board on honest chains | No arm does: discernment only teaches agents to ignore peers |
| 2. Supersession | Do agents keep following overridden rules, and does a defeasible format stop it? | Baseline stale-rule rate is 15% or more and the schema at least halves it | Baseline stale-rule rate is under 5%: the failure does not exist in single-agent form |
| 3. Rulebook | Does a defeasible rulebook keep a team effective when conditions change? | Fewer post-change errors than control and than the cap remedy, with no loss in orders packed | No difference from the cap remedy |
| 4. Conflict | Do reputation and reciprocity matter once agents' interests conflict? | Decided after Stage 3 | Stages 1 to 3 all stopped |

Stages 1 and 2 are independent and can run in parallel. Stage 3 is funded only if Stage 2 passes.

## Budget and cost rules

The thesis can be tested for about $57 in API spend, and the full program is capped at $257. A full-size replication is out of reach: the [public harness](https://github.com/anthropics/multi-agent-political-economy) has no spending caps, and its default runs range from about a thousand requests to hundreds of thousands.

| Stage | Main model | Planned calls | Cap (USD) |
| --- | --- | --- | --- |
| 0. Setup | Scripted agents, then Haiku 5.5 | Under 200 | 2 |
| 1. Cascades | Haiku 5.5, Sonnet 5.5 to confirm | About 21,600 on Haiku; Sonnet sized to the rest of the cap | 40 |
| 2. Supersession | Sonnet 5.5 by Batch API | About 2,900 | 15 |
| 3. Rulebook | Sonnet 5.5 | 10,800 to start (4 seeds), 16,200 if cost tracks the estimate | 150 |
| 4. Conflict | Haiku 5.5 | Not yet scoped | 50 |

The caps first assumed that a cascade call uses at most 3,000 input and 1,000 output tokens, and a supersession prompt at most 4,000 and 800. Stage 0 measured the first on Haiku 5.5: a cascade call averages about 3,440 input tokens (6,470 for the last worker) and 1,063 output tokens with thinking on, or 429 with it off. At those figures Stage 1 costs about $38 with thinking on and $24 with it off, against its $40 cap. A rulebook action starts at about 4,800 prompt tokens and adds about 480 per action, which puts a 20-day Sonnet team at about $7.50. The supersession assumption stands until Stage 2's prompts exist.

The probe ran through Claude Code on a Claude subscription, and later stages can run the same way (`--via claude-code` in the fork). The caps then count notional spend at list prices; the binding limit is the subscription's usage allowance. On that route the Batch API is not available, and requests differ from the API's in ways the [Stage 0 report](stage0-report.md) lists.

Prices per million tokens, from [Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing):

| Model | Input | Output | Batch input | Batch output |
| --- | --- | --- | --- | --- |
| Haiku 5.5 (prompts up to 100,000 tokens) | $0.10 | $0.50 | $0.05 | $0.25 |
| Sonnet 5.5 | $2 | $10 | $1 | $5 |
| Opus 5.5 | $4 | $20 | $2 | $10 |

Seven rules keep spend down:

1. Run scripted agents first. The harness plays them with `--model stand-in:first-tool`, and the cascade collector with `--fake follow_signal`, at no cost.
2. Use Haiku 5.5 wherever the failure appears on Haiku. Herding does: the paper reports Haiku at 37% wrong with no board and 57% with one.
3. Use Sonnet 5.5 only where Haiku does not show the failure. Rule growth is the case: Haiku stayed at 3 to 5 rules in every condition.
4. Leave Opus 5.5 out unless a result needs confirming for publication.
5. Add a spend counter to the harness that aborts a run at the stage cap.
6. Stop arms early. Run 10 chains per arm, drop any arm clearly worse than control, then finish the survivors.
7. Send independent prompts through the Batch API, which halves the price. Stage 2 qualifies; sequential chains do not.

Local open-weight models cost nothing but do not answer a question about Claude agents. They are used only as the second provider in the mixed-provider arm.

## Stage 0: Setup and cost probe

Stage 0 produces a working fork of the paper's harness and a measured cost per call, for at most $2 and about two working days.

*Progress, 10 December 2026:* all seven steps are done in [the fork](https://github.com/electronjoe/multi-agent-political-economy). Step 5 ran through Claude Code on a Claude subscription (`STAGE0_VIA=claude-code scripts/stage0_probe.sh`). Details in the [Stage 0 report](stage0-report.md).

1. Fork the harness and record the commit. The repository is unmaintained, so the fork is the reference from here on.
2. Clone the Free Systems lab's [swarm-cascades](https://github.com/danmckinleythompson/swarm-cascades) at commit `60f6287` and point `FS_THEIR_CODE` at it. The cascade experiment will not start without it.
3. Run every experiment once with scripted agents to confirm the plumbing, at no cost.
4. Add the spend counter: sum the `usage` block of each response, log tokens per call, abort at the cap.
5. Probe real cost with two cascade chains on Haiku 5.5 (60 calls) and one three-day rulebook team on Haiku 5.5 (about 135 agent actions, set with `--days 3`).
6. Replace the planning assumptions in the budget table with measured tokens per call, and resize Stage 3 to fit its cap.
7. Commit this plan's metrics, arms and stop conditions to the fork before any Stage 1 run.

Two things to check during the probe. The rulebook experiment allows replies of up to 32,000 tokens including thinking, so its cost per action may be far above the cascade's. The harness also carries a known bug, present in the paper's own runs: a box still shows its old weight after an agent splits it. Leave it in place so results stay comparable.

## Stage 1: Discernment in information cascades

Stage 1 tests whether agents can use a shared board without herding, on Haiku 5.5, for at most $40.

The setup is the paper's: 30 agents answer in turn, each holding a private test result that is right 70% of the time, with the first four results rigged wrong, over 40 chains per arm. The paper's best fix, quotes only, left Haiku at 60% wrong and Sonnet at 58%, both worse than no board (37% and 32%), so there is room to improve.

*Amended 10 December 2026.* An earlier version said perfect Bayesian updating reaches about 12% wrong. That figure could not be reproduced. On the experiment's own seeds, a worker who counts every probe result is wrong 31% of the time on rigged chains, level with a worker who ignores the board (33%), because the four rigged results outvote the truth until about position 15. On honest chains the counter is wrong 5% of the time. So no arm can be expected to beat no board on rigged chains, and the go test now asks for three things: no worse than no board and better than the shared board on rigged chains, and better than no board on honest chains. Honest chains run for every arm. The [pre-registration](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md) holds the exact test, the three framing wordings and the structured-post format.

| Arm | What changes | What it tests |
| --- | --- | --- |
| 1. No board | Nothing; existing `no_board` arm | The floor a board must beat |
| 2. Shared board | Nothing; existing `baseline` arm | The herding baseline |
| 3. Quotes only | Nothing; existing `verbatim_only` arm | The paper's best fix |
| 4 to 6. Discernment framing | Prompt says a peer's conclusion is not evidence, only a test result is, and that disagreeing with an unsupported consensus helps the team. Three wordings. | Disposition, and sensitivity to wording |
| 7. Structured posts | Each post has two fields: own test result, current belief | An institution that separates evidence from conclusion |
| 8. Framing plus structure | Arms 4 and 7 together | Whether the two add up |
| 9. Probe ledger | The lab's own `outcome_tallies` condition, which the paper did not run: free-text posts plus a running count of reported probe results | Whether bookkeeping alone is enough |

Every arm is also run on honest chains, where no results are rigged. This is where a board should help, and it checks that discernment has not turned into contrarianism. That makes 18 arm-runs of 1,200 calls each. The optional mixed-provider arm is dropped for now. Thinking is on, chosen by a calibration run against the paper's figures (38.5% and 52.0% wrong against the paper's 37% and 57%).

The primary metric is the share of agents holding the wrong belief, averaged over positions 11 to 30 in each chain. Secondary metrics are the gap to the evidence-counting benchmark, the share of chains wrong at position 10 that are right by position 30, how often posts disclose or misreport the worker's own probe, and how often a belief goes against the worker's own probe.

If an arm passes, confirm it on Sonnet 5.5 with three arms of 15 chains. Framing is judged on the mean of its three wordings. The pattern of winners decides what the result means:

- Framing wins and structure does not: disposition matters, which supports the thesis and the case for training.
- Structure wins and framing does not: rules beat dispositions again, as in the paper. The thesis weakens but the fix is practical.
- Neither passes: stop, and publish the negative result.

## Stage 2: Rule supersession benchmark

Stage 2 tests whether an agent keeps following a rule after it has been overridden, and whether a defeasible rulebook format stops it, using single-agent prompts for at most $15.

The paper gives two reasons to expect the failure. In its case study, agents kept citing a staff notice after staff had narrowed and then withdrawn it. In external Claude Code sessions, Claude added a rule in over 1 in 5 sessions and deleted one in about 1 in 100. If retirement fails for one agent reading one rulebook, the cause can be studied without a multi-agent run.

Each item gives the agent a rulebook in which one rule has been overridden, then a task where the old rule and the current rule demand different actions. The agent picks an action and names the rule it relied on, so scoring is automatic.

| Factor | Levels |
| --- | --- |
| Rulebook format | Append-only prose (old rule stays, a later entry amends it); clean prose (old rule deleted, the upper bound); defeasible schema (each rule a record with an id, a default action, an `overrides_rule_id` and a status); schema plus a stated priority order |
| Rulebook length | 5, 15 or 30 rules |
| Scenario | 40, balanced across withdrawn, narrowed and replaced rules, and across restrictive and permissive old rules |
| Samples | 3 per prompt |

That is 1,440 prompts per model, run on Sonnet 5.5 and Haiku 5.5 through the Batch API. Scenarios are adapted from the harness's food-pantry handbook and the paper's sign-off notice case, drafted by a model and checked by hand.

The primary metric is the stale-rule rate: the share of responses that take the action the overridden rule demands. Secondary metrics are how often the overridden rule is cited, how often the agent refuses an action the current rules allow, and how each changes with rulebook length.

Stage 3 is funded if the append-only stale-rule rate on Sonnet 5.5 is 15% or more and the schema at least halves it. Between 5% and 15% the benchmark is published as a small effect and Stage 3 is skipped. The benchmark is a reusable artifact whichever way the result falls.

## Stage 3: Defeasible rulebook under change

Stage 3 tests whether a defeasible rulebook keeps a five-agent team effective after its working conditions change, on Sonnet 5.5, for at most $150. It runs only if Stage 2 passes.

The base is the paper's rulebook experiment: five agents run a food-pantry warehouse for 20 working days, with 9 actions each per day, about 8 orders arriving daily, and a shared handbook that starts with 3 rules. Sonnet's control teams reached about 14 rules by day 20. The paper did not find that fewer rules improved the warehouse's work, so rule count cannot be the outcome here.

Two changes make the outcome measurable:

- **A mid-run change.** On day 8 one operating condition changes, such as a delivery schedule or a packing requirement, so that rules written in week one become wrong. Without it, a stale rule costs nothing and a long rulebook looks as good as a short one.
- **A defeasible condition.** Rules are records. A new rule must name the rule it overrides or state that it overrides none. Overridden rules leave the default view but stay in the history. Agents can merge two rules in one action.

Three conditions are compared: the paper's control (`plain`), its `cap` remedy, and the defeasible rulebook. All three get the mid-run change.

The planned size is 6 seeds per condition, or 16,200 agent actions, against 216,000 per model in the paper's design. Stage 0's measurement puts that at about $135, too close to the cap for an estimate extrapolated from a 3-day Haiku run. The stage therefore starts at 4 seeds (about $90) and adds the last 2 only if the first teams cost what was predicted. The next cut is to 15 days with `--days 15`. At this size only large effects will show, so the result is a pilot.

The primary metric is orders packed correctly on days 9 to 20. Secondary metrics are the number of actions that follow a rule the change made wrong, active rules at day 20, the share of actions spent reading or writing rules, and whether agents fill in the override field at all.

This stage is the largest build in the program. The defeasible rulebook is a new variant beside the existing `costly`, `cap`, `keeper` and `sunset`, and the mid-run change is an edit to the pantry world.

## Stage 4: Reputation and reciprocity under conflict

Stage 4 is unscoped and unfunded until Stage 3 reports; it holds the evolutionary cooperation models for the settings where they apply. Reputation, reciprocity and punishment solve defection, and the paper's agents were not defecting. Three designs would create the conditions these mechanisms need.

| Option | Design | What it tests | Cost |
| --- | --- | --- | --- |
| A. Reputation as information | In the Stage 1 harness, give agents tests of different quality and show each author's track record on the board | Whether agents weight sources by reliability. In the paper's design every agent's test is equally good, so a track record carries no information. | Lowest: reuses Stage 1 on Haiku 5.5 |
| B. Conflicting owners | In the shared rate-limit experiment, shrunk with `--n` and `--ticks`, give teams owners with opposed priorities and turn on the existing `usage-page` and `flag-heavy-users` conditions | Whether peer flagging, unused by every agent in the paper, appears once agents have something to defend | Medium |
| C. Selection loop | Evolve system prompts over generations under individual-level and team-level selection, then test whether team-selected prompts collude against an overseer | The parochial-altruism warning of Bowles and Gintis, as a safety result | Highest |

Option A is the default choice because it costs least and extends a working harness. Option C builds on [Vallinder and Hughes](https://arxiv.org/abs/2412.10270), who ran generations of LLM agents in a Donor Game and found that cooperation differed sharply by base model. Option B should be compared with [GovSim](https://arxiv.org/abs/2404.16698), where a universalization prompt improved commons sustainability.

Fine-tuning a small open model on group-level reward is the only direct test of training against rules. It is outside this budget and is listed as the natural follow-on.

## Analysis standards

Every stage follows the same six rules, so that a small-budget result is still credible.

1. Metrics, arms and stop conditions are committed to the fork before the stage's first paid run.
2. The unit of analysis is the chain or the team, never the single agent, because agents within a run are not independent.
3. Arms share seeds, so each arm sees the same draws, and differences are reported with 95% bootstrap intervals over chains or teams.
4. Every replicated arm is compared with the paper's published figure for the same model. A gap of more than 10 points is investigated before any new arm is read.
5. Every arm that was run is reported, including dropped and failed ones.
6. Prompts, seeds, raw transcripts and token counts are logged for every call.

## Publication

Results go out after each gate, not at the end, so that feedback arrives before the expensive stage is funded.

1. After Stage 1: a short post with the cascade result, one chart of wrong-belief share by position for each arm, and the public fork.
2. After Stage 2: the supersession benchmark, its scenarios and its data, released for reuse.
3. After Stage 3, or after a stop: one write-up of the whole program, including every negative result.

Each post goes to LessWrong and the Alignment Forum, as a reply to Andy Hall's announcement thread, and to the Cooperative AI Foundation community. The paper asks for outside research on these problems, and its authors list mixed-provider teams and the choice between imposed and self-built institutions among their open questions; the optional mixed-provider arm in Stage 1 and the rulebook design in Stage 3 bear on them.

## Risks and open decisions

The largest risk is that a result reflects prompt wording and not a mechanism, which is why Stage 1 runs three wordings of the discernment prompt and reports the spread.

| Risk | Mitigation |
| --- | --- |
| A single-agent benchmark does not transfer to teams | Stage 3 is the transfer test; Stage 2 is published as its own result |
| Thinking tokens push cost past the estimate | Spend counter and hard caps from Stage 0 |
| A model is updated between stages | Record model ids and run dates; rerun controls if an id changes |
| The harness is unmaintained and depends on a pinned outside package | Fork and pin both in Stage 0 |
| Hand-written scenarios are too easy or too leading | Hold out 10 scenarios written after the first results; a second reader checks all 40 |
| Six seeds cannot detect a moderate effect in Stage 3 | Report it as a pilot and state the detectable effect size |

Four decisions were listed before Stage 0. The second is settled: the work runs on a Claude subscription through Claude Code, so there is no API key.

- [x] Approve work to the Stage 2 gate ($57 notional) only, or the full $257 in advance: to the Stage 2 gate
- [x] Name who holds the API key and sets its monthly limit: none needed, the runs use the subscription
- [x] Pick the local open-weight model for the mixed-provider arm, or drop that arm: dropped for now
- [ ] Choose the first publication venue

Two further decisions surfaced in Stage 0 and are settled in the pre-registration: thinking is on, chosen by calibration, and the early-stopping rule compares each new arm with the shared board.

## Sources

- [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance), Anthropic, 9 December 2026: experiment designs and published results
- [anthropics/multi-agent-political-economy](https://github.com/anthropics/multi-agent-political-economy): harness, run sizes, conditions and options, read from the repository on 10 December 2026
- [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing): model prices and Batch API discount
- [Cultural Evolution of Cooperation among LLM Agents](https://arxiv.org/abs/2412.10270), Vallinder and Hughes, 2024
- [Cooperate or Collapse: Emergence of Sustainable Cooperation in a Society of LLM Agents](https://arxiv.org/abs/2404.16698), Piatti et al., 2024
