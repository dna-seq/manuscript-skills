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

**State:** unattended (decided: retro fixes are the lead's, D9); waits for that run's full retro, then one release
**Owner:** lead

Early notes from the stage agents of a full manuscript-improve run, relayed by the run's session (2026-12-13), not yet
checked against the run: `stage_findings.py` refuses a proposal citing `stage-report.md` before the report exists, and
four stages wrote a duplicate report around it; `runs.py add --name` read as a label (nine "brief: skeptic" entries)
and `add` copying a seat's `findings.json` over the stage's own; `runs.py apply` crashing on an edit that empties a
revision segment; `skeptic.py apply` rewriting a registered `claims.yaml`, after which `finish` refuses;
`comments.py findings` refusing a ledger whose answered items quote text the master changed since, and no command to
set ledger fields from a differences file; the integrity check taking quotes from the main text only (supplement
findings carry no quote); `models.py` recording a seat that wrote its whole expected file before a usage limit as
`limited` and refusing a rerun in its workspace; a seat's `findings.json` with a stray trailing brace; parallel stages
exhausting a 5-hour limit twice; improve's stage table missing the story stage's outside-expert seat; the figures stage
never remaking a figure (a wish: a remake step and a per-figure export folder for submission); `uv run` inside a
project reinstalling its workspace packages. The full retro (`retro.py collect` with the transcript) follows when the
run ends; each defect is fixed only once it reproduces there.
