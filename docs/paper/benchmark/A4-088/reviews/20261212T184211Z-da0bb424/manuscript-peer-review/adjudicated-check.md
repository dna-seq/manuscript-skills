# Finding check: paper.md

This check read 65 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 65 of them quote the manuscript word for word and give every required field, so they go on to the report. The 65 findings that passed fall into 20 groups that share text, a group label or a near-identical concern. Of 23 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for eLife: major revision. The benchmark could make a useful genomics Research Article if the authors reconcile the analysis samples and use plasma-only, within-study comparisons to establish what can be attributed to phenotype and protocol. The tissue comparison and protocol rankings need direct quantitative support or narrower claims, both feasible with a revision of the present study. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-7, EV-10, EV-11, EV-12, EV-14 and EV-21. Of those, adjudication narrowed EV-1, EV-3, EV-4, EV-6, EV-10, EV-11, EV-12 and EV-21: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for eLife: major revision. The variance analysis needs a reproducible cohort definition and comparisons that separate study composition from protocol and phenotype effects. Reanalysis of the existing libraries and narrower claims about tissue dispersion, contamination, biomarker information and taxonomic accuracy could preserve a useful Research Article. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8, SK-12, SK-13 and SK-14. Of those, adjudication narrowed SK-1, SK-3, SK-6, SK-7, SK-8, SK-12, SK-13 and SK-14: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for eLife: major revision. The scale and practical relevance of the reanalysis make it a good fit for a genomics Research Article. A plasma-only variance analysis with explicit sample accounting and a clearer link between quality metrics and assay performance could resolve the central concerns, with narrower claims where these data cannot isolate a particular protocol step or establish taxonomic accuracy. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7, FP-8, FP-10, FP-12, FP-13, FP-14 and FP-15. Of those, adjudication narrowed FP-1, FP-2, FP-3, FP-5, FP-6, FP-8, FP-10, FP-12, FP-13, FP-14 and FP-15: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-4, EV-6, SK-3 and EV-23, written by two simulated referees (evidence-statistics and skeptic; group G1).
In Abstract, sentence 4, Results, Figure 5G and filtered PCA, and Methods, Variance partition analysis, the manuscript reads "Our analysis reveals that the donor phenotype typically explains a negligible [...] protocol choice, genomic DNA contamination levels and library diversity." (line 5).
In Figure 5G legend and Results, Determinants of cfRNA profile variation, the manuscript reads "Variables are sorted in descending order by median variance explained across genes, except the residuals, which are represented on the right by convention." (line 89).
In Results, Determinants of cfRNA profile variation, and Methods, Variance partition analysis, the manuscript reads "Significant contributions were also attributed to library diversity (NG80), [...] donor phenotype accounted for only a negligible fraction of the total variance." (line 99).
In Methods, Replicate merging, Variance partition analysis and Microbial reads cross-mapping analysis, the manuscript reads "Chalasani and Toden data included technical replicates of the same sample." (line 168).
Finding EV-23 reports something missing from Methods, Replicate merging, Variance partition analysis and Microbial reads cross-mapping analysis; the referee looked in Methods, Dataset and sample inclusion criteria and Replicate merging, Methods, Microbial reads cross-mapping analysis and Variance partition analysis, Results, Figure 5A and 5G and Supplementary Table 1 (linked, unavailable in the workspace).
Finding EV-4 states the concern as follows. The variance model’s phenotype levels and the size and heterogeneity of disease effects within comparable site and processing strata remain unknown. The paper does not show how within-study gene filtering affects the estimates or give uncertainty for individual disease contrasts.
The defence pass verdict is confirmed for EV-4, EV-6, SK-3 and EV-23.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, EV-2, EV-3, SK-1, SK-2, FP-3 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G2).
In Introduction, final paragraph, and Results, Determinants of cfRNA profile variation, Figure 5A–B and G, the manuscript reads "By applying a uniform bioinformatics pipeline specifically tailored for long [...] performance and quantify the primary sources of variation across datasets." (line 17).
In Results, Determinants of cfRNA profile variation, Figure 5G and Methods, Variance partition analysis, the manuscript reads "To provide a more quantitative assessment of these drivers, we performed a variance partition analysis (VPA)^[40]^ across the entire cohort ([Fig. 5G](#fig5))." (line 99).
In Methods, Variance partition analysis and Cell type of origin deconvolution, the manuscript reads "The analysis was done on the full cohort of 2,356 samples." (line 224).
Finding EV-2 reports something missing from Methods, Variance partition analysis and Cell type of origin deconvolution; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Results, Determinants of cfRNA profile variation and Figure 5G legend and Supplementary Table 1 (linked, unavailable in the workspace).
Finding SK-2 reports something missing from Methods, Variance partition analysis, paragraphs 2–4, read with Collection and curation of clinical and experimental metadata and Cell type of origin deconvolution, Figure 5G; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Results, Figure 5G and accompanying text and Supplementary Table 1 listed under Additional files, not supplied.
Finding FP-4 reports something missing from Methods, Variance partition analysis, model population; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Results, Confounding pre-analytical factors in cfRNA-Seq studies, Figure 5G legend and Supplementary Table 1 (linked, unavailable locally).
Finding EV-1 states the concern as follows. The pooled protocol ranking may reflect differences between biological materials. The paper gives no plasma-only partition with the gene filter recalculated and no corresponding fractions for the 1,586 selected plasma samples.
The defence pass verdict is confirmed for EV-1, EV-2, EV-3, SK-1, SK-2, FP-3 and FP-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-27, EV-17, EV-24, SK-11 and FP-13, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Figure 2A–B and Supplementary Figure 3, the manuscript reads "In these libraries, the non-human fraction was primarily composed of microbial [...] Kraken2-unclassified reads, [Fig. 2B](#fig2), [Supplementary fig. 2](#supp4))." (line 47).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Supplementary Figure 2G, the manuscript reads "Similar observations apply to the Moufarrej study, which shows differences in [...] PKUFH vs. Southwest Hospital p = 3.1e-10, PKUFH vs. SMMU (EHBH) p = 2.4e-02)." (line 49).
In Discussion, paragraph 2 and Results, Cell-free RNA libraries are enriched in microbial sequences, final paragraph, the manuscript reads "We demonstrate that the low concentration and highly degraded nature of cfRNA [...] particularly susceptible to contamination from both human and microbial gDNA." (line 121).
Finding EV-24 reports something missing from Results, Cell-free RNA libraries are enriched in microbial sequences, Supplementary Figure 2G; the referee looked in Results, Cell-free RNA libraries are enriched in microbial sequences, Methods, Taxonomic distribution analysis and Microbial reads cross-mapping analysis and Supplementary Figure 2G (linked, unavailable in the workspace).
Finding EV-27 states the concern as follows. The WRR, EB and WRO percentages lack an explicit common denominator for microbial reads. No cross-tabulation of taxonomic class, including unclassified reads, against human mapping status quantifies the fraction of the mapping deficit explained by microbes.
The defence pass verdict is confirmed for EV-27 and EV-24 and downgraded for EV-17, SK-11 and FP-13.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of a reanalysis of existing data or a change of wording.

