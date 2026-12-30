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
- More open-review papers, and whether a revised version answers what the run raised. Two papers with a revised version ran
  blind on 2026-12-28 (D15), plugin 0.102.0 in Codex. A8 (gene expression programs in long-lived mutants) is scored: its
  version 1 had already been revised after Review Commons, so only two referee points were open, both partly caught; its
  version 2 changes nothing the run alone raised (`docs/paper/benchmark/A8/`). A7 (mitochondrial DNA variants and telomere
  length, 21 referee points) is run and not scored: a safeguard stopped the scoring agent, and redoing it on Fable waits
  for Anton's go (asked in `human decisions`, 2026-12-28). Left: A7's score, and one or two papers whose version 1 no referee has
  seen before.
- More retracted papers, with reasons in images, data or an analysis the text does not show. Three are ready as
  blind texts, not yet run: B13 (brown fat in ageing; wrong source data), B11 (drought trends; an error in the code) and
  B24 (sarcoma proteomics; repeated images). They run after A7 and A8.
- Papers referees resisted that proved useful: the measure is fixed and five pairs are drawn
  (`docs/paper/benchmark/resisted.md`). Left: ten runs, for which Anton is asked first.
- The same runs on papers whose outcome the model surely knows.
- Use by authors outside the maintainers. It depends on others, so the ETA does not wait for it: with none by then, the
  paper states it as a limitation.

The ETA is an estimate, to be moved when the first of the new runs gives a rate.

## RM21 — what is left of a 25-hour improve run's defects

**State:** unattended
**Owner:** lead

From just-dna-lite/writer's retrospective of 2026-12-29 (message 656502388). Nine of its twelve items are in 0.104.0. Left:

1. `rounds.py open` does not cover a project that moves its files to the new round with `git mv` and then restores the old
   folder: `--restore-previous COMMIT`.
2. With a panel per journal, a seat's name takes the journal only as `custom:NAME`; `skeptic:nar` would keep the seat's own
   remit and prefix. It touches the seat names in `workspaces.py`, `check_findings.py` and the dashboard.
3. Antigravity's `agy` (Google) as a fourth CLI of `models.py`: it has `--mode accept-edits` and `--output-format
   stream-json`; headless it denies shell commands, so the brief must ask for file tools only. Needs a real seat to test.
