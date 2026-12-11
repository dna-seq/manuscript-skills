# Finding check: paper.md

This check read 49 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 49 of them quote the manuscript word for word and give every required field, so they go on to the report. The 49 findings that passed fall into 22 groups that share text, a group label or a near-identical concern. Of 15 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for elife: major revision. Several headline statements (phenotype negligible, BPC primary, variation exceeding tissues, DNase rather than capture) need reanalysis within datasets and on plasma-only libraries with a positive control, or narrower wording. The resource and descriptive findings are sound enough to justify revision rather than rejection. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-8 and EV-10. Of those, adjudication narrowed EV-5, EV-6, EV-8 and EV-10: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for elife: major revision. The resource and the qualitative message are sound, but the claim that phenotype explains negligible variance needs within-study estimates, and the benchmark and recommendation language must be narrowed to what quality proxies from lab-confounded protocols can show. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-7 and SK-9. Of those, adjudication narrowed SK-2, SK-4 and SK-9: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for elife: major revision (on the journal's form: "Reviewed Preprint (panel scale: major revision)"). The resource and the reprocessing suit eLife, but the claims that phenotype is negligible and that cfRNA variation exceeds tissue variation need a positive biological control, a plasma-only and within-study variance analysis, and validated gDNA and diversity metrics. Without these, the eLife Assessment would have to rate the evidence as incomplete. It rests on FP-1, FP-2, FP-3, FP-4, FP-6, FP-7, FP-8, FP-9, FP-10, FP-12, FP-13 and FP-14. Of those, adjudication narrowed FP-6, FP-7, FP-12 and FP-13: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-8 and FP-6, written by two simulated referees (evidence-statistics and practitioner; group G1).
In Results, Genomic DNA contamination, paragraph 1; Methods, Primary and secondary bioinformatics analysis; Figure 3A, Figure 5D, the manuscript reads "Since only RNA-derived fragments are expected to span splice junctions, FSR is inversely correlated with the level of gDNA contamination." (line 53).
In Results, Genomic DNA contamination; Methods, Primary and secondary bioinformatics analysis, the manuscript reads "Based on these metrics, **we classified dataset batches with a median FSR > 10% or FER > 75% as “gDNA-free**”." (line 61).
Finding EV-8 states the concern as follows. A splicing-independent proxy (strandedness) is reported as concordant. Still, FSR's dependence on effective fragment length and biotype share is not shown, and the VPA and PCA attribution to 'gDNA contamination' is not repeated with the alternative proxy. The Abstract's naming of gDNA contamination as a main determinant therefore rests on FSR alone.
The defence pass verdict is confirmed for EV-8 and FP-6.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-6, SK-6 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G2).
In Results, Genomic DNA contamination (paragraph on EB datasets), the manuscript reads "[...] it selects fragments by complementarity to exonic bait sequences, **a criterion met equally by cDNA and gDNA fragments that happen to overlap exonic regions**." (line 57).
In Results, Genomic DNA contamination, paragraph 2; Recommendations; Figure 1A legend, the manuscript reads "Rigorous DNase treatment, not the choice of enrichment chemistry per se, is the determinant of a gDNA-free library." (line 109).
Finding EV-6 states the concern as follows. The Toden inference is flagged, but the attribution of low gDNA to DNase rather than capture is stated as a conclusion ('is therefore attributable') without a test. The paper notes that only exon-overlapping gDNA is captured ('gDNA fragments that happen to overlap exonic regions'). It does not consider that this alone would sharply reduce the gDNA fraction, and it gives no estimate of the expected gDNA after capture without DNase.
The defence pass verdict is confirmed for EV-6, SK-6 and FP-7.
As proposed, it needs new work from the authors, at the cost of a change of wording.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-17, SK-2, FP-8 and FP-9, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Results, Impact of protocol on cfRNA library diversity; Fig. 6 legend, the manuscript reads "In this context, **library diversity (LD) serves as a critical quality metric, providing a faithful proxy to a library’s information content**." (line 65).
In Methods, RNA library diversity analysis; Methods, Primary and secondary bioinformatics analysis, the manuscript reads "**The NG80 metric (number of genes accounting for 80% of a sequencing library’s mapped and deduplicated reads) was calculated using the Salmon raw counts matrix** [...]" (line 206).
In Methods, Variance partition analysis; Results, VPA paragraph, the manuscript reads "Candidate variables for the model were all pre-analytical variables reported in [...] identified as relevant: NG80, FER, FSR, platelet contribution, and mapped reads" (line 226).
Finding EV-17 states the concern as follows. It is unclear whether NG80 is computed on deduplicated data. The Salmon matrix in nf-core/rnaseq is quantified from the transcriptome BAM, not the deduplicated genome BAM. Deduplication also differs by protocol ("samtools “markDuplicates” or umiTools “UMI-dedup”"), and position-based deduplication of low-diversity, fragmented libraries compresses abundant transcripts and raises evenness. NG80 differences between UMI and non-UMI datasets could therefore partly reflect processing.
The defence pass verdict is confirmed for EV-17, SK-2, FP-8 and FP-9.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 4. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, EV-3, SK-1, FP-2 and FP-3, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G4).
In Fig. 5G legend; Results, Determinants of cfRNA profile variation, the manuscript reads "**Variables are sorted in descending order by median variance explained across genes**, except the residuals, which are represented on the right by convention." (line 89).
In Methods, Variance partition analysis; Figure 5G, the manuscript reads "The analysis was done on the full cohort of 2,356 samples." (line 224).
In Methods, Variance partition analysis; Results, Determinants of cfRNA profile variation; Figure 5G, the manuscript reads "Categorical variables (Dataset, Phenotype, and BPC) were modelled as random effects." (line 228).
Finding EV-1 states the concern as follows. Phenotype is largely aliased with Dataset: four datasets contain only healthy donors, most others compare healthy donors with one disease, and phenotype is coded only as "a simplified phenotype label (healthy, cancer or non-cancer disease)". When phenotype and Dataset are fitted together as random effects, variance they share is not identifiable, so a small phenotype share may reflect how the model splits that shared variance rather than how much biology the data hold.
The defence pass verdict is confirmed for EV-1, EV-3, SK-1, FP-2 and FP-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 5. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-4, SK-3 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G5).
In Results, Determinants of cfRNA profile variation, paragraph on ENCODE; Fig. 5A; Abstract, the manuscript reads "Remarkably, the variation observed even within the gDNA-free cfRNA-Seq datasets [...] across 29 different tissues sampled from 4 individuals in ENCODE samples" (line 97).
Finding EV-4 states the concern as follows. The comparison is a visual impression of spread on PC1 and PC2 of a single PCA fitted to all libraries, including cfDNA. Those axes are set by cfRNA and cfDNA variation, so ENCODE's spread along them does not measure its total variance. The cited panel (Fig. 5A, "All datasets") is not the gDNA-free subset, and no dispersion statistic or test is given. The cfRNA spread is also mostly between studies (15 laboratories), whereas the abstract describes it as "variation within plasma cfRNA samples".
The defence pass verdict is confirmed for EV-4, SK-3 and FP-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-2, EV-10, SK-7, SK-9, FP-1, FP-14 and FP-15, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Results, Determinants of cfRNA profile variation; Figure 5G, the manuscript reads "[...] gDNA contamination levels (FSR) and dataset-specific batch effects, **while the donor phenotype accounted for only a negligible fraction of the total variance**." (line 99).
In Abstract; Results, Recommendations paragraph 2; Fig. 6 legend; Results, Library diversity paragraph 1, the manuscript reads "[...] preparation protocol, **we have compiled our main quality metrics into a comprehensive figure that scores methodologies according to their performance** ([Fig." (line 109).
In Discussion, paragraph 5; Methods, Batch effect correction by linear modeling; Supplementary fig. 7C, the manuscript reads "[...] remains a vital future perspective, **these results suggest that experimental standardization is the only reliable path to robust cfRNA biomarker discovery**." (line 127).
In Methods, Batch effect correction by linear modeling; Discussion, the manuscript reads "In the final correction model, the main unwanted sources of variation were NG80 and FSR." (line 232).
Finding FP-1 reports something missing from Results, Determinants of cfRNA profile variation are predominantly technical; Fig. 5G; the referee looked in Results, Determinants of cfRNA profile variation are predominantly technical, Methods, Variance partition analysis, Methods, Batch effect correction by linear modeling, Figure 5 legend and Discussion.
Finding EV-2 states the concern as follows. The paper gives no reference point for what a real biological signal looks like on this scale. Disease signals in cfRNA usually involve a few hundred genes, so a genome-wide median variance explained would be small even in a well-controlled study. Without a positive control, "negligible" cannot be read as evidence that the biology is masked.
The defence pass verdict is confirmed for EV-2, EV-10, SK-7, SK-9, FP-1, FP-14 and FP-15.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-5 and SK-4, written by two simulated referees (evidence-statistics and skeptic; group G7).
In Results, Recommendations for cfRNA-Seq studies; Figure 6, the manuscript reads "We recommend exome capture based (EB) workflows for studies focusing on known [...] genes, as they consistently produced the most diverse and gDNA-free libraries." (line 109).
Finding EV-5 states the concern as follows. The paper says the EB datasets share one workflow and WRO has one dataset. It does not give the number of independent laboratories per BPC, and metrics are summarised per sample (for example '2,571 +/- 656, median NG80 +/- SD') rather than per dataset. The 'consistently' claims therefore partly reflect within-laboratory homogeneity.
The defence pass verdict is confirmed for EV-5 and SK-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 8. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-7, SK-5 and FP-12, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G8).
In Results, Recommendations for cfRNA-Seq studies, paragraph 3; Methods, Flomics cfRNA-Seq library preparation, the manuscript reads "Our analysis suggests double DNase treatment as a highly effective approach producing the most consistent high-quality libraries among all non-EB protocols." (line 109).
Finding EV-7 states the concern as follows. The text never says which datasets used double DNase treatment, or how many. The only one identifiable from the Methods is the authors' in-house Flomics dataset ("bovine DNase I (Promega) and HL-dsDNase"). If that is the only one, double DNase is aliased with one laboratory, one kit, one cohort and the authors' own optimisation, and the recommendation rests on a single dataset.
The defence pass verdict is confirmed for EV-7, SK-5 and FP-12.
As proposed, it needs new work from the authors, at the cost of a change of wording.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-9 and SK-8, written by two simulated referees (evidence-statistics and skeptic; group G9).
In Results, Genomic DNA contamination, last paragraph; Figure 6 legend, the manuscript reads "High-quality libraries are defined as those exhibiting an NG80 of more than 1,000 and an FSR greater than 20% or an FER of more than 75%." (line 111).
Finding EV-9 states the concern as follows. The gDNA-free filter uses a batch-median FSR above 10%, while the high-quality definition uses a per-library FSR above 20% and NG80 above 1,000. No reason or sensitivity analysis is given for either set of values. The gDNA-free subset determines which datasets enter deconvolution, Fig. 5E–F and the N=1,586 PCA, and the high-quality definition ranks protocols in Fig. 6.
The defence pass verdict is confirmed for EV-9 and SK-8.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G10).
In Results, The cellular origin of cfRNA; Fig. 4A, the manuscript reads "Furthermore, **the two Reggiardo batches exhibited high-erythrocyte signatures consistent with high levels of hemolysis during plasma extraction** ([Fig." (line 81).
Finding FP-11 states the concern as follows. Reggiardo is the only oligo-dT-primed (WRO) dataset, and oligo-dT priming selectively recovers intact polyadenylated messages such as haemoglobin mRNA. The erythrocyte fraction from nu-SVR may therefore reflect priming bias rather than haemolysis, and no direct haemolysis measure is reported.
The defence pass verdict is confirmed for FP-11.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 11. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-11, EV-12 and FP-17, written by two simulated referees (evidence-statistics and practitioner; group G11).
In Results, Determinants of cfRNA profile variation (microbial benchmark); Methods, Microbial reads cross-mapping analysis, the manuscript reads "We found that the correlation between these ‘human-only’ and ‘unfiltered’ gene abundances is both high (**median r=0.96 across all samples**, [Supplementary fig." (line 95).
In Results, Recommendations for cfRNA-Seq studies, last paragraph; Results, Determinants, paragraph 4, the manuscript reads "Finally, while **we find that human gene quantification is generally robust against microbial sequence interference regardless of fragment length**, we identify an [...]" (line 115).
Finding EV-11 states the concern as follows. A Pearson r on log10(count+1) across all genes in a sample is driven by the many-orders-of-magnitude range of expression. A median r of 0.96 is compatible with large shifts in a subset of genes, which is what would matter for a biomarker study.
The defence pass verdict is confirmed for EV-11, EV-12 and FP-17.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 12. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-13, written by one simulated referee (practitioner; group G12).
In Results, Recommendations for cfRNA-Seq studies; Methods, Dataset and sample inclusion criteria, the manuscript reads "[...] diversity of WRR methods, **affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs**, as employed in other [...]" (line 109).
Finding FP-13 states the concern as follows. 'As employed in other studies' marks the recommendation as coming from the literature, and the February 2024 cut-off explains why Nesselbush et al. 2025 is absent. The paper does not say why Larson et al. 2021 (ref. 5), which predates the cut-off, is excluded. It also does not state that the benchmark excludes depletion- or affinity-based workflows.
The defence pass verdict is confirmed for FP-13.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 13. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-10, written by one simulated referee (practitioner; group G13).
In Methods, Primary and secondary bioinformatics analysis (Kraken2); Results, Cell-free RNA libraries are enriched in microbial sequences, the manuscript reads "All Kraken2 parameters were set to default." (line 186).
Finding FP-10 states the concern as follows. Kraken2's default confidence of 0 is known to give many false-positive bacterial and fungal assignments, including from human reads and from contaminated reference genomes. The paper reports no extraction or library blanks, which low-biomass microbial work relies on to separate reagent contamination from sample signal. The reported microbial fractions, and the conclusion that some batch differences reflect laboratory contamination, therefore cannot yet be read as levels of microbial RNA.
The defence pass verdict is confirmed for FP-10.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 14. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-16, written by one simulated referee (practitioner; group G14).
In Methods, Biotype representation; Results, Impact of protocol on cfRNA library diversity; Fig. 3C, the manuscript reads "The total aggregated expression per biotype was calculated for each sample by **summing the TPM values of all genes belonging to each biotype category**." (line 192).
Finding FP-16 states the concern as follows. TPM divides by effective transcript length, so short abundant RNAs (RN7SL is about 300 nt, plus snoRNAs and other small RNAs) are inflated relative to their read share in fragmented cfRNA libraries. The biotype fractions, reported as 'protein-coding fragments', therefore overstate the non-coding share in WRR, and they are computed on a different basis (TPM) from NG80 (counts).
The defence pass verdict is confirmed for FP-16.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 15. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-10, written by one simulated referee (skeptic; group G15).
In Abstract; Results, Confounding pre-analytical factors; Fig. 1C, the manuscript reads "Finally, we demonstrate that critical pre-analytical factors are often [...] patient phenotypes, jeopardizing the validity of biomarker discovery efforts." (line 5).
Finding SK-10 states the concern as follows. The Results present the consequence as a possibility, but the Abstract says 'we demonstrate ... jeopardizing the validity of biomarker discovery efforts'. The paper does not show that any published signature tracks a confounded variable such as the Reggiardo provider.
The defence pass verdict is confirmed for SK-10.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 16. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-18, written by one simulated referee (evidence-statistics; group G16).
In Results, Impact of protocol on cfRNA library diversity, paragraph 2; Supplementary fig. 4B, the manuscript reads "**NG80 offers important advantages over these measures: it is mathematically bounded** and provides a more conceptually intuitive representation of transcriptomic [...]" (line 67).
Finding EV-18 states the concern as follows. The interpretability advantage is stated. 'Mathematically bounded' does not distinguish NG80 from Gini or Shannon entropy. The correlation type and the unrounded value behind 'R=-1' are not given, and the paper does not say what NG80 adds beyond Gini.
The defence pass verdict is confirmed for EV-18.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 17. An optional concern raised by 1 of 3 simulated referees

