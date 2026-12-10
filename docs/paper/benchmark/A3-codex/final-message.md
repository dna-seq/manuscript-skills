Run folder `reviews/20261210T125427Z-d1a5a5a7` · [Run index](reviews/20261210T125427Z-d1a5a5a7/README.md) · [Run log](run-log.md) · [Contamination check](contamination.md)

Both stages passed `stage_check.py`, and `runs.py validate --final` found no validation problems. Both stages are marked partial because the figure images, table bodies, supplement, local code, and some citation evidence were unavailable. Live venue rules were outside the blind scope. Fresh Codex sessions failed, so one agent ran all four passes sequentially. `paper.md` was unchanged.

| Stage | Findings | Wall time |
|---|---:|---:|
| [Integrity check](reviews/20261210T125427Z-d1a5a5a7/manuscript-integrity-check/stage-report.md) | 22 | 16m 11s |
| [Simulated peer review](reviews/20261210T125427Z-d1a5a5a7/manuscript-peer-review/stage-report.md) | 13 distinct findings from 19 referee concerns | 9m 53s |

**Panel recommendations.** All three simulated referees recommended **major revision** on the panel’s scale. The software reviewer focused on benchmark fairness and reproducibility. The skeptic focused on optical and architectural claims. The microscopy practitioner focused on label definitions, applicable comparators, and performance on new samples. eLife publishes an assessment for Reviewed Preprints.

**Top five concerns**

1. The zero-shot Cellpose-SAM substitution and unclear StarDist-3D downsampling can change the benchmark ranking.
2. Missing split membership, instance-matching rules, and fold-level results make the accuracy lead hard to verify.
3. The ablations do not isolate GeoCaps routing from label hints or establish that it reduces splits of large objects.
4. Small segmentation gains do not establish that the Zernike layer corrects physical microscope aberrations.
5. The stated non-commercial license may conflict with the recorded eLife Tools and Resources open-source condition.

**Three worst moments from the log**

1. Every fresh referee and defender launch failed with a read-only filesystem error. The initial CLI check hid the underlying error.
2. The merge script treated retry-folder suffixes as referee names, so all three recommendations failed validation until the labels were normalized.
3. The online scanner required a wrapper to enforce the blind source limits. It took roughly 12 minutes and still needed a separate registry check to recover five unanswered DOI lookups.