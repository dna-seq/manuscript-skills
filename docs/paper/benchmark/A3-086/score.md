# A3 on Codex with 0.86.0: the blind rerun scored against the eLife reviews

Run: `reviews/20261211T215944Z-e562b76d`, Codex CLI with the plugin 0.86.0 (dbd164b) installed, model gpt-6.3-astra.
manuscript-integrity-check (with its reference-check and reporting-check substages), manuscript-peer-review with the
default panel (evidence-statistics, skeptic, practitioner) and the defender, and the optional argument map, each
referee, the defender and the mapper a fresh Codex session; no fallback. `runs.py validate --final` passed; the whole
run took 16 minutes. The run knew nothing of the paper (`contamination.md`). Scored by the lead's agent against the 21
referee items of `../A3/score.md`, on the same scale: **full** (the run raised the same point), **partly** (a related
point or part of it), **missed**. A point counts when it is in a stage report or a finding; a point a seat wrote that
the adjudication dropped before the report is named under "Lost in adjudication" and not counted.

| Item | Point | 0.86.0 (this run) | Codex-4 (`../A3-codex-4/`) | Codex, one agent (`../A3-codex/`) | Claude 0.77.1 (`../A3/`) |
|---|---|---|---|---|---|
| R1.1 | Training data is the bottleneck | partly (PR-17, IC-12: training time and the labelled volumes a new user needs) | partly | partly | missed |
| R1.2 | Distance regression widespread | partly (PR-19, RF-1: priority claims with no search) | partly | partly | partly |
| R1.3.1 | Baseline training and inference | full (PR-2, IC-1; EV-1 asks versions and initialisation) | full | full | full |
| R1.3.2 | Cellpose-SAM's 3D mode | partly (PR-2, Referee 3's concern 4: the comparators' anisotropy handling) | partly | partly | missed |
| R1.3.3 | State-of-the-art baselines | partly (PR-6: two comparator families, EmbedSeg named) | partly | partly | partly |
| R2.1 | Nuclei, not cells | partly (PR-10, IC-4: three nuclear benchmarks, against the membrane claim only) | partly | full | full |
| R2.2 | Choices not attributed | full (PR-9, PR-11, PR-12, IC-6) | full | full | full |
| R2.3 | 2D and 3D not delineated | missed | missed | missed | missed |
| R2.4 | Baselines from scratch or weights | full (PR-2, IC-1) | full | full | full |
| R2.5 | No generalisation experiment | full (PR-6: test held-out modalities to claim transfer; EV-20) | partly | full | partly |
| R2.6 | Zernike evaluation | full (PR-8, PR-5, PR-7, IC-5) | full | full | full |
| R2.7 | Block sizes, overlap, TTA | partly (IC-9, IC-12, PR-2: memory, the dark-tile shortcut, TTA given to one side; no ask for block size or overlap) | full | full | full |
| R2.m1 | Contrast range, bit depth | partly (IC-9: what set the clipping percentiles) | missed | partly | partly |
| R2.m2 | StarDist misdescribed | full (PR-13, IC-8: a coarse grid is not decimation; star-convex is not convex) | partly | full | full |
| R2.m3 | Heatmap and distance terms | missed | missed | missed | missed |
| R2.m4 | Zero-shot in one case | full (PR-2) | full | full | full |
| R2.m5 | "Replicated on multiple machines" | partly (PR-14: the machines and configurations of the replication unnamed) | missed | missed | missed |
| R2.m6 | Brightness sampling | partly (IC-9: the dark-tile shortcut, as Codex-4's PR-18 was read) | partly | missed | missed |
| R2.m7 | "Bicubic" for one axis | missed | missed | missed | missed |
| R2.m8 | The Windows remark | missed | missed | missed | missed |
| R2.m9 | Downsampling beyond 2 | partly (PR-13: input decimation against a coarse grid) | partly | partly | missed |

**Totals:** 0.86.0 7 full, 10 partly, 4 missed; Codex-4 (0.80.0+) 6, 9, 6; the one-agent Codex run 9, 6, 6; Claude
0.77.1 8, 4, 9. Of the 12 major items, 5 full, 6 partly, 1 missed (Codex-4 the same); of the 9 minor items,
2 full, 4 partly, 3 missed (Codex-4: 1, 3, 5).

**Against the earlier runs:** 0.86.0 held the panel's main line and has the fewest misses of any A3 run (4). Against
Codex-4 it gained R2.5 and R2.m2 (partly to full) and R2.m1 and R2.m5 (missed to partly), and lost R2.7 (full to
partly: no referee asked why the block size and overlap were chosen). The four misses are the field-knowledge and
taste points every run missed (R2.3, R2.m3, R2.m7, R2.m8); R2.m3 and R2.m5 were sorted as gaps in `../A3/misses.md`,
and R2.m5 is now caught in part.

## Lost in adjudication

Two seats wrote points the report lost when the agent joined the grouped items to the decisions (retro R1):

- The practitioner (FP-5) asked to "Identify the input and scoring grids, Cellpose 3D mode, axis order and
  anisotropy": R1.3.2 in full. The report's PR-2 and Referee 3's concern 4 keep only "the anisotropy handling".
- The practitioner (FP-8) said the benchmark leaves "the general inferiority of 2D aggregation untested": R2.3 in
  part. PR-6 keeps only the missing comparators.

Counted, the run would be 8 full, 10 partly, 3 missed.

## The argument map

54 findings (251 nodes, 290 links, 74 flags; the mapper took 6.4 minutes). Matched by hand against this run's other
stages, as in `../maps-085/overlap.md` and `../maps-085/score.md`:

| | Findings | Which |
|---|---|---|
| Repeats another stage | 18 | AM-5, 6, 7, 9, 10, 11, 20, 23, 28, 30, 35, 38, 39, 42, 43, 46, 47, 49 |
| Complements another stage | 4 | AM-2, 12, 25, 45 |
| New and correct | 5 | AM-22, 26, 33, 40, 44 |
| Noise | 27 (50 %) | AM-1, 3, 4, 8, 13 to 19, 21, 24, 27, 29, 31, 32, 34, 36, 37, 41, 48, 50 to 54 |

- **Noise** by cause: Methods procedure or captions mapped as claims and flagged unsupported-intermediate (AM-15, 17,
  18, 19, 21, 31, 32, 34, 36, 37: 10); design rationale flagged causal from observation on an unrelated preprocessing
  sentence (AM-1, 14, 16); future-work sentence as support or cause (AM-3, 29); headline on its own Introduction
  restatement (AM-4, 8); method rationale resting on a citation (AM-13, 24); "one system" for four datasets (AM-27);
  a supplement pointer read as not shown (AM-41); "between 0.1 and 0.9" against "0.1 - 0.9" (AM-48, major); unlinked
  background and procedure (AM-50 to 54).
- **New and correct**, all minor: the j=24 ringing artefact reported only in the Discussion and never shown (AM-26,
  AM-44, one point twice; maps-085 found it too); "a sliding-window step size of half the predicted cube works best"
  with nothing shown (AM-33, near R2.7); the sampling strategy's bias observed but never shown (AM-40, the passage of
  R2.m6); "not confined to Linux-based environments" resting only on a citation (AM-22, the passage of R2.m8, not its
  point).