It comes from findings EV-13 and EV-14, written by one simulated referee (evidence-statistics; group G17).
In Methods, Dataset and sample inclusion criteria, the manuscript reads "We systematically included cfRNA-Seq datasets published prior to February 2024 that we identified as having publicly accessible raw FASTQ files." (line 143).
In Methods, Dataset and sample inclusion criteria (ENCODE), the manuscript reads "- - ENCODE: **From the EN-TEx resource, non-human, total RNA-seq paired-ended samples were excluded (n = 1,494).**" (line 164).
Finding EV-13 reports something missing from Methods, Dataset and sample inclusion criteria; the referee looked in Methods, Dataset and sample inclusion criteria, Results, Lack of standardization, Introduction, last paragraph and Data availability.
Finding EV-13 states the concern as follows. The search (sources, terms, date) and the studies found but not included are not stated, so a reader cannot tell how the 15 studies relate to the published cfRNA-Seq literature. One included dataset (Decruyenaere) was obtained on request from EGA, which does not fit the stated public-FASTQ rule.
The defence pass verdict is confirmed for EV-13 and EV-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-12, written by one simulated referee (skeptic; group G18).
In Results, Determinants paragraph 4; Methods, Microbial reads cross-mapping analysis; Supplementary fig. 8 (not supplied), the manuscript reads "For each biological sample, we calculated the Pearson correlation coefficient (r) between “human-only” and “unfiltered” reads-based quantifications." (line 202).
Finding SK-12 states the concern as follows. A genome-wide Pearson correlation of log10(count+1) is dominated by the large dynamic range across genes and stays high even when a subset of genes is strongly distorted; reads that Kraken2 leaves unclassified are not removed, so microbial reads that are unclassified and cross-map remain in both quantifications. The test is therefore weak evidence for 'confirming that microbial sequences do not skew human gene quantification'.
The defence pass verdict is refuted for SK-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.
The paper answers it, but far from the claim, so a referee may misread it the same way: bring the answer next to the claim it qualifies.

