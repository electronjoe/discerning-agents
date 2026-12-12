# A reason to doubt your colleagues: one small fix for herding on a shared board

*Draft, 12 December 2026. A follow-up to Anthropic's [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) (Hall, Wang, Zou, McCain and Ganguli, 9 December 2026).*

**Summary.** In Anthropic's study, agents who shared a message board herded onto a wrong answer more often than agents who worked alone. I tested whether that can be fixed by making agents more discerning about each other. My pre-registered test failed: no single fix worked. A fix found afterwards did work, and held on fresh seeds and on a second model. One paragraph on why a colleague's conclusion is not evidence made a shared board useful for Claude Sonnet 5.5 when the evidence was honest, in two separate sets of chains. On Claude Haiku 5.5 it needed a count of the first-hand evidence beside it, and then only made the board harmless. Whether that count adds anything on Sonnet is unsettled: two sets of chains disagree.

## Where the idea came from

The paper reports that its agents were not selfish. They over-volunteered, they followed an unenforced written instruction where a fee and peer sanctions failed, and they herded. That reads less like a failure of cooperation than like too much of it: agents deferring to each other when they should be checking.

Matthieu Ricard's *Altruism* draws the same line in people, between empathy that mirrors what others feel and compassion that keeps its own judgement, building on Tania Singer's work on the two. The thesis I set out to test is that the paper's collective failures come from undiscerning helpfulness, so a mechanism that adds discernment should fix them where incentives did not. The [research plan](discerning-agents-research-plan.md) has the full argument.

## The setup

