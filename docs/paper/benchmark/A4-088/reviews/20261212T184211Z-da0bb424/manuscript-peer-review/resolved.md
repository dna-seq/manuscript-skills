# Finding check: paper.md

This check read 65 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 65 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 65 findings that passed fall into 31 groups that share text, a group label or a near-identical concern. Of 23 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for eLife: major revision. The benchmark could make a useful genomics Research Article if the authors reconcile the analysis samples and use plasma-only, within-study comparisons to establish what can be attributed to phenotype and protocol. The tissue comparison and protocol rankings need direct quantitative support or narrower claims, both feasible with a revision of the present study. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-7, EV-10, EV-11, EV-12, EV-14 and EV-21.
- A simulated referee (skeptic), for eLife: major revision. The variance analysis needs a reproducible cohort definition and comparisons that separate study composition from protocol and phenotype effects. Reanalysis of the existing libraries and narrower claims about tissue dispersion, contamination, biomarker information and taxonomic accuracy could preserve a useful Research Article. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8, SK-12, SK-13 and SK-14.
- A simulated referee (practitioner), for eLife: major revision. The scale and practical relevance of the reanalysis make it a good fit for a genomics Research Article. A plasma-only variance analysis with explicit sample accounting and a clearer link between quality metrics and assay performance could resolve the central concerns, with narrower claims where these data cannot isolate a particular protocol step or establish taxonomic accuracy. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7, FP-8, FP-10, FP-12, FP-13, FP-14 and FP-15.

## Groups

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G1).
In Abstract, sentence 4, Results, Figure 5G and filtered PCA, and Methods, Variance partition analysis, the manuscript reads "Our analysis reveals that the donor phenotype typically explains a negligible [...] protocol choice, genomic DNA contamination levels and library diversity." (line 5).
Finding SK-3 states the concern as follows. One pooled random effect for Phenotype can be small when disease contrasts differ by study, act in opposite directions or involve only a few genes. Figure 5G summarises per-gene fractions for genes passing a cohort-wide prevalence filter, and neither their median nor lack of separation on two principal components estimates the typical within-study disease signal.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, EV-3, EV-4, EV-11, EV-15, SK-1, SK-8, FP-3, FP-10, SK-10 and FP-16, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G2).
In Introduction, final paragraph, and Results, Determinants of cfRNA profile variation, Figure 5A–B and G, the manuscript reads "By applying a uniform bioinformatics pipeline specifically tailored for long [...] performance and quantify the primary sources of variation across datasets." (line 17).
In Results, The cellular origin of cfRNA, Figure 4B and Supplementary Figure 6D, read with Figure 1C, the manuscript reads "Clustering samples based on relative MCT contribution revealed that [...] in the contribution of platelet-derived RNA ([Supplementary Fig. 6D](#supp4))." (line 81).
In Results, Determinants of cfRNA profile variation, Figure 5G and Methods, Variance partition analysis, the manuscript reads "To provide a more quantitative assessment of these drivers, we performed a variance partition analysis (VPA)^[40]^ across the entire cohort ([Fig. 5G](#fig5))." (line 99).
In Recommendations for cfRNA-Seq studies, paragraph 3, and Results, Genomic DNA contamination, paragraph 2, the manuscript reads "Our analysis suggests double DNase treatment as a highly effective approach producing the most consistent high-quality libraries among all non-EB protocols." (line 109).
Finding EV-1 states the concern as follows. The 2,356-library analysis includes 90 cfDNA and 100 tissue RNA references, and the correction section also identifies Ibarra serum and buffy coat. Because cfDNA itself defines a protocol category and the authors describe these samples as PCA outliers, a difference between biological materials can count toward the estimated protocol contribution.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-1, written by one simulated referee (practitioner; group G3).
In Results, Genomic DNA contamination, Figure 3A and the definition of gDNA-free batches, the manuscript reads "We assessed the gDNA contamination level across all datasets using the fraction [...] FSR (0.08 +/- 0.01%, median +/- SD), confirming the metric’s validity." (line 53).
Finding FP-1 states the concern as follows. The Wei DNA libraries establish a background rate for false splice calls, but provide no estimate of the junction rate for pure RNA. That rate depends on read length, fragmentation and single-exon content, as the Decruyenaere exception illustrates, while exon capture can give even genomic fragments a high exonic fraction.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-10, written by one simulated referee (evidence-statistics; group G4).
In Results, Genomic DNA contamination, final paragraph, and Methods, Primary and secondary bioinformatics analysis, the manuscript reads "Based on these metrics, we classified dataset batches with a median FSR > 10% or FER > 75% as “gDNA-free”." (line 61).
Finding EV-10 states the concern as follows. Near-zero splicing in pure cfDNA establishes one endpoint, but read length and genuine unspliced RNA also affect junction detection, as the Decruyenaere exception illustrates. Exome capture can enrich exonic DNA as the authors acknowledge, and a passing batch median can retain individual libraries with substantial DNA.

