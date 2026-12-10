Run folder `reviews/20261210T172338Z-7ade4276` · [Run index](reviews/20261210T172338Z-7ade4276/README.md) · [Run log](run-log.md) · [Contamination check](contamination.md)

| Stage | Findings | Status |
|---|---:|---|
| [Integrity check](reviews/20261210T172338Z-7ade4276/manuscript-integrity-check/stage-report.md) | 21 | Partial coverage |
| [Peer review](reviews/20261210T172338Z-7ade4276/manuscript-peer-review/stage-report.2.md) | 26 | Completed |

Final validation passed. The integrity audit was limited by the missing figure images, table bodies, supplement and raw runs, and by the blindness restrictions on live venue and repository checks. `paper.md` matched its original hash. No commit or push was made.

**Panel recommendations.** The software and methods referee, skeptical referee, and microscopy practitioner each recommended **major revision** on the simulation’s four-way scale. The exact eLife reviewer form was unavailable under the blindness rules. All three referees and the defender completed separate fresh Codex sessions.

**Top five concerns**

1. Benchmark settings leave tuning parity unresolved, especially the zero-shot Cellpose-SAM substitution and StarDist’s fourfold input downsampling.
2. The benchmark needs specimen-level split assignments, explicit instance matching and score aggregation, and paired fold results to establish how stable the ranking is.
3. The Zernike ablation measures segmentation gains. Physical correction of microscope aberrations needs a direct test.
4. The reported 15% Mouse Skull gain combines GeoCaps routing with label hints and leaves their individual effects and split-error rates unresolved.
5. High instance IoU does not validate local boundary accuracy for membrane dynamics or protein localization.

**Three worst moments in the run log**

1. The live venue and repository workflows conflicted with blindness, so I used the cached eLife catalogue and the offline availability check.
2. The StarDist DOI lookup supplied no full text, a retry failed on a required field, and an arXiv identifier I guessed returned a cosmology paper. I excluded it and left passage support unresolved.
3. The referee checker interpreted “existing approaches” as a prior-work allegation and rejected two records. I corrected the derived merge, preserved the original seat outputs, and reran the checker before defence.