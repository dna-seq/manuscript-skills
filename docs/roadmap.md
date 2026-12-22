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

## RM16 — the plugin paper's own improve run (plugin 0.96.0, 2026-12-22)

**State:** unattended (decided: retro fixes are the lead's, D9)
**Owner:** lead

The first whole improve run on `docs/paper/draft.md` (D14), by a fresh agent with a struggle log (the run folder stays
on the machine that ran it: it holds its paths). 109 problems, 36 major; the paper's edits are on main (8d3b33d).
RM14 and RM15 closed with it: their last items (R12, R25, R27: rebuilds and re-checks) were measured on this run.
Rebuilds took about 25 of its 100 minutes, less than the referee panel, so no incremental rebuild is built; the new
problems came from a new Abstract (4) and the coordinator's fixes of the outside reader's stops (6). Released in
0.97.0 (1ce461e): the dashboard reads `recheck.py --inventory`'s fields; a seat's filled worksheet
(`--expect`) comes back and other changed files are kept in `seat-changed/`; finding and evidence quotes match across
a line break in stage_check and the dashboard; the coordinator's edits count under `improve`, not unattributed;
`runs.py words` carries httpx; `runs.py brief` briefs the dashboard; the dashboard's page is its stage report;
`stage_findings.py answer` takes a proposal as a record; `runs.py times` lists seat sessions; `finish --status
complete` reads as completed; the co-authors' ledger names its master relative to itself; the claim guard reads a
number a new Abstract restates from the body as no new number. Since on main: the outside reader's fixes are checked with `recheck.py numbers` before the second re-check
(improve step 7). Left, by cost in the log: an edits builder for the revise step (the coordinator's
helpers across six findings files); applied edits that name their findings (83 change links mapped by hand);
`stage_findings.py` writing the `figures` and `story` objects; a brief and workspace builder for the argument map's
mapper and second reader; scan.py counting `[citation needed]` markers and checking works named in prose with no
reference list; `effort.py` honouring `section_order: flexible`; venue facts saved outside the shipped catalogue,
documented; `runs.py exec` printing its output's tail; hygiene.py reading third-party pages under a benchmark folder.

## RM17 — the just-dna-lite paper's improve run (plugin 0.94.0, 2026-12-22)

**State:** unattended (decided: retro fixes are the lead's, D9)
**Owner:** lead

just-dna-lite's writer sent five defects from its retro (23 defects; the full issue waits on Anton's word, since it
quotes the unpublished paper). Fixed: revision marks dropped when an edit spanned a segment and the words beside it
(d4b524c); the dashboard refusing `recheck.py --inventory`'s file and the second reader's worksheet never copied back
(both in 0.97.0). Left: the story stage's outside reader hands its stops to prose-edit, which has already run, so
they stay in the text (the order of stages, or the stops fixed where they are read); stage-brief rule 12 does not stop
uv syncing the authors' project (`uv run --script -` on stdin, a relative script path after `cd`); `workspaces.py
merge` lets other-model seats' ids collide with the host's; no brief template for the revise, assembly and finishing
steps; under `edits: apply` the body grew by about 800 words at revise and the re-check judged the length findings
worse.