### 5. A major concern raised by 2 of 3 simulated referees

It comes from findings FP-12 and EV-26, written by two simulated referees (evidence-statistics and practitioner; group G5).
In Results, Impact of protocol on cfRNA library diversity, Figure 3C and Methods, Biotype representation, the manuscript reads "To investigate this, we analyzed the composition of each library by aggregating [...] +/- 17.9%), and were instead comparatively enriched in various noncoding RNAs." (line 69).
Finding FP-12 states the concern as follows. The 21.0% WRR result is described as a percentage of fragments, but the calculation sums length-normalized TPM. Short transcripts such as RN7SL can account for a large fraction of TPM with far fewer reads, so the 48.32% ENCODE srpRNA value also cannot by itself explain count-based diversity or establish the read burden of random priming.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-6, written by one simulated referee (evidence-statistics; group G6).
In Figure 5G legend and Results, Determinants of cfRNA profile variation, the manuscript reads "Variables are sorted in descending order by median variance explained across genes, except the residuals, which are represented on the right by convention." (line 89).
Finding EV-6 states the concern as follows. The median fraction across genes gives equal weight to genes with very different variances, so it need not rank factors in the same order as their contributions to total variance. The spread across 18,985 genes does not give the uncertainty of a difference between factors over independent studies.

### 7. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-5 and FP-5, written by two simulated referees (evidence-statistics and practitioner; group G7).
In Results, Determinants of cfRNA profile variation, Figure 5C, and Methods, Variance partition analysis and Batch effect correction, the manuscript reads "Consistent with this protocol-driven separation, the primary driver of [...] (measured by NG80, [Fig. 5C](#fig5)), which was strongly correlated with PC1." (line 91).
Finding EV-5 states the concern as follows. NG80 is calculated from the same gene counts underlying the PCA, and inferred platelet fractions also come from expression. Using these summaries to label expression differences as technical is circular when a biological shift toward a few transcripts can produce the same association and be removed by adjustment for NG80.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-4, written by one simulated referee (skeptic; group G8).
In Results, Determinants of cfRNA profile variation, Figure 5C, E and G, and Methods, RNA library diversity analysis and Cell type of origin deconvolution, the manuscript reads "Given that library diversity is itself mainly driven by technical variables [...] strategy, these findings confirm the dominance of technical factors." (line 91).
Finding SK-4 states the concern as follows. NG80 and the expression profiles come from the same sequencing counts, and platelet fraction is inferred from expression. A biological increase in a few abundant cell-specific transcripts can move PC1, lower NG80 and change predicted cell fractions together, so crediting their shared variation to technical noise assumes the conclusion.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-18, EV-19, SK-12, SK-13, FP-14 and FP-15, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G9).
In Results, Determinants of cfRNA profile variation, Supplementary Figure 8A–B, and Methods, Microbial reads cross-mapping analysis, the manuscript reads "We found that the correlation between these ‘human-only’ and ‘unfiltered’ gene [...] confirming that microbial sequences do not skew human gene quantification." (line 95).
In Results, Recommendations for cfRNA-Seq studies, last paragraph, and Methods, Microbial reads cross-mapping analysis, the manuscript reads "Finally, while we find that human gene quantification is generally robust [...] 100 bp as a requirement for cfRNA-Seq studies involving phylogenetic profiling." (line 115).
Finding EV-18 states the concern as follows. Pearson correlation across genes from two overlapping read sets can remain high despite systematic losses or large errors for a subset of genes, and both sets can retain reads misclassified as human. For short fragments the reported median falls to 0.61, so even stability to filtering is conditional.

