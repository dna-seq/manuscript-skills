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

## RM14 — a whole improve run's defects (a co-authored paper, plugin 0.89.0)

**State:** building, claimed by lead since 2026-12-22: Anton said yes on desk #215; a full improve run on the plugin paper (docs/paper/draft.md) measures it
**Owner:** lead

The run's retro (21 defects) and one found after it. Released in 0.91.0: R1 to R8, R10, R13, R15, the ledger check
after the last edit, and the texts for R9 and R21. Since on main (2026-12-13): R14 (1bf3451), R20 (34ea2fd), R19
(487f904), R16 (f8a7479), R17 in part (f4e8112), R18 (10c9c50, e7e813a, 34dc47c), R9 (02bbcd8, runs.py brief), R17's section pointer (8ab9fae), R17's rest (33bbe29, `figures.py inventory --run`), R11 (`figures.py export`: the files to submit, and
remaking a figure by the code that names it). Left: R12 (six rebuilds of the corrected version, each verified
again), joined with RM15's R25/R27, measured on the plugin paper's own run (2026-12-22, RM16).

## RM15 — a second whole improve run's defects (a 29,000-word paper, plugins 0.82.0 and 0.90.0)

**State:** building, claimed by lead since 2026-12-22: Anton said yes on desk #215; a full improve run on the plugin paper (docs/paper/draft.md) measures it
**Owner:** lead

A full manuscript-improve run of another seat's paper sent its retro (31 checked defects) on Anton's word. The issue
quotes the unpublished paper, so it stays outside the repository with the lead; the defects are free to use. Already
fixed before it arrived: R2 and R4 (0.91.0), R18's fetch-only list in part. Blocking or wrong-result first: R1
(collect.py refuses an older figures record with a null limit count), R16 (support.py reads no PDF or spreadsheet
source), R3 (questions on applied edits never reach the Word review), R25 and R27 (re-checks and whole-chain rebuilds,
joined with RM14's R12). Then the time costs: R21 and R8 (brief and reading-copy fillers, joined with RM14's R9), R22
(a paper kept as section files), R23 (panel stages split by hand), R26 (requested-claims written by hand), R9 (an
edits builder), R6 (a seat rerun after a usage limit), R7 (figures the manuscript never links), R17 (source readers),
R5 (a registered file appended to), R24 (a hand-off to a reused stage). False alarms: R10 to R15, R30. The rest: R19,
R20, R28, R29, R31, and `retro.py issue` copying machine paths from failed-command evidence.

Done on main (2026-12-13): R1 (ceaf3ec), R3 (1b511ba), R16's readers (1a1762f: PDF and spreadsheet sources), R18 (0a2472a), R19 (896ad32), the issue's
machine paths (51d711b), R28 (8ce0eff), R15 (68f973e), R10 (c9bf326), R30 (bb8ecdb), R13 (d7be509), R14 (052bec0), R11 (b31ccf8), R12 (36bc4c4), R5's early warning (81bea7b), R24 (f67ebf8, bc9f9b6), R26 (c0904cc), R31 (5d30f70), R29's
labels (fb4d796; one shared counter is left), R7 (7e2800b), R6 (c0cca4b), R20 (90037c5), R9 (9b41461), R21 (02bbcd8), R8 (40eb4a8); released in 0.93.0. Since: R16's rest (2d6ab42 run-folder .gitignore,
c5b5fd0 capped download of a source's file link), R17 (e315fda), R23 (21178be), R22 (835973f), the measurements R25 and R27 asked for first (de45b4c recheck.py's introduced problems by stage
and kind, d5d2a5d runs.py times). Left: what those measurements show on the next whole run (a check added to the
stage whose edits introduce most, an incremental rebuild if rebuilds dominate; joined with RM14 R12). R29's
shared counter is on main (`runs.py words`). The plugin paper's run (RM16) measured it: rebuilds took about 25 of
its 100 minutes, less than the referee panel, so no incremental rebuild; the new problems came from a new Abstract
(4) and from the coordinator's fixes of the outside reader's stops (6), so the check goes there.

## RM16 — the plugin paper's own improve run (plugin 0.96.0, 2026-12-22)

**State:** building, claimed by lead since 2026-12-22
**Owner:** lead

The first whole improve run on `docs/paper/draft.md` (D14), by a fresh agent with a struggle log (the run folder stays
on the machine that ran it: it holds its paths). 109 problems, 36 major; the paper's edits are on main (8d3b33d).
Fixed on main, not released: the dashboard reads `recheck.py --inventory`'s fields; a seat's filled worksheet
(`--expect`) comes back and other changed files are kept in `seat-changed/`; finding and evidence quotes match across
a line break in stage_check and the dashboard; the coordinator's edits count under `improve`, not unattributed;
`runs.py words` carries httpx; `runs.py brief` briefs the dashboard; the dashboard's page is its stage report;
`stage_findings.py answer` takes a proposal as a record; `runs.py times` lists seat sessions; `finish --status
complete` reads as completed; the co-authors' ledger names its master relative to itself; the claim guard reads a
number a new Abstract restates from the body as no new number. Left, by cost in the log: the outside reader's fixes
checked before the second re-check (the R12/R25/R27 check); an edits builder for the revise step (the coordinator's
helpers across six findings files); applied edits that name their findings (83 change links mapped by hand);
`stage_findings.py` writing the `figures` and `story` objects; a brief and workspace builder for the argument map's
mapper and second reader; scan.py counting `[citation needed]` markers and checking works named in prose with no
reference list; `effort.py` honouring `section_order: flexible`; venue facts saved outside the shipped catalogue,
documented; `runs.py exec` printing its output's tail; hygiene.py reading third-party pages under a benchmark folder.
