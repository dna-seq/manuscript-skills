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
notice in PMC. B22 was stopped by the Opus safeguard and runs in Codex; its Fable rerun waits until Fable's weekly
window resets (2026-12-14 09:59).

## RM9 — the defects of the B21 Codex run

**State:** unattended
**Owner:** lead

From `docs/paper/benchmark/B21-codex/score.md`: under Codex, a script path written through `scripts/../` made uv treat
the call as a project run and try to change the plugin's read-only `.venv` (guard.py, check_availability.py; find
the documented paths that do this and make every call a plain `--script` path that never touches the plugin folder's
project); scan.py counted a 201-word structured Abstract as zero words; guard.py --summary compared abbreviation
definitions with unrelated Discussion sentences; check_findings.py --resolve-prior skipped identifiers a referee had
marked `checked_by` without a lookup. Each fix general, with a test.