## Also found, belongs to other checks

### 19. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-19 and FP-5, written by two simulated referees (evidence-statistics and practitioner; group G19).
In Results, Confounding pre-analytical factors, paragraph 1; Methods, Dataset and sample inclusion criteria, the manuscript reads "The cohorts represented a wide range of conditions, including healthy controls (N=979), various cancers (N=739), and non-cancer diseases (N=572)." (line 33).
In Methods, Batch effect correction by linear modeling; Results, gDNA-free classification, the manuscript reads "[...] datasets were taken into account in this analysis (i.e., **excluding “Ibarra buffy coat”, “Ibarra serum” as well as “Wei” (cfDNA) and ENCODE (tissue RNA)**." (line 232).
Finding EV-19 states the concern as follows. These counts sum to 2,290, which with the 66 samples of unknown phenotype gives 2,356, the total including the 90 cfDNA and 100 ENCODE tissue libraries. They therefore appear to include non-cfRNA libraries, whereas the abstract counts 2,166 cfRNA samples. It is unclear whether the "healthy controls (N=979)" sub-analyses include ENCODE tissue donors. Similarly, "The 15 selected studies comprised a total of 2,747 samples" only reconciles with the exclusions if Wei and ENCODE are among the 15.
The defence pass verdict is confirmed for EV-19 and FP-5.
As proposed, it can be fixed in the text, at the cost of a reanalysis of existing data.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-11, written by one simulated referee (skeptic; group G20).
In Discussion, paragraphs 1 and 2, the manuscript reads "We show for the first time on a large scale that human gDNA contamination of cfRNA creates strong biases in human gene expression quantification." (line 121).
Finding SK-11 states the concern as follows. The paper cites Verwilt et al. and limits its priority to scale. Still, 'We show for the first time on a large scale that human gDNA contamination ... creates strong biases' is not set against what Verwilt et al. already showed. The paper also shows a cross-study association with FSR, not a quantified bias in gene expression.
The defence pass verdict is confirmed for SK-11.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reference-check; mention it there rather than as a referee concern.

