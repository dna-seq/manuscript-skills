# A4 on Codex with 0.88.0: the blind rerun scored against the eLife reviews

Run: `reviews/20261212T184211Z-da0bb424`, Codex CLI with the plugin 0.88.0 (1cdc2c3) installed, model gpt-6.3-astra.
manuscript-integrity-check (with its reference-check and reporting-check substages), manuscript-peer-review with the
default panel (evidence-statistics, skeptic, practitioner) and the defender, and the optional argument map with its
new second reading, each referee, the defender, the mapper and the second reader a fresh Codex session; no fallback.
`runs.py validate --final` passed; the whole run took 37 minutes (15 for 0.86.0; the map stage alone took 20). The run
knew nothing of the paper (`contamination.md`). Scored by the lead's agent against the 14 referee items of
`../A4/score.md`, on the same scale: **full** (the run raised the same point), **partly** (a related point or part of
it), **missed**. A point counts when it is in a stage report or a finding; a point a seat wrote that the adjudication
dropped before the report is named under "Lost in adjudication" and not counted.

| Item | Point | 0.88.0 (this run) | 0.86.0 (`../A4-086/`) | Claude, main after 149b400 (`../A4/`) |
|---|---|---|---|---|
| R1.1 | Protocol category inseparable from study and laboratory; one study for WRO | full (PR-2: "Protocol and laboratory can identify the same libraries", three capture datasets from one laboratory; the single WRO study only in AM-7, merged into PR-11) | full | full |
| R1.2a | High NG80 put down to gDNA, though other low-FSR datasets do not show it | partly (IC-10 and EV-13 under PR-10: NG80 is highest in the DNA controls; IC-5, PR-6: low splicing does not measure the DNA fraction; not the Giráldez and Wang exception) | partly | partly |
| R1.2b | What NP80/NG80 adds beyond the biotype composition, and its stability | partly (RP-5: "2.68 +/- 40.90", a spread that gives no typical range; PR-9: the ratio "can rise when its denominator falls"; not its added value) | partly | partly |
| R1.2c | NG80 against FSR, sequencing depth and protocol | full (PR-9: absolute NP80 and depth curves at equal depth; PR-4: "To explain variation in NG80 itself, model it as the outcome"; IC-10: very high counts in DNA controls) | full | full |
| R1.3a | Phenotype pooled into three classes, disease absorbed by Dataset | full (PR-3, EV-4, SK-3: name the phenotype levels, estimate disease effects within studies; IC-3) | full | full |
| R1.3b | Centre and phenotype associated in the Chen cellular-origin analysis | full (PR-15, EV-15: "Collection center and phenotype in Chen have Cramér’s V of 0.6, so a cluster aligned with center can also reflect phenotype"; Part 2 item 15 "Chen also has site imbalance"; RP-2) | full | missed |
| R1.3c | Within-dataset analyses, or narrow the conclusion | full (PR-3: limit the inference to the fitted cohort or estimate within-study disease effects; IC-3) | full | full |
| R1.4a | QC thresholds neither explained nor validated against an endpoint | full (PR-7, IC-7: the parenthesised rule, its rationale and the 10 % against 20 % cutoffs; PR-10: no independent endpoint; IC-13: the 80 % target) | full | full |
| R1.4b | The criteria depend on protocol and penalise WRR, against the paper's own WRR recommendation | partly (PR-7: pass counts by protocol for each screen and the ranking's sensitivity; PR-9: the ratio rises when NG80 falls; the penalty itself was narrowed away, below) | partly | full |
| R2.1 | Phenotype variance within studies (Zhu); low variance does not mean irrelevant signal | full (PR-3; PR-4: "Zhu illustrates a biological alternative"; PR-17: targeted disease signals can persist; IC-14) | full | full |
| R2.2 | Phenotype confounded with collection centre; use an unconfounded cohort | full (PR-17: "Point to within-site contrasts such as Moufarrej"; PR-3 option 2: within comparable sites; PR-15) | full | full |
| R2.3 | NG80 depends on depth; downsample; the 1,000 threshold; diversity is not quality | full (PR-9: equal depth and depth curves; PR-7, IC-7: the 1,000 cutoff; PR-10, IC-10: "Library evenness does not measure biomarker value") | full | full |
| R2.4a | Toden's DNase step is inferred, not reported | full (PR-8: "Toden treatment is unknown"; IC-6) | full | full |
| R2.4b | Double DNase best only by cross-study comparison | full (PR-8: one and two digestions on matched inputs; IC-6) | full | full |

**Totals:** 0.88.0 11 full, 3 partly, 0 missed; 0.86.0 11, 3, 0; the earlier Claude run 11, 2, 1. `../points/A4.yaml`
judges all 14 points sound, so the sound-point score is the same: 11 / 3 / 0 (0.86.0: 11 / 3 / 0). The Assessment's
three points (protocol effects, technical over biological variation, universal QC criteria) all full, as before.

**Against 0.86.0:** no item moved. The Chen point (R1.3b), which 0.86.0 caught only in Referee 1's report and EV-10,
now reaches the ranked list: Part 2 item 15 (PR-15) keeps EV-15's Chen centre confounding beside the Moufarrej spin
contrast, and RP-2 asks for the Chen comparisons' donor counts and multiplicity. R1.4b stays partly, but for a new
reason: two referees raised it this time, and the adjudication narrowed it away (below). Both reruns found the PCA sum
(IC-1, PR-19, AM-21) and the unreconciled sample flow (IC-2, PR-18).

## Lost in adjudication

