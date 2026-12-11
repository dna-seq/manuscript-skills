# The argument map's flags (experimental)

142 nodes, 163 links, 36 flags. Root claims: 15; median depth 2, deepest 6.

| Root | Depth | Evidence |
|---|---|---|
| R1 | 5 | 14 |
| R2 | 2 | 1 |
| R3 | 2 | 3 |
| R4 | 6 | 27 |
| R5 | 6 | 15 |
| D1 | 5 | 15 |
| D2 | 2 | 2 |
| D3 | 2 | 6 |
| D4 | 4 | 4 |
| D5 | 2 | 2 |
| D6 | 3 | 7 |
| D7 | 2 | 4 |
| D8 | 4 | 4 |
| D9 | 2 | 3 |
| D10 | 1 | 1 |

## single-support (5)

- Every line of evidence for this root claim passes through E46; if it falls, the claim has none.
  - R2 (Abstract): "this technical noise is so profound that variation within plasma cfRNA samples exceeds that found across a wide range of human tissues"
  - E46 (Results: determinants): "the variation observed even within the gDNA-free cfRNA-Seq datasets was larger than that observed across 29 different tissues sampled from 4 individuals in ENCO"
- Every line of evidence for this root claim passes through C27; if it falls, the claim has none.
  - D4 (Discussion): "We show for the first time on a large scale that human gDNA contamination of cfRNA creates strong biases in human gene expression quantification"
  - C27 (Results: determinants): "The second major driver was the gDNA contamination level"
- Every line of evidence for this root claim passes through C29; if it falls, the claim has none.
  - D5 (Discussion): "while microbial sequences are common, they likely have a negligible impact on human gene abundance profiles"
  - C29 (Results: determinants): "confirming that microbial sequences do not skew human gene quantification"
- Every line of evidence for this root claim passes through C37; if it falls, the claim has none.
  - D8 (Discussion): "the strong biases introduced by most technical and pre-analytical variables are largely controllable"
  - C37 (Results: recommendations): "Rigorous DNase treatment, not the choice of enrichment chemistry per se, is the determinant of a gDNA-free library"
- Every line of evidence for this root claim passes through E42; if it falls, the claim has none.
  - D10 (Discussion): "This suggests that the technical noise in cfRNA is deeply embedded across multiple levels"
  - E42 (Results: determinants): "Attempts to regress out the dominant influence of gDNA contamination and library diversity through linear modeling failed to restore biological clustering"

## causal-from-observation (18)

- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - D3 (Discussion): "We demonstrate that the low concentration and highly degraded nature of cfRNA makes it particularly susceptible to contamination from both human and microbial g"
  - E12 (Results: microbial): "bulk tissue RNA libraries consisted predominantly of human sequences (97 +/- 4.6% mean relative abundance +/- SD), while cell-free WRR-based samples showed a ma"
  - E13 (Results: microbial): "the non-human fraction was primarily composed of microbial (i.e., fungal or bacterial) sequences (50.2 +/- 26.6% mean +/- SD, excluding Kraken2-unclassified rea"
  - E14 (Results: microbial): "EB libraries were largely devoid of microbial reads (2.1 +/- 4.6%), consistent with their use of human-specific capture probesets"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - D4 (Discussion): "We show for the first time on a large scale that human gDNA contamination of cfRNA creates strong biases in human gene expression quantification"
  - E18 (Results: gDNA): "cfDNA samples from the Wei study consistently exhibited near-zero FSR (0.08 +/- 0.01%, median +/- SD), confirming the metric’s validity"
  - E19 (Results: gDNA): "displayed extremely low FSR values (0.80 +/- 2.50%), suggesting these samples consisted almost entirely of gDNA"
  - E20 (Results: gDNA): "Conversely, EB and WRO datasets showed consistently low levels of gDNA"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - D7 (Discussion): "we confirm the significant influence of platelet RNA contamination on cell-free transcriptome profiles"
  - E36 (Results: cellular origin): "Similarly, differences in centrifugation protocols"
  - E40 (Results: determinants): "which was strongly correlated with PC1"
  - E41 (Results: determinants): "which was strongly correlated with PC2 and thus has a strong influence on the cfRNA profile"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C4 (Results: confounding): "This raises the concern that the observed differences in cfRNA-Seq profile could stem from variations in sample processing between providers rather than the dis"
  - E4 (Results: confounding): "was completely confounded in the Reggiardo study (score = 1.0), where pancreatic cancer and healthy samples originated from two different providers"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C7 (Results: microbial): "we posit that the poor mapping rates in affected samples are largely explained by a high proportion of microbial-derived sequences"
  - E12 (Results: microbial): "bulk tissue RNA libraries consisted predominantly of human sequences (97 +/- 4.6% mean relative abundance +/- SD), while cell-free WRR-based samples showed a ma"
  - E13 (Results: microbial): "the non-human fraction was primarily composed of microbial (i.e., fungal or bacterial) sequences (50.2 +/- 26.6% mean +/- SD, excluding Kraken2-unclassified rea"
  - E14 (Results: microbial): "EB libraries were largely devoid of microbial reads (2.1 +/- 4.6%), consistent with their use of human-specific capture probesets"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C8 (Results: microbial): "This is possibly attributable to the shorter effective fragment length"
  - E15 (Results: microbial): "Custom protocols were instead characterized by an enrichment in sequences unclassified by Kraken2"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C9 (Results: microbial): "This disparity strongly suggests varying contamination levels during experimental procedures"
  - E16 (Results: microbial): "the “pilot” cohort exhibited a significantly higher microbial read fraction (52.0%) compared to its “validation” counterpart (6.4%) (Mann-Whitney U test p=2.8e-"
  - E17 (Results: microbial): "Similar observations apply to the Moufarrej study, which shows differences in microbial fractions between the Site 1 (8.6%) and Site 2 (2.4%) batches"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C11 (Results: gDNA): "The low gDNA content of EB samples is therefore attributable to the DNAse treatment step rather than an intrinsic property of the exome capture chemistry"
  - E20 (Results: gDNA): "Conversely, EB and WRO datasets showed consistently low levels of gDNA"
  - E21 (Results: gDNA): "Chalasani et al. and Ibarra et al. both report DNase treatment prior to reverse transcription"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C12 (Results: gDNA): "We hypothesize that the “pilot” cohort consists mainly of significantly degraded RNA"
  - E16 (Results: microbial): "the “pilot” cohort exhibited a significantly higher microbial read fraction (52.0%) compared to its “validation” counterpart (6.4%) (Mann-Whitney U test p=2.8e-"
  - E23 (Results: gDNA): "The Roskams-Hieter “pilot” cohort had a much higher gDNA contamination level than its “validation” counterpart (18.8% vs 32.3%, respectively, MWW test p=5.5e-14"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C16 (Results: library diversity): "This is likely an artifact of uniform genomic sampling from contaminating gDNA"
  - E27 (Results: library diversity): "In contrast, gDNA-contaminated datasets (Block, Sun) displayed high NG80 values"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C18 (Results: library diversity): "This analysis revealed that the library’s biotype profile was fundamentally dictated by the BPC methodology, particularly the underlying capture and reverse tra"
  - E29 (Results: library diversity): "EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - E30 (Results: library diversity): "Signal recognition particle RNAs (srpRNAs) were particularly prominent in this category"
  - E32 (Results: library diversity): "The high srpRNA fraction observed in the ENCODE bulk tissue data (mean: 48.32 +/- 22.99%) is explained by its reliance on random priming"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C20 (Results: library diversity): "These results indicate that the reduced LD in whole-transcriptome datasets is a direct consequence of the overwhelming abundance of specific non-coding RNA subc"
  - E29 (Results: library diversity): "EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - E30 (Results: library diversity): "Signal recognition particle RNAs (srpRNAs) were particularly prominent in this category"
  - E32 (Results: library diversity): "The high srpRNA fraction observed in the ENCODE bulk tissue data (mean: 48.32 +/- 22.99%) is explained by its reliance on random priming"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C23 (Results: cellular origin): "differences in centrifugation protocols (double vs single centrifugation) between the two Moufarrej collection sites led to a significant disparity in the contr"
  - E36 (Results: cellular origin): "Similarly, differences in centrifugation protocols"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C26 (Results: determinants): "the primary driver of cell-free transcriptome variation was library diversity"
  - E25 (Results: library diversity): "All EB enrichment protocols produced consistently diverse libraries (2,571 +/- 656, median NG80 +/- SD), comparable to those from bulk tissue RNA (ENCODE, 2,375"
  - E26 (Results: library diversity): "gDNA-free whole-cfRNA-Seq studies (including both WRO and WRR datasets) consistently displayed lower library diversities (261 +/- 1,023)"
  - E40 (Results: determinants): "which was strongly correlated with PC1"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C27 (Results: determinants): "The second major driver was the gDNA contamination level"
  - E18 (Results: gDNA): "cfDNA samples from the Wei study consistently exhibited near-zero FSR (0.08 +/- 0.01%, median +/- SD), confirming the metric’s validity"
  - E19 (Results: gDNA): "displayed extremely low FSR values (0.80 +/- 2.50%), suggesting these samples consisted almost entirely of gDNA"
  - E20 (Results: gDNA): "Conversely, EB and WRO datasets showed consistently low levels of gDNA"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C31 (Results: determinants): "This observation corroborates our hypothesis that the high variability across the datasets studied is mainly due to technical effects"
  - E46 (Results: determinants): "the variation observed even within the gDNA-free cfRNA-Seq datasets was larger than that observed across 29 different tissues sampled from 4 individuals in ENCO"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C37 (Results: recommendations): "Rigorous DNase treatment, not the choice of enrichment chemistry per se, is the determinant of a gDNA-free library"
  - E18 (Results: gDNA): "cfDNA samples from the Wei study consistently exhibited near-zero FSR (0.08 +/- 0.01%, median +/- SD), confirming the metric’s validity"
  - E19 (Results: gDNA): "displayed extremely low FSR values (0.80 +/- 2.50%), suggesting these samples consisted almost entirely of gDNA"
  - E20 (Results: gDNA): "Conversely, EB and WRO datasets showed consistently low levels of gDNA"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C39 (Results: recommendations): "affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs"
  - E25 (Results: library diversity): "All EB enrichment protocols produced consistently diverse libraries (2,571 +/- 656, median NG80 +/- SD), comparable to those from bulk tissue RNA (ENCODE, 2,375"
  - E26 (Results: library diversity): "gDNA-free whole-cfRNA-Seq studies (including both WRO and WRR datasets) consistently displayed lower library diversities (261 +/- 1,023)"
  - E29 (Results: library diversity): "EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"