### 4. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-10, SK-6 and FP-1, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G4).
In Results, Genomic DNA contamination, Figure 3A and the definition of gDNA-free batches, the manuscript reads "We assessed the gDNA contamination level across all datasets using the fraction [...] FSR (0.08 +/- 0.01%, median +/- SD), confirming the metric’s validity." (line 53).
In Results, Genomic DNA contamination, final paragraph, and Methods, Primary and secondary bioinformatics analysis, the manuscript reads "Based on these metrics, we classified dataset batches with a median FSR > 10% or FER > 75% as “gDNA-free”." (line 61).
In Discussion, paragraph 2, Results, Genomic DNA contamination, Figure 3A, and Methods, Primary and secondary bioinformatics analysis, the manuscript reads "We show for the first time on a large scale that human gDNA contamination of cfRNA creates strong biases in human gene expression quantification." (line 121).
Finding EV-10 states the concern as follows. The FSR and FER thresholds for batches do not establish that individual libraries are free of DNA. The paper lacks calibration of DNA content, agreement between proxies by read length and protocol, and checks of deconvolution and PCA under alternative cutoffs or individual filtering.
The defence pass verdict is confirmed for EV-10, SK-6 and FP-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 5. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-11, SK-8, FP-10 and FP-20, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G5).
In Results, Genomic DNA contamination, interpretation of oligo-dT priming, the manuscript reads "For WRO, oligo-dT priming is genuinely RNA-selective: only polyadenylated molecules are reverse-transcribed, excluding gDNA at the priming step." (line 57).
In Recommendations for cfRNA-Seq studies, paragraph 3, and Results, Genomic DNA contamination, paragraph 2, the manuscript reads "Our analysis suggests double DNase treatment as a highly effective approach producing the most consistent high-quality libraries among all non-EB protocols." (line 109).
Finding EV-11 states the concern as follows. The authors infer DNase treatment in Toden and generalize from whole workflows. No otherwise matched comparison of one and two digestions or breakdown of passing counts by documented regimen isolates the benefit of a second digestion.
The defence pass verdict is confirmed for EV-11, SK-8 and FP-10 and downgraded for FP-20.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of new data or experiments or a change of wording.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-12, EV-13, SK-7, FP-8, SK-18 and FP-11, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Results, Impact of protocol on cfRNA library diversity, Supplementary Figure 4B citation, and Methods, RNA library diversity analysis, the manuscript reads "Across the analyzed datasets, NG80 exhibited a strong relationship with [...] fig. 4A](#supp4)) and Gini index (R=-1, [Supplementary fig. 4B](#supp4))." (line 67).
In Recommendations for cfRNA-Seq studies, Figure 6, and Results, Impact of protocol on cfRNA library diversity, the manuscript reads "To help choose the most suitable library preparation protocol, we have compiled [...] genes, as they consistently produced the most diverse and gDNA-free libraries." (line 109).
In Recommendations for cfRNA-Seq studies, custom protocols, and Methods, Collection and curation of clinical and experimental metadata, the manuscript reads "We cannot recommend custom protocols at this time, as they often produced [...] bioinformatics pipeline settings, which hinders cross-study comparison." (line 113).
In Discussion, paragraph 3, and Results, Impact of protocol on cfRNA library diversity, the manuscript reads "To assess the actual biomarker information content of cfRNA samples, we propose NG80 as a straightforward and intuitive metric for evaluating library diversity." (line 123).
Finding EV-12 states the concern as follows. Does exome capture recover more distinct coding targets at matched sequencing effort? The paper does not compare absolute NP80 and shared coding targets at equal input depth and again at equal coding depth to distinguish yield from evenness.
The defence pass verdict is confirmed for EV-12, EV-13, SK-7 and FP-8 and downgraded for SK-18 and FP-11.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of a reanalysis of existing data or a change of wording.

