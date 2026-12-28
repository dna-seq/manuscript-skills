**All three referees recommend major revision.** The blind run finished in 46m59s. `paper.md` remains unchanged, verified by SHA-256. No commits or pushes were made.

[Run folder](reviews/20261228T092456Z-3f93f8c8/) · [Run log](run-log.md) · [Contamination check](contamination.md) · [Validation](reviews/20261228T092456Z-3f93f8c8/validation.txt)

### Findings by stage

| Stage | Findings |
|---|---:|
| [Integrity](reviews/20261228T092456Z-3f93f8c8/manuscript-integrity-check/stage-report.md) | 17 |
| [References](reviews/20261228T092456Z-3f93f8c8/manuscript-reference-check/stage-report.md) | 6 |
| [Reporting](reviews/20261228T092456Z-3f93f8c8/manuscript-reporting-check/stage-report.2.md) | 10 |
| [Peer review](reviews/20261228T092456Z-3f93f8c8/manuscript-peer-review/stage-report.md) | 28 |
| [Argument map](reviews/20261228T092456Z-3f93f8c8/manuscript-argument-map/stage-report.md) | **8** |

The argument map took **24m52s**, retaining eight of 17 structural flags. The [combined inventory](reviews/20261228T092456Z-3f93f8c8/manuscript-dashboard/findings.2.json) contains 41 distinct findings after merging overlaps.

### Panel recommendations

| Referee | Recommendation |
|---|---|
| Evidence and statistics | Major revision |
| Skeptic | Major revision |
| Practitioner | Major revision |

All referees and the defender ran in separate fresh Codex sessions. Of 77 concerns, 64 were confirmed, 11 downgraded and two refuted.

### Top five concerns

1. **Correlation statistics.** Both Figure 2 p-values fit signed correlations with ten observations, raising a possible R² labeling error.
2. **Confounding.** Three sequencing series, potentially shared controls and developmental temperature differences complicate cross-strain comparisons.
3. **Group selection.** The strongest opposing-expression comparison uses four of six group 1 mutants, with insufficient justification.
4. **Causal interpretation.** Opposing expression patterns do not establish distinct causal mechanisms of longevity.
5. **Internal inconsistencies.** The screening allocations total 115 rather than 116, three transcription factors remain unclassified, and enrichment thresholds disagree.

### Three worst moments from the log

- The mapper’s no-command brief prevented it from reading its inputs. A fresh session succeeded with the same material embedded inline.
- The numerical checker missed central discrepancies, and my first independent probability calculation contained an off-by-one error. All 16 corrected probabilities were subsequently verified.
- The registry scan left all 65 titles uncompared automatically, requiring manual inspection, while the FastQC link remained unanswered after retry.

**Validation passed with zero problems.** The workflow correctly retains partial coverage for integrity, references and reporting because figures, spreadsheets, code, full source texts and current journal instructions were unavailable within the blind review constraints. The automated scanner also checked HTTP response codes for manuscript links, without inspecting their contents.

[Reporting audit](paper.reporting-audit.md) · [Availability review](paper.availability.md)