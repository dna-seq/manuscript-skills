# A second opinion: Codex gpt-6.3-astra on the argument map

Asked on 2026-12-11 at the maintainer's request, read-only, with the brief below and none of our conclusion.

## The brief

You are reviewing one skill of the manuscript-skills plugin (this repository) for its maintainer, who asked for your independent opinion.

The skill: skills/manuscript-argument-map (SKILL.md, references/method.md, scripts/argmap.py). It maps a manuscript's argument as a graph of quoted nodes and flags structural problems as findings, as an optional stage beside the integrity check and a simulated referee panel.

Evidence to read, and verify against the files they cite where you can:
- docs/argument-map-experiment.md (a first experiment on four papers)
- docs/paper/benchmark/maps-085/score.md (blind maps on eight published papers, scored against real referee reports or retraction notices)
- docs/paper/benchmark/maps-085/overlap.md (how its findings overlap the other stages')
- docs/paper/benchmark/maps-085/graph-review.md (whether the graph is readable)
- docs/paper/benchmark/maps-085/retro/ (where runs struggled)
- each paper's own score of the other stages: docs/paper/benchmark/*/score.md

Answer, in at most 500 words, plain prose:
1. Is the skill useful enough to keep? Choose one: keep as a default stage, keep as an optional stage, keep only the graph (no findings), or remove it. Say why, with the numbers that decide it.
2. What does the evidence not show that would change your answer (sample size, who scored, noise, cost)?
3. The one change most likely to make it earn its place, if any.

Be critical: if the evidence is weak, say so. Read only; change no file.

## Its answer

**Keep it as an optional stage.** I would ask for it when revising a paper’s argument, but would leave it out of a routine review.

The first experiment passed its stated test, with five additional referee matches and 35% noise. Four of those five points had already been caught partly, and the stronger A1 panel subsequently caught all three of A1’s contributions.

The eight-paper benchmark is more telling. Of 26 referee points or retraction reasons the other stages missed or caught partly, the map added **zero full catches and two partial ones**. Even those are generous. On A3 it questioned an unsupported assertion about 3D methods without identifying the distinction the referee wanted. On A4 it questioned a causal attribution without identifying the specific confound.

Of 158 findings, 76 repeated another stage, 26 complemented one, and 42 were noise. Eleven were judged correct and raised by nobody else, all minor. I would question even that count. A3’s AM-18 treats a competitor scoring higher as evidence against Penumbria performing well. Both can be true.

The graph earns the skill another chance. Following a headline claim down to its evidence and back to the paper’s own caveats is useful during revision. The redesigned dashboard makes this plausible, although A4’s default view still spans 3,120 pixels and has 18 links passing through boxes.

**What remains unproven.** Eight papers provide little independent evidence. Three retracted papers left nothing for the map to catch, and A3 accounts for 15 of the 26 opportunities. One agent scored everything knowing the answers. The builders were blind, the judge was not. I reproduced the reduction from 158 findings to 120 with the current checker, but 133 flags remain before grouping. The fixes were developed on these same papers. Their precision on fresh manuscripts is unknown.

Building each map took roughly three to eight reported minutes. Token costs, adjudication time and whether authors actually make better revisions remain unmeasured. I would want an independently scored comparison on fresh papers, including author time, before making it default.

**The one change I would make** is to require a second reading of the manuscript before promoting a structural flag to a finding. Have that reader identify the precise claim, quote the evidence or caveat that undermines it, check for an answer elsewhere, and explain what the author should change. Leave everything that fails this test visible on the graph alone. The most promising contribution is showing authors where their own evidence limits their conclusions. That deserves a much higher bar than detecting a missing graph edge.