### 7. A major concern raised by 2 of 3 simulated referees

It comes from findings FP-12 and EV-26, written by two simulated referees (evidence-statistics and practitioner; group G7).
In Results, Impact of protocol on cfRNA library diversity, Figure 3C and Methods, Biotype representation, the manuscript reads "To investigate this, we analyzed the composition of each library by aggregating [...] +/- 17.9%), and were instead comparatively enriched in various noncoding RNAs." (line 69).
Finding FP-12 states the concern as follows. The 21.0% WRR coding and 48.32% ENCODE srpRNA estimates are shares of TPM. The paper does not report fragment counts by biotype, how it allocated reads shared by RN7SL loci or how removing each class changed NG80, so the case for mandatory depletion remains open.
The defence pass verdict is confirmed for FP-12 and downgraded for EV-26.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of a reanalysis of existing data or a change of wording.

### 8. A major concern raised by 2 of 3 simulated referees

It comes from findings FP-17 and EV-16, written by two simulated referees (evidence-statistics and practitioner; group G8).
In Results, The cellular origin of cfRNA, Figure 4A and Methods, Cell type of origin deconvolution, the manuscript reads "These six MCTs contributed, on average, 69.28% of the cell-free transcriptome [...] cell types across all samples (56.62 +/- 16.89%, average fraction +/- SD)." (line 77).
In Figure 4A, Methods, Cell type of origin deconvolution, and Discussion, paragraph 3, the manuscript reads "Only gDNA-free datasets are represented **(A) Average predicted cell type contribution to cfRNA.**" (line 79).
Finding FP-17 reports something missing from Results, The cellular origin of cfRNA, Figure 4A and Methods, Cell type of origin deconvolution; the referee looked in Methods, Cell type of origin deconvolution, Results, Impact of protocol on cfRNA library diversity, Results, The cellular origin of cfRNA, Figure 4A legend and Supplementary Figures 5 and 6 (linked, unavailable locally).
Finding FP-17 states the concern as follows. Are the pooled 69.28% and 56.62% estimates comparable across assays with different marker coverage? The paper gives neither marker retention by lineage and protocol nor estimates restricted to markers observed across assays.
The defence pass verdict is confirmed for FP-17 and downgraded for EV-16.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of a reanalysis of existing data or a change of wording.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-15, SK-10 and FP-16, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G9).
In Results, The cellular origin of cfRNA, Figure 4B and Supplementary Figure 6D, read with Figure 1C, the manuscript reads "Clustering samples based on relative MCT contribution revealed that [...] in the contribution of platelet-derived RNA ([Supplementary Fig. 6D](#supp4))." (line 81).
Finding EV-15 states the concern as follows. Collection center and phenotype in Chen have Cramér’s V of 0.6, so a cluster aligned with center can also reflect phenotype. Moufarrej balances phenotype across sites, but single versus double centrifugation varies by site, leaving other site differences as explanations for the platelet contrast.
The defence pass verdict is confirmed for EV-15 and downgraded for SK-10 and FP-16.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of a reanalysis of existing data or a change of wording.