### 10. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-7, SK-5 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G10).
In Results, Determinants of cfRNA profile variation, Figure 5A and Abstract, the manuscript reads "Remarkably, the variation observed even within the gDNA-free cfRNA-Seq datasets [...] tissues sampled from 4 individuals in ENCODE samples ([Fig. 5A](#fig5))." (line 97).
Finding SK-5 reports something missing from Results, Determinants of cfRNA profile variation, Figure 5A, and Abstract, sentence 5; the referee looked in Abstract, Results, Determinants of cfRNA profile variation, including Figure 5A–F legend and the restricted plasma PCA, Methods, Dimensionality reduction and Variance partition analysis, Discussion, opening paragraph and Supplementary Figure 7 cited in the text, PDF not supplied.
Finding EV-7 states the concern as follows. Figure 5A is described as a projection onto two axes fitted across all datasets, including the cfDNA outliers, and the text gives no common measure of dispersion for the two groups. Visual spread among many plasma studies and among 100 tissue libraries from four donors depends on sampling and projection, and a larger plasma spread would still combine technical and biological differences.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-2, EV-21, SK-2, FP-4, EV-22, SK-16 and FP-19, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G11).
In Results, Confounding pre-analytical factors in cfRNA-Seq studies and Determinants of cfRNA profile variation, final paragraph, the manuscript reads "When colored by clinical status, samples of different phenotypes remained [...] confirmed that protocol-driven separation persists regardless of donor health." (line 101).
In Methods, Dataset and sample inclusion criteria, Introduction and Results, Lack of standardization in pre-analytical and library preparation protocols, the manuscript reads "The 15 selected studies comprised a total of 2,747 samples after replicate merging, plus 52 internal Flomics samples, bringing the total to 2,799." (line 143).
In Methods, Variance partition analysis and Cell type of origin deconvolution, the manuscript reads "The analysis was done on the full cohort of 2,356 samples." (line 224).
Finding EV-2 reports something missing from Methods, Variance partition analysis and Cell type of origin deconvolution; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Results, Determinants of cfRNA profile variation and Figure 5G legend and Supplementary Table 1 (linked, unavailable in the workspace).
Finding SK-2 reports something missing from Methods, Variance partition analysis, paragraphs 2–4, read with Collection and curation of clinical and experimental metadata and Cell type of origin deconvolution, Figure 5G; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Results, Figure 5G and accompanying text and Supplementary Table 1 listed under Additional files, not supplied.
Finding FP-4 reports something missing from Methods, Variance partition analysis, model population; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Results, Confounding pre-analytical factors in cfRNA-Seq studies, Figure 5G legend and Supplementary Table 1 (linked, unavailable locally).
Finding EV-22 reports something missing from Results, Confounding pre-analytical factors in cfRNA-Seq studies and Determinants of cfRNA profile variation, final paragraph; the referee looked in Results, Confounding pre-analytical factors in cfRNA-Seq studies, Results, Determinants of cfRNA profile variation, first and last paragraphs, Methods, Collection and curation of clinical and experimental metadata and Dimensionality reduction and Supplementary Table 1 and Supplementary Figure 7 (linked, unavailable in the workspace).
Finding EV-2 states the concern as follows. Platelet contribution enters the model as a fixed effect although deconvolution covered only the cfRNA datasets classified as gDNA-free, and phenotype enters as a random effect although 66 labels were unknown. The text gives no way to reconstruct a complete design matrix for 2,356 libraries or tell whether selective omissions or placeholder values drive the partition.

