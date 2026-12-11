# Finding check: paper.md

This check read 41 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 41 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 41 findings that passed fall into 24 groups that share text, a group label or a near-identical concern. Of 14 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for eLife: major revision. The genomics benchmark fits a Research Article, but its main inference depends on reconstructing the fitted cohort and separating pooled study differences from within-study phenotype effects. Reanalysis of the existing data and more limited claims about contamination, dispersion and workflow performance could resolve the central concerns. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-7, EV-8, EV-9, EV-10, EV-11 and EV-12.
- A simulated referee (skeptic), for eLife: major revision. The cross-study resource fits eLife’s genomics and bioinformatics scope and can support a useful Research Article. The authors need to reconcile the fitted cohort, distinguish within-study from pooled variation and bring the tissue comparison, quality recommendations and microbial claims within the evidence. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8, SK-9, SK-10, SK-11 and SK-12.
- A simulated referee (practitioner), for eLife: major revision. This genomics benchmark fits eLife’s scope and could inform experimental design. The central comparisons need a documented plasma-only analysis and recommendations tied to the measured endpoints, which the authors can address with existing data and narrower claims. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7, FP-8 and FP-9.

## Groups

### 1. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-3 and SK-1, written by two simulated referees (evidence-statistics and skeptic; group G1).
In Abstract and Results, Figure 5G, the manuscript reads "Our analysis reveals that the donor phenotype typically explains a negligible [...] protocol choice, genomic DNA contamination levels and library diversity." (line 5).
Finding EV-3 states the concern as follows. A pooled phenotype random effect across unrelated diseases cannot establish typical within-study effects. Disease-specific shifts can cancel or be absorbed by dataset, and intermingling on the first two PCs gives no bound on their size.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-7, SK-5 and FP-1, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G2).
In Results, Genomic DNA contamination, Figure 3A, the manuscript reads "Based on these metrics, we classified dataset batches with a median FSR > 10% or FER > 75% as “gDNA-free”." (line 61).
Finding EV-7 states the concern as follows. Near-zero splicing in cfDNA checks one endpoint only. Genuine unspliced RNA in Decruyenaere, exonic DNA captured by EB and the Roskams-Hieter pilot described as more contaminated despite passing illustrate why neither a batch median nor the alternative exon criterion establishes individual purity.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-7, written by one simulated referee (practitioner; group G3).
In Results, Impact of protocol on cfRNA library diversity, Figure 3C, the manuscript reads "The high srpRNA fraction observed in the ENCODE bulk tissue data (mean: 48.32 [...] reliance on random priming, the same method used by the WRR cfRNA protocols." (line 71).
Finding FP-7 states the concern as follows. Figure 3C aggregates length-normalized TPM for three RN7SL genes, whereas NG80 uses raw estimated counts. A short RNA can contribute a large TPM share with a much smaller fragment share, so the 48.32% tissue reference cannot establish sequencing burden or attribute it to priming.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-10, written by one simulated referee (evidence-statistics; group G4).
In Results, Cellular origin, Figure 4B and Supplementary Figure 6D, the manuscript reads "Clustering samples based on relative MCT contribution revealed that [...] was primarily driven by pre-analytical variables rather than donor phenotype" (line 81).
Finding EV-10 states the concern as follows. Chen has center–phenotype V=0.6, and the Moufarrej centrifugation protocols differ by site even though phenotype is balanced. Visual clusters cannot resolve those alternatives or isolate centrifugation from other site effects.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-11, written by one simulated referee (skeptic; group G5).
In Results, cellular origin, Figure 4A–B and Supplementary Figure 6D, the manuscript reads "differences in centrifugation protocols (double vs single centrifugation) [...] led to a significant disparity in the contribution of platelet-derived RNA" (line 81).
Finding SK-11 states the concern as follows. Balanced phenotype across sites does not separate centrifugation from other site-specific handling or recruitment. The heatmap and nu-SVR estimates describe relative signatures, which can shift when other components change.