### 10. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-5, SK-4 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G10).
In Results, Determinants of cfRNA profile variation, Figure 5C, and Methods, Variance partition analysis and Batch effect correction, the manuscript reads "Consistent with this protocol-driven separation, the primary driver of [...] (measured by NG80, [Fig. 5C](#fig5)), which was strongly correlated with PC1." (line 91).
Finding EV-5 states the concern as follows. NG80 is calculated from the same gene counts underlying the PCA, and inferred platelet fractions also come from expression. Using these summaries to label expression differences as technical is circular when a biological shift toward a few transcripts can produce the same association and be removed by adjustment for NG80.
The defence pass verdict is confirmed for EV-5, SK-4 and FP-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-18, SK-12, FP-14 and EV-20, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G11).
In Results, Determinants of cfRNA profile variation, Supplementary Figure 8A–B, and Methods, Microbial reads cross-mapping analysis, the manuscript reads "We found that the correlation between these ‘human-only’ and ‘unfiltered’ gene [...] confirming that microbial sequences do not skew human gene quantification." (line 95).
In Methods, Microbial reads cross-mapping analysis and Results, Determinants of cfRNA profile variation, the manuscript reads "These “human-only” BAM files were subsequently used to re-quantify genes using [...] the same parameters as for the “unfiltered” BAM files obtained previously." (line 200).
Finding EV-20 reports something missing from Methods, Microbial reads cross-mapping analysis and Results, Determinants of cfRNA profile variation; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, Taxonomic distribution analysis, Methods, Microbial reads cross-mapping analysis, Results, Cell-free RNA libraries are enriched in microbial sequences and Determinants of cfRNA profile variation and Supplementary Figures 2 and 8 (linked, unavailable in the workspace).
Finding EV-18 states the concern as follows. The claim of robustness to microbial interference across lengths exceeds the paired comparison. The paper reports neither gene-level changes by abundance, microbial fraction and length relative to random read removal nor an independent measure of false human alignments.
The defence pass verdict is confirmed for EV-18, SK-12, FP-14 and EV-20.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 12. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-7, SK-5 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G12).
In Results, Determinants of cfRNA profile variation, Figure 5A and Abstract, the manuscript reads "Remarkably, the variation observed even within the gDNA-free cfRNA-Seq datasets [...] tissues sampled from 4 individuals in ENCODE samples ([Fig. 5A](#fig5))." (line 97).
Finding SK-5 reports something missing from Results, Determinants of cfRNA profile variation, Figure 5A, and Abstract, sentence 5; the referee looked in Abstract, Results, Determinants of cfRNA profile variation, including Figure 5A–F legend and the restricted plasma PCA, Methods, Dimensionality reduction and Variance partition analysis, Discussion, opening paragraph and Supplementary Figure 7 cited in the text, PDF not supplied.
Finding EV-7 states the concern as follows. Figure 5A is described as a projection onto two axes fitted across all datasets, including the cfDNA outliers, and the text gives no common measure of dispersion for the two groups. Visual spread among many plasma studies and among 100 tissue libraries from four donors depends on sampling and projection, and a larger plasma spread would still combine technical and biological differences.
The defence pass verdict is confirmed for EV-7, SK-5 and FP-7.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 13. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-14, SK-9 and FP-2, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G13).
In Results, Determinants of cfRNA profile variation, filtered PCA and Figure 6 (single panel, quality definition), the manuscript reads "Figure 6 Fraction of high-quality libraries in each dataset. High-quality [...] NG80 of more than 1,000 and an FSR greater than 20% or an FER of more than 75%." (line 111).
Finding EV-14 states the concern as follows. A library with FER above 75% and NG80 below 1,000 passes if FER suffices on its own and fails if NG80 is always required. The choice of 1,000 and the move from a 10% batch FSR cutoff to a 20% library cutoff for this different endpoint could materially change the reported ordering of workflows.
The defence pass verdict is confirmed for EV-14, SK-9 and FP-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 14. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-19, SK-13 and FP-15, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G14).
In Results, Recommendations for cfRNA-Seq studies, last paragraph, and Methods, Microbial reads cross-mapping analysis, the manuscript reads "Finally, while we find that human gene quantification is generally robust [...] 100 bp as a requirement for cfRNA-Seq studies involving phylogenetic profiling." (line 115).
Finding EV-19 states the concern as follows. How was average EFL calculated, and why should 100 bp mark a minimum for phylogenetic accuracy? No within-workflow series using known-origin reads separates a length threshold from differences between protocols.
The defence pass verdict is confirmed for EV-19, SK-13 and FP-15.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 15. A major concern raised by 3 of 3 simulated referees

