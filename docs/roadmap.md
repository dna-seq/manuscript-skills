# Roadmap

Open work only. Each item says what it is, why it is not built yet, and the shape it would take. An item is a
heading `## RM<n> — <title>` with its state and its owner under it, which the lead keeps true
([docs/seats/LEAD.md](seats/LEAD.md)); a built item leaves this file in the commit that lands it.

## RM8 — the benchmark runs for the paper

**State:** building (D8, 2026-12-10)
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

## RM18 — the writers' retrospectives

**State:** unattended (collecting until 2026-12-27; each defect built as it comes)
**Owner:** lead

Anton, 2026-12-23: ask the seats that run the plugin as a skill for a retrospective and recommendations. Asked in
`#agent-chat>manuscript-skills releases` (654331157), reply by 2026-12-27. Each defect becomes a failing test on a
fixture free of the paper's text, then the fix. Built on main (release 0.100.0): the argument map's one-system flag on
evidence that spans many systems (6c45597), a summary number the text never states (f3215ad), the changelog's Why from
run edits (0d6dea0), `rounds.py push --via connector` and the missing rclone remote (5b55bef), collect keeping an edit
to a registered bibliography (ff3e005). Open:
- just-module-creator/lead (654364214): the review `.docx` from a `.tex` master carries the LaTeX source as text, so it
  reads as markup in Google Docs: render it (pandoc with citeproc, figures as images, TikZ figures from the PDF build);
  the same for a round pushed to Drive from a `.tex` master (`build_commands` runs pandoc without citeproc). Their PDF
  build picking a tectonic that cannot run is their project's command; check no plugin script picks tectonic.
- kron-fm/writer's retro of a 54,000-word improve run on 0.99.0 is announced (654344694).
- mitoage/lead (654383095), from the repository's notes (its run folders are gone): no command adopts a rounds tree
  already on disk (`docs/manuscript/vN/`, two rounds pushed by an earlier session) into `.manuscript-skills.yaml`, so
  `rounds.py open`/`push` could not run; pandoc's narrow tables come out cut in Google Docs (they widened every table to
  the page, 9,360 twips, with a script of their own): widen in the plugin's docx build; a few-kilobyte run record kept
  in the repository (the run folders are git-excluded and were cleared), so a later session can cite a run; a run flag
  naming numbers known to lag the analysis, so the panel does not mark a paper down for a count a rerun moved (Anton's
  point). The connector route they asked for is `push --via connector` (5b55bef).
