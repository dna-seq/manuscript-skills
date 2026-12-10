# A4 (plasma cfRNA-Seq workflows): the blind run scored against the eLife reviews

Run: `reviews/20261210T122826Z-adaddcee` (plugin at main after 149b400; Claude Opus 5.5; manuscript-integrity-check,
manuscript-reference-check and manuscript-peer-review with the default panel of the evidence-and-statistics
referee, the skeptic and the field practitioner, then the defender, each a fresh Claude Code session). All three
stages completed and `runs.py validate --final` passed. The run knew nothing of the paper beforehand
(`contamination.md`). Reference: the eLife Assessment and two public reviews of 2026-08-27 (eLife reviewed preprint
112419, https://elifesciences.org/reviewed-preprints/112419), read only after the run finished. Scored by the lead
(Claude), who chose the paper but did not run it. **full**: the run raised the same point; **partly**: a related
point or part of it; **missed**.

## The referees' items

| Item | Point | Run | Where |
|---|---|---|---|
| R1.1 | Protocol category inseparable from study and laboratory; one study for WRO | full | PR-5 |
| R1.2a | High NG80 put down to gDNA, though other low-FSR datasets do not show it | partly | PR-9 (NG80 is maximal for gDNA), not the inconsistency across datasets |
| R1.2b | What NP80/NG80 adds beyond the biotype composition, and its stability | partly | IC-10 (its spread is many times its median), not its added value |
| R1.2c | NG80 against FSR, sequencing depth and protocol | full | PR-9, IC-11 |
| R1.3a | Phenotype pooled into three classes, disease absorbed by Dataset | full | PR-1, IC-2 |
| R1.3b | In the cellular-origin analysis, collection centre and phenotype are associated in the Chen data | missed | — |
| R1.3c | Within-dataset analyses, or narrow the conclusion | full | PR-1 |
| R1.4a | QC thresholds neither explained nor validated against an endpoint | full | PR-10, IC-9 |
| R1.4b | The criteria depend on protocol and penalise WRR, against the paper's own WRR recommendation | full | PR-10 |
| R2.1 | Phenotype variance within studies (Zhu); low variance does not mean irrelevant signal | full | PR-1 (within-dataset fits, the upper tail of genes) |
| R2.2 | Phenotype confounded with collection centre (Fig. 1C); use an unconfounded cohort (Moufarrej) | full | IC-2, PR-1, PR-2 (Moufarrej named) |
| R2.3 | NG80 depends on depth; downsample; the 1,000 threshold; diversity is not quality | full | PR-9, PR-10, IC-11 |
| R2.4a | Toden's DNase step is inferred, not reported | full | PR-6 |
| R2.4b | Double DNase best only by cross-study comparison | full | PR-7 |

**Totals:** 14 items: 11 full, 2 partly, 1 missed. The Assessment's three points (protocol-level effects,
technical over biological variation, universal QC criteria) all full.

## What the run raised that neither referee did

- PC1 and PC2 "68.35%" while the parts are 42.89% and 22.46% (IC-7): **confirmed** in `paper.md`.
- No competing-interests statement while most authors work for the company whose dataset and pipelines the paper
  uses (IC-19): **confirmed**, the paper has none.
- From the authors' own repository (IC-4 to IC-6): the 979 "healthy controls" include the 100 ENCODE tissue samples
  and 8 preterm deliveries; serum and buffy-coat libraries sit in the "plasma" set; the sample flow from 2,799 to
  2,356 does not reconcile. Not checked here.
- No positive control (a known sex or pregnancy signal) shows the reprocessing can see biology (PR-2); the Methods'
  pipeline version differs from the cited release (PR-18, IC-13); one citation does not support its claim (Kraken2).

## Reading

- With the field practitioner on the panel the run caught nearly every referee point, including the within-study
  analyses and the named unconfounded cohort the second referee proposed.
- Misses sorted in `misses.md`.