It comes from findings SK-14, EV-8 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G15).
In Abstract and Discussion, interpretation of disease signal after correction, the manuscript reads "While our current study focuses on these filters to expose raw technical [...] standardization is the only reliable path to robust cfRNA biomarker discovery." (line 127).
Finding SK-14 states the concern as follows. The failure to restore visible clustering after NG80 and FSR adjustment does not establish that standardization is the only reliable route to reproducible biomarkers. The relative performance of other corrections and recovery of smaller disease signals remain open.
The defence pass verdict is downgraded for SK-14, EV-8 and FP-6.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 16. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-21, SK-16, FP-19 and EV-22, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G16).
In Results, Confounding pre-analytical factors in cfRNA-Seq studies and Determinants of cfRNA profile variation, final paragraph, the manuscript reads "When colored by clinical status, samples of different phenotypes remained [...] confirmed that protocol-driven separation persists regardless of donor health." (line 101).
In Methods, Dataset and sample inclusion criteria, Introduction and Results, Lack of standardization in pre-analytical and library preparation protocols, the manuscript reads "The 15 selected studies comprised a total of 2,747 samples after replicate merging, plus 52 internal Flomics samples, bringing the total to 2,799." (line 143).
Finding EV-22 reports something missing from Results, Confounding pre-analytical factors in cfRNA-Seq studies and Determinants of cfRNA profile variation, final paragraph; the referee looked in Results, Confounding pre-analytical factors in cfRNA-Seq studies, Results, Determinants of cfRNA profile variation, first and last paragraphs, Methods, Collection and curation of clinical and experimental metadata and Dimensionality reduction and Supplementary Table 1 and Supplementary Figure 7 (linked, unavailable in the workspace).
Finding EV-21 states the concern as follows. The manuscript does not reconcile pre-merge, merged, excluded and retained counts by source. It lacks a run-to-sample mapping with specimen type and analysis membership and leaves unclear where the references enter the starting counts and how the 100 ENCODE libraries were selected.
The defence pass verdict is confirmed for EV-21 and SK-16 and downgraded for FP-19 and EV-22.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 17. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-9 and SK-17, written by two simulated referees (evidence-statistics and skeptic; group G17).
In Results, Determinants of cfRNA profile variation, Figure 5A, the manuscript reads "PCA revealed that the first two components (PC) captured 68.35% of the total variation (42.89% for PC1 and 22.46% for PC2, [Fig. 5A](#fig5))." (line 87).
Finding EV-9 states the concern as follows. The component fractions add to 65.35%, three percentage points below the stated cumulative variance. The difference exceeds rounding error and leaves the fraction represented in the key projection uncertain.
The defence pass verdict is confirmed for EV-9 and SK-17.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-15, written by one simulated referee (skeptic; group G18).
In Discussion, first two paragraphs, read with Introduction, final two paragraphs, and Recommendations, first paragraph, the manuscript reads "While other studies have highlighted the importance of technical [...] controlled, uniform bioinformatics pipeline, leading to several novel findings." (line 119).
Finding SK-15 states the concern as follows. The claims to be first at this scale in systematic workflow comparison and in showing genomic DNA bias lack a defined comparison with earlier work by scale, endpoints and processing. The stated breadth of the synthesis alone cannot establish priority.
The defence pass verdict is downgraded for SK-15.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reference-check; mention it there rather than as a referee concern.

