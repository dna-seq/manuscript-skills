# The argument map's flags

320 nodes, 409 links. Root claims: 15; median depth 5, deepest 12. 36 flags.

| Root | Depth | Evidence |
|---|---|---|
| title | 7 | 56 |
| scope | 5 | 11 |
| control | 2 | 1 |
| pheno | 3 | 5 |
| tech | 7 | 39 |
| spread | 2 | 1 |
| noise | 8 | 39 |
| conf | 3 | 2 |
| risk | 5 | 5 |
| bench | 6 | 56 |
| guide | 10 | 60 |
| path | 12 | 65 |
| clinical | 1 | 0 |
| logistics | 0 | 0 |
| framework | 11 | 63 |

## single-support (1)

- Every line of evidence for this root claim passes through bench; if it falls, the claim has none.
  - title (Title): "Systematic cross-study assessment of RNA-Seq experimental workflows for plasma cell-free transcriptome profiling"
  - bench (Abstract): "Our work serves as a comprehensive benchmark of current cfRNA-Seq methodologies"

## causal-from-observation (21)

- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - noise (Abstract): "Remarkably, this technical noise is so profound that variation within plasma cfRNA samples exceeds that found across a wide range of human tissues."
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - centerCell (Results): "For instance, distinct sample clusters in the Chen ([Fig. 4B](#fig4)) and Flomics ([Supplementary fig. 6A](#supp4)) datasets were strongly associated with speci"
  - codingCalc (Methods): "NP80 (number of genes accounting for 80% of protein-coding reads) values were calculated using the same procedure, after pre-filtering the raw counts matrix to "
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - risk (Abstract): "critical pre-analytical factors are often confounded with patient phenotypes, jeopardizing the validity of biomarker discovery efforts"
  - both (Results): "both cohorts included non-cancer and cancer phenotypes"
  - more (Results): "Similar observations apply to the Moufarrej study, which shows differences in microbial fractions between the Site 1 (8.6%) and Site 2 (2.4%) batches (p = 2.5e-"
  - otherV (Results): "Other confounding factors included read length (Block and Roskams-Hieter, score = 0.4) and centrifugation protocol (Ibarra (plasma), score = 1.0), which were pa"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - microRisk (Discussion): "this susceptibility to microbial contamination can confound studies that aim to link microbial signatures to specific phenotypes"
  - both (Results): "both cohorts included non-cancer and cancer phenotypes"
  - more (Results): "Similar observations apply to the Moufarrej study, which shows differences in microbial fractions between the Site 1 (8.6%) and Site 2 (2.4%) batches (p = 2.5e-"
  - otherV (Results): "Other confounding factors included read length (Block and Roskams-Hieter, score = 0.4) and centrifugation protocol (Ibarra (plasma), score = 1.0), which were pa"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - oligo (Results): "For WRO, oligo-dT priming is genuinely RNA-selective: only polyadenylated molecules are reverse-transcribed, excluding gDNA at the priming step."
  - lowDNA (Results): "EB and WRO datasets showed consistently low levels of gDNA"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - digest (Results): "The low gDNA content of EB samples is therefore attributable to the DNAse treatment step rather than an intrinsic property of the exome capture chemistry."
  - lab (Results): "shared lab origin (namely, Molecular Stethoscope Inc.) and near-identical extraction protocol across all three studies"
  - lowDNA (Results): "EB and WRO datasets showed consistently low levels of gDNA"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - suscept (Discussion): "We demonstrate that the low concentration and highly degraded nature of cfRNA makes it particularly susceptible to contamination from both human and microbial g"
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - fungi (Results): "the non-human fraction was primarily composed of microbial (*i.e.*, fungal or bacterial) sequences (50.2 +/- 26.6% mean +/- SD, excluding Kraken2-unclassified r"
  - hum (Results): "bulk tissue RNA libraries consisted predominantly of human sequences (97 +/- 4.6% mean relative abundance +/- SD)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - biotypes (Results): "This analysis revealed that the library’s biotype profile was fundamentally dictated by the BPC methodology, particularly the underlying capture and reverse tra"
  - ebcod (Results): "EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - enc (Results): "The high srpRNA fraction observed in the ENCODE bulk tissue data (mean: 48.32 +/- 22.99%)"
  - srp (Results): "Signal recognition particle RNAs (srpRNAs) were particularly prominent in this category, whereas they were detected at negligible levels in capture-based librar"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - random (Results): "The high srpRNA fraction observed in the ENCODE bulk tissue data (mean: 48.32 +/- 22.99%) is explained by its reliance on random priming, the same method used b"
  - enc (Results): "The high srpRNA fraction observed in the ENCODE bulk tissue data (mean: 48.32 +/- 22.99%)"
  - srp (Results): "Signal recognition particle RNAs (srpRNAs) were particularly prominent in this category, whereas they were detected at negligible levels in capture-based librar"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - dominance (Results): "These results indicate that the reduced LD in whole-transcriptome datasets is a direct consequence of the overwhelming abundance of specific non-coding RNA subc"
  - codingCalc (Methods): "NP80 (number of genes accounting for 80% of protein-coding reads) values were calculated using the same procedure, after pre-filtering the raw counts matrix to "
  - ebcod (Results): "EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - ebng (Results): "consistently diverse libraries (2,571 +/- 656, median NG80 +/- SD)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - driver (Results): "library diversity is itself mainly driven by technical variables such as gDNA contamination levels and the library preparation strategy"
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - codingCalc (Methods): "NP80 (number of genes accounting for 80% of protein-coding reads) values were calculated using the same procedure, after pre-filtering the raw counts matrix to "
  - dirty (Results): "In contrast, gDNA-contaminated datasets (Block, Sun) displayed high NG80 values (11,545 +/- 5,497 and 4,429 +/- 2,766, respectively)."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - spinEffect (Results): "Similarly, differences in centrifugation protocols (double vs single centrifugation) between the two Moufarrej collection sites led to a significant disparity i"
  - spinobs (Results): "differences in centrifugation protocols (double vs single centrifugation) between the two Moufarrej collection sites led to a significant disparity in the contr"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - challenge (Discussion): "This profound heterogeneity, which we show can create more variation than that observed across 29 distinct human tissues, represents a critical challenge to the"
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - centerCell (Results): "For instance, distinct sample clusters in the Chen ([Fig. 4B](#fig4)) and Flomics ([Supplementary fig. 6A](#supp4)) datasets were strongly associated with speci"
  - codingCalc (Methods): "NP80 (number of genes accounting for 80% of protein-coding reads) values were calculated using the same procedure, after pre-filtering the raw counts matrix to "
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - false (Results): "genuine human fragments are mistakenly removed during the filtering process"
  - longval (Results): "longer fragments (median r=0.96; p < 2.2e-16, Wilcoxon rank sum test, [Supplementary fig. 8A](#supp4))"
  - short (Results): "shorter effective fragment length (EFL, which depends on both cDNA fragment size and sequencing fragment length) of these libraries"
  - shortval (Results): "below 100 bp (median r=0.61)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - require (Results): "we identify an effective sequencing fragment length (EFL) of at least 100 bp as a requirement for cfRNA-Seq studies involving phylogenetic profiling"
  - longval (Results): "longer fragments (median r=0.96; p < 2.2e-16, Wilcoxon rank sum test, [Supplementary fig. 8A](#supp4))"
  - short (Results): "shorter effective fragment length (EFL, which depends on both cDNA fragment size and sequencing fragment length) of these libraries"
  - shortval (Results): "below 100 bp (median r=0.61)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - humanbias (Discussion): "human gDNA contamination of cfRNA creates strong biases in human gene expression quantification"
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - dirty (Results): "In contrast, gDNA-contaminated datasets (Block, Sun) displayed high NG80 values (11,545 +/- 5,497 and 4,429 +/- 2,766, respectively)."
  - fspc (Results): "gDNA contamination level (measured by FSR, [Fig. 5D](#fig5)), which was strongly correlated with PC2"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - randomize (Results): "When uniform processing is not feasible, experimental design must incorporate randomization of samples across variables of interest to avoid confounding results"
  - otherV (Results): "Other confounding factors included read length (Block and Roskams-Hieter, score = 0.4) and centrifugation protocol (Ibarra (plasma), score = 1.0), which were pa"
  - siteV (Results): "In particular, the collection center was partially confounded with the phenotype in the Chen (Crámer’s V score = 0.6) and Toden (score = 0.8) studies, and was c"
  - zero (Results): "evenly distributing control and disease samples across its two collection sites and centrifugation protocols (score=0.0)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - dnase (Results): "Rigorous DNase treatment, not the choice of enrichment chemistry *per se*, is the determinant of a gDNA-free library."
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - lab (Results): "shared lab origin (namely, Molecular Stethoscope Inc.) and near-identical extraction protocol across all three studies"
  - low (Results): "several cfRNA-Seq datasets lacking DNase treatment (Block, Giráldez, Sun and Wang, [Fig. 1A](#fig1)) displayed extremely low FSR values (0.80 +/- 2.50%)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - deplete (Results): "To correct for typical low library diversity of WRR methods, affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs, as e"
  - codingCalc (Methods): "NP80 (number of genes accounting for 80% of protein-coding reads) values were calculated using the same procedure, after pre-filtering the raw counts matrix to "
  - ebcod (Results): "EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - ebng (Results): "consistently diverse libraries (2,571 +/- 656, median NG80 +/- SD)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - future (Discussion): "Their influence can be minimized both prospectively, through the use of optimal, consistent experimental conditions"
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - centerCell (Results): "For instance, distinct sample clusters in the Chen ([Fig. 4B](#fig4)) and Flomics ([Supplementary fig. 6A](#supp4)) datasets were strongly associated with speci"
  - codingCalc (Methods): "NP80 (number of genes accounting for 80% of protein-coding reads) values were calculated using the same procedure, after pre-filtering the raw counts matrix to "
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - retro (Discussion): "retrospectively, by applying computational data quality filters"
  - agree (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness ([Supplem"
  - cleanlist (Results): "The studies meeting these criteria (at both the dataset and batch level) were Chalasani, Chen, Decruyenaere, Flomics, Ibarra, Moufarrej, Reggiardo, Roskams-Hiet"
  - wei (Results): "cfDNA samples from the Wei study consistently exhibited near-zero FSR (0.08 +/- 0.01%, median +/- SD)"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - prepRisk (Results): "its composition can be biased by experimental factors leading to cellular RNA contamination"
  - centerCell (Results): "For instance, distinct sample clusters in the Chen ([Fig. 4B](#fig4)) and Flomics ([Supplementary fig. 6A](#supp4)) datasets were strongly associated with speci"
  - red (Results): "the two Reggiardo batches exhibited high-erythrocyte signatures"
  - spinobs (Results): "differences in centrifugation protocols (double vs single centrifugation) between the two Moufarrej collection sites led to a significant disparity in the contr"

## unsupported (2)

- No path of support leads from this root claim to the paper's own evidence.
  - clinical (Discussion): "Implementing such standardization in clinical practice, however, remains a primary challenge."
- No path of support leads from this root claim to the paper's own evidence.
  - logistics (Discussion): "Logistical constraints often make it difficult to homogenize procedures between healthy and disease cohorts, which can perpetuate the confounding variables iden"

## citation-only (3)

- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - compareMetrics (Results): "NG80 offers important advantages over these measures: it is mathematically bounded and provides a more conceptually intuitive representation of transcriptomic c"
  - definition (Results): "A higher NG80 value indicates greater LD, reflecting a more even capture of the cfRNA profile without domination by a few highly abundant transcripts."
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - insilico (Results): "The *in-silico* removal of unspliced reads, a strategy previously proposed to mitigate gDNA contamination^[2],[5],[24]^, is often impractical."
  - discard (Results): "This approach not only leads to a considerable loss of sequence data, but also systematically discards all genuine single-exon genes from downstream analyses."
  - previous (Results): "a strategy previously proposed to mitigate gDNA contamination^[2],[5],[24]^"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - tailproblem (Results): "This latter approach is generally considered unsuitable for cfRNA, as the high degree of RNA degradation means most fragments lack the polyA tail required by th"
  - frag (Introduction): "A primary hurdle is the biochemical instability of RNA in solution, which leads to exceedingly low concentrations of cfRNA in plasma, combined with high levels "
  - poly (Results): "only polyadenylated molecules are reverse-transcribed"

## general-from-one-system (1)

- A general claim whose evidence comes from one system (gdna-free cfrna).
  - blood (Results): "Across all studies, the cfRNA landscape was dominated by only six major cell types (MCTs, see Methods) (platelets, monocytes, erythrocytes, B cells, macrophages"
  - six (Results): "These six MCTs contributed, on average, 69.28% of the cell-free transcriptome"
  - two (Results): "erythrocytes and platelets being the two most abundant cell types across all samples (56.62 +/- 16.89%, average fraction +/- SD)"
  - union (Methods): "This global MCT list consisted of platelets, monocytes, erythrocytes, B cells, macrophages and neutrophils, and was kept for further analysis."

## stronger-than-support (1)

- Strongly worded, while every claim supporting it is hedged.
  - stable (Results): "confirming that microbial sequences do not skew human gene quantification"
  - cross (Results): "suggesting that microbial reads do not cross-map to the human genome to skew human gene abundance profiles"

## unanswered-attack (6)

- The paper states this against the claim and does not answer it: clinical (Discussion): "Implementing such standardization in clinical practice, however, remains a primary challenge.".
  - path (Abstract): "By highlighting the dominance of controllable technical factors, we offer a path towards more robust and reproducible cfRNA research."
  - clinical (Discussion): "Implementing such standardization in clinical practice, however, remains a primary challenge."
- The paper states this against the claim and does not answer it: missing (Results): "Importantly, assessing the full impact of these variables was hindered by the lack of metadata reporting.".
  - conf (Abstract): "we demonstrate that critical pre-analytical factors are often confounded with patient phenotypes"
  - missing (Results): "Importantly, assessing the full impact of these variables was hindered by the lack of metadata reporting."
- The paper states this against the claim and does not answer it: relative (Results): "artificially inflating the relative abundance of more stable contaminants like human gDNA and microbial sequences".
  - contam (Results): "This disparity strongly suggests varying contamination levels during experimental procedures"
  - relative (Results): "artificially inflating the relative abundance of more stable contaminants like human gDNA and microbial sequences"
- The paper states this against the claim and does not answer it: bio (Results): "we cannot conclusively rule out a genuine biological signal without orthogonal validation".
  - zbatch (Results): "the magnitude of this difference in platelet RNA representation raises the strong possibility of a technical batch effect"
  - bio (Results): "we cannot conclusively rule out a genuine biological signal without orthogonal validation"
- The paper states this against the claim and does not answer it: failure (Discussion): "even regressing out primary technical drivers (NG80 and FSR) was insufficient to recover a cohesive biological signal"; removal (Results): "removing contaminated samples is insufficient to overcome the lack of standardization in the cfRNA-Seq field".
  - retro (Discussion): "retrospectively, by applying computational data quality filters"
  - failure (Discussion): "even regressing out primary technical drivers (NG80 and FSR) was insufficient to recover a cohesive biological signal"
  - removal (Results): "removing contaminated samples is insufficient to overcome the lack of standardization in the cfRNA-Seq field"
- The paper states this against the claim and does not answer it: obstacle (Discussion): "Logistical constraints often make it difficult to homogenize procedures between healthy and disease cohorts".
  - only (Discussion): "these results suggest that experimental standardization is the only reliable path to robust cfRNA biomarker discovery"
  - obstacle (Discussion): "Logistical constraints often make it difficult to homogenize procedures between healthy and disease cohorts"

## arithmetic (1)

- 'pca combined' is given as 68.35 %, but its parts 42.89 % + 22.46 % add up to 65.35.
  - pca (Results): "PCA revealed that the first two components (PC) captured 68.35% of the total variation"
  - p1 (Results): "42.89% for PC1"
  - p2 (Results): "and 22.46% for PC2"