### 6. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-4 and SK-3, written by two simulated referees (evidence-statistics and skeptic; group G6).
In Results, Figure 5C–E and G, the manuscript reads "**Consistent with this protocol-driven separation, the primary driver of cell-free transcriptome variation was library diversity** (measured by NG80, [Fig." (line 91).
Finding EV-4 states the concern as follows. NG80 summarizes the same gene counts that generate the expression profiles, and platelet estimates also derive from expression. A real increase in a few transcripts can reduce NG80 and move PC1 together, so variance assigned to these summaries need not be technical.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-5, SK-4 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G7).
In Results, Figure 5A, Determinants of cfRNA profile variation, the manuscript reads "Remarkably, the variation observed even within the gDNA-free cfRNA-Seq datasets [...] across 29 different tissues sampled from 4 individuals in ENCODE samples" (line 97).
Finding SK-4 reports something missing from Results, Figure 5A and Abstract; the referee looked in Results, Determinants of cfRNA profile variation, Figure 5A legend, Methods, Dimensionality reduction and Supplementary Figure 7 (not supplied).
Finding EV-5 states the concern as follows. A visual comparison on axes learned from the pooled libraries gives no estimate of total within-group dispersion. The larger plasma collection can occupy a wider range by sample size alone, and tissues from four donors are repeated observations.

### 8. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-2 and FP-5, written by two simulated referees (evidence-statistics and practitioner; group G8).
In Results, Determinants of cfRNA profile variation, Figure 5G, the manuscript reads "This analysis confirmed that the Broad Protocol Category (BPC) is the primary [...] variation, explaining the largest fraction of variance across genes." (line 99).
Finding EV-2 states the concern as follows. The full model includes cfDNA as its own protocol class and tissue RNA, while all three capture studies share a lab and WRO has one study. A dataset random effect and a collinearity screen cannot separate chemistry from specimen type or laboratory where these coincide, even among healthy controls.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-8, SK-6 and FP-2, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G9).
In Recommendations for cfRNA-Seq studies, Figure 6, the manuscript reads "Our analysis suggests double DNase treatment as a highly effective approach producing the most consistent high-quality libraries among all non-EB protocols." (line 109).
Finding EV-8 reports something missing from Recommendations for cfRNA-Seq studies, Figure 6; the referee looked in Results, Genomic DNA contamination, Recommendations and Figure 6 legend, Methods, Flomics cfRNA-Seq library preparation and Supplementary Figure 9 (not supplied).
Finding SK-6 reports something missing from Results, Recommendations for cfRNA-Seq studies, Figure 6; the referee looked in Results, Genomic DNA contamination, Recommendations and Figure 6 legend, Methods, Flomics cfRNA-Seq library preparation and Supplementary Table 1 and Figure 9 (not supplied).
Finding FP-2 reports something missing from Recommendations for cfRNA-Seq studies, Figure 6; the referee looked in Results, Genomic DNA contamination, Recommendations and Figure 6 legend, Methods, Flomics cfRNA-Seq library preparation and Supplementary Figure 9 (not supplied).
Finding EV-8 states the concern as follows. Flomics combines two enzymes with its own extraction, centrifugation and library preparation. No matched single-digestion comparison is described, and the EB argument also assumes an unreported digestion in Toden.

### 10. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-11 and SK-8, written by two simulated referees (evidence-statistics and skeptic; group G10).
In Results, Figure 5F and Supplementary Figure 8A–B, Recommendations, the manuscript reads "Finally, while **we find that human gene quantification is generally robust against microbial sequence interference regardless of fragment length**, we identify an [...]" (line 115).
Finding EV-11 states the concern as follows. Correlation of two log-count profiles sharing most reads can remain high despite large changes in individual genes, and the short-fragment median is only 0.61. Kraken2 filtering cannot itself establish which altered reads were genuinely human.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-12, SK-9 and FP-8, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G11).
In Recommendations and Methods, Microbial reads cross-mapping analysis, the manuscript reads "[...] length, **we identify an effective sequencing fragment length (EFL) of at least 100 bp as a requirement for cfRNA-Seq studies involving phylogenetic profiling.**" (line 115).
Finding EV-12 states the concern as follows. The rank test compares human-count correlations across a chosen split, with short fragments concentrated in custom workflows. It estimates neither taxonomic accuracy nor a transition at 100 bp.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-9, written by one simulated referee (practitioner; group G12).
In Discussion, contamination paragraph and Results, Figure 2B, the manuscript reads "We demonstrate that the low concentration and highly degraded nature of cfRNA [...] particularly susceptible to contamination from both human and microbial gDNA." (line 121).
Finding FP-9 states the concern as follows. Kraken2 identifies taxonomic sequence matches shared by microbial DNA and reverse-transcribed microbial RNA. A 52.0% versus 6.4% batch difference can also arise through loss of human material and gives no molecular identification of the foreign template.