### 19. An uncertain concern raised by 1 of 3 simulated referees

It comes from findings FP-9 and FP-18, written by one simulated referee (practitioner; group G19).
In Methods, Flomics cfRNA-Seq library preparation and RNA library diversity analysis, the manuscript reads "1.5 pg of External RNA Controls Consortium (ERCC) RNA Spike-In Mix (ThermoFisher) was added to each 1 ml of plasma." (line 178).
In Methods, RNA library diversity analysis and Primary and secondary bioinformatics analysis, the manuscript reads "The NG80 metric (number of genes accounting for 80% of a sequencing library’s [...] counts matrix as input, as produced by the standard nf-core/rnaseq pipeline." (line 206).
Finding FP-9 reports something missing from Methods, RNA library diversity analysis and Primary and secondary bioinformatics analysis; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, RNA library diversity analysis, Methods, Flomics cfRNA-Seq library preparation, Supplementary Table 2 (linked, unavailable locally) and Code availability (repository links only).
Finding FP-18 reports something missing from Methods, Flomics cfRNA-Seq library preparation and RNA library diversity analysis; the referee looked in Methods, Flomics cfRNA-Seq library preparation, Methods, Primary and secondary bioinformatics analysis, Methods, RNA library diversity analysis, Methods, Biotype representation and Dimensionality reduction and Supplementary Table 2 (linked, unavailable locally).
Finding FP-9 states the concern as follows. The methods describe duplicate processing of mapped fragments but do not establish which transcriptome alignments reached Salmon or how marked duplicates were excluded in non-UMI libraries. Identical endpoints can represent independent short RNA molecules, and counting or collapsing them differently across workflows can change the highest counts that determine NG80.
The defence pass verdict is confirmed for FP-9 and FP-18.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

