**Run folder:** [reviews/20261212T184211Z-da0bb424](reviews/20261212T184211Z-da0bb424/README.md)

[Contamination check](contamination.md) · [Run log](run-log.md) · [Validation](reviews/20261212T184211Z-da0bb424/validate-final.txt)

The blind run finished in **37 minutes 31 seconds**. Both validation commands passed. `paper.md` remains byte-for-byte unchanged. Nothing was committed or pushed.

### Findings by stage

| Stage | Findings | Wall time | Status |
|---|---:|---:|---|
| [Integrity check](reviews/20261212T184211Z-da0bb424/manuscript-integrity-check/stage-report.2.md) | 17 | 26m 03s | Partial |
| [Reference check](reviews/20261212T184211Z-da0bb424/manuscript-reference-check/stage-report.2.md) | 16 | 25m 47s | Partial |
| [Reporting check](reviews/20261212T184211Z-da0bb424/manuscript-reporting-check/stage-report.2.md) | 7 | 4m 33s | Partial |
| [Peer review](reviews/20261212T184211Z-da0bb424/manuscript-peer-review/stage-report.2.md) | 22 | 33m 34s | Complete |

**Argument map separately:** [13 findings](reviews/20261212T184211Z-da0bb424/manuscript-argument-map/stage-report.md), including three major findings, from 27 flags. Wall time was 19m 49s.

Stages overlapped. All 75 original findings are represented in the [46 consolidated findings](reviews/20261212T184211Z-da0bb424/manuscript-dashboard/findings.json).

Validation reports `workflow_complete: false` because figures, supplementary files, external analysis code and some cited texts could not be inspected under the blind conditions.

### Panel recommendations

| Simulated referee | Recommendation |
|---|---|
| Evidence and statistics | Major revision |
| Skeptic | Major revision |
| Practitioner | Major revision |

All three referees, the defender, mapper and second reader ran in fresh Codex sessions. No fallback was needed. They shared the same model. These recommendations are simulated assessments, not predictions of an eLife decision.

### Top five concerns

1. **Analysis population.** The 2,356-library variance model includes reference materials and predictors unavailable for some samples.
2. **Confounding.** Protocol, laboratory and study overlap, limiting attribution of variation to technical factors versus phenotype.
3. **DNA contamination.** Splicing and exon-coverage proxies cannot establish DNA purity or isolate the benefit of double digestion.
4. **Tissue comparison.** The claim that plasma variation exceeds variation across 29 tissues lacks a quantitative dispersion comparison.
5. **Numerical inconsistency.** The reported PCA components sum to 65.35%, whereas the manuscript states 68.35%.

### Three worst moments from the run log

1. Source retrieval took roughly 16 minutes on the first pass, with one nominal 25-second timeout lasting 168 seconds.
2. The quotation checker rejected two accurate but widely separated excerpts and generated repeated numerical false alarms.
3. The adjudication checker flagged 15 omitted specifics, then six more after report compression because it ignored the numbered options. All were resolved.