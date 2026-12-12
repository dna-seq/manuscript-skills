**Blind benchmark finished.** Both validation commands passed with zero problems. `paper.md` remains unchanged. No commits or pushes were made.

[Run folder](reviews/20261212T180402Z-e42955dd/README.md) · [Run log](run-log.md) · [Contamination check](contamination.md)

`reviews/20261212T180402Z-e42955dd/`

### Findings by stage

| Stage | Findings | Wall time | Status |
|---|---:|---:|---|
| [Integrity check](reviews/20261212T180402Z-e42955dd/manuscript-integrity-check/stage-report.md) | 15 | 11m 12s | Partial |
| [Reference check](reviews/20261212T180402Z-e42955dd/manuscript-reference-check/stage-report.md) | 5 | 5m 53s | Partial |
| [Reporting check](reviews/20261212T180402Z-e42955dd/manuscript-reporting-check/stage-report.md) | 6 | 6m 51s | Partial |
| [Peer review](reviews/20261212T180402Z-e42955dd/manuscript-peer-review/stage-report.md) | 23 | 33m 22s | Completed |
| [Argument map](reviews/20261212T180402Z-e42955dd/manuscript-argument-map/reading-guide.md) | **16** | **19m 44s** | Completed |

The argument map contributed four additional questions beyond the panel. Stage timings overlap. Total elapsed time was 37m 29s.

The three partial stages reflect unavailable code, numerical tables, figures, supplementary material and restricted external verification. Consequently, validation reports `valid: true` and `workflow_complete: false`.

### Panel recommendations

| Simulated referee | Recommendation |
|---|---|
| Software and methods | Major revision |
| Skeptical reader | Major revision |
| Microscopy practitioner | Major revision |

Every referee, the defender and both argument-map readers completed fresh Codex sessions. No fallback was needed. The defender found 24 partial answers and 38 unanswered concerns among the 62 submitted.

### Top five concerns

1. **Benchmark independence.** Missing specimen-level split records leave test isolation and design-selection independence unresolved.
2. **Headline performance.** The 38.1% gain lacks reproducible matching, aggregation and comparable tuning details.
3. **Dataset discrepancy.** Six annotated images in Data availability remain unreconciled with seven benchmark volumes containing 1,543 neurons.
4. **Optical correction.** Segmentation improvements do not establish that the Zernike layer physically corrects aberrations.
5. **Downstream validity.** Volumetric overlap on predominantly nuclear datasets cannot establish membrane or protein-localization accuracy.

### Three worst moments from the run log

1. **DOI routing.** Two scans exited 3 because six cited arXiv DOIs used an excluded API. Permitted DOI metadata resolution recovered all six.
2. **Inconsistent venue guidance.** The venue catalogue omitted a bundled eLife software-licensing condition that may conflict with the manuscript’s non-commercial licence.
3. **Incorrect automatic grouping.** The plugin merged unrelated concerns, including annotation quality and training speed, and subsequently missed an argument-map duplicate. Explicit regrouping and a second collection resolved these issues.