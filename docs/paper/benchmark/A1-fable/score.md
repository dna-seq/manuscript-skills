# A1 on Fable 5.2: the blind run scored against the eLife reviews

Run: `reviews/20261210T130038Z-74c4da2c`, the coordinator and every seat on Fable 5.2 (D12: Opus 5.5's safeguards had
stopped the first A1 run), plugin at main after 149b400. manuscript-integrity-check, manuscript-reference-check and
manuscript-peer-review with the default panel (evidence-statistics, skeptic, practitioner) and the defender, each a
fresh session. All three stages finished; `runs.py validate --final` valid. The paper's text here
(`paper.md`) is the corrected conversion, saying the two tables are images. Scored by the lead against the same 20
referee items as `../A1/score.md`.

| Item | Point | Fable run | Opus run (raw seats, unfinished) |
|---|---|---|---|
| R1.1a | Male-specific healthspan with no hermaphrodite comparison | full (PR-6, IC-6) | full |
| R1.1b | Observational; conclusions beyond the experiments | full (PR-14, IC-8) | full |
| R1.2 | Lipids claimed as the cause | full (IC-7) | full |
| R1.3a | No genotype-by-sex interaction test | full (PR-4) | missed |
| R1.3b | Replicates shown apart, pooled in the tests | full (PR-3) | full |
| R1.4 | Prior work on sex-specific worm ageing; "unstudied" | full (PR-12, RF-9: the uncited 2025 study of DAF-2 in males) | partly |
| R1.5 | Males per plate, sexes apart, censoring | full (PR-1, PR-3, IC-12) | full |
| R1.6 | Heat-shock males; groups not treated alike | full (PR-5) | full |
| R2.1 | One allele, background mutations | full (PR-9) | full |
| R2.2 | Males single or grouped, how many censored | full (PR-1) | full |
| R2.3 | Male-male interaction as an explanation | full (PR-1) | partly |
| R2.4 | Wild-type length rising late; check the measurement | partly (PR-8, IC-10) | partly |
| R2.5 | Plate-leaving may differ by genotype | full (PR-3) | full |
| R2.6 | The palmitic acid barrier changes body size | full (PR-16, RF-2) | missed |
| R3.1 | Incremental on earlier daf-2 male work | full (PR-12, RF-5) | partly |
| R3.2 | The epistasis experiment run once | full (PR-5: no repeats, no concurrent daf-2 males) | partly |
| R3.3 | Hermaphrodite daf-2 unusual | full (PR-2, IC-2) | full |
| R3.4 | Somatic versus embryonic fat | missed | missed |
| R3.5 | The fatty-acid barrier as a source of the lipid phenotype | full (PR-16: "may modify growth and/or metabolism") | missed |
| R3.6 | Link lipid to longevity mechanistically | full (IC-7) | full |

**Totals:** Fable 18 full, 1 partly, 1 missed; the Opus run 12, 5, 3. The two runs differ in more than the model:
the Fable run finished every stage and had the field practitioner and the reference check, and the barrier point
(R2.6, R3.5) came from the reference check reading the cited source. The one miss is taste (`../A1/misses.md`).

## What the run raised that no referee did

The cited Wang 2008 ties longevity to fat breakdown, against the sentence citing it (RF-1); a mouse study cited for
lifespan extension concludes there is none (RF-6, as the Opus run found); "Twice as Long" over ratios of three to
five (IC-3); two Funding sections and no competing-interests statement (IC-21).
