# Finding check: paper.md

This check read 41 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 41 of them quote the manuscript word for word and give every required field, so they go on to the report. The 41 findings that passed fall into 20 groups that share text, a group label or a near-identical concern. Of 14 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for eLife: major revision. The genomics benchmark fits a Research Article, but its main inference depends on reconstructing the fitted cohort and separating pooled study differences from within-study phenotype effects. Reanalysis of the existing data and more limited claims about contamination, dispersion and workflow performance could resolve the central concerns. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-7, EV-8, EV-9, EV-10, EV-11 and EV-12. Of those, adjudication narrowed EV-2, EV-3, EV-4, EV-7, EV-8, EV-9, EV-10, EV-11 and EV-12: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for eLife: major revision. The cross-study resource fits eLife’s genomics and bioinformatics scope and can support a useful Research Article. The authors need to reconcile the fitted cohort, distinguish within-study from pooled variation and bring the tissue comparison, quality recommendations and microbial claims within the evidence. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8, SK-9, SK-10, SK-11 and SK-12. Of those, adjudication narrowed SK-1, SK-3, SK-5, SK-6, SK-7, SK-8, SK-9, SK-10 and SK-11: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for eLife: major revision. This genomics benchmark fits eLife’s scope and could inform experimental design. The central comparisons need a documented plasma-only analysis and recommendations tied to the measured endpoints, which the authors can address with existing data and narrower claims. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7, FP-8 and FP-9. Of those, adjudication narrowed FP-1, FP-3, FP-5, FP-7, FP-8 and FP-9: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-2, EV-3, SK-1 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G1).
In Abstract and Results, Figure 5G, the manuscript reads "Our analysis reveals that the donor phenotype typically explains a negligible [...] protocol choice, genomic DNA contamination levels and library diversity." (line 5).
In Results, Determinants of cfRNA profile variation, Figure 5G, the manuscript reads "This analysis confirmed that the Broad Protocol Category (BPC) is the primary [...] variation, explaining the largest fraction of variance across genes." (line 99).
Finding EV-2 states the concern as follows. Can the BPC association be separated from specimen and laboratory in a plasma-only partition with independent laboratory contrasts and leave-one-laboratory-out checks?
The defence pass verdict is confirmed for EV-2, EV-3, SK-1 and FP-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-16 and FP-9, written by two simulated referees (evidence-statistics and practitioner; group G2).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Supplementary Figure 2G, the manuscript reads "This disparity strongly suggests varying contamination levels during [...] true biological differences in circulating microbial RNA abundance unlikely." (line 49).
In Discussion, contamination paragraph and Results, Figure 2B, the manuscript reads "We demonstrate that the low concentration and highly degraded nature of cfRNA [...] particularly susceptible to contamination from both human and microbial gDNA." (line 121).
Finding EV-16 states the concern as follows. The attribution to experimental contamination remains unresolved without phenotype-stratified comparisons and evidence separating microbial input from loss of endogenous RNA.
The defence pass verdict is confirmed for EV-16 and FP-9.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-7, SK-5 and FP-1, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Results, Genomic DNA contamination, Figure 3A, the manuscript reads "Based on these metrics, we classified dataset batches with a median FSR > 10% or FER > 75% as “gDNA-free”." (line 61).
Finding EV-7 states the concern as follows. What justifies the two numerical cutoffs, and how do per-library and alternative cutoffs affect membership and PCA? Purity of the 1,586 samples lacks independent calibration.
The defence pass verdict is confirmed for EV-7, SK-5 and FP-1.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-7, written by one simulated referee (practitioner; group G4).
In Results, Impact of protocol on cfRNA library diversity, Figure 3C, the manuscript reads "The high srpRNA fraction observed in the ENCODE bulk tissue data (mean: 48.32 [...] reliance on random priming, the same method used by the WRR cfRNA protocols." (line 71).
Finding FP-7 states the concern as follows. What fraction of assigned fragments comes from the three RN7SL genes, and how does removing only them change NG80? The TPM share cannot isolate sequencing burden or a priming effect.
The defence pass verdict is confirmed for FP-7.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 5. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-10 and SK-11, written by two simulated referees (evidence-statistics and skeptic; group G5).
In Results, Cellular origin, Figure 4B and Supplementary Figure 6D, the manuscript reads "Clustering samples based on relative MCT contribution revealed that [...] was primarily driven by pre-analytical variables rather than donor phenotype" (line 81).
Finding EV-10 states the concern as follows. Do within-phenotype center and within-center phenotype contrasts with uncertainty support the proposed ranking? Moufarrej site and centrifugation remain inseparable in the comparison described.
The defence pass verdict is confirmed for EV-10 and SK-11.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 6. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-4 and SK-3, written by two simulated referees (evidence-statistics and skeptic; group G6).
In Results, Figure 5C–E and G, the manuscript reads "**Consistent with this protocol-driven separation, the primary driver of cell-free transcriptome variation was library diversity** (measured by NG80, [Fig." (line 91).
Finding EV-4 states the concern as follows. How do protocol and phenotype components change without expression-derived covariates? Preserving fitted disease coefficients does not establish that all biological variation survives removal of NG80-associated expression.
The defence pass verdict is confirmed for EV-4 and SK-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-5, SK-4 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G7).
In Results, Figure 5A, Determinants of cfRNA profile variation, the manuscript reads "Remarkably, the variation observed even within the gDNA-free cfRNA-Seq datasets [...] across 29 different tissues sampled from 4 individuals in ENCODE samples" (line 97).
Finding SK-4 reports something missing from Results, Figure 5A and Abstract; the referee looked in Results, Determinants of cfRNA profile variation, Figure 5A legend, Methods, Dimensionality reduction and Supplementary Figure 7 (not supplied).
Finding EV-5 states the concern as follows. A visual comparison on axes learned from the pooled libraries gives no estimate of total within-group dispersion. The larger plasma collection can occupy a wider range by sample size alone, and tissues from four donors are repeated observations.
The defence pass verdict is confirmed for EV-5, SK-4 and FP-6.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 8. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-8, SK-6 and FP-2, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G8).
In Recommendations for cfRNA-Seq studies, Figure 6, the manuscript reads "Our analysis suggests double DNase treatment as a highly effective approach producing the most consistent high-quality libraries among all non-EB protocols." (line 109).
Finding EV-8 reports something missing from Recommendations for cfRNA-Seq studies, Figure 6; the referee looked in Results, Genomic DNA contamination, Recommendations and Figure 6 legend, Methods, Flomics cfRNA-Seq library preparation and Supplementary Figure 9 (not supplied).
Finding SK-6 reports something missing from Results, Recommendations for cfRNA-Seq studies, Figure 6; the referee looked in Results, Genomic DNA contamination, Recommendations and Figure 6 legend, Methods, Flomics cfRNA-Seq library preparation and Supplementary Table 1 and Figure 9 (not supplied).
Finding FP-2 reports something missing from Recommendations for cfRNA-Seq studies, Figure 6; the referee looked in Results, Genomic DNA contamination, Recommendations and Figure 6 legend, Methods, Flomics cfRNA-Seq library preparation and Supplementary Figure 9 (not supplied).
Finding EV-8 states the concern as follows. No matched single-versus-double comparison estimates the incremental benefit or its uncertainty among non-EB workflows. Toden treatment cannot be taken as confirmed.
The defence pass verdict is confirmed for EV-8, SK-6 and FP-2.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-11 and SK-8, written by two simulated referees (evidence-statistics and skeptic; group G9).
In Results, Figure 5F and Supplementary Figure 8A–B, Recommendations, the manuscript reads "Finally, while **we find that human gene quantification is generally robust against microbial sequence interference regardless of fragment length**, we identify an [...]" (line 115).
Finding EV-11 states the concern as follows. Do gene-level changes vary with abundance, microbial fraction and length relative to random removal? Handling of unclassified reads and the true origin of removed reads remain unclear.
The defence pass verdict is confirmed for EV-11 and SK-8.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-12, SK-9 and FP-8, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G10).
In Recommendations and Methods, Microbial reads cross-mapping analysis, the manuscript reads "[...] length, **we identify an effective sequencing fragment length (EFL) of at least 100 bp as a requirement for cfRNA-Seq studies involving phylogenetic profiling.**" (line 115).
Finding EV-12 states the concern as follows. How was mean EFL calculated and why was 100 bp chosen? The comparison does not locate a taxonomic accuracy threshold within workflows using known origins.
The defence pass verdict is confirmed for EV-12, SK-9 and FP-8.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-9, SK-7 and FP-3, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G11).
In Discussion and Recommendations, Figures 3B–D and 6, the manuscript reads "To assess the actual biomarker information content of cfRNA samples, we propose NG80 as a straightforward and intuitive metric for evaluating library diversity." (line 123).
Finding EV-9 states the concern as follows. Does FER replace FSR alone or the combined rule, and how stable is the ranking to the NG80 and FSR cutoffs? Matched-depth coding breadth and independent biomarker performance remain untested.
The defence pass verdict is confirmed for EV-9, SK-7 and FP-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-10, written by one simulated referee (skeptic; group G12).
In Discussion, paragraph 5, the manuscript reads "[...] remains a vital future perspective, **these results suggest that experimental standardization is the only reliable path to robust cfRNA biomarker discovery.**" (line 127).
Finding SK-10 states the concern as follows. Failure to recover PCA clusters does not establish that only standardization supports reproducible biomarkers. Is recovery of disease signatures across independent batches evaluated for competing strategies?
The defence pass verdict is confirmed for SK-10.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-10, written by one simulated referee (practitioner; group G13).
In Methods, Primary and secondary bioinformatics analysis and RNA library diversity analysis, the manuscript reads "The NG80 metric (number of genes accounting for 80% of a sequencing library’s [...] counts matrix as input, as produced by the standard nf-core/rnaseq pipeline." (line 206).
Finding FP-10 reports something missing from Methods, Primary and secondary bioinformatics analysis and RNA library diversity analysis; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, RNA library diversity analysis and Supplementary Table 2 (not supplied).
Finding FP-10 states the concern as follows. Which transcriptome records reached Salmon in each branch, were marked duplicates excluded, and what assigned-fragment denominator entered NG80? The sensitivity of protocol rankings to comparable duplicate handling remains unknown.
The defence pass verdict is confirmed for FP-10.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 14. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, SK-2 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G14).
In Methods, Variance partition analysis and Cell type of origin deconvolution, Figure 5G, the manuscript reads "The analysis was done on the full cohort of 2,356 samples." (line 224).
Finding SK-2 reports something missing from Methods, Variance partition analysis and Cell type of origin deconvolution, Figure 5G; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Figure 5G legend and Supplementary Table 1 (not supplied).
Finding EV-1 states the concern as follows. Platelet contribution enters as a fixed effect, yet deconvolution explicitly covered only gDNA-free cfRNA datasets. Phenotype was unavailable for 66 samples as well, so complete cases, imputation and an explicit unknown category would each yield different comparisons.
The defence pass verdict is confirmed for EV-1, SK-2 and FP-4.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Then the writing

