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

## RM13 — the 0.88.0 reruns' defects

**State:** unattended (decided: retro fixes are the lead's, D9; built next, one release)
**Owner:** lead

The rerun of A3, A4 and B22 on 0.88.0 ([benchmark/rerun-088.md](paper/benchmark/rerun-088.md)) closed RM12: A3 rose
to 10 / 7 / 4 (8 / 2 / 1 on sound points), A4 and B22 held, and the map's noise fell from 47 % to 3 %. Its retros
join into fourteen defects. Two cost points: narrowing a concern to the defender's open part dropped A4's R1.4b when
the "answer" was the paper's other side (adjudication.md's instruction, then `--draft-decisions`), and `argmap.py
findings --reading` holds back an item whose reader filled both `answered` and `change`. The rest, in the table there:
`asks_left_out` false alarms and the `unknown` severity, `check_findings.py --adjudicated` regrouping, `collect.py`'s
fold and merges, `runs.py finish` moving stage times, `scan.py` (arXiv DOIs, dates), the venue catalogue, `support.py`,
`stage_findings.py`, four instructions followed as written, `models.py`, `retro.py`. Fixes are general (D9).

Done on main (2026-12-12): defect 2 (a9ee6f8: an answer beside a change is partial, the item kept; eleven maps: right
kept 50 to 51 of 65, noise unchanged), defect 1 (e315941: adjudication.md and `--draft-decisions` test the defence's
answer before narrowing), defect 4 (f35d95b, 8a096a1), 7 (a6c4d30), 11 (e9f3f34), 12 (7c50a44), 14 (ea1e43f).
Released in 0.89.0 (71beee0, pinned). Since on main: 5 (436f3ca), 3 (3fcb141), 9 (da64fcd, 0280c6b), 8's arXiv
route (fb6e551). Next: 6 (collect.py's fold and cross-stage merges), 10 (support.py), 13 (models.py), 8's rest
(scan.py's "[[28]]" and dates), then the release.

## RM14 — a whole improve run's defects (a co-authored paper, plugin 0.89.0)

**State:** unattended (decided: retro fixes are the lead's, D9)
**Owner:** lead

The run's retro (21 defects) and one found after it. Released in 0.91.0: R1 to R8, R10, R13, R15, the ledger check
after the last edit, and the texts for R9 and R21. Left: R12 (six rebuilds of the corrected version, each verified
again), R14 (guard.py `--summary` reads "remains necessary to" as a certainty claim), R16 (comprehension.py wants a
`--known-file` of spelled-out abbreviations), R17 to R20 (false alarms in figures.py, scan.py, number_check.py,
check_availability.py), a script that fills the stage brief (R9), and R11's figure remake and handover export.