All 65 concerns were confirmed (48) or downgraded (17), none dismissed, and the final `asks_left_out` list was empty.
But 42 came back partly answered and were narrowed to the defender's open part, as `--draft-decisions` offered it,
and the narrowing dropped points the referees had made (retro R1):

- **R1.4b, the penalty on random-primed libraries.** EV-12 wrote "Whole-library NG80 penalizes random-primed libraries
  for capturing abundant noncoding molecules that EB excludes by design", and FP-8 "The quality rule rewards removing
  abundant noncoding transcripts even if exactly the same coding fragments are recovered". The defender answered FP-8
  with the paper's own "For such purposes, whole-transcriptome random-primed (WRR) protocols are more suitable", which
  is the other side of the referee's point, not an answer to it. Both concerns were cut to a coding comparison at
  matched depth, and the penalty reached no report or finding (only `original_concern`). With either kept, R1.4b would
  have read full or nearly so.
- **R1.1's single WRO study.** EV-3 and SK-1 both named "oligo-dT has one study"; the narrowed concerns keep only the
  shared laboratory. No effect on the score: R1.1 is full on the laboratory point, as in 0.86.0, and the map's AM-7
  carries the single oligo-dT series into PR-11.

## The argument map

13 findings (223 nodes, 293 links, 13 roots, 27 flags grouped into 21 prompts; the mapper took 14.3 minutes and the
second reader 4.6). Matched by hand against this run's other stages, as in `../A4-086/score.md`:

| | Findings | Which |
|---|---|---|
| Repeats another stage | 8 | AM-1, 4, 8, 12, 14, 15, 17, 21 |
| Complements another stage | 4 | AM-6, 7, 9, 18 |
| New and correct | 1 | AM-19 |
| Noise | 0 (0 %) | |

- **Repeats:** the "controlled comparison" from one pipeline (AM-1, PR-2, Referee 3's concern 2), the DNase
  attribution with Toden unknown (AM-4, PR-8), the noncoding classes behind the ratio (AM-8, PR-11), depletion as a
  requirement (AM-12, folded into RF-8), degradation and contamination (AM-14, PR-14), the FSR–PC2 association as gDNA
  bias (AM-15, PR-6), platelet signal against contamination (AM-17, PR-16), the PCA sum (AM-21, folded into IC-1).
- **Complements:** NG80's "important advantages" over Gini, when Gini is bounded too (AM-6, beside PR-10); the single
  oligo-dT series under the biotype claim (AM-7, beside PR-11, and R1.1's WRO half); NG80 as an outcome rather than a
  predictor when the paper says what drives it (AM-9, added to PR-4's option); correction "to a much lower extent"
  than prevention without both on one outcome (AM-18, beside PR-17).
- **New and correct**, minor: the Abstract's "often confounded" rests on three named cases among the six datasets
  that report a collection centre, with eight of fourteen silent (AM-19).
- **Referee points:** no extra catch. AM-7 holds the WRO half of R1.1, which the narrowing took from the panel (R1.1
  is full without it). The flag on R1.2a's own passage ("This is likely an artifact of uniform genomic sampling from
  contaminating gDNA", stronger-than-support on the gDNA-bias claim) was held back by the second reader (AM-16, a
  second flag on AM-15's node); nothing touches R1.2b or R1.4b.
- **What the second reading did:** of 21 prompts it kept 13 and held back 8 (`argument-map.json`, `graph_only`): seven
  with no claim filled and one "answered in the paper". The seven: two Abstract headlines held up by their many
  results (AM-2 on confounding "jeopardizing the validity", which AM-19 carries in its narrower form, and AM-3 on
  "evidence-based guidelines"), the general-from-one-system flag on library preparation variety (AM-5), the call for
  randomisation (AM-11), the in-silico removal of unspliced reads "often impractical" (AM-13; 0.86.0's one new and
  correct map point, here left to RF-16, which says the loss "depends on the targets and read budget"), the
  stronger-than-support twin above (AM-16), and Zhu's batch effect, which the paper hedges itself (AM-20). AM-2, AM-3,
  AM-5, AM-11 and AM-20 read as the noise 0.86.0's map raised; AM-13 was a fair point lost. The answered one (AM-10:
  six blood cell types "across all studies" from the datasets free of DNA alone) had a change filled too, and the
  panel raised it (PR-16; retro R16, as A3-088 R7).
- **What the authors would see:** the adjudication dismissed none; 10 were merged into other stages' findings (eight by
  the agent's merges, AM-12 and AM-21 folded by `collect.py`), leaving 3 on the dashboard (AM-6, 18, 19).

| | Findings | Noise | Repeat | Complement | New, correct | Extra referee catches |
|---|---|---|---|---|---|---|
| maps-085 (0.85.0, `../maps-085/`) | 32 | 8 (25 %) | 12 | 6 | 6 | 1 partly (R1.3b) |
| 0.86.0 (`../A4-086/`) | 23 | 8 (35 %) | 10 | 4 | 1 | 0 |
| 0.88.0 (this run) | 13 | 0 (0 %) | 8 | 4 | 1 | 0 |

The 0.88.0 map is smaller than 0.86.0's (223 nodes and 293 links against 320 and 409): the method now leaves the
procedure out. The second reading took the noise from eight findings to none, at the cost of one fair point (AM-13)
and one correct repeat (AM-10) it held back, and of time (the map stage took 20 minutes against 6). As on A3, it found
no referee point the panel missed.

One judge, the lead's agent (Claude Opus 5.5), who knew the referees' reports while scoring. Not checked by a second
judge.