### 21. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-16 and FP-18, written by two simulated referees (evidence-statistics and practitioner; group G21).
In Methods, Primary and secondary bioinformatics analysis; reference 31, the manuscript reads "All RNA-Seq datasets were processed using the nf-core/rnaseq^[31]^ Nextflow^[32]^ **pipeline (version 3.8.1**, [Fig." (line 182).
In Methods, Primary and secondary bioinformatics analysis; Reference 31, the manuscript reads "**nf-core/rnaseq: nf-core/rnaseq v3.18.0 - Lithium Lynx**." (line 368).
Finding EV-16 states the concern as follows. The Methods give nf-core/rnaseq version 3.8.1, but the cited release is v3.18.0. These versions differ in defaults that affect quantification, so a reader does not know which one produced the counts.
The defence pass verdict is confirmed for EV-16 and FP-18.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

## Before submission, once the code is final

### 22. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-15, written by one simulated referee (evidence-statistics; group G22).
In Methods; Code availability, the manuscript reads "**The full analysis script is available in the project’s GitHub repository** [...]" (line 202).
Finding EV-15 reports something missing from Methods; Code availability; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, Cell type of origin deconvolution, Methods, Dimensionality reduction, Methods, Batch effect correction by linear modeling and Code availability.
Finding EV-15 states the concern as follows. The script links point to a mutable 'dev' branch with no tag, commit or archive DOI. STAR, Salmon, samtools, umi-tools, RSeQC, limma, scikit-learn and the nu-SVR implementation have no stated versions, and no t-SNE seed is given. The stated pipeline version also conflicts with ref. 31 (see D22).
The defence pass verdict is confirmed for EV-15.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (evidence-statistics): major concerns: EV-8 (concern 1), EV-6 (concern 2), EV-17 (concern 3), EV-1 (concern 4), EV-3 (concern 4), EV-4 (concern 5), EV-2 (concern 6), EV-10 (concern 6), EV-5 (concern 7), EV-7 (concern 8), EV-9 (concern 9) and EV-19 (concern 19); minor concerns: EV-11 (concern 11), EV-12 (concern 11), EV-18 (concern 16), EV-13 (concern 17), EV-14 (concern 17), EV-16 (concern 21) and EV-15 (concern 22); questions for the authors: none.
- A simulated referee (practitioner): major concerns: FP-6 (concern 1), FP-7 (concern 2), FP-8 (concern 3), FP-9 (concern 3), FP-2 (concern 4), FP-3 (concern 4), FP-4 (concern 5), FP-1 (concern 6), FP-14 (concern 6), FP-15 (concern 6), FP-12 (concern 8) and FP-5 (concern 19); minor concerns: FP-11 (concern 10), FP-17 (concern 11), FP-13 (concern 12), FP-10 (concern 13), FP-16 (concern 14) and FP-18 (concern 21); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-6 (concern 2), SK-2 (concern 3), SK-1 (concern 4), SK-3 (concern 5), SK-7 (concern 6), SK-9 (concern 6), SK-4 (concern 7), SK-5 (concern 8) and SK-8 (concern 9); minor concerns: SK-10 (concern 15) and SK-11 (concern 20); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 8 criteria; 7 led to a finding.
- A simulated referee (practitioner) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 6 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **EV-4**, raised by a simulated referee (evidence-statistics), reads "The comparison is a visual impression of spread on PC1 and PC2 of a single PCA fitted to all libraries, including cfDNA. Those axes are set by cfRNA and cfDNA [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **EV-10**, raised by a simulated referee (evidence-statistics), reads "The conclusion that standardization is 'the only reliable path' rests on one limma correction. That correction subtracts only NG80 and FSR (disease status and [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **EV-15**, raised by a simulated referee (evidence-statistics), reads "The script links point to a mutable 'dev' branch with no tag, commit or archive DOI. STAR, Salmon, samtools, umi-tools, RSeQC, limma, scikit-learn and the [...]" The quote occurs 2 times in paper.md, so the section named in the finding decides which passage is meant (the first is at line 202).
- The concern of **EV-17**, raised by a simulated referee (evidence-statistics), reads "It is unclear whether NG80 is computed on deduplicated data. The Salmon matrix in nf-core/rnaseq is quantified from the transcriptome BAM, not the deduplicated [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **EV-19**, raised by a simulated referee (evidence-statistics), reads "These counts sum to 2,290, which with the 66 samples of unknown phenotype gives 2,356, the total including the 90 cfDNA and 100 ENCODE tissue libraries. They [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **FP-4**, raised by a simulated referee (practitioner), reads "The comparison is read off the first two PCs of a PCA whose axes are set by cfDNA and cfRNA protocol differences (PC1 tracks NG80 and PC2 tracks FSR). Tissue [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).

## Prior work named in findings

- **SK-11** names Verwilt J et al. PNAS 2020, 'When DNA gets in the way: A cautionary note for DNA contamination in extracellular RNA-seq studies' (manuscript ref. 12), https://doi.org/10.1073/pnas.2001675117. Its identifier resolved to this work (checked by coordinator, Crossref record resolved 2026-12-10 (integrity scan for works in the reference list)).
- **FP-10** names Zhu L et al. Rethinking the tumor microbiome: Methodological challenges and a framework for rigorous research. mLife 2026, https://doi.org/10.1002/mlf2.70107. Its identifier resolved to this work (checked by coordinator, Crossref record resolved 2026-12-10 (integrity scan for works in the reference list)).
- **FP-13** names Nesselbush et al. An ultrasensitive method for detection of cell-free RNA. Nature 2025, https://doi.org/10.1038/s41586-025-08834-1. Its identifier resolved to this work (checked by coordinator, Crossref record resolved 2026-12-10 (integrity scan for works in the reference list)).
- **FP-13** names Larson et al. A comprehensive characterization of the cell-free transcriptome reveals tissue- and subtype-specific biomarkers for cancer detection. Nat Commun 2021, https://doi.org/10.1038/s41467-021-22444-1. Its identifier resolved to this work (checked by coordinator, Crossref record resolved 2026-12-10 (integrity scan for works in the reference list)).
- **FP-14** names Moufarrej et al. Early prediction of preeclampsia in pregnancy with cell-free RNA. Nature 2022, https://doi.org/10.1038/s41586-022-04410-z. Its identifier resolved to this work (checked by coordinator, Crossref record resolved 2026-12-10 (integrity scan for works in the reference list)).
