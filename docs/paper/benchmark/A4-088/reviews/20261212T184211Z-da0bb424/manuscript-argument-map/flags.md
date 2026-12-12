# The argument map's flags

223 nodes, 293 links. Root claims: 13; median depth 7, deepest 12. 27 flags.

| Root | Depth | Evidence |
|---|---|---|
| Assessment | 9 | 39 |
| CrossStudy | 2 | 6 |
| Controlled | 2 | 1 |
| Phenotype | 2 | 4 |
| Technical | 8 | 34 |
| Tissues | 1 | 1 |
| Confounding | 2 | 2 |
| Validity | 7 | 17 |
| Benchmark | 8 | 31 |
| Guidance | 11 | 60 |
| Reproducibility | 9 | 37 |
| Logistics | 2 | 2 |
| Framework | 12 | 60 |

## causal-from-observation (17)

- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Controlled (Abstract): "applying a uniform bioinformatics pipeline to enable a controlled comparison of experimental workflows."
  - SamePipeline (Results): "To ensure a standardized analysis of all datasets, we processed all samples with a single, uniform bioinformatics pipeline, nf-core/rnaseq^[31]^ ([Fig. [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Validity (Abstract): "critical pre-analytical factors are often confounded with patient phenotypes, jeopardizing the validity of biomarker discovery efforts."
  - BatchMapping (Results): "Notably, a stark divergence was observed even within the same protocol, with the Roskams-Hieter “pilot” and “validation” cohorts showing markedly different [...]"
  - BatchMix (Results): "both cohorts included non-cancer and cancer phenotypes"
  - CenterScores (Results): "In particular, the collection center was partially confounded with the phenotype in the Chen (Crámer’s V score = 0.6) and Toden (score = 0.8) studies, and was [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Guidance (Abstract): "provides evidence-based guidelines to improve experimental design."
  - AfterAdjustment (Results): "Even after major technical drivers were corrected for, donor phenotypes remained non-separable, while dataset-specific batch effects persisted as the primary [...]"
  - Balanced (Results): "In contrast, the Moufarrej dataset demonstrated appropriate experimental design by evenly distributing control and disease samples across its two collection [...]"
  - BatchMapping (Results): "Notably, a stark divergence was observed even within the same protocol, with the Roskams-Hieter “pilot” and “validation” cohorts showing markedly different [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Reproducibility (Abstract): "By highlighting the dominance of controllable technical factors, we offer a path towards more robust and reproducible cfRNA research."
  - AfterAdjustment (Results): "Even after major technical drivers were corrected for, donor phenotypes remained non-separable, while dataset-specific batch effects persisted as the primary [...]"
  - CaptureDiversity (Results): "All EB enrichment protocols produced consistently diverse libraries (2,571 +/- 656, median NG80 +/- SD), comparable to those from bulk tissue RNA (ENCODE [...]"
  - CellAgreement (Results): "Within datasets, the gene abundance-based PCA also revealed clusters of samples consistent with the groupings observed in the cell type of origin analysis [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - EBDigestion (Results): "The low gDNA content of EB samples is therefore attributable to the DNAse treatment step rather than an intrinsic property of the exome capture chemistry."
  - LowDNA (Results): "Conversely, EB and WRO datasets showed consistently low levels of gDNA, though the underlying mechanism differs between the two categories."
  - LowFSR (Results): "For instance, several cfRNA-Seq datasets lacking DNase treatment (Block, Giráldez, Sun and Wang, [Fig. 1A](#fig1)) displayed extremely low FSR values (0.80 +/- [...]"
  - OtherProxies (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Biotypes (Results): "This analysis revealed that the library’s biotype profile was fundamentally dictated by the BPC methodology, particularly the underlying capture and reverse [...]"
  - CodingEB (Results): "As expected, EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - CodingWRO (Results): "The importance of the library construction method was further underscored in the WRO-based samples where libraries rich in protein-coding genes were produced."
  - CodingWRR (Results): "In stark contrast, WRR datasets had a lower fraction of protein-coding fragments (21.0 +/- 17.9%), and were instead comparatively enriched in various noncoding [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - NoncodingEffect (Results): "These results indicate that the reduced LD in whole-transcriptome datasets is a direct consequence of the overwhelming abundance of specific non-coding RNA [...]"
  - CodingEB (Results): "As expected, EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - CodingRatioEB (Results): "As predicted, capture-based datasets exhibited a ratio close to one (1.03 +/- 3.17, median NP80/NG80 +/- SD)."
  - CodingRatioWRR (Results): "WRR datasets, in contrast, displayed a substantially higher ratio (2.68 +/- 40.90), with the most pronounced increases in datasets dominated by non-coding RNAs [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - DiversitySources (Results): "library diversity is itself mainly driven by technical variables such as gDNA contamination levels and the library preparation strategy"
  - CaptureDiversity (Results): "All EB enrichment protocols produced consistently diverse libraries (2,571 +/- 656, median NG80 +/- SD), comparable to those from bulk tissue RNA (ENCODE [...]"
  - CodingEB (Results): "As expected, EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - CodingRatioEB (Results): "As predicted, capture-based datasets exhibited a ratio close to one (1.03 +/- 3.17, median NP80/NG80 +/- SD)."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - SpinEffect (Results): "differences in centrifugation protocols (double vs single centrifugation) between the two Moufarrej collection sites led to a significant disparity in the [...]"
  - PlateletSites (Results): "differences in centrifugation protocols (double vs single centrifugation) between the two Moufarrej collection sites led to a significant disparity in the [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - HumanLoss (Results): "In these cases, genuine human fragments are mistakenly removed during the filtering process, whereas longer fragments (EFL ≥ 100 bp) provide the necessary [...]"
  - LengthCorrelation (Results): "However, this stability is lost in samples with an average effective fragment length (EFL, defined in [Supplementary fig. 1B](#supp4)) below 100 bp (median [...]"
  - ShortCustom (Results): "the shorter effective fragment length (EFL, which depends on both cDNA fragment size and sequencing fragment length) of these libraries ([Supplementary fig. [...]"
  - Unclassified (Results): "Custom protocols were instead characterized by an enrichment in sequences unclassified by Kraken2 (median fraction: 83.5%, 60.7% and 53.3%, respectively)."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Randomization (Results): "When uniform processing is not feasible, experimental design must incorporate randomization of samples across variables of interest to avoid confounding [...]"
  - Balanced (Results): "In contrast, the Moufarrej dataset demonstrated appropriate experimental design by evenly distributing control and disease samples across its two collection [...]"
  - CenterScores (Results): "In particular, the collection center was partially confounded with the phenotype in the Chen (Crámer’s V score = 0.6) and Toden (score = 0.8) studies, and was [...]"
  - OtherScores (Results): "Other confounding factors included read length (Block and Roskams-Hieter, score = 0.4) and centrifugation protocol (Ibarra (plasma), score = 1.0), which were [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - DigestionEffect (Results): "Rigorous DNase treatment, not the choice of enrichment chemistry *per se*, is the determinant of a gDNA-free library."
  - LowDNA (Results): "Conversely, EB and WRO datasets showed consistently low levels of gDNA, though the underlying mechanism differs between the two categories."
  - LowFSR (Results): "For instance, several cfRNA-Seq datasets lacking DNase treatment (Block, Giráldez, Sun and Wang, [Fig. 1A](#fig1)) displayed extremely low FSR values (0.80 +/- [...]"
  - OtherProxies (Results): "Finally, alternative proxies for gDNA contamination, such as the fraction of exonic reads (FER, [Supplementary fig. 1C](#supp4)) and data strandedness [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Deplete (Results): "To correct for typical low library diversity of WRR methods, affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs, as [...]"
  - CodingEB (Results): "As expected, EB datasets yielded libraries composed predominantly of protein-coding genes (mRNA, 91.8 +/- 14.7% median fraction +/- SD)"
  - CodingRatioEB (Results): "As predicted, capture-based datasets exhibited a ratio close to one (1.03 +/- 3.17, median NP80/NG80 +/- SD)."
  - CodingRatioWRR (Results): "WRR datasets, in contrast, displayed a substantially higher ratio (2.68 +/- 40.90), with the most pronounced increases in datasets dominated by non-coding RNAs [...]"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - MinimumLength (Results): "we identify an effective sequencing fragment length (EFL) of at least 100 bp as a requirement for cfRNA-Seq studies involving phylogenetic profiling."
  - LengthCorrelation (Results): "However, this stability is lost in samples with an average effective fragment length (EFL, defined in [Supplementary fig. 1B](#supp4)) below 100 bp (median [...]"
  - ShortCustom (Results): "the shorter effective fragment length (EFL, which depends on both cDNA fragment size and sequencing fragment length) of these libraries ([Supplementary fig. [...]"
  - Unclassified (Results): "Custom protocols were instead characterized by an enrichment in sequences unclassified by Kraken2 (median fraction: 83.5%, 60.7% and 53.3%, respectively)."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - Susceptibility (Discussion): "We demonstrate that the low concentration and highly degraded nature of cfRNA makes it particularly susceptible to contamination from both human and microbial [...]"
  - BatchMapping (Results): "Notably, a stark divergence was observed even within the same protocol, with the Roskams-Hieter “pilot” and “validation” cohorts showing markedly different [...]"
  - DepthAndMapping (Results): "An initial quality control analysis revealed substantial disparities across all datasets in both sequencing depth ([Supplementary fig. 1A](#supp4)) and the [...]"
  - EBMapping (Results): "In contrast, EB protocols (Chalasani, Ibarra, Toden) yielded high mapping statistics comparable to those of tissue-derived libraries."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - HumanBias (Discussion): "human gDNA contamination of cfRNA creates strong biases in human gene expression quantification."
  - DNAReferenceDiversity (Results): "the high LD observed in pure cfDNA libraries (Wei, 16,680 +/- 423)."
  - FSRAxis (Results): "The second major driver was the gDNA contamination level (measured by FSR, [Fig. 5D](#fig5)), which was strongly correlated with PC2"
  - HighNG80 (Results): "In contrast, gDNA-contaminated datasets (Block, Sun) displayed high NG80 values (11,545 +/- 5,497 and 4,429 +/- 2,766, respectively)."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - PlateletBias (Discussion): "In addition, we confirm the significant influence of platelet RNA contamination on cell-free transcriptome profiles."
  - BloodFraction (Results): "These six MCTs contributed, on average, 69.28% of the cell-free transcriptome (SD: 12.74%, [Fig. 4A](#fig4) and [Supplementary fig. 5](#supp4)), with [...]"
  - CellAgreement (Results): "Within datasets, the gene abundance-based PCA also revealed clusters of samples consistent with the groupings observed in the cell type of origin analysis [...]"
  - CenterClusters (Results): "For instance, distinct sample clusters in the Chen ([Fig. 4B](#fig4)) and Flomics ([Supplementary fig. 6A](#supp4)) datasets were strongly associated with [...]"

## general-from-one-system (2)

- A general claim whose evidence comes from one system (published cfrna studies and flomics).
  - Preparation (Results): "Similar variability was also observed in the library preparation protocols."
  - Capture (Results): "The majority of datasets consisted of whole-transcriptome libraries, with three studies using exome capture instead."
  - Digestion (Results): "Moreover, a number of studies did not perform DNase treatment to remove contaminating genomic DNA (gDNA)."
  - Kits (Results): "While most studies utilized established commercial kits, others employed custom methods."
- A general claim whose evidence comes from one system (gdna-free cfrna datasets).
  - BloodCells (Results): "Across all studies, the cfRNA landscape was dominated by only six major cell types (MCTs, see Methods) (platelets, monocytes, erythrocytes, B cells [...]"
  - BloodFraction (Results): "These six MCTs contributed, on average, 69.28% of the cell-free transcriptome (SD: 12.74%, [Fig. 4A](#fig4) and [Supplementary fig. 5](#supp4)), with [...]"

## citation-only (2)

- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - MetricAdvantages (Results): "NG80 offers important advantages over these measures: it is mathematically bounded and provides a more conceptually intuitive representation of transcriptomic [...]"
  - Evenness (Results): "A higher NG80 value indicates greater LD, reflecting a more even capture of the cfRNA profile without domination by a few highly abundant transcripts."
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - ReadRemoval (Results): "The *in-silico* removal of unspliced reads, a strategy previously proposed to mitigate gDNA contamination^[2],[5],[24]^, is often impractical."
  - LostTranscripts (Results): "This approach not only leads to a considerable loss of sequence data, but also systematically discards all genuine single-exon genes from downstream analyses."

## stronger-than-support (2)

- Strongly worded, while every claim supporting it is hedged.
  - Deplete (Results): "To correct for typical low library diversity of WRR methods, affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs, as [...]"
  - FewSpecies (Discussion): "Using this measure, our analysis reveals that cfRNA libraries are prone to being overwhelmed by a few, likely uninformative RNA species."
- Strongly worded, while every claim supporting it is hedged.
  - HumanBias (Discussion): "human gDNA contamination of cfRNA creates strong biases in human gene expression quantification."
  - Inflation (Results): "This is likely an artifact of uniform genomic sampling from contaminating gDNA, which mimics the high LD observed in pure cfDNA libraries (Wei, 16,680 +/- 423)."

## comparison-one-sided (1)

- The claim compares consistent experimental conditions, computational data quality filters, but no evidence under it measured consistent experimental conditions.
  - Prospective (Discussion): "Their influence can be minimized both prospectively, through the use of optimal, consistent experimental conditions, and retrospectively, by applying [...]"
  - AfterAdjustment (Results): "Even after major technical drivers were corrected for, donor phenotypes remained non-separable, while dataset-specific batch effects persisted as the primary [...]"
  - FilteredPC (Results): "the first principal component (PC1) accounted for 60.49% of the total variance and primarily separated samples by protocol and laboratory ([Supplementary fig. [...]"
  - FilteredPhenotypes (Results): "When colored by clinical status, samples of different phenotypes remained largely intermingled within their respective technical clusters, and a targeted [...]"

## unanswered-attack (2)

- The paper states this against the claim and does not answer it: MissingCenters (Results): "For example, information about the collection center was not specified in 8 of the 14 datasets, making it impossible to assess its influence in those cases.".
  - Confounding (Abstract): "Finally, we demonstrate that critical pre-analytical factors are often confounded with patient phenotypes"
  - MissingCenters (Results): "For example, information about the collection center was not specified in 8 of the 14 datasets, making it impossible to assess its influence in those cases."
- The paper states this against the claim and does not answer it: ZhuBiology (Results): "we cannot conclusively rule out a genuine biological signal without orthogonal validation.".
  - ZhuBatch (Results): "the magnitude of this difference in platelet RNA representation raises the strong possibility of a technical batch effect"
  - ZhuBiology (Results): "we cannot conclusively rule out a genuine biological signal without orthogonal validation."

## arithmetic (1)

- 'full cohort first two pcs variance' is given as 68.35 %, but its parts 42.89 % + 22.46 % add up to 65.35.
  - PCAFraction (Results): "PCA revealed that the first two components (PC) captured 68.35% of the total variation"
  - FirstPC (Results): "42.89% for PC1"
  - SecondPC (Results): "22.46% for PC2"