## stronger-than-support (2)

- Strongly worded, while every claim supporting it is hedged.
  - D3 (Discussion): "We demonstrate that the low concentration and highly degraded nature of cfRNA makes it particularly susceptible to contamination from both human and microbial g"
  - C7 (Results: microbial): "we posit that the poor mapping rates in affected samples are largely explained by a high proportion of microbial-derived sequences"
  - C9 (Results: microbial): "This disparity strongly suggests varying contamination levels during experimental procedures"
  - C12 (Results: gDNA): "We hypothesize that the “pilot” cohort consists mainly of significantly degraded RNA"
- Strongly worded, while every claim supporting it is hedged.
  - C18 (Results: library diversity): "This analysis revealed that the library’s biotype profile was fundamentally dictated by the BPC methodology, particularly the underlying capture and reverse tra"
  - C19 (Results: library diversity): "This likely occurred due to the use of oligo-dT RT priming, which selectively enriches poly-adenylated transcripts"

## citation-only (3)

- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C5 (Results: pipeline): "we processed all samples with a single, uniform bioinformatics pipeline"
  - X4 (Results: pipeline): "the pipeline encapsulates best-practice methodologies for NGS analysis of long RNAs"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C41 (Results: recommendations): "The in-silico removal of unspliced reads, a strategy previously proposed to mitigate gDNA contamination"
  - A7 (Results: recommendations): "This approach not only leads to a considerable loss of sequence data, but also systematically discards all genuine single-exon genes from downstream analyses"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C42 (Results: recommendations): "we hesitate to recommend oligo-dT-based (WRO) methods, as they are ill-suited for the degraded nature of cfRNA"
  - A1 (Results: standardization): "This latter approach is generally considered unsuitable for cfRNA, as the high degree of RNA degradation means most fragments lack the polyA tail required by th"

