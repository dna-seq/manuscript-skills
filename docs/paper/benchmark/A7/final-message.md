**Run folder:** [reviews/20261228T092430Z-4a4a3a13](reviews/20261228T092430Z-4a4a3a13/README.md)

[Run log](run-log.md) · [Contamination check](contamination.md) · [Final validation](reviews/20261228T092430Z-4a4a3a13/validate-final.log)

The blind run took **40m14s**. Validation passed with zero problems. The manuscript's SHA-256 hash is unchanged. No commits or pushes were made.

### Findings by stage

| Stage | Findings | Wall time |
|---|---:|---:|
| [Integrity check](reviews/20261228T092430Z-4a4a3a13/manuscript-integrity-check/stage-report.2.md) | 13 | 15m19s |
| [Reference check](reviews/20261228T092430Z-4a4a3a13/manuscript-reference-check/stage-report.md) | 6 | 13m44s |
| [Reporting check](reviews/20261228T092430Z-4a4a3a13/manuscript-reporting-check/stage-report.md) | 8 | 8m44s |
| [Peer review](reviews/20261228T092430Z-4a4a3a13/manuscript-peer-review/stage-report.2.md) | 22 | 34m30s |

**[Argument map](reviews/20261228T092430Z-4a4a3a13/manuscript-argument-map/reading-note.md)** — 141 nodes, 155 links, 12 structural flags and **4 retained findings**, in 20m22s. All four overlap with panel concerns.

The integrity, reference and reporting stages are marked partial because of unavailable figures, supplementary materials, full texts and live journal guidance. Consequently, validation reports `workflow_complete: false`.

### Panel recommendations

| Simulated eLife referee | Recommendation |
|---|---|
| Evidence and statistics | Major revision |
| Skeptical reader | Major revision |
| Experimental practitioner | Major revision |

All three referees and the defender ran in separate fresh Codex sessions using the same model. Of 58 original concerns, 49 were confirmed and nine downgraded after adjudication. There were 34 partial answers.

### Top five concerns

1. **Variant attribution.** Whole mitochondrial genome transfers cannot isolate the effects of individual nucleotide substitutions.
2. **Donor accounting.** Figure 1 describes eight donors, while Results and Discussion describe seven, undermining reproducibility of the correlation.
3. **Replication and statistics.** Single-clone functional measurements, unclear experimental units and possible dependence on Cyb3 weaken the principal associations.
4. **Treatment and mechanism.** Selected clone outcomes cannot establish reversal, exclude preferential outgrowth or demonstrate NAD⁺–PARP1 mediation.
5. **Human inheritance.** The selected pedigrees and sparse carrier counts provide insufficient evidence for mitochondrial transmission of long telomeres.

### Three worst moments from the run log

1. **Mapper failure.** The generated no-command brief prevented the first mapper from reading its inputs. A fresh retry with the complete inputs embedded in the brief succeeded.
2. **Numerical blind spots.** The automated checker missed the seven/eight discrepancy and ambiguous *p* value. Independent calculation reproduced 0.153 only after pooling two groups.
3. **Conflicting map instructions.** The skill's prose and installed script disagree about partial answers. Following the script retained four findings that a literal reading of the prose would have excluded.

All original attempts, workarounds and adjudication evidence are retained in the run folder.