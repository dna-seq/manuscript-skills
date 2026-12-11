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

## RM11 — the argument map on the whole benchmark

**State:** built on branch rm11 (2026-12-11), not merged: `docs/paper/benchmark/maps-085/` (score, overlap, retro,
graph review)
**Owner:** lead

Anton: "apply it to our benhcmark and see what happens, than check if we do not have conflictcs with other skills or
duplciations, than do retrospective and check also if we managed to catch more valid reviwer concerns". Blind maps
with the released skill on A1, A3, A4, A5, B1, B21, B22, B23 (fresh agents, a frozen worktree, two or three at a
time; a safeguard stop reruns on Fable or Codex). Score each map's AM findings against the paper's referee items or
retraction reasons, counting only what its panel run missed or caught partly, and the noise; compare with the same
paper's other stages for repeats and disagreements, and fix overlaps with a merge rule so authors never see one point
twice; a retro of the map runs with general fixes; a report of extra catches, noise and overlap per paper. Anton:
"also use figure analysis skill to actually see if the graph it produces as visualization is usable at all": render
the dashboard's Argument map tab and argmap.py's graph for real maps of different sizes to images (a headless browser
through uv), and review them with manuscript-figures as a reader would see them (legible labels, overlaps, crossings,
whether the flags stand out, how 150 nodes read), then fix what it finds. If the layered layout overlaps or tangles
on the large maps, try a force-directed layout (Anton: "check if it is needed at all"), inline and offline, and keep
whichever the figure review reads better, measured by overlaps and crossings on the same maps.