### 12. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-12 and FP-8, written by two simulated referees (evidence-statistics and practitioner; group G12).
In Recommendations for cfRNA-Seq studies, Figure 6, and Results, Impact of protocol on cfRNA library diversity, the manuscript reads "To help choose the most suitable library preparation protocol, we have compiled [...] genes, as they consistently produced the most diverse and gDNA-free libraries." (line 109).
Finding EV-12 states the concern as follows. Whole-library NG80 penalizes random-primed libraries for capturing abundant noncoding molecules that EB excludes by design. The NP80/NG80 ratio can rise just because the denominator falls, so it leaves the absolute breadth of coding coverage at comparable sequencing effort unresolved.

### 13. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-14, FP-2 and SK-9, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G13).
In Results, Determinants of cfRNA profile variation, filtered PCA and Figure 6 (single panel, quality definition), the manuscript reads "Figure 6 Fraction of high-quality libraries in each dataset. High-quality [...] NG80 of more than 1,000 and an FSR greater than 20% or an FER of more than 75%." (line 111).
Finding EV-14 states the concern as follows. A library with FER above 75% and NG80 below 1,000 passes if FER suffices on its own and fails if NG80 is always required. The choice of 1,000 and the move from a 10% batch FSR cutoff to a 20% library cutoff for this different endpoint could materially change the reported ordering of workflows.

### 14. A major concern raised by 3 of 3 simulated referees

It comes from findings FP-13, EV-17 and SK-11, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G14).
In Discussion, second paragraph, and Results, Cell-free RNA libraries are enriched in microbial sequences, the manuscript reads "We demonstrate that the low concentration and highly degraded nature of cfRNA [...] particularly susceptible to contamination from both human and microbial gDNA." (line 121).
Finding FP-13 states the concern as follows. A bacterial or fungal Kraken2 assignment identifies sequence similarity without distinguishing DNA from reverse-transcribed RNA or reagent carryover from donor material. Even the Roskams-Hieter difference of 52.0% versus 6.4% is relative and could increase when recoverable human RNA falls, as the authors themselves suggest.

### 15. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-6, written by one simulated referee (skeptic; group G15).
In Discussion, paragraph 2, Results, Genomic DNA contamination, Figure 3A, and Methods, Primary and secondary bioinformatics analysis, the manuscript reads "We show for the first time on a large scale that human gDNA contamination of cfRNA creates strong biases in human gene expression quantification." (line 121).
Finding SK-6 states the concern as follows. Near-zero splicing in the Wei DNA control checks the DNA endpoint, but short fragments or genuine unspliced RNAs can also lower FSR. The authors acknowledge the latter possibility for Decruyenaere, and exonic baits can capture DNA, so the additional FER and strandedness checks still leave DNA content and the magnitude of gene-level error uncalibrated.

### 16. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-7 and EV-13, written by two simulated referees (evidence-statistics and skeptic; group G16).
In Discussion, paragraph 3, Results, Impact of protocol on cfRNA library diversity, Figure 3B–D, and Recommendations, Figure 6, the manuscript reads "To assess the actual biomarker information content of cfRNA samples, we propose NG80 as a straightforward and intuitive metric for evaluating library diversity." (line 123).
Finding SK-7 states the concern as follows. NG80 counts how many genes account for most reads, so a library enriched for one highly discriminative transcript could score poorly and the Wei DNA controls score exceptionally well. The NP80/NG80 ratio usefully shows sensitivity to noncoding RNA abundance, but it does not establish that exome capture recovers more useful coding markers or that abundant transcripts are uninformative.

### 17. A major concern raised by 3 of 3 simulated referees

