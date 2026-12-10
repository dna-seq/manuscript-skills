# Finding check: paper.md

This check read 49 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 49 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 49 findings that passed fall into 35 groups that share text, a group label or a near-identical concern. Of 15 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for elife: major revision. Several headline statements (phenotype negligible, BPC primary, variation exceeding tissues, DNase rather than capture) need reanalysis within datasets and on plasma-only libraries with a positive control, or narrower wording. The resource and descriptive findings are sound enough to justify revision rather than rejection. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-8 and EV-10.
- A simulated referee (skeptic), for elife: major revision. The resource and the qualitative message are sound, but the claim that phenotype explains negligible variance needs within-study estimates, and the benchmark and recommendation language must be narrowed to what quality proxies from lab-confounded protocols can show. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-7 and SK-9.
- A simulated referee (practitioner), for elife: major revision (on the journal's form: "Reviewed Preprint (panel scale: major revision)"). The resource and the reprocessing suit eLife, but the claims that phenotype is negligible and that cfRNA variation exceeds tissue variation need a positive biological control, a plasma-only and within-study variance analysis, and validated gDNA and diversity metrics. Without these, the eLife Assessment would have to rate the evidence as incomplete. It rests on FP-1, FP-2, FP-3, FP-4, FP-6, FP-7, FP-8, FP-9, FP-10, FP-12, FP-13 and FP-14.

## Groups

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-8, written by one simulated referee (evidence-statistics; group G1).
In Results, Genomic DNA contamination, paragraph 1; Methods, Primary and secondary bioinformatics analysis; Figure 3A, Figure 5D, the manuscript reads "Since only RNA-derived fragments are expected to span splice junctions, FSR is inversely correlated with the level of gDNA contamination." (line 53).
Finding EV-8 states the concern as follows. FSR also depends on effective fragment length (short fragments rarely span a junction) and on the share of unspliced RNAs (srpRNA, mt-rRNA, single-exon and intronic pre-mRNA reads). Both differ systematically by protocol here, as the Decruyenaere exception shows. FSR is used as the measure of gDNA contamination in the variance partition and PCA, so part of the variance attributed to "gDNA contamination" may be fragment length or biotype composition.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-7, written by one simulated referee (practitioner; group G2).
In Results, Genomic DNA contamination (paragraph on EB datasets), the manuscript reads "[...] it selects fragments by complementarity to exonic bait sequences, **a criterion met equally by cDNA and gDNA fragments that happen to overlap exonic regions**." (line 57).
Finding FP-7 states the concern as follows. The authors themselves note that exome capture enriches exon-overlapping gDNA. The 'FER > 75%' arm of the gDNA-free rule therefore cannot detect gDNA in EB libraries. The claim that EB libraries are gDNA-free, including Toden (DNase not reported), rests on a metric that capture inflates by design.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-6, written by one simulated referee (practitioner; group G3).
In Results, Genomic DNA contamination; Methods, Primary and secondary bioinformatics analysis, the manuscript reads "Based on these metrics, **we classified dataset batches with a median FSR > 10% or FER > 75% as “gDNA-free**”." (line 61).
Finding FP-6 states the concern as follows. The chance that a fragment spans a junction depends on read length and effective fragment length, which differ widely across datasets (Fig. 1C, Supp. Fig. 1B), and on biotype mix (unspliced ncRNAs such as RN7SL and mitochondrial RNAs lower FSR without any gDNA). A single FSR threshold across protocols therefore mixes gDNA with read geometry and composition, and FSR is then used as a covariate in the VPA and the regression.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-8, written by one simulated referee (practitioner; group G4).
In Results, Impact of protocol on cfRNA library diversity; Fig. 6 legend, the manuscript reads "In this context, **library diversity (LD) serves as a critical quality metric, providing a faithful proxy to a library’s information content**." (line 65).
Finding FP-8 states the concern as follows. NG80 is never validated against an independent measure of information content. By the authors' own analysis it is driven by biotype composition (srpRNA), and it is maximal for gDNA. Fig. 6 then ranks protocols by 'an NG80 of more than 1,000', so the ranking is defined by the same metric it is used to support, with no external ground truth.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-3, written by one simulated referee (practitioner; group G5).
In Fig. 5G legend; Results, Determinants of cfRNA profile variation, the manuscript reads "**Variables are sorted in descending order by median variance explained across genes**, except the residuals, which are represented on the right by convention." (line 89).
Finding FP-3 states the concern as follows. Disease signals in cfRNA are usually carried by a few tissue-specific or disease genes, so a median across 18,985 genes will be near zero even for a real, replicable signal. A genome-wide median is not evidence that phenotype is uninformative for biomarker discovery.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-4, SK-3 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Results, Determinants of cfRNA profile variation, paragraph on ENCODE; Fig. 5A; Abstract, the manuscript reads "Remarkably, the variation observed even within the gDNA-free cfRNA-Seq datasets [...] across 29 different tissues sampled from 4 individuals in ENCODE samples" (line 97).
Finding EV-4 states the concern as follows. The comparison is a visual impression of spread on PC1 and PC2 of a single PCA fitted to all libraries, including cfDNA. Those axes are set by cfRNA and cfDNA variation, so ENCODE's spread along them does not measure its total variance. The cited panel (Fig. 5A, "All datasets") is not the gDNA-free subset, and no dispersion statistic or test is given. The cfRNA spread is also mostly between studies (15 laboratories), whereas the abstract describes it as "variation within plasma cfRNA samples".

### 7. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-1, EV-2 and FP-1, written by two simulated referees (evidence-statistics and practitioner; group G7).
In Results, Determinants of cfRNA profile variation; Figure 5G, the manuscript reads "[...] gDNA contamination levels (FSR) and dataset-specific batch effects, **while the donor phenotype accounted for only a negligible fraction of the total variance**." (line 99).
In Methods, Variance partition analysis; Results, Determinants of cfRNA profile variation; Figure 5G, the manuscript reads "Categorical variables (Dataset, Phenotype, and BPC) were modelled as random effects." (line 228).
Finding FP-1 reports something missing from Results, Determinants of cfRNA profile variation are predominantly technical; Fig. 5G; the referee looked in Results, Determinants of cfRNA profile variation are predominantly technical, Methods, Variance partition analysis, Methods, Batch effect correction by linear modeling, Figure 5 legend and Discussion.
Finding EV-1 states the concern as follows. Phenotype is largely aliased with Dataset: four datasets contain only healthy donors, most others compare healthy donors with one disease, and phenotype is coded only as "a simplified phenotype label (healthy, cancer or non-cancer disease)". When phenotype and Dataset are fitted together as random effects, variance they share is not identifiable, so a small phenotype share may reflect how the model splits that shared variance rather than how much biology the data hold.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-7, written by one simulated referee (skeptic; group G8).
In Abstract; Results, Recommendations paragraph 2; Fig. 6 legend; Results, Library diversity paragraph 1, the manuscript reads "[...] preparation protocol, **we have compiled our main quality metrics into a comprehensive figure that scores methodologies according to their performance** ([Fig." (line 109).
Finding SK-7 states the concern as follows. The 'benchmark' has no ground truth: protocols are scored on NG80 and FSR/FER, which are proxies of library composition, not on whether a protocol recovers a known signal (spike-in ratios, sex genes, or a within-study phenotype contrast); the paper therefore answers 'which protocol gives diverse, unspliced-read-poor libraries' rather than the question it motivates, which protocol best supports biomarker discovery. NG80 is described as 'a faithful proxy to a library’s information content' while the paper itself shows gDNA-contaminated libraries reach the highest NG80.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-5 and SK-4, written by two simulated referees (evidence-statistics and skeptic; group G9).
In Results, Recommendations for cfRNA-Seq studies; Figure 6, the manuscript reads "We recommend exome capture based (EB) workflows for studies focusing on known [...] genes, as they consistently produced the most diverse and gDNA-free libraries." (line 109).
Finding EV-5 states the concern as follows. Each protocol category is represented by very few datasets: the three EB datasets come from one company's laboratory, and WRO has one dataset. Protocol is therefore aliased with laboratory, cohort, extraction kit, sequencing depth and read length. The protocol comparisons are summarised at the sample level (median ± SD over libraries), but the unit that varies is the dataset or laboratory, so the apparent consistency mostly reflects within-laboratory homogeneity.

### 10. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-6 and SK-6, written by two simulated referees (evidence-statistics and skeptic; group G10).
In Results, Genomic DNA contamination, paragraph 2; Recommendations; Figure 1A legend, the manuscript reads "Rigorous DNase treatment, not the choice of enrichment chemistry per se, is the determinant of a gDNA-free library." (line 109).
Finding EV-6 states the concern as follows. The data cannot separate DNase treatment from capture, because every EB dataset is treated as DNase-treated; for Toden this is inferred from shared laboratory origin, while Fig. 1A records no DNase. The argument against capture also overlooks that exome baits retain only gDNA fragments that overlap exons, about 1–2% of the genome, so capture alone would sharply cut the gDNA fraction even if it does not tell cDNA from gDNA.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-13, written by one simulated referee (practitioner; group G11).
In Results, Recommendations for cfRNA-Seq studies; Methods, Dataset and sample inclusion criteria, the manuscript reads "[...] diversity of WRR methods, **affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs**, as employed in other [...]" (line 109).
Finding FP-13 states the concern as follows. The paper says such depletion 'is required' for WRR libraries, but no included dataset uses it. The current protocols that do (the Larson et al. 2021 cfRNA workflow and RARE-seq, Nesselbush et al. 2025, both cited) are absent from the benchmark, so it does not cover the methods a reader would now consider state of practice.

### 12. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-7, SK-5 and FP-12, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G12).
In Results, Recommendations for cfRNA-Seq studies, paragraph 3; Methods, Flomics cfRNA-Seq library preparation, the manuscript reads "Our analysis suggests double DNase treatment as a highly effective approach producing the most consistent high-quality libraries among all non-EB protocols." (line 109).
Finding EV-7 states the concern as follows. The text never says which datasets used double DNase treatment, or how many. The only one identifiable from the Methods is the authors' in-house Flomics dataset ("bovine DNase I (Promega) and HL-dsDNase"). If that is the only one, double DNase is aliased with one laboratory, one kit, one cohort and the authors' own optimisation, and the recommendation rests on a single dataset.

### 13. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-10, SK-9 and FP-14, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G13).
In Discussion, paragraph 5; Methods, Batch effect correction by linear modeling; Supplementary fig. 7C, the manuscript reads "[...] remains a vital future perspective, **these results suggest that experimental standardization is the only reliable path to robust cfRNA biomarker discovery**." (line 127).
Finding EV-10 states the concern as follows. This conclusion rests on one correction: a limma model removing only NG80 and FSR, without a dataset term, judged by eye on whether "biological clustering" returns. A pooled phenotype label spanning different diseases from different datasets is not expected to cluster even after perfect correction. The authors also say that established batch-correction methods were not evaluated.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-10, written by one simulated referee (practitioner; group G14).
In Methods, Primary and secondary bioinformatics analysis (Kraken2); Results, Cell-free RNA libraries are enriched in microbial sequences, the manuscript reads "All Kraken2 parameters were set to default." (line 186).
Finding FP-10 states the concern as follows. Kraken2's default confidence of 0 is known to give many false-positive bacterial and fungal assignments, including from human reads and from contaminated reference genomes. The paper reports no extraction or library blanks, which low-biomass microbial work relies on to separate reagent contamination from sample signal. The reported microbial fractions, and the conclusion that some batch differences reflect laboratory contamination, therefore cannot yet be read as levels of microbial RNA.

### 15. A major concern raised by 2 of 3 simulated referees

It comes from findings FP-9 and EV-17, written by two simulated referees (evidence-statistics and practitioner; group G15).
In Methods, RNA library diversity analysis; Methods, Primary and secondary bioinformatics analysis, the manuscript reads "**The NG80 metric (number of genes accounting for 80% of a sequencing library’s mapped and deduplicated reads) was calculated using the Salmon raw counts matrix** [...]" (line 206).
Finding FP-9 states the concern as follows. NG80 is defined on deduplicated reads but computed from the nf-core Salmon counts, which come from the transcriptome BAM and are not deduplicated by default. Deduplication is also position-based for some datasets and UMI-based for others. In low-input cfRNA libraries, PCR duplication strongly lowers apparent diversity, so NG80 differences between protocols may partly reflect library complexity and differing deduplication rather than RNA composition.

### 16. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-3, SK-1 and FP-2, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G16).
In Methods, Variance partition analysis; Figure 5G, the manuscript reads "The analysis was done on the full cohort of 2,356 samples." (line 224).
Finding EV-3 states the concern as follows. The variance partition includes the 90 cfDNA libraries and 100 ENCODE tissue libraries. BPC contains a "cfDNA" category, and tissue RNA is a different analyte, so the BPC share includes the DNA-versus-RNA and tissue-versus-plasma contrasts the reference sets were added to show. BPC is also nested within Dataset and has few datasets per level (WRO and cfDNA have one each), so how variance is split between BPC and Dataset is weakly identified.

### 17. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-2, written by one simulated referee (skeptic; group G17).
In Methods, Variance partition analysis; Results, VPA paragraph, the manuscript reads "Candidate variables for the model were all pre-analytical variables reported in [...] identified as relevant: NG80, FER, FSR, platelet contribution, and mapped reads" (line 226).
Finding SK-2 states the concern as follows. NG80, FER, FSR and the platelet fraction are computed from the same reads and gene abundance matrix whose per-gene variance is being decomposed, so they are summaries of the outcome rather than independent drivers; NG80 in particular is a direct function of how evenly TPM is spread across genes, so its correlation with PC1 of log(TPM+1) and its share of variance are partly guaranteed by construction. Calling library diversity the 'primary driver' therefore restates a property of the profile rather than identifying a cause.

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-10, written by one simulated referee (skeptic; group G18).
In Abstract; Results, Confounding pre-analytical factors; Fig. 1C, the manuscript reads "Finally, we demonstrate that critical pre-analytical factors are often [...] patient phenotypes, jeopardizing the validity of biomarker discovery efforts." (line 5).
Finding SK-10 states the concern as follows. The paper shows confounding in metadata (Cramér's V, Fig. 1C), including read length, which is removable by trimming, but does not show that any published biomarker or DE result is altered by it; 'demonstrate' and 'jeopardizing the validity' therefore go beyond what was measured, which is the possibility of confounding.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-19, written by one simulated referee (evidence-statistics; group G19).
In Results, Confounding pre-analytical factors, paragraph 1; Methods, Dataset and sample inclusion criteria, the manuscript reads "The cohorts represented a wide range of conditions, including healthy controls (N=979), various cancers (N=739), and non-cancer diseases (N=572)." (line 33).
Finding EV-19 states the concern as follows. These counts sum to 2,290, which with the 66 samples of unknown phenotype gives 2,356, the total including the 90 cfDNA and 100 ENCODE tissue libraries. They therefore appear to include non-cfRNA libraries, whereas the abstract counts 2,166 cfRNA samples. It is unclear whether the "healthy controls (N=979)" sub-analyses include ENCODE tissue donors. Similarly, "The 15 selected studies comprised a total of 2,747 samples" only reconciles with the exclusions if Wei and ENCODE are among the 15.

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-18, written by one simulated referee (evidence-statistics; group G20).
In Results, Impact of protocol on cfRNA library diversity, paragraph 2; Supplementary fig. 4B, the manuscript reads "**NG80 offers important advantages over these measures: it is mathematically bounded** and provides a more conceptually intuitive representation of transcriptomic [...]" (line 67).
Finding EV-18 states the concern as follows. The Gini index (bounded on [0,1]) and Shannon entropy (bounded by log of the number of genes) are also bounded, so the stated advantage does not set NG80 apart. A reported correlation of R=-1 with Gini implies NG80 carries the same information. The paper presents NG80 as a new metric without showing what it adds.

### 21. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G21).
In Results, The cellular origin of cfRNA; Fig. 4A, the manuscript reads "Furthermore, **the two Reggiardo batches exhibited high-erythrocyte signatures consistent with high levels of hemolysis during plasma extraction** ([Fig." (line 81).
Finding FP-11 states the concern as follows. Reggiardo is the only oligo-dT-primed (WRO) dataset, and oligo-dT priming selectively recovers intact polyadenylated messages such as haemoglobin mRNA. The erythrocyte fraction from nu-SVR may therefore reflect priming bias rather than haemolysis, and no direct haemolysis measure is reported.

### 22. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-17, written by one simulated referee (practitioner; group G22).
In Results, Determinants of cfRNA profile variation (microbial benchmark); Methods, Microbial reads cross-mapping analysis, the manuscript reads "We found that the correlation between these ‘human-only’ and ‘unfiltered’ gene abundances is both high (**median r=0.96 across all samples**, [Supplementary fig." (line 95).
Finding FP-17 states the concern as follows. A Pearson correlation of log10(count+1) across all genes is dominated by many zero or near-zero genes and by highly abundant genes, so it can be high even when individual low-abundance genes, which are typical biomarker candidates, shift.

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-11, written by one simulated referee (evidence-statistics; group G23).
In Results, Determinants of cfRNA profile variation, paragraph 4; Methods, Microbial reads cross-mapping analysis; Supplementary fig. 8A, the manuscript reads "8B](#supp4)), **confirming that microbial sequences do not skew human gene quantification**." (line 95).
Finding EV-11 states the concern as follows. A Pearson r on log10(count+1) across all genes in a sample is driven by the many-orders-of-magnitude range of expression. A median r of 0.96 is compatible with large shifts in a subset of genes, which is what would matter for a biomarker study.

### 24. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-9 and SK-8, written by two simulated referees (evidence-statistics and skeptic; group G24).
In Results, Genomic DNA contamination, last paragraph; Figure 6 legend, the manuscript reads "High-quality libraries are defined as those exhibiting an NG80 of more than 1,000 and an FSR greater than 20% or an FER of more than 75%." (line 111).
Finding EV-9 states the concern as follows. The gDNA-free filter uses a batch-median FSR above 10%, while the high-quality definition uses a per-library FSR above 20% and NG80 above 1,000. No reason or sensitivity analysis is given for either set of values. The gDNA-free subset determines which datasets enter deconvolution, Fig. 5E–F and the N=1,586 PCA, and the high-quality definition ranks protocols in Fig. 6.

### 25. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-12, written by one simulated referee (evidence-statistics; group G25).
In Results, Recommendations for cfRNA-Seq studies, last paragraph; Results, Determinants, paragraph 4, the manuscript reads "Finally, while **we find that human gene quantification is generally robust against microbial sequence interference regardless of fragment length**, we identify an [...]" (line 115).
Finding EV-12 states the concern as follows. For EFL below 100 bp the correlation falls to a median r of 0.61, and the explanation given (genuine human reads misclassified by Kraken2) is not tested. The alternative, short microbial reads cross-mapping to human genes, would predict the same drop. As it stands, the data do not support "regardless of fragment length".

### 26. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-11, written by one simulated referee (skeptic; group G26).
In Discussion, paragraphs 1 and 2, the manuscript reads "We show for the first time on a large scale that human gDNA contamination of cfRNA creates strong biases in human gene expression quantification." (line 121).
Finding SK-11 states the concern as follows. Priority claims carry part of the novelty case ('ours is the first to systematically investigate this issue at such a comprehensive scale ... leading to several novel findings'), but the paper's own reference 12 (Verwilt et al. 2020, 'When DNA gets in the way') already established that DNA contamination biases extracellular RNA-seq quantification, and the 'first' qualifiers rest on scale alone; this study shows the association across studies rather than a quantified bias.

### 27. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-13, written by one simulated referee (evidence-statistics; group G27).
In Methods, Dataset and sample inclusion criteria, the manuscript reads "We systematically included cfRNA-Seq datasets published prior to February 2024 that we identified as having publicly accessible raw FASTQ files." (line 143).
Finding EV-13 reports something missing from Methods, Dataset and sample inclusion criteria; the referee looked in Methods, Dataset and sample inclusion criteria, Results, Lack of standardization, Introduction, last paragraph and Data availability.
Finding EV-13 states the concern as follows. The search (sources, terms, date) and the studies found but not included are not stated, so a reader cannot tell how the 15 studies relate to the published cfRNA-Seq literature. One included dataset (Decruyenaere) was obtained on request from EGA, which does not fit the stated public-FASTQ rule.

### 28. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-14, written by one simulated referee (evidence-statistics; group G28).
In Methods, Dataset and sample inclusion criteria (ENCODE), the manuscript reads "- - ENCODE: **From the EN-TEx resource, non-human, total RNA-seq paired-ended samples were excluded (n = 1,494).**" (line 164).
Finding EV-14 states the concern as follows. This rule, as written, says total RNA-seq paired-end samples were excluded, and does not say how the 100 retained ENCODE libraries (29 tissues, 4 individuals) were chosen. Those 100 libraries are the comparator for the tissue-variation claim, and the 90 Wei cfDNA libraries are the comparator for FSR.

### 29. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-18, written by one simulated referee (practitioner; group G29).
In Methods, Primary and secondary bioinformatics analysis; reference 31, the manuscript reads "All RNA-Seq datasets were processed using the nf-core/rnaseq^[31]^ Nextflow^[32]^ **pipeline (version 3.8.1**, [Fig." (line 182).
Finding FP-18 states the concern as follows. The pipeline version used (3.8.1) differs from the cited release (v3.18.0), and deduplication and Salmon-input behaviour differ between these versions, which affects rerunning the NG80 and FSR metrics from the public accessions.

### 30. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-16, written by one simulated referee (practitioner; group G30).
In Methods, Biotype representation; Results, Impact of protocol on cfRNA library diversity; Fig. 3C, the manuscript reads "The total aggregated expression per biotype was calculated for each sample by **summing the TPM values of all genes belonging to each biotype category**." (line 192).
Finding FP-16 states the concern as follows. TPM divides by effective transcript length, so short abundant RNAs (RN7SL is about 300 nt, plus snoRNAs and other small RNAs) are inflated relative to their read share in fragmented cfRNA libraries. The biotype fractions, reported as 'protein-coding fragments', therefore overstate the non-coding share in WRR, and they are computed on a different basis (TPM) from NG80 (counts).

### 31. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-12, written by one simulated referee (skeptic; group G31).
In Results, Determinants paragraph 4; Methods, Microbial reads cross-mapping analysis; Supplementary fig. 8 (not supplied), the manuscript reads "For each biological sample, we calculated the Pearson correlation coefficient (r) between “human-only” and “unfiltered” reads-based quantifications." (line 202).
Finding SK-12 states the concern as follows. A genome-wide Pearson correlation of log10(count+1) is dominated by the large dynamic range across genes and stays high even when a subset of genes is strongly distorted; reads that Kraken2 leaves unclassified are not removed, so microbial reads that are unclassified and cross-map remain in both quantifications. The test is therefore weak evidence for 'confirming that microbial sequences do not skew human gene quantification'.

### 32. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-15, written by one simulated referee (evidence-statistics; group G32).
In Methods; Code availability, the manuscript reads "**The full analysis script is available in the project’s GitHub repository** [...]" (line 202).
Finding EV-15 reports something missing from Methods; Code availability; the referee looked in Methods, Primary and secondary bioinformatics analysis, Methods, Cell type of origin deconvolution, Methods, Dimensionality reduction, Methods, Batch effect correction by linear modeling and Code availability.
Finding EV-15 states the concern as follows. The scripts are linked on a mutable "dev" branch with no tag, commit or archive DOI. The versions of STAR, Salmon, samtools, umi-tools, RSeQC, limma, scikit-learn and the nu-SVR implementation, and the t-SNE seed, are not stated, so the figures cannot be regenerated at the version used.

### 33. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-15, written by one simulated referee (practitioner; group G33).
In Methods, Batch effect correction by linear modeling; Discussion, the manuscript reads "In the final correction model, the main unwanted sources of variation were NG80 and FSR." (line 232).
Finding FP-15 states the concern as follows. The only correction tried regresses two continuous covariates out of pooled data. Dataset and laboratory, which the paper shows dominate, are not modelled, and methods used in practice (ComBat-seq, RUV, within-study analysis with meta-analysis) are not tried. That 'donor phenotypes remained non-separable' after this step does not show that computational correction cannot recover biology.

### 34. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-16, written by one simulated referee (evidence-statistics; group G34).
In Methods, Primary and secondary bioinformatics analysis; Reference 31, the manuscript reads "**nf-core/rnaseq: nf-core/rnaseq v3.18.0 - Lithium Lynx**." (line 368).
Finding EV-16 states the concern as follows. The Methods give nf-core/rnaseq version 3.8.1, but the cited release is v3.18.0. These versions differ in defaults that affect quantification, so a reader does not know which one produced the counts.

### 35. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-5, written by one simulated referee (practitioner; group G35).
In Methods, Batch effect correction by linear modeling; Results, gDNA-free classification, the manuscript reads "[...] datasets were taken into account in this analysis (i.e., **excluding “Ibarra buffy coat”, “Ibarra serum” as well as “Wei” (cfDNA) and ENCODE (tissue RNA)**." (line 232).
Finding FP-5 states the concern as follows. Buffy-coat (cellular) and serum libraries are removed only from the batch-correction analysis. The gDNA-free list names 'Ibarra' without saying which Ibarra batches it covers, so it is unclear whether cellular RNA contributes to the 'within cfRNA' variation, the 2,166 'cfRNA-Seq samples', the deconvolution and the PCA. Buffy coat would inflate between-sample variation and the haematopoietic signal.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 8 criteria; 7 led to a finding.
- A simulated referee (practitioner) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 6 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **EV-4**, raised by a simulated referee (evidence-statistics), reads "The comparison is a visual impression of spread on PC1 and PC2 of a single PCA fitted to all libraries, including cfDNA. Those axes are set by cfRNA and cfDNA [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **EV-15**, raised by a simulated referee (evidence-statistics), reads "The scripts are linked on a mutable "dev" branch with no tag, commit or archive DOI. The versions of STAR, Salmon, samtools, umi-tools, RSeQC, limma, [...]" The quote occurs 2 times in paper.md, so the section named in the finding decides which passage is meant (the first is at line 202).
- The concern of **EV-17**, raised by a simulated referee (evidence-statistics), reads "It is unclear whether NG80 is computed on deduplicated data. The Salmon matrix in nf-core/rnaseq is quantified from the transcriptome BAM, not the deduplicated [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **EV-19**, raised by a simulated referee (evidence-statistics), reads "These counts sum to 2,290, which with the 66 samples of unknown phenotype gives 2,356, the total including the 90 cfDNA and 100 ENCODE tissue libraries. They [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **FP-4**, raised by a simulated referee (practitioner), reads "The comparison is read off the first two PCs of a PCA whose axes are set by cfDNA and cfRNA protocol differences (PC1 tracks NG80 and PC2 tracks FSR). Tissue [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).

## Prior work named in findings

- **SK-11** names Verwilt J et al. PNAS 2020, 'When DNA gets in the way: A cautionary note for DNA contamination in extracellular RNA-seq studies' (manuscript ref. 12), https://doi.org/10.1073/pnas.2001675117. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-10** names Zhu L et al. Rethinking the tumor microbiome: Methodological challenges and a framework for rigorous research. mLife 2026, https://doi.org/10.1002/mlf2.70107. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-13** names Nesselbush et al. An ultrasensitive method for detection of cell-free RNA. Nature 2025, https://doi.org/10.1038/s41586-025-08834-1. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-13** names Larson et al. A comprehensive characterization of the cell-free transcriptome reveals tissue- and subtype-specific biomarkers for cancer detection. Nat Commun 2021, https://doi.org/10.1038/s41467-021-22444-1. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-14** names Moufarrej et al. Early prediction of preeclampsia in pregnancy with cell-free RNA. Nature 2022, https://doi.org/10.1038/s41586-022-04410-z. Its identity is not confirmed, because the identifier could not be resolved.