### 15. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G15).
In Recommendations for cfRNA-Seq studies, custom protocols, the manuscript reads "We cannot recommend custom protocols at this time, as they often produced [...] bioinformatics pipeline settings, which hinders cross-study comparison." (line 113).
Finding FP-11 states the concern as follows. How do the two Giráldez arms perform separately on their intended fragments? The shared pipeline cannot by itself establish poor recovery of short RNA.
The defence pass verdict is downgraded for FP-11.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 16. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-13 and SK-12, written by two simulated referees (evidence-statistics and skeptic; group G16).
In Results, Figure 1B and Methods, Dataset and sample inclusion criteria, the manuscript reads "The cohorts represented a wide range of conditions, including healthy controls (N=979), various cancers (N=739), and non-cancer diseases (N=572)." (line 33).
In Methods, Dataset and sample inclusion criteria and Batch effect correction by linear modeling, the manuscript reads "Only plasma cfRNA-Seq datasets were taken into account in this analysis (i.e., [...] buffy coat”, “Ibarra serum” as well as “Wei” (cfDNA) and ENCODE (tissue RNA)." (line 232).
Finding EV-13 reports something missing from Methods, Dataset and sample inclusion criteria and Batch effect correction by linear modeling; the referee looked in Introduction, Methods, Dataset and sample inclusion criteria, Methods, Batch effect correction by linear modeling and Supplementary Table 1 (not supplied).
Finding EV-13 states the concern as follows. Subtracting 90 cfDNA and 100 tissue libraries from 2,356 leaves exactly 2,166, with no allowance for Ibarra buffy coat or serum if present. The stated exclusions also total 443 before the separate 1,494 ENCODE exclusions, already exhausting the difference between 2,799 and 2,356.
The defence pass verdict is confirmed for EV-13 and SK-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 17. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-6 and SK-13, written by two simulated referees (evidence-statistics and skeptic; group G17).
In Results, Figure 5A, the manuscript reads "PCA revealed that the first two components (PC) captured 68.35% of the total variation (42.89% for PC1 and 22.46% for PC2, [Fig. 5A](#fig5))." (line 87).
Finding EV-6 states the concern as follows. The two reported components sum to 65.35%, three percentage points below the reported total.
The defence pass verdict is confirmed for EV-6 and SK-13.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-15, written by one simulated referee (evidence-statistics; group G18).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Figure 2B, the manuscript reads "[...] fraction was primarily composed of microbial (i.e., fungal or bacterial) sequences (**50.2 +/- 26.6% mean +/- SD, excluding Kraken2-unclassified reads**, [Fig." (line 47).
Finding EV-15 states the concern as follows. What exact denominators were used for WRR, EB and WRO, and what fraction of all reads was both classified as microbial and unmapped to human?
The defence pass verdict is downgraded for EV-15.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-14, written by one simulated referee (skeptic; group G19).
In Discussion, paragraphs 1–2 and final Introduction paragraph, the manuscript reads "ours is the first to systematically investigate this issue at such a [...] controlled, uniform bioinformatics pipeline, leading to several novel findings." (line 119).
Finding SK-14 states the concern as follows. What defined comparison substantiates either first-at-scale statement? The scope of the joint analysis is described, but priority for its individual contributions remains unverified.
The defence pass verdict is downgraded for SK-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reference-check; mention it there rather than as a referee concern.

