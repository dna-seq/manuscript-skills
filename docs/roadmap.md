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

## RM20 — the defects of the first two 0.102.0 benchmark runs

**State:** unattended
**Owner:** lead

From the retrospectives of A7 and A8 (`docs/paper/benchmark/A7/retro/`, `A8/retro/`; R numbers there, A7 first). Two are fixed
(af76c8a: the argument map's "Run no command" briefs, and its rule on partial answers). Each of the rest becomes a failing test
on a fixture free of the paper's text, then a general fix (D9). In this order:

Wrong results:
1. `scan.py` checks length without the venue's `body_words_excludes` (R3/R3). One counter, `runs.py words --venue`, that scan uses.
2. `number_check.py` misses counts written in words and "of these" parts that miss their total (R4/R4).
3. `number_check.py` does not recompute a p-value beside an R² or beside counts per group (R5/R5).
4. `reader_metrics.py` reads a Results heading that contains "reference" or "availability" as back matter (R6/-).
5. `collect.py` loses an absorbed finding's quote, so a map finding comes back as a duplicate (-/R6).

Time lost:
6. `style_profile.py` C16 fails our own reports (R7/R7).
7. `workspaces.py` `asks_left_out` lists everyday abbreviations, surnames and plurals (R8/R8; seen before in A4-088).
8. `sample_claims.py` writes no identifier per citation (R9/R9).
9. `stage_findings.py`: quotes in a report's hand-written head and tail are not checked (R10/R10).
10. `support.py`: direction warnings that are wrong, and one hidden behind the exit code (R12/R12; no small input yet).
11. `scan.py` reports titles as not compared though it compared them (-/R13).
12. `argmap.py` refuses `background` on a citation (-/R15).
13. `workspaces.py` accepts a two-word quote that `stage_findings.py` refuses later (R17/-).
14. `scan.py --online` took 11 minutes in both runs and 2 on main (R18/R16): the cause is a guess, so log the wait per service first.

Smaller: code rules asked of papers they do not fit (R11/R11), old-style DOIs with angle brackets unread (R13/-), values offered
in a named table called unlocated (R14/-), cited background read as overclaim (R15/-), a late result with a figure pointer missed
(R16/-), a range of figure links read as a citation (-/R14), failed seats that give the retrospective no signal (R21/R19), no switch
to keep `scan.py --online` to the references (R19/R17), and no eLife referee form or MDAR items (R20/R18).

From the longevity run's misses (`docs/paper/benchmark/A8/misses.md`): check a grouping against a dependence the paper reports
across its groups; look at screen hits in the direction not followed; run `comprehension.py scan` in a review too.