### 13. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-9, SK-7 and FP-3, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G13).
In Discussion and Recommendations, Figures 3B–D and 6, the manuscript reads "To assess the actual biomarker information content of cfRNA samples, we propose NG80 as a straightforward and intuitive metric for evaluating library diversity." (line 123).
Finding EV-9 states the concern as follows. NG80 measures count concentration and has reported R=-1 with Gini. Depleting abundant noncoding molecules can increase NG80 without improving coding-gene recovery, and NP80/NG80 does not compare absolute coding diversity at a common sequencing depth.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-10, written by one simulated referee (skeptic; group G14).
In Discussion, paragraph 5, the manuscript reads "[...] remains a vital future perspective, **these results suggest that experimental standardization is the only reliable path to robust cfRNA biomarker discovery.**" (line 127).
Finding SK-10 states the concern as follows. Failure of one NG80/FSR adjustment to produce visible disease clusters does not test reproducibility of sparse disease signatures. The paragraph itself leaves other correction methods unevaluated.

### 15. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, SK-2 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G15).
In Methods, Variance partition analysis and Cell type of origin deconvolution, Figure 5G, the manuscript reads "The analysis was done on the full cohort of 2,356 samples." (line 224).
Finding SK-2 reports something missing from Methods, Variance partition analysis and Cell type of origin deconvolution, Figure 5G; the referee looked in Methods, Collection and curation of clinical and experimental metadata, Methods, Cell type of origin deconvolution, Methods, Variance partition analysis, Figure 5G legend and Supplementary Table 1 (not supplied).
Finding EV-1 states the concern as follows. Platelet contribution enters as a fixed effect, yet deconvolution explicitly covered only gDNA-free cfRNA datasets. Phenotype was unavailable for 66 samples as well, so complete cases, imputation and an explicit unknown category would each yield different comparisons.

### 16. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-15, written by one simulated referee (evidence-statistics; group G16).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Figure 2B, the manuscript reads "[...] fraction was primarily composed of microbial (i.e., fungal or bacterial) sequences (**50.2 +/- 26.6% mean +/- SD, excluding Kraken2-unclassified reads**, [Fig." (line 47).
Finding EV-15 states the concern as follows. The human fraction averages 77.4%, leaving 22.6% on that denominator. The 50.2% could describe the microbial share of classified non-human reads, but that conditional share cannot quantify the fraction of all reads lost to microbial sequences.

### 17. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-16, written by one simulated referee (evidence-statistics; group G17).
In Results, Cell-free RNA libraries are enriched in microbial sequences, Supplementary Figure 2G, the manuscript reads "This disparity strongly suggests varying contamination levels during [...] true biological differences in circulating microbial RNA abundance unlikely." (line 49).
Finding EV-16 states the concern as follows. Presence of both diagnostic categories does not balance their proportions or clinical composition, particularly given Chen’s center association. The paper itself proposes loss of endogenous RNA in the pilot, which could increase the fraction at constant microbial input.

### 18. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-6 and SK-13, written by two simulated referees (evidence-statistics and skeptic; group G18).
In Results, Figure 5A, the manuscript reads "PCA revealed that the first two components (PC) captured 68.35% of the total variation (42.89% for PC1 and 22.46% for PC2, [Fig. 5A](#fig5))." (line 87).
Finding EV-6 states the concern as follows. The two reported components sum to 65.35%, three percentage points below the reported total.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G19).
In Recommendations for cfRNA-Seq studies, custom protocols, the manuscript reads "We cannot recommend custom protocols at this time, as they often produced [...] bioinformatics pipeline settings, which hinders cross-study comparison." (line 113).
Finding FP-11 states the concern as follows. Both Giráldez arms were grouped as custom for convenience, including phospho-RNA-Seq, described in reference 19 as a modified small RNA method. Short genuine RNA fragments have fewer opportunities to span junctions under the specified STAR overhang rules, so a long-RNA quality screen can penalize recovery of the intended analyte.

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-14, written by one simulated referee (skeptic; group G20).
In Discussion, paragraphs 1–2 and final Introduction paragraph, the manuscript reads "ours is the first to systematically investigate this issue at such a [...] controlled, uniform bioinformatics pipeline, leading to several novel findings." (line 119).
Finding SK-14 states the concern as follows. Neither scale qualifier defines the priority comparison, and the introduction bundles a controlled comparison, biological masking and cellular attribution into the promise of one analysis. The manuscript itself credits earlier accounts of several effects, while its observational evidence supports a wider synthesis.