## Before submission, once the code is final

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-14, written by one simulated referee (evidence-statistics; group G20).
In Methods, Primary and secondary bioinformatics analysis, reference 31 and Code availability, the manuscript reads "[...] processed using the nf-core/rnaseq^[31]^ Nextflow^[32]^ **pipeline (version 3.8.1, [Fig. 1D](#fig1))** from raw data (FASTQ files), using STAR^[33]^ as the read [...]" (line 182).
Finding EV-14 reports something missing from Methods, Primary and secondary bioinformatics analysis, reference 31 and Code availability; the referee looked in Primary and secondary bioinformatics analysis, Microbial reads cross-mapping analysis, RNA library diversity analysis, Code availability, Reference 31 and Supplementary Table 2 (not supplied).
Finding EV-14 states the concern as follows. Reference 31 names nf-core/rnaseq v3.18.0 while Methods names 3.8.1, and the linked analysis scripts point to a moving dev branch. The supplied text does not pin the revisions used for the in-house workflows.
The defence pass verdict is confirmed for EV-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (evidence-statistics): major concerns: EV-2 (concern 1), EV-3 (concern 1), EV-16 (concern 2), EV-7 (concern 3), EV-10 (concern 5), EV-4 (concern 6), EV-5 (concern 7), EV-8 (concern 8), EV-11 (concern 9), EV-12 (concern 10), EV-9 (concern 11), EV-1 (concern 14), EV-13 (concern 16) and EV-6 (concern 17); minor concerns: EV-15 (concern 18) and EV-14 (concern 20); questions for the authors: none.
- A simulated referee (practitioner): major concerns: FP-5 (concern 1), FP-9 (concern 2), FP-1 (concern 3), FP-7 (concern 4), FP-6 (concern 7), FP-2 (concern 8), FP-8 (concern 10), FP-3 (concern 11), FP-10 (concern 13) and FP-4 (concern 14); minor concerns: FP-11 (concern 15); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-1 (concern 1), SK-5 (concern 3), SK-11 (concern 5), SK-3 (concern 6), SK-4 (concern 7), SK-6 (concern 8), SK-8 (concern 9), SK-9 (concern 10), SK-7 (concern 11), SK-10 (concern 12), SK-2 (concern 14), SK-12 (concern 16) and SK-13 (concern 17); minor concerns: SK-14 (concern 19); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 6 criteria; 6 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **EV-8**, raised by a simulated referee (evidence-statistics), reads "No matched single-versus-double comparison estimates the incremental benefit or its uncertainty among non-EB workflows. Toden treatment cannot be taken as [...]" The concern reads like a claim about prior work (read from "incremental"), but it is marked as not being one (external_claim is false); check that it names no existing work.

## Prior work named in findings

- **SK-14** names Verwilt et al. (2020), https://doi.org/10.1073/pnas.2001675117. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names Li et al. (2022), https://doi.org/10.1186/s12864-022-08785-1. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names exRNAQC Consortium (2025), https://doi.org/10.1038/s41467-025-58607-7. Its identity is not confirmed: resolved in Crossref to another work than the citation names: "Blood collection tube and RNA purification method recommendations for extracellular RNA transcriptome profiling".
- **SK-14** names Vorperian et al. (2022), https://doi.org/10.1038/s41587-021-01188-9. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names Nesselbush et al. (2025), https://doi.org/10.1038/s41586-025-08834-1. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names Van et al. (2024), https://doi.org/10.1002/1878-0261.13647. Its identity is not confirmed: resolved in Crossref to another work than the citation names: "Subpar reporting of pre‐analytical variables in <scp>RNA</scp>‐focused blood plasma studies".
- **SK-14** names Wood et al. (2019), https://doi.org/10.1186/s13059-019-1891-0. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-2** names exRNAQC Consortium (2025), Blood collection tube and RNA purification method recommendations for extracellular RNA transcriptome profiling, https://doi.org/10.1038/s41467-025-58607-7. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
