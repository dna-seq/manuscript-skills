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

## RM12 — the 0.86.0 rerun's defects, and a second reader for the argument map

**State:** unattended (decided: retro fixes are the lead's, D9; built next, one release)
**Owner:** lead

The rerun of A3, A4 and B22 on 0.86.0 ([benchmark/rerun-086.md](paper/benchmark/rerun-086.md)) found 16 defects.
Two cost referee points or most of the noise: the agents again wrote their own script to carry grouped report items
into `decisions.yaml`, replacing each seat's own ask with its group's action, so A3 lost "Cellpose in 3D mode"
(`workspaces.py adjudicate` should take the groups itself and keep each member's ask); and the mappers mapped the
Methods' procedure, which `argmap.py` reads as claims (47 % noise against 25 % on maps-085). The rest: citation
reading shared between `sample_claims.py` and `scan.py` ("[[6], [7]]", value lists), `support.py` refusing `priority:
all`, `check_findings.py --adjudicated` exiting 0 on a failure, quotes clipped by `argmap.py`, smaller ones in
`check_availability.py`, `scan.py`, `guard.py`, `models.py`, `retro.py`. Fixes are general (D9). Then the second
reader Codex gpt-6.3-astra proposed ([maps-085/astra-review.md](paper/benchmark/maps-085/astra-review.md)): a flag
becomes a finding only when a fresh reader names the claim, quotes what undermines it and finds no answer elsewhere;
measured on all eleven maps by the noise it removes and the catches it keeps.

Added on the maintainer's word (2026-12-12): the two costliest defects were instructions followed as written
(`method.md` "leave out nothing the paper offers"; output-format's "one item per root cause"), so both texts change
first ([rerun-086.md](paper/benchmark/rerun-086.md), "Instructions that read as logical"); manuscript-retro reads
Codex's `exec --json` events as it reads a Claude transcript; and every referee point in the benchmark's scores is
judged sound, opinion or mistaken against the paper, with catches and misses counted on sound points only (a referee
can be too opinionated or wrong, and a run that echoes that earns nothing).

Done on main (2026-12-12): the two instruction texts (8c9e545, released in 0.87.0); the argument map's defects 1 to 5
(f553462: A3-086 74 to 58 flags, A4-086 36 to 32, B22-086 9 to 7, every flag removed a listed noise class, the A3
partial catch kept); defects 8 to 16 (79dffb1, 15daa75, 99e40ae; one citation reading in scan.py, guard.py and
sample_claims.py: A3 1 to 43 cited sentences). Defect 7 does not reproduce (the script exits 1; the agent's wrapper
lost the code). Defect 6: `workspaces.py adjudicate --items ITEMS.yaml` takes the groups from the report's items and lists `asks_left_out` (on A3-086, 13 of 45 members, among them both lost points, "Cellpose 3D mode" and "2D aggregation"; A4-086's Chen point was not lost in grouping, its item names it). `retro.py collect --transcript` reads Codex's `exec --json` events (failed and unfinished commands, busy refusals, scripts written by a redirect or a patch; `/data/<account>` masked); on A3-086 it found decide.py and two failed steps. The referee points judged (`benchmark/points/`, a fresh reader blind to the scores; 58 sound, 12 opinion, 4 mistaken over A1, A3, A4, A5) and the scores recounted on sound points (`benchmark/sound-points.md`): A3's misses fall from 4 to 9 per run to 1 or 2, A4 unchanged. The "design choice not tested" item dropped (the one referee point of that kind, A3 R2.2, every run caught in full without the map, so the flag would only repeat the panel and add one item per root). The second reader (20534d8) measured on the eleven maps by two blind readers (`benchmark/second-reading.md`): noise held back 94 of 111, right kept 50 of 65, findings 187 to 73; A3 AM-4 (a partial R2.3, itself judged mistaken) held back. Released in 0.88.0 (1cdc2c3, pinned). Left: the rerun of A3, A4 and B22 on 0.88.0, started 2026-12-12 in Codex (`manuscript-bench/*-088`; restarted that evening after a stalled Codex hook), then its scores.