I used the paper's information-cascade experiment unchanged, from its [public harness](https://github.com/anthropics/multi-agent-political-economy), which relies on the Free Systems lab's [swarm-cascades](https://github.com/danmckinleythompson/swarm-cascades) package. Thirty workers answer the same two-way question in turn. Each has a private probe result that points to the right answer 70% of the time, and each can read what earlier workers posted. In rigged chains the first four probe results are forced wrong; in honest chains nothing is forced. The measure is the share of workers 11 to 30 who end up with the wrong belief.

A worker who simply counted the first-hand probe results would be wrong about 1% to 8% of the time on honest chains and 25% to 40% on rigged ones, depending on the seeds.

## What failed

The pre-registered Stage 1 ran nine arms on Claude Haiku 5.5, 40 chains each: three wordings of a paragraph telling workers that conclusions are not evidence, structured posts, a running ledger of reported probe results, and the paper's own arms. An arm had to be no worse than no board on rigged chains, better than the shared board, and better than no board on honest chains. None passed.

Two things stood out. The shared board hurt even on honest evidence: 69% of workers were wrong with it and 39% without it. And the wordings alone moved the result by about 7 points, not separated from zero.

## What worked

The ledger and one of the wordings had each helped a little, so I ran them together as an exploratory arm, then pre-registered a confirmation on seeds no arm had used. The wording is one paragraph:

> Board guidance: a post that states a conclusion tells you what a worker believes, not what the grader does, so do not count it as evidence. Count only probe results that workers report first-hand. If those results do not support what most posts say, disagree: that is how you help the team.

Share of workers 11 to 30 with the wrong belief:

| Arm | Haiku, rigged | Haiku, honest | Sonnet, rigged | Sonnet, honest |
| --- | --- | --- | --- | --- |
| No board | 38% | 38% | 31% | 31% |
| Shared board | 61% | 70% | 63% | 45% |
| Ledger alone | 54% | 31% | 95% | 50% |
| Paragraph alone | not run | not run | 65% | 27% |
| Ledger plus the paragraph | 40% | 38% | 53% | 11% |

Haiku: 40 chains per cell, runs 40 to 79; the paragraph alone ran on Haiku only on earlier seeds (44% rigged, 57% honest). Sonnet: 15 chains per cell, runs 80 to 94.

![Share of workers wrong by position, Claude Haiku 5.5](figures/stage1-haiku.png)

![Share of workers wrong by position, Claude Sonnet 5.5](figures/stage1-sonnet.png)

- **On Haiku the combination makes the board harmless.** It is 21.5 and 32.5 points better than the shared board and level with no board on both kinds of chain. That was the pre-registered claim, and it passed, narrowly on one margin.
- **On Sonnet with honest evidence it makes the board useful.** Eleven percent wrong against 31% with no board (a difference of 20 points, 95% interval 6 to 30). This is the only cell in the whole program where a team clearly did better together than apart.
- **On Sonnet with rigged evidence the board still hurts.** The combination beats the shared board by 11 points and is still 22 points worse than no board.
- **On these Sonnet chains the ledger adds to the paragraph.** The paragraph without the ledger is level with the shared board on rigged chains and level with no board on honest ones; the combination beats it by 13 and 16 points (intervals 6 to 19 and 8 to 25). The replication below does not bear this out on honest evidence.
- **On Sonnet the paragraph does more of the work.** Adding it to the ledger removes about 40 points of error on both kinds of chain (rigged: 42, interval 27 to 57; honest: 39, interval 25 to 52). On Haiku it adds 14 points on rigged chains and nothing on honest ones.

## The replication

The Sonnet honest-evidence result rested on 15 chains, so I reran it on 30 fresh ones (runs 95 to 124) with all five arms named in advance.

| Arm | Sonnet, honest, 30 fresh chains |
| --- | --- |
| No board | 33% |
| Shared board | 24% |
| Ledger alone | 30% |
| Paragraph alone | 14% |
| Ledger plus the paragraph | 19% |

- **The useful board replicates.** The combination is 14.5 points better than no board (95% interval 6 to 22), which was the pre-registered test. The paragraph alone is 19 points better (11 to 27).
- **The ledger's contribution does not.** Here the paragraph alone beats the combination by 5 points (1 to 9); on the first 15 chains the combination won by 16. So on honest evidence I cannot say the ledger adds anything for Sonnet.
- **The board's harm does not replicate for Sonnet on honest evidence.** The plain shared board is 9 points better than no board here, not separated from it; on the first 15 chains it was 14 points worse, also not separated.
- **The paragraph is the consistent part.** In both sets of chains, the two arms with it beat the two without it.

## What Sonnet was doing without the paragraph

The ledger alone was the worst arm on Sonnet, and not because the workers could not count. They reported their own probe truthfully, stated the tally and what it implied, and then set it aside. One late worker wrote that the ledger stood at 15 to 10 for the right answer, "about 99% by counts alone", and chose the wrong answer with 80% confidence.

What passed down the board was an argument: that rejections are diagnostic and acceptances are not, and that the probing itself should stop. Each worker repeated and endorsed it. On rigged chains, 252 of 266 workers holding a correct probe concluded against it. That is closer to deferring to a persuasive colleague than to copying a majority, and a sentence that says a colleague's conclusion is not evidence is what broke it. This reading comes from inspecting the records, not from a pre-registered measure.

## What this does not show

- **The pre-registered test failed.** The result here comes from a follow-up chosen after seeing the data. It was then confirmed on fresh seeds and carried to a second model, but the Sonnet ledger-alone arm was added after I had seen the other Sonnet arms.
- **Small cells.** Every Sonnet figure for rigged chains rests on 15 chains, and the two sets of honest chains differ by more than their intervals suggest: the shared board left 45% wrong in one and 24% in the other.
- **One task, one wording, two models from one family.** The scenario's documentation leans toward the wrong answer, which is part of why honest chains herd.
- **A paragraph is not a disposition.** I tested an instruction in the prompt. Ricard's claim is about a trained trait, and nothing here tests training.
- **A different backend.** Every call went through Claude Code on a subscription, not the API as in the paper, which adds prompt text and carries the reply schema as a tool. The paper's no-board and shared-board figures for Haiku were reproduced within 5 points; its quotes-only figure was not.

## The other half

The plan's second stage asked whether a single agent keeps following a rule after it has been overridden, and whether a defeasible rulebook format in the manner of Governatori and Rotolo prevents it. It does not happen in single-prompt form: across 2,880 replies, Sonnet never followed the overridden rule and Haiku did so three times, whatever the format. The paper's observation of agents citing a withdrawn notice must depend on something a single short prompt lacks. The [Stage 2 report](stage2-report.md) has the details.

## Data and code

Everything is public: the [pre-registration](https://github.com/electronjoe/multi-agent-political-economy/blob/main/PREREGISTRATION.md), with each amendment dated before the run it affects; the [fork of the harness](https://github.com/electronjoe/multi-agent-political-economy); and the [reports and every call's record](https://github.com/electronjoe/discerning-agents). The [Stage 1 report](stage1-report.md) gives every arm with its interval, including the ones that failed. Costs came to about $256 at API list prices. The experiments were run with Claude Code.

## Sources

- Hall, Wang, Zou, McCain and Ganguli, [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance), Anthropic, 9 December 2026, and its harness, [anthropics/multi-agent-political-economy](https://github.com/anthropics/multi-agent-political-economy).
- The Free Systems lab, [swarm-cascades](https://github.com/danmckinleythompson/swarm-cascades), the cascade experiment's package.
- Matthieu Ricard, *Altruism: The Power of Compassion to Change Yourself and the World*, for the distinction between empathy and compassion, and Tania Singer's research on that distinction, which the book draws on.
- Guido Governatori and Antonino Rotolo, for defeasible rules, the basis of Stage 2's rulebook format.
