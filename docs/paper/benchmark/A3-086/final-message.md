## Blind benchmark results

**Run folder:** [reviews/20261211T215944Z-e562b76d](reviews/20261211T215944Z-e562b76d/README.md)

[Run log](run-log.md) · [Contamination check](contamination.md) · [Final validation](reviews/20261211T215944Z-e562b76d/validation.json)

All three referees, the defender and the argument mapper completed fresh Codex sessions. No fallback was needed. `paper.md` remains byte-for-byte unchanged.

### Findings by stage

| Stage | Findings | Status |
|---|---:|---|
| [Integrity check](reviews/20261211T215944Z-e562b76d/manuscript-integrity-check/stage-report.md) | 14 | Partial |
| [Reference check](reviews/20261211T215944Z-e562b76d/manuscript-reference-check/stage-report.md) | 1 | Partial |
| [Reporting check](reviews/20261211T215944Z-e562b76d/manuscript-reporting-check/stage-report.md) | 4 | Partial |
| [Peer review](reviews/20261211T215944Z-e562b76d/manuscript-peer-review/stage-report.md) | 20 | Completed |

**Argument map, separately:** [54 findings](reviews/20261211T215944Z-e562b76d/manuscript-argument-map/stage-report.md) from 74 structural flags, 251 nodes and 290 links. Wall time was 439 seconds.

Final validation passed with zero problems. The workflow retains partial statuses because the blind protocol restricted external checks, and figure images, table bodies, supplementary material and implementation files were unavailable.

### Panel recommendations

| Simulated referee | Recommendation |
|---|---|
| Evidence and statistics | Major revision |
| Skeptic | Major revision |
| Microscopy practitioner | Major revision |

These use the panel’s recommendation scale. The bundled eLife entry lacked its reviewer form.

### Top five concerns

1. **Evaluation independence.** Specimen-level separation, fold membership and data used for design decisions remain unclear.
2. **Benchmark fairness.** Penumbria received extensive tuning, while baseline budgets and the Platy-CBG switch to zero-shot Cellpose require clarification.
3. **Dataset consistency.** Seven zebrafish volumes and 1,543 annotations are claimed, but availability describes six images without a retrieval link.
4. **Quantitative reproducibility.** Matching rules, aggregation, paired uncertainty and the headline 38% improvement cannot be independently reconstructed.
5. **Mechanistic claims.** Segmentation gains do not establish optical correction, routing-specific benefits or downstream membrane measurement accuracy.

### Three worst moments from the run log

1. **Citation extraction failed silently.** The sampler identified the intensity range `[0, 1]` as citations while missing the actual double-bracket citations. I reconstructed 43 cited sentences manually.
2. **The Codex model identifier failed.** The generic `gpt-6` identifier was rejected. The configured host model, `gpt-6.3-astra`, subsequently completed every session.
3. **The argument map generated false alarms.** It treated equivalent descriptions of the 0.1–0.9 IoU range as conflicting quantities. Adjudication dismissed that finding and distinguished procedural descriptions from unsupported scientific claims.