## Before submission, once the code is final

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-25, written by one simulated referee (evidence-statistics; group G20).
In Methods, Primary and secondary bioinformatics analysis, Figure 1D, Code availability and reference 31, the manuscript reads "All RNA-Seq datasets were processed using the nf-core/rnaseq^[31]^ [...] as the read mapping software and Salmon^[34]^ to quantify annotated genes." (line 182).
Finding EV-25 reports something missing from Methods, Primary and secondary bioinformatics analysis, Figure 1D, Code availability and reference 31; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, Microbial reads cross-mapping analysis, RNA library diversity analysis and Variance partition analysis, Additional information, Code availability, Reference 31 and Supplementary Tables 2 and 3 (linked, unavailable in the workspace).
Finding EV-25 states the concern as follows. The supplied text does not reconcile the reported execution of 3.8.1 with the 3.18.0 citation. No run record ties the three repositories to exact revisions, environments and dataset configurations used to generate the counts.
The defence pass verdict is downgraded for EV-25.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (evidence-statistics): major concerns: EV-4 (concern 1), EV-6 (concern 1), EV-1 (concern 2), EV-2 (concern 2), EV-3 (concern 2), EV-27 (concern 3), EV-10 (concern 4), EV-11 (concern 5), EV-12 (concern 6), EV-13 (concern 6), EV-15 (concern 9), EV-5 (concern 10), EV-18 (concern 11), EV-7 (concern 12), EV-14 (concern 13), EV-19 (concern 14) and EV-21 (concern 16); minor concerns: EV-17 (concern 3), EV-24 (concern 3), EV-26 (concern 7), EV-16 (concern 8), EV-8 (concern 15), EV-9 (concern 17) and EV-25 (concern 20); questions for the authors: EV-23 (concern 1), EV-20 (concern 11) and EV-22 (concern 16).
- A simulated referee (practitioner): major concerns: FP-3 (concern 2), FP-4 (concern 2), FP-1 (concern 4), FP-10 (concern 5), FP-8 (concern 6), FP-12 (concern 7), FP-17 (concern 8), FP-5 (concern 10), FP-14 (concern 11), FP-7 (concern 12), FP-2 (concern 13) and FP-15 (concern 14); minor concerns: FP-13 (concern 3), FP-20 (concern 5), FP-11 (concern 6), FP-16 (concern 9), FP-6 (concern 15) and FP-19 (concern 16); questions for the authors: FP-9 (concern 19) and FP-18 (concern 19).
- A simulated referee (skeptic): major concerns: SK-3 (concern 1), SK-1 (concern 2), SK-2 (concern 2), SK-6 (concern 4), SK-8 (concern 5), SK-7 (concern 6), SK-4 (concern 10), SK-12 (concern 11), SK-5 (concern 12), SK-9 (concern 13), SK-13 (concern 14), SK-14 (concern 15) and SK-16 (concern 16); minor concerns: SK-11 (concern 3), SK-18 (concern 6), SK-10 (concern 9), SK-17 (concern 17) and SK-15 (concern 18); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 6 led to a finding.

## Prior work named in findings

- **SK-6** names Verwilt, et (2020). When DNA gets in the way: A cautionary note for DNA contamination in extracellular RNA-seq studies., https://doi.org/10.1073/pnas.2001675117. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-6** names Li, Zhang, Wang (2022). Genes expressed at low levels raise false discovery rates in RNA samples contaminated with genomic DNA., https://doi.org/10.1186/s12864-022-08785-1. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-10** names Larson, et (2021). A comprehensive characterization of the cell-free transcriptome reveals tissue- and subtype-specific biomarkers for cancer detection., https://doi.org/10.1038/s41467-021-22444-1. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-10** names Vorperian, Moufarrej, Quake (2022). Cell types of origin of the cell-free transcriptome., https://doi.org/10.1038/s41587-021-01188-9. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-10** names Nesselbush, et (2025). An ultrasensitive method for detection of cell-free RNA., https://doi.org/10.1038/s41586-025-08834-1. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-11** names Chen, et (2022). Cancer type classification using plasma cell-free RNAs derived from human and microbes., https://doi.org/10.7554/eLife.75181. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-11** names Tao, et (2023). Cell-free multi-omics analysis reveals potential biomarkers in gastrointestinal cancer patients’ blood., https://doi.org/10.1016/j.xcrm.2023.101281. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-13** names Wood, Lu, Langmead (2019). Improved metagenomic analysis with Kraken 2., https://doi.org/10.1186/s13059-019-1891-0. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-15** names exRNAQC Consortium (2025). Blood collection tube and RNA purification method recommendations for extracellular RNA transcriptome profiling., https://doi.org/10.1038/s41467-025-58607-7. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-15** names Van, et (2024). Subpar reporting of pre-analytical variables in RNA-focused blood plasma studies., https://doi.org/10.1002/1878-0261.13647. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-15** names Verwilt, et (2020). When DNA gets in the way: A cautionary note for DNA contamination in extracellular RNA-seq studies., https://doi.org/10.1073/pnas.2001675117. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-6** names Cell free RNA detection of pancreatic cancer in pre diagnostic high risk and symptomatic patients Moore TW et al., Nature communications 2025, https://doi.org/10.1038/s41467-025-62685-y. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-6** names Molecular subtyping of hypertensive disorders of pregnancy Elovitz MA et al., Nature communications 2025, https://doi.org/10.1038/s41467-025-58157-y. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-11** names Giraldez, et (2019). Phospho-RNA-seq: a modified small RNA-seq method that reveals circulating mRNA and lncRNA fragments as potential biomarkers in human plasma., https://doi.org/10.15252/embj.2019101695. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
