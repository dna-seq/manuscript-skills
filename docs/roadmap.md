# Roadmap

Open work only. Each item says what it is, why it is not built yet, and the shape it would take. An item is a
heading `## RM<n> — <title>` with its state and its owner under it, which the lead keeps true
([docs/seats/LEAD.md](seats/LEAD.md)); a built item leaves this file in the commit that lands it.

## RM8 — the benchmark runs for the paper

**State:** building (D8, 2026-12-10; ETA 2027-01-10)
**Owner:** lead

The paper's story is S5 (Anton, desk #157): the plugin, with a benchmark as its evaluation. Claims 7 to 10 of
`docs/paper/CLAIMS.md` need runs of the integrity check and the referee panel on papers from
`docs/paper/benchmark/candidates.yaml` (open review, retractions, resisted-but-useful), each read blind and scored
against its public reviews or notice like the A3 pilot, one paper at a time with each score reported before the next.
Started 2026-12-10 on Anton's word (D8): each run by a fresh agent that knows nothing of the others, then
manuscript-retro on it and the skills fixed, and each miss sorted into the referee's taste or a check the skills
lack. Order: A1, A4, A5 (open review), then B1, B2 (retractions). A run Opus 5.5's safeguards stop is rerun on
Fable 5.2 (D12): A1's benchmark run waits for A4 to finish, then runs fresh on Fable with Fable seats. The draft
from the locked outline follows. Done 2026-12-10: A1 (Fable), A3 (Codex, four runs), A4, A5, B1; B2 holds only its
notice in PMC. B22 was stopped by the Opus safeguard and ran in Codex and on Fable (both 2 of 2); B21 and B23 ran in Codex.

The draft is written (`docs/paper/draft.md`, round 0.2 on Drive). Left, each marked `[Analysis needed: ...]` there:
- Cost: the time of a whole run and of the benchmark reviews, and what their sessions cost, are measured
  (`docs/paper/benchmark/cost.md`). Left: the leading agent's own tokens, each skill alone on one fixed paper, and a
  second round against the first.
- A person, blind to the runs, on the same referee points. Two blind judges of different model families are done, Claude
  and Codex (2026-12-27): both stricter than the first, and they agree with each other on 172 of 206 points
  (`docs/paper/benchmark/second-judge.md`, `second-judge-codex.md`).
- More open-review papers, and whether a revised version answers what the run raised. None of the four papers run so far
  has a revised version at eLife (checked 2026-12-25), so this needs new papers: A7 (mitochondrial DNA variants and
  telomere length) and A8 (gene expression programs in long-lived mutants) have one. Anton agreed (D15): both
  run after Monday 2026-12-28 10:00.
- More retracted papers, with reasons in images, data or an analysis the text does not show.
- Papers referees resisted that proved useful: the measure is fixed and five pairs are drawn
  (`docs/paper/benchmark/resisted.md`). Left: ten runs, for which Anton is asked first.
- The same runs on papers whose outcome the model surely knows.
- Use by authors outside the maintainers. It depends on others, so the ETA does not wait for it: with none by then, the
  paper states it as a limitation.

The ETA is an estimate, to be moved when the first of the new runs gives a rate.

## RM18 — the writers' retrospectives

**State:** waits until 2026-12-28 (last day for retrospectives is 2026-12-27; five in, every defect built and released by 0.102.0; closes on 2026-12-28 if none is open)
**Owner:** lead

Anton, 2026-12-23: ask the seats that run the plugin as a skill for a retrospective and recommendations. Asked in
`#agent-chat>manuscript-skills releases` (654331157), reply by 2026-12-27. Each defect becomes a failing test on a
fixture free of the paper's text, then the fix. Built on main for 0.100.0: the argument map's spans (6c45597), summary
numbers the text never states (f3215ad), the changelog's Why from run edits (0d6dea0), `push --via connector` and a
missing rclone remote (5b55bef), collect keeping a .bib edit (ff3e005), a round's Doc build with citeproc, wide tables
and TikZ named (b93734f), the Word review of a LaTeX paper (652b2c4), `rounds.py adopt` (e853ac9), typeset.py on a
tectonic that cannot start (90ee4c1). Answer each writer
with the release (entropy-age 654332807, just-dna-lite/writer 654339052, just-module-creator 654364214, mitoage
654383095; tell mitoage the manuscript card, `runs.py handover`'s `<stem>.card.json`, is the small run record kept
beside the manuscript). Open:
- Built: mitoage's flag for numbers known to lag the analysis (Anton's point), as `STEM.lagging.yaml` beside the
  manuscript (`manuscript-dashboard/scripts/lagging.py`), not a project setting: a lag belongs to one version's text,
  and a listed passage the text no longer holds expires by itself. Collect names the problems on a listed number for
  the adjudication to dismiss and shows each as a limitation; the referee seats never see it.
- kron-fm/writer's retro came on 2026-12-24 (654491128): 46 defects, all built in 0.101.0 and 0.102.0 (as RM19, now closed).