## comparison-one-sided (3)

- The claim compares no DNase, DNase, but no evidence under it measured DNase.
  - C10 (Results: gDNA): "High levels of gDNA contamination were strongly associated with the absence of DNase treatment during library preparation"
  - E18 (Results: gDNA): "cfDNA samples from the Wei study consistently exhibited near-zero FSR (0.08 +/- 0.01%, median +/- SD), confirming the metric’s validity"
  - E19 (Results: gDNA): "displayed extremely low FSR values (0.80 +/- 2.50%), suggesting these samples consisted almost entirely of gDNA"
  - E20 (Results: gDNA): "Conversely, EB and WRO datasets showed consistently low levels of gDNA"
- The claim compares EB, WRR, WRO, Custom, but no evidence under it measured WRR, Custom.
  - C36 (Results: recommendations): "We recommend exome capture based (EB) workflows for studies focusing on known protein-coding genes, as they consistently produced the most diverse and gDNA-free"
  - E20 (Results: gDNA): "Conversely, EB and WRO datasets showed consistently low levels of gDNA"
  - E25 (Results: library diversity): "All EB enrichment protocols produced consistently diverse libraries (2,571 +/- 656, median NG80 +/- SD), comparable to those from bulk tissue RNA (ENCODE, 2,375"
  - E51 (Results: recommendations): "High-quality libraries are defined as those exhibiting an NG80 of more than 1,000 and an FSR greater than 20% or an FER of more than 75%"
- The claim compares double DNase, other non-EB protocols, but no evidence under it measured other non-EB protocols.
  - C40 (Results: recommendations): "Our analysis suggests double DNase treatment as a highly effective approach producing the most consistent high-quality libraries among all non-EB protocols"
  - E51 (Results: recommendations): "High-quality libraries are defined as those exhibiting an NG80 of more than 1,000 and an FSR greater than 20% or an FER of more than 75%"
  - E52 (Methods: Flomics): "Genomic DNA was removed using bovine DNase I (Promega) and HL-dsDNase (ArcticZymes Technologies)"

## unanswered-attack (3)

- The paper states this against the claim and does not answer it.
  - E8 (Results: confounding): "information about the collection center was not specified in 8 of the 14 datasets, making it impossible to assess its influence in those cases"
  - C3 (Results: confounding): "we observed that the phenotype was sometimes confounded with pre-analytical variables"
- The paper states this against the claim and does not answer it.
  - K4 (Results: cellular origin): "the Zhu dataset was the only case where samples clustered clearly by phenotype (healthy vs liver cancer)"
  - C22 (Results: cellular origin): "inter-sample heterogeneity was primarily driven by pre-analytical variables rather than donor phenotype"
- The paper states this against the claim and does not answer it.
  - K7 (Discussion): "Logistical constraints often make it difficult to homogenize procedures between healthy and disease cohorts"
  - D8 (Discussion): "the strong biases introduced by most technical and pre-analytical variables are largely controllable"

## conflicting-quantity (1)

- 'primary driver of cfrna variation' is given as library diversity (NG80) (C26) and as BPC (C32).
  - C26 (Results: determinants): "the primary driver of cell-free transcriptome variation was library diversity"
  - C32 (Results: determinants): "This analysis confirmed that the Broad Protocol Category (BPC) is the primary determinant of transcriptomic variation"

## unlinked (1)

- The paper states this but the map ties it to no claim.
  - C14 (Results: gDNA): "This specific discrepancy may be attributable to an enrichment of genuine, small unspliced transcripts in these libraries"