It comes from findings SK-14, FP-6 and EV-8, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G17).
In Abstract and Discussion, interpretation of disease signal after correction, the manuscript reads "While our current study focuses on these filters to expose raw technical [...] standardization is the only reliable path to robust cfRNA biomarker discovery." (line 127).
Finding SK-14 states the concern as follows. I would quote this sentence in a rejection letter because it rules out alternatives the authors explicitly leave for future work. A regression that retains disease status while adjusting for NG80 and FSR can leave the leading PCs dominated by study even when a smaller disease-specific signal is reproducible.

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-27, written by one simulated referee (evidence-statistics; group G18).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Figure 2A–B and Supplementary Figure 3, the manuscript reads "In these libraries, the non-human fraction was primarily composed of microbial [...] Kraken2-unclassified reads, [Fig. 2B](#fig2), [Supplementary fig. 2](#supp4))." (line 47).
Finding EV-27 states the concern as follows. The 50.2% figure appears to refer to the classified non-human subset, while the mapping deficit concerns all reads and the EB and WRO estimates of 2.1% have no explicit denominator in this comparison. The share of non-human calls assigned to microbes alone cannot establish what fraction of unmapped reads they account for.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-24, written by one simulated referee (evidence-statistics; group G19).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Supplementary Figure 2G, the manuscript reads "Similar observations apply to the Moufarrej study, which shows differences in [...] PKUFH vs. Southwest Hospital p = 3.1e-10, PKUFH vs. SMMU (EHBH) p = 2.4e-02)." (line 49).
Finding EV-24 reports something missing from Results, Cell-free RNA libraries are enriched in microbial sequences, Supplementary Figure 2G; the referee looked in Results, Cell-free RNA libraries are enriched in microbial sequences, Methods, Taxonomic distribution analysis and Microbial reads cross-mapping analysis and Supplementary Figure 2G (linked, unavailable in the workspace).
Finding EV-24 states the concern as follows. The reported center comparisons do not identify how many contrasts were examined or which were preselected. This matters for the weaker Chen result, as a nominal p of 0.024 would exceed 0.05 after even a three-pair Bonferroni adjustment.

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-20, written by one simulated referee (practitioner; group G20).
In Results, Genomic DNA contamination, interpretation of oligo-dT priming, the manuscript reads "For WRO, oligo-dT priming is genuinely RNA-selective: only polyadenylated molecules are reverse-transcribed, excluding gDNA at the priming step." (line 57).
Finding FP-20 states the concern as follows. An oligo-dT primer can anneal to an accessible internal A-rich tract. Preferential recovery of polyadenylated transcripts in one workflow therefore gives no assurance that every template arose from a polyadenylated RNA or that DNA was excluded.

### 21. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-18, written by one simulated referee (skeptic; group G21).
In Results, Impact of protocol on cfRNA library diversity, Supplementary Figure 4B citation, and Methods, RNA library diversity analysis, the manuscript reads "Across the analyzed datasets, NG80 exhibited a strong relationship with [...] fig. 4A](#supp4)) and Gini index (R=-1, [Supplementary fig. 4B](#supp4))." (line 67).
Finding SK-18 states the concern as follows. The reported perfect inverse association is surprising because counts of (81, 10, 9) and (99, 1, 0), for example, both give NG80 of one and different Gini values. Methods specifies separate calculations on the same matrix, but the supplied text leaves open rounding of a strong association driven largely by differences between studies.

### 22. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-16, written by one simulated referee (evidence-statistics; group G22).
In Figure 4A, Methods, Cell type of origin deconvolution, and Discussion, paragraph 3, the manuscript reads "Only gDNA-free datasets are represented **(A) Average predicted cell type contribution to cfRNA.**" (line 79).
Finding EV-16 states the concern as follows. The common Tabula Sapiens reference is applied across workflows that observe different sets of transcripts, so unequal recovery of marker genes could change the inferred fractions at unchanged cellular composition. Even a well-estimated relative platelet contribution need not represent contamination, as the authors acknowledge for the Zhu contrast.

