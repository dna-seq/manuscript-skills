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
fixture free of the paper's text, then the fix. In so far:
- entropy-age (654332807), the argument map in report-only mode: 8 of 11 flags noise, five from the one-system check,
  which read a consortium's dataset and a claim across 34 tissue groups as one system each; and no check that a number
  the Abstract gives appears in the body (theirs stood only in a figure image).
- just-dna-lite/writer (654339052), a round released without rclone: `rounds.py push` has only rclone (or a synced
  folder) to upload, so 16 Word files went up by hand through the Drive connector; wanted a push that prints a
  connector plan (each file, its title, the folder) and records the links it gets back. (`rounds.py record --doc
  NAME=LINK` already records links: said in the reply.) `comments.py changelog` leaves Why empty for rows that answer
  no comment (127 of 141): fill it from the commits and findings that changed the row.
- just-module-creator/lead (654364214), an improve run on a LaTeX paper: `collect.py` refused a change record on
  `references.bib` (the agent unlinked it by hand): accept it or say why and what to do; the review `.docx` from a `.tex`
  master carries the LaTeX source as text, so it reads as markup in Google Docs: render it (pandoc with citeproc, figures
  as images, TikZ figures from the PDF build); the same for a round pushed to Drive from a `.tex` master. Their PDF build
  (`uv run manuscript manuscript` picking a tectonic that cannot run on the cluster) is their project's command; check
  whether any plugin script picks tectonic before taking it.