- **Referee points**: the map caught none in full that the panel missed. It added one in part: AM-12 flags the steps
  under "a natively 3D approach" (the 2D Cellpose ViT sentence among them) as carried with nothing beneath, R2.3 in
  part, as AM-4 did in maps-085. Its other touches (AM-9 on R1.2, AM-39 on R2.m5, AM-33 on R2.7, AM-40 on R2.m6)
  restate or sit beside what the panel already caught in part.
- **What the authors would see:** the adjudication merged 26 AM findings into other stages' findings and dismissed
  17 (14 as procedure, 3 as background), leaving 11 on the dashboard.

| | Findings | Noise | Repeat | Complement | New, correct | Extra referee catches |
|---|---|---|---|---|---|---|
| maps-085 (0.85.0, `../maps-085/`) | 20 | 3 (15 %) | 12 | 2 | 3 | 1 partly (R2.3) |
| 0.86.0 (this run) | 54 | 27 (50 %) | 18 | 4 | 5 | 1 partly (R2.3) |

The 0.86.0 map is three times larger (251 nodes and 290 links against 75 and 79) because its mapper put the Methods'
procedure in it, and the checks read each procedure sentence as a claim: more findings and a higher noise share for
the same single extra catch. Retro R3 to R5 (`retro/retro.yaml`).

One judge, the lead's agent (Claude Opus 5.5), who knew the referees' reports while scoring. Not checked by a second
judge.