### 23. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-9 and SK-17, written by two simulated referees (evidence-statistics and skeptic; group G23).
In Results, Determinants of cfRNA profile variation, Figure 5A, the manuscript reads "PCA revealed that the first two components (PC) captured 68.35% of the total variation (42.89% for PC1 and 22.46% for PC2, [Fig. 5A](#fig5))." (line 87).
Finding EV-9 states the concern as follows. The component fractions add to 65.35%, three percentage points below the stated cumulative variance. The difference exceeds rounding error and leaves the fraction represented in the key projection uncertain.

### 24. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G24).
In Recommendations for cfRNA-Seq studies, custom protocols, and Methods, Collection and curation of clinical and experimental metadata, the manuscript reads "We cannot recommend custom protocols at this time, as they often produced [...] bioinformatics pipeline settings, which hinders cross-study comparison." (line 113).
Finding FP-11 states the concern as follows. The custom category pools the standard and phospho-RNA-seq arms of Giráldez, whose cited method targets fragments with a modified small-RNA assay (manuscript reference 19, doi:10.15252/embj.2019101695, absent from literature.md and unverified). Short fragments have fewer opportunities to span a junction, so poor performance on a long-RNA screen can follow from the intended analyte even after the stated pipeline adaptations.

### 25. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-15, written by one simulated referee (skeptic; group G25).
In Discussion, first two paragraphs, read with Introduction, final two paragraphs, and Recommendations, first paragraph, the manuscript reads "While other studies have highlighted the importance of technical [...] controlled, uniform bioinformatics pipeline, leading to several novel findings." (line 119).
Finding SK-15 states the concern as follows. The phrases “at such a comprehensive scale” and “on a large scale” supply no boundary for either priority claim. The manuscript itself credits exRNAQC with evaluating pre-analytical choices, Van and colleagues with documenting reporting gaps and Verwilt and colleagues with the DNA problem, leaving priority for this particular combination of scale and comparisons unverified.

### 26. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-17, written by one simulated referee (practitioner; group G26).
In Results, The cellular origin of cfRNA, Figure 4A and Methods, Cell type of origin deconvolution, the manuscript reads "These six MCTs contributed, on average, 69.28% of the cell-free transcriptome [...] cell types across all samples (56.62 +/- 16.89%, average fraction +/- SD)." (line 77).
Finding FP-17 reports something missing from Results, The cellular origin of cfRNA, Figure 4A and Methods, Cell type of origin deconvolution; the referee looked in Methods, Cell type of origin deconvolution, Results, Impact of protocol on cfRNA library diversity, Results, The cellular origin of cfRNA, Figure 4A legend and Supplementary Figures 5 and 6 (linked, unavailable locally).
Finding FP-17 states the concern as follows. A single Tabula Sapiens basis is applied across capture and whole-transcriptome libraries with very different gene representation. Without evidence that marker coverage is comparable, loss of one lineage’s markers can inflate another lineage’s relative contribution even in an unchanged mixture.

### 27. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding EV-23, written by one simulated referee (evidence-statistics; group G27).
In Methods, Replicate merging, Variance partition analysis and Microbial reads cross-mapping analysis, the manuscript reads "Chalasani and Toden data included technical replicates of the same sample." (line 168).
Finding EV-23 reports something missing from Methods, Replicate merging, Variance partition analysis and Microbial reads cross-mapping analysis; the referee looked in Methods, Dataset and sample inclusion criteria and Replicate merging, Methods, Microbial reads cross-mapping analysis and Variance partition analysis, Results, Figure 5A and 5G and Supplementary Table 1 (linked, unavailable in the workspace).
Finding EV-23 states the concern as follows. Merging sequencing runs establishes sample identity but leaves the number of independent people in the cfRNA comparisons unclear. The full model lists no donor term despite 100 ENCODE libraries from four people, and the text does not say whether any cfRNA donors contribute multiple specimens to the rank tests or partition.

