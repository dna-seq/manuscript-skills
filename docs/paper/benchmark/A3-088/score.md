# A3 on Codex with 0.88.0: the blind rerun scored against the eLife reviews

Run: `reviews/20261212T180402Z-e42955dd`, Codex CLI with the plugin 0.88.0 (1cdc2c3) installed, model gpt-6.3-astra.
manuscript-integrity-check (with its reference-check and reporting-check substages), manuscript-peer-review with the
default panel (this time the software-and-methods main seat, the skeptic and the practitioner) and the defender, and
the optional argument map with its new second reading, each referee, the defender, the mapper and the second reader a
fresh Codex session; no fallback. `runs.py validate --final` passed; the whole run took 37 minutes (16 for 0.86.0;
the map alone took 20). The run knew nothing of the paper (`contamination.md`). Scored by the lead's agent against
the 21 referee items of `../A3/score.md`, on the same scale: **full** (the run raised the same point), **partly** (a
related point or part of it), **missed**. A point counts when it is in a stage report or a finding; a point a seat
wrote that the adjudication dropped before the report is named under "Lost in adjudication" and not counted.

| Item | Point | 0.88.0 (this run) | 0.86.0 (`../A3-086/`) | Codex-4 (`../A3-codex-4/`) | Codex, one agent (`../A3-codex/`) | Claude 0.77.1 (`../A3/`) |
|---|---|---|---|---|---|---|
| R1.1 | Training data is the bottleneck | partly (IC-5: the Discussion's dependence on training data, "the need for local labels"; PR-19 training time) | partly | partly | partly | missed |
| R1.2 | Distance regression widespread | partly (PR-6: closer distance-regression work the Methods name, a Scherr-type comparison asked; PR-22, RF-1 priority) | partly | partly | partly | partly |
| R1.3.1 | Baseline training and inference | full (PR-4: versions, initialisation, training and stopping per competitor; IC-4) | full | full | full | full |
| R1.3.2 | Cellpose-SAM's 3D mode | full (PR-4: "including Cellpose-SAM 3D reconstruction", with z anisotropy, per dataset; FP-3) | partly | partly | partly | missed |
| R1.3.3 | State-of-the-art baselines | partly (PR-6: EmbedSeg and Scherr named, not microSAM or uSeg3D) | partly | partly | partly | partly |
| R2.1 | Nuclei, not cells | partly (PR-7, IC-9, RP-4: three nuclear benchmarks and the labelled compartment, against the membrane claim) | partly | partly | full | full |
| R2.2 | Choices not attributed | full (PR-12, PR-16, PR-17, IC-8, IC-10) | full | full | full | full |
| R2.3 | 2D and 3D not delineated | missed | missed | missed | missed | missed |
| R2.4 | Baselines from scratch or weights | full (PR-4: initialisation per competitor) | full | full | full | full |
| R2.5 | No generalisation experiment | full (IC-5: "No transfer result is reported"; training per domain tests adaptability with labels) | full | partly | full | partly |
| R2.6 | Zernike evaluation | full (PR-16, PR-8, PR-9, IC-13: paired fold scores, the control, the mode-selection data, indices 3, 4, 12) | full | full | full | full |
| R2.7 | Block sizes, overlap, TTA | full (IC-11: tile stride, eight transformations and background cutoff with their basis and sensitivity; IC-14 memory and tiles; PR-4 TTA for one side) | partly | full | full | full |
| R2.m1 | Contrast range, bit depth | partly (IC-11: no basis for the percentile clipping) | partly | missed | partly | partly |
| R2.m2 | StarDist misdescribed | full (PR-18: an elongated ellipsoid stays star-convex; a coarse output grid is not input downsampling) | full | partly | full | full |
| R2.m3 | Heatmap and distance terms | missed | missed | missed | missed | missed |
| R2.m4 | Zero-shot in one case | full (PR-5, IC-4) | full | full | full | full |
| R2.m5 | "Replicated on multiple machines" | full (PR-5: "changing machines cannot isolate a release effect", false positives by configuration and machine; SW-7) | partly | missed | missed | missed |
| R2.m6 | Brightness sampling | partly (IC-11: the crop mixture and the background cutoff unresolved, read as 0.86.0's IC-9 was) | partly | partly | missed | missed |
| R2.m7 | "Bicubic" for one axis | missed | missed | missed | missed | missed |
| R2.m8 | The Windows remark | missed | missed | missed | missed | missed |
| R2.m9 | Downsampling beyond 2 | partly (PR-14: interpolating distance targets between grids; PR-18) | partly | partly | partly | missed |

**Totals:** 0.88.0 10 full, 7 partly, 4 missed; 0.86.0 7, 10, 4; Codex-4 (0.80.0+) 6, 9, 6; the one-agent Codex run
9, 6, 6; Claude 0.77.1 8, 4, 9. Of the 12 major items, 7 full, 4 partly, 1 missed (0.86.0: 5, 6, 1); of the 9 minor
items, 3 full, 3 partly, 3 missed (0.86.0: 2, 4, 3). On the 11 points `../points/A3.yaml` judges sound, 8 full, 2
partly, 1 missed (0.86.0: 6, 4, 1).

**Against 0.86.0:** three items rose from partly to full and none fell. R1.3.2 (the comparator's 3D mode) is the
point 0.86.0 lost in adjudication: the practitioner asked again for the "3D reconstruction" of Cellpose-SAM (FP-3),
and this time the ask survived grouping into PR-4, since `adjudicate --items` keeps each member's own ask. R2.7 rose
on the integrity check, which asked the basis and sensitivity of the tile stride and the eight test-time
transformations (IC-11) beside the memory cost of tiling (IC-14). R2.m5 rose because PR-5 now says why the machines do
not matter, not only that they are unnamed. The four misses are the same field-knowledge and taste points every run
missed (R2.3, R2.m3, R2.m7, R2.m8); of them only R2.m7 is judged sound.

## Lost in adjudication

None that changes a score. Every seat's point on a referee item reached the report: all 62 concerns were confirmed (51)
or downgraded (11), none dismissed, and the final `asks_left_out` list was empty. One named detail was lost without
effect on the score: the practitioner (FP-2) named MLDA-Net and CellSeg3D as recent 3D comparators; PR-6 keeps only
EmbedSeg and Scherr and colleagues, so R1.3.3 stays partly either way (the referee named microSAM and uSeg3D).

## The argument map

16 findings (127 nodes, 137 links, 34 flags grouped into 27 prompts; the mapper took 13.0 minutes and the second
reader 5.3). Matched by hand against this run's other stages, as in `../A3-086/score.md`:

| | Findings | Which |
|---|---|---|
| Repeats another stage | 12 | AM-6, 9, 10, 11, 18, 19, 22, 23, 24, 25, 26, 27 |
| Complements another stage | 2 | AM-13, 14 |
| New and correct | 1 | AM-2 |
| Noise | 1 (6 %) | AM-16 |

- **Repeats:** routing "only confident" (AM-6, PR-11), membrane uses (AM-9, PR-7), "easily and quickly trained"
  (AM-10, PR-19), the two priority claims (AM-11, AM-19, PR-22, RF-1), in-house backbone and FRN claims (AM-18,
  AM-25, PR-17), StarDist's resolution and star-convexity (AM-22, AM-23, PR-18), the Platy-CBG failure never shown
  (AM-24, PR-5), the 15 % SGG result (AM-26, PR-12), six images against seven volumes (AM-27, IC-1, PR-21).
- **Complements:** the "simple counting tasks" use rests on MaP alone (AM-13, beside PR-7's membrane point); five
  rationale sentences under one root, the EDT "discretization issues" among them, asked to be measured against
  discrete labels (AM-14, beside PR-11, PR-17, PR-18).
- **New and correct**, minor: the Abstract's "without shape priors" against the Discussion's "minimal shape priors",
  and the assumption that heatmap peaks mark centres (AM-2).
- **Noise:** the h-maxima transform's robustness, a property of the cited method, asked to be shown (AM-16; 0.86.0
  sorted such method rationale resting on a citation as noise).
- **Referee points:** the map caught none the panel missed, in full or in part (0.86.0's map added R2.3 in part; this
  one has no flag on the 2D aggregation passage). It sits beside R2.m5 (AM-24, AM-25) and R2.2 (AM-26), which the
  panel caught in full.
- **What the second reading did:** of 27 prompts it kept 16 and held back 11 (`argument-map.json`, `graph_only`):
  nine where it found no claim the paper's own text undermines (citation-only and unsupported flags on the
  Abstract's list of features, procedure and design rationale, a single-support on the membrane root that AM-9
  already carries, a discussion-only on detection at low IoU) and two it marked "answered in the paper". Those two
  were correct and the panel raised both: the Abstract's end-to-end GPU inference, which Methods limits to an
  auxiliary variant (AM-3, PR-20), and the Abstract's four wins, which include a zero-shot comparator (AM-7, PR-5);
  the reader wrote a change for each but `findings --reading` held back any item with an answer (retro R7). Of the
  nine, one more was a fair point the panel made in full: "small but consistent performance gains across different
  imaging conditions" (AM-20, general-from-one-system; PR-16). The other eight read as the noise 0.86.0's map raised.
- **What the authors would see:** the adjudication dismissed none; 12 were merged into other stages' findings (ten by
  the agent's merges, two folded by `collect.py`, after a second collect, retro R5), leaving 4 on the dashboard
  (AM-2, 13, 14, 16).

| | Findings | Noise | Repeat | Complement | New, correct | Extra referee catches |
|---|---|---|---|---|---|---|
| maps-085 (0.85.0, `../maps-085/`) | 20 | 3 (15 %) | 12 | 2 | 3 | 1 partly (R2.3) |
| 0.86.0 (`../A3-086/`) | 54 | 27 (50 %) | 18 | 4 | 5 | 1 partly (R2.3) |
| 0.88.0 (this run) | 16 | 1 (6 %) | 12 | 2 | 1 | none |

The 0.88.0 map is half the size of 0.86.0's (127 nodes and 137 links against 251 and 290): the method now leaves the
procedure out. The second reading then took the noise from half the findings to one, at the cost of two correct
repeats it held back and of time (the map stage took 20 minutes against 6). It found fewer new points than either
earlier map (one against three and five) and no referee point.

One judge, the lead's agent (Claude Opus 5.5), who knew the referees' reports while scoring. Not checked by a second
judge.
