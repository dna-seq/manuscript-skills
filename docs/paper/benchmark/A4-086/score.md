# A4 on Codex with 0.86.0: the blind rerun scored against the eLife reviews

Run: `reviews/20261211T221604Z-b366b6b5`, Codex CLI with the plugin 0.86.0 (dbd164b) installed, model gpt-6.3-astra.
manuscript-integrity-check, manuscript-peer-review with the default panel (evidence-statistics, skeptic,
practitioner) and the defender, and the optional argument map, each referee, the defender and the mapper a fresh
Codex session; no fallback. `runs.py validate --final` passed; the run took 15 minutes. The run knew nothing of the
paper (`contamination.md`). Scored by the lead's agent against the 14 referee items of `../A4/score.md`, on the same
scale (**full**, **partly**, **missed**); a point counts when it is in a stage report or a finding.

| Item | Point | 0.86.0 (this run) | Claude, main after 149b400 (`../A4/`) |
|---|---|---|---|
| R1.1 | Protocol category inseparable from study and laboratory; one study for WRO | full (PR-2, IC-2: laboratory, specimen and protocol coincide; the single WRO study not named) | full |
| R1.2a | High NG80 put down to gDNA, though other low-FSR datasets do not show it | partly (IC-6, PR-5: a low splice fraction does not measure the DNA fraction, as the Decruyenaere exception shows) | partly |
| R1.2b | What NP80/NG80 adds beyond the biotype composition, and its stability | partly (PR-7, IC-9, PR-13: NG80 is not marker content, and three short RNAs drive it; not its added value or stability) | partly |
| R1.2c | NG80 against FSR, sequencing depth and protocol | full (IC-9, PR-7, Referee 2's concern 4: high NG80 in DNA controls, coverage at comparable depth; IC-8) | full |
| R1.3a | Phenotype pooled into three classes, disease absorbed by Dataset | full (PR-2: separate diseases can have opposing effects; EV-3 asks which phenotype levels entered) | full |
| R1.3b | Centre and phenotype associated in the Chen cellular-origin analysis | full (Referee 1's concern 7: "Site and phenotype overlap in Chen. Show a within-site contrast"; EV-10 under PR-11) | missed |
| R1.3c | Within-dataset analyses, or narrow the conclusion | full (PR-2, IC-2) | full |
| R1.4a | QC thresholds neither explained nor validated against an endpoint | full (IC-8, IC-9, PR-5, PR-7) | full |
| R1.4b | The criteria depend on protocol and penalise WRR, against the paper's own WRR recommendation | partly (IC-8, FP-3 under PR-7: how the ranking moves with the cutoffs; not that they penalise WRR) | full |
| R2.1 | Phenotype variance within studies (Zhu); low variance does not mean irrelevant signal | full (PR-2, IC-2: samples intermingled in two dimensions can still carry disease information) | full |
| R2.2 | Phenotype confounded with collection centre; use an unconfounded cohort | full (PR-2: cohorts with overlapping processing; PR-11, Referee 1's concern 7) | full |
| R2.3 | NG80 depends on depth; downsample; the 1,000 threshold; diversity is not quality | full (PR-7 and Referee 2: comparable depth; IC-8 and FP-3: the 1,000 cutoff; IC-9: diversity is not biomarker content) | full |
| R2.4a | Toden's DNase step is inferred, not reported | full (IC-7, PR-6) | full |
| R2.4b | Double DNase best only by cross-study comparison | full (PR-6) | full |

**Totals:** 0.86.0 11 full, 3 partly, 0 missed; the earlier run 11, 2, 1. The Assessment's three points (protocol
effects, technical over biological variation, universal QC criteria) all full, as before.

**Against the earlier run:** 0.86.0 held every full point but one and caught the one item no run had caught: R1.3b,
which the evidence-statistics referee raised in its report (the merged PR-11 keeps only the Moufarrej sites, so the
Chen point is in Referee 1's report and EV-10, not in the ranked list). It lost R1.4b from full to partly: no referee
said that the thresholds penalise WRR against the paper's own recommendation. Both runs found the PC1 + PC2 sum
(IC-3, PR-17) and the unreconciled sample flow (IC-4, PR-16).

## The argument map

23 findings (320 nodes, 409 links, 36 flags grouped to 23; the mapper took 6.3 minutes). Matched by hand against this
run's other stages, as in `../maps-085/overlap.md` and `../maps-085/score.md`:

| | Findings | Which |
|---|---|---|
| Repeats another stage | 10 | AM-2, 7, 8, 10, 12, 13, 18, 21, 22, 23 |
| Complements another stage | 4 | AM-9, 16, 17, 20 |
| New and correct | 1 | AM-14 |
| Noise | 8 (35 %) | AM-1, 3, 4, 5, 6, 11, 15, 19 |

- **Noise** by cause: Discussion background made roots and flagged major unsupported (AM-4, AM-5); a descriptive
  title on the Abstract's restatement (AM-1); a stated confounding typed causal (AM-3); a hedged "can confound"
  (AM-6); "one system" for the paper's own scope (AM-11); a background sentence on citations (AM-15); an acknowledged
  limitation read as an unanswered attack (AM-19).
- **Repeats** include the PCA sum (AM-23, now caught by the `parts` check: IC-3, PR-17), the DNase attribution (AM-8:
  IC-7, PR-6), the plasma-against-tissue spread (AM-2, AM-12: PR-4, IC-5), and the Chen centre clusters (AM-18, on the
  evidence of Referee 1's concern 7).
- **New and correct**: AM-14, the in-silico removal of unspliced reads "systematically discards all genuine
  single-exon genes" with no result of the paper's own (maps-085's AM-24 made the same point).
- **Referee points**: no extra catch. The three items the panel caught only in part: AM-10 (library diversity
  "mainly driven by" gDNA, from observation) touches R1.2a, AM-9 (NG80's "important advantages" resting on its
  definition) touches R1.2b, both no further than the panel; nothing touches R1.4b. The maps-085 map's one extra catch
  (R1.3b, in part) the panel now caught in full.
- **What the authors would see:** the adjudication merged 14 AM findings into other stages' findings and dismissed 4,
  leaving 5 on the dashboard.

| | Findings | Noise | Repeat | Complement | New, correct | Extra referee catches |
|---|---|---|---|---|---|---|
| maps-085 (0.85.0, `../maps-085/`) | 32 | 8 (25 %) | 12 | 6 | 6 | 1 partly (R1.3b) |
| 0.86.0 (this run) | 23 | 8 (35 %) | 10 | 4 | 1 | 0 |

The grouping of flags (one finding for three or more of a kind under a root) cut the count from 32 to 23 on a larger
map (320 nodes against 142); the noise classes the 0.86.0 rules meant to remove (background roots, hedged guesses)
are still raised (retro R6).

One judge, the lead's agent (Claude Opus 5.5), who knew the referees' reports while scoring. Not checked by a second
judge.