### 28. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-18, written by one simulated referee (practitioner; group G28).
In Methods, Flomics cfRNA-Seq library preparation and RNA library diversity analysis, the manuscript reads "1.5 pg of External RNA Controls Consortium (ERCC) RNA Spike-In Mix (ThermoFisher) was added to each 1 ml of plasma." (line 178).
Finding FP-18 reports something missing from Methods, Flomics cfRNA-Seq library preparation and RNA library diversity analysis; the referee looked in Methods, Flomics cfRNA-Seq library preparation, Methods, Primary and secondary bioinformatics analysis, Methods, RNA library diversity analysis, Methods, Biotype representation and Dimensionality reduction and Supplementary Table 2 (linked, unavailable locally).
Finding FP-18 states the concern as follows. The reference includes synthetic sequences and the paper specifies their exclusion for several analyses, but their handling in NG80 is unclear. In a low-input sample the same ERCC dose can occupy very different proportions of the counts as endogenous yield changes, shifting a cumulative 80% cutoff.

### 29. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding EV-25, written by one simulated referee (evidence-statistics; group G29).
In Methods, Primary and secondary bioinformatics analysis, Figure 1D, Code availability and reference 31, the manuscript reads "All RNA-Seq datasets were processed using the nf-core/rnaseq^[31]^ [...] as the read mapping software and Salmon^[34]^ to quantify annotated genes." (line 182).
Finding EV-25 reports something missing from Methods, Primary and secondary bioinformatics analysis, Figure 1D, Code availability and reference 31; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, Microbial reads cross-mapping analysis, RNA library diversity analysis and Variance partition analysis, Additional information, Code availability, Reference 31 and Supplementary Tables 2 and 3 (linked, unavailable in the workspace).
Finding EV-25 states the concern as follows. Methods specify 3.8.1 while reference 31 names nf-core/rnaseq v3.18.0, and the analysis links point to repository roots or a dev branch. I could not establish the exact code and per-dataset configurations that generated the counts used for the protocol rankings from the supplied material.

### 30. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding EV-20, written by one simulated referee (evidence-statistics; group G30).
In Methods, Microbial reads cross-mapping analysis and Results, Determinants of cfRNA profile variation, the manuscript reads "These “human-only” BAM files were subsequently used to re-quantify genes using [...] the same parameters as for the “unfiltered” BAM files obtained previously." (line 200).
Finding EV-20 reports something missing from Methods, Microbial reads cross-mapping analysis and Results, Determinants of cfRNA profile variation; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, Taxonomic distribution analysis, Methods, Microbial reads cross-mapping analysis, Results, Cell-free RNA libraries are enriched in microbial sequences and Determinants of cfRNA profile variation and Supplementary Figures 2 and 8 (linked, unavailable in the workspace).
Finding EV-20 states the concern as follows. Removing reads called non-human and retaining only reads positively called human are different operations for unclassified reads. The distinction could especially affect the short-fragment result given median unclassified fractions of 53.3% to 83.5% in custom protocols and the unclear scope of ‘all samples’ after the gDNA restriction.

### 31. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-9, written by one simulated referee (practitioner; group G31).
In Methods, RNA library diversity analysis and Primary and secondary bioinformatics analysis, the manuscript reads "The NG80 metric (number of genes accounting for 80% of a sequencing library’s [...] counts matrix as input, as produced by the standard nf-core/rnaseq pipeline." (line 206).
Finding FP-9 reports something missing from Methods, RNA library diversity analysis and Primary and secondary bioinformatics analysis; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, RNA library diversity analysis, Methods, Flomics cfRNA-Seq library preparation, Supplementary Table 2 (linked, unavailable locally) and Code availability (repository links only).
Finding FP-9 states the concern as follows. The methods describe duplicate processing of mapped fragments but do not establish which transcriptome alignments reached Salmon or how marked duplicates were excluded in non-UMI libraries. Identical endpoints can represent independent short RNA molecules, and counting or collapsing them differently across workflows can change the highest counts that determine NG80.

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