### 21. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-14, written by one simulated referee (evidence-statistics; group G21).
In Methods, Primary and secondary bioinformatics analysis, reference 31 and Code availability, the manuscript reads "[...] processed using the nf-core/rnaseq^[31]^ Nextflow^[32]^ **pipeline (version 3.8.1, [Fig. 1D](#fig1))** from raw data (FASTQ files), using STAR^[33]^ as the read [...]" (line 182).
Finding EV-14 reports something missing from Methods, Primary and secondary bioinformatics analysis, reference 31 and Code availability; the referee looked in Primary and secondary bioinformatics analysis, Microbial reads cross-mapping analysis, RNA library diversity analysis, Code availability, Reference 31 and Supplementary Table 2 (not supplied).
Finding EV-14 states the concern as follows. Reference 31 names nf-core/rnaseq v3.18.0 while Methods names 3.8.1, and the linked analysis scripts point to a moving dev branch. The supplied text does not pin the revisions used for the in-house workflows.

### 22. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding SK-12, written by one simulated referee (skeptic; group G22).
In Results, Figure 1B and Methods, Dataset and sample inclusion criteria, the manuscript reads "The cohorts represented a wide range of conditions, including healthy controls (N=979), various cancers (N=739), and non-cancer diseases (N=572)." (line 33).
Finding SK-12 states the concern as follows. These counts sum to 2,290, exactly 2,356 minus 66 unknowns, exceeding the 2,166 cfRNA libraries. The correction methods explicitly exclude Ibarra serum and buffy coat, yet the healthy-only count stays at 979 even in the account of filtered plasma analyses.

### 23. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-10, written by one simulated referee (practitioner; group G23).
In Methods, Primary and secondary bioinformatics analysis and RNA library diversity analysis, the manuscript reads "The NG80 metric (number of genes accounting for 80% of a sequencing library’s [...] counts matrix as input, as produced by the standard nf-core/rnaseq pipeline." (line 206).
Finding FP-10 reports something missing from Methods, Primary and secondary bioinformatics analysis and RNA library diversity analysis; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, RNA library diversity analysis and Supplementary Table 2 (not supplied).
Finding FP-10 states the concern as follows. The described genomic deduplication does not establish which records entered Salmon's transcriptome BAM or whether marked duplicates were excluded. Coordinate collapsing can also merge independent short fragments from abundant RNAs, changing the very concentration being compared.

### 24. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding EV-13, written by one simulated referee (evidence-statistics; group G24).
In Methods, Dataset and sample inclusion criteria and Batch effect correction by linear modeling, the manuscript reads "Only plasma cfRNA-Seq datasets were taken into account in this analysis (i.e., [...] buffy coat”, “Ibarra serum” as well as “Wei” (cfDNA) and ENCODE (tissue RNA)." (line 232).
Finding EV-13 reports something missing from Methods, Dataset and sample inclusion criteria and Batch effect correction by linear modeling; the referee looked in Introduction, Methods, Dataset and sample inclusion criteria, Methods, Batch effect correction by linear modeling and Supplementary Table 1 (not supplied).
Finding EV-13 states the concern as follows. Subtracting 90 cfDNA and 100 tissue libraries from 2,356 leaves exactly 2,166, with no allowance for Ibarra buffy coat or serum if present. The stated exclusions also total 443 before the separate 1,494 ENCODE exclusions, already exhausting the difference between 2,799 and 2,356.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 6 criteria; 6 led to a finding.

## Prior work named in findings

- **SK-14** names Verwilt et al. (2020), https://doi.org/10.1073/pnas.2001675117. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names Li et al. (2022), https://doi.org/10.1186/s12864-022-08785-1. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names exRNAQC Consortium (2025), https://doi.org/10.1038/s41467-025-58607-7. Its identity is not confirmed: resolved in Crossref to another work than the citation names: "Blood collection tube and RNA purification method recommendations for extracellular RNA transcriptome profiling".
- **SK-14** names Vorperian et al. (2022), https://doi.org/10.1038/s41587-021-01188-9. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names Nesselbush et al. (2025), https://doi.org/10.1038/s41586-025-08834-1. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names Van et al. (2024), https://doi.org/10.1002/1878-0261.13647. Its identity is not confirmed: resolved in Crossref to another work than the citation names: "Subpar reporting of pre‐analytical variables in <scp>RNA</scp>‐focused blood plasma studies".
- **SK-14** names Wood et al. (2019), https://doi.org/10.1186/s13059-019-1891-0. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-2** names exRNAQC Consortium (2025), Blood collection tube and RNA purification method recommendations for extracellular RNA transcriptome profiling, https://doi.org/10.1038/s41467-025-58607-7. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
