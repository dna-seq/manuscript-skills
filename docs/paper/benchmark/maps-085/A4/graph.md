```mermaid
flowchart BT
  R1["R1: Donor phenotype explains little of the variation in cfRNA profiles."]
  R2["R2: Technical factors (protocol, gDNA contamination, library diversity) are what determine"]
  R3["R3: Variation among plasma cfRNA samples is larger than across human tissues."]
  R4["R4: Pre-analytical factors are often confounded with phenotype, threatening biomarker stud"]
  R5["R5: The study is a benchmark of cfRNA-Seq methods with evidence-based guidelines."]
  R6["R6: The dominant technical factors are controllable, which offers a path to reproducible r"]
  R7["R7: Concluding claim: the work is a framework for designing better cfRNA-Seq studies."]
  R8["R8: One uniform pipeline makes the comparison of workflows a controlled one."]
  C1["C1: Protocols differ widely across and within studies."]
  E1("E1: Centrifugation steps, speeds and durations differ between studies.")
  E2("E2: Several studies used no DNase treatment.")
  E3("E3: One dataset used oligo-dT priming, the others random priming.")
  X1[["X1: Poor reporting of pre-analytical parameters was described before."]]
  A1{{"A1: Oligo-dT priming is taken to be unsuitable for degraded cfRNA."}}
  C2["C2: Within studies, phenotype is sometimes confounded with pre-analytical variables."]
  E4("E4: Collection centre fully confounded with phenotype in Reggiardo (Cramér's V 1.0).")
  E5("E5: Collection centre partly confounded with phenotype in Chen (0.6) and Toden (0.8).")
  E6("E6: Read length and centrifugation also confounded with phenotype in some datasets.")
  K1>"K1: One dataset was balanced across sites, so confounding is not universal."]
  K2>"K2: Confounding could not be assessed in most datasets for lack of metadata."]
  C3["C3: Disease differences reported in such studies may come from processing between provider"]
  C4["C4: All samples went through one pipeline."]
  E7("E7: Same STAR parameters for every sample.")
  K3>"K3: Settings were adapted per dataset, so processing was not identical."]
  K4>"K4: Scope limited to long RNAs."]
  C5["C5: cfRNA libraries hold many microbial reads."]
  E8("E8: WRR cfRNA libraries map to human less often than tissue libraries.")
  E9("E9: Human fraction 77% in WRR vs 97% in tissue.")
  E10("E10: Non-human reads are mostly fungal or bacterial (50%).")
  C6["C6: Low mapping rates are due to microbial reads."]
  E11("E11: Exome-capture libraries have almost no microbial reads.")
  C7["C7: Microbial-fraction differences between batches come from lab contamination."]
  E12("E12: Pilot batch 52% microbial vs 6.4% in validation batch.")
  E13("E13: Microbial fraction differs between collection sites.")
  K5>"K5: Alternative: donors may truly differ in circulating microbial RNA."]
  A2{{"A2: Mixed phenotypes in both batches make a biological cause unlikely."}}
  E14("E14: Custom-protocol libraries have many unclassified reads.")
  C8["C8: Unclassified reads come from short fragments."]
  X2[["X2: Short fragments are known to impair Kraken2 classification."]]
  C9["C9: gDNA contamination goes with skipping DNase."]
  A3{{"A3: The fraction of spliced reads measures gDNA contamination inversely."}}
  E15("E15: Datasets without DNase have near-zero spliced reads.")
  E16("E16: gDNA contamination varies across studies.")
  E17("E17: Pure DNA libraries show near-zero FSR, as the metric expects.")
  X3[["X3: gDNA reads are known to skew gene quantification."]]
  E18("E18: EB and WRO libraries are low in gDNA.")
  C10["C10: EB libraries are gDNA-free because of DNase, not capture."]
  X4[["X4: Two EB studies report DNase treatment."]]
  A4{{"A4: Toden is assumed to have used DNase though its Methods do not say so."}}
  K6>"K6: One of the three EB datasets reports no DNase step."]
  C11["C11: The pilot batch's contamination reflects degraded RNA inflating contaminants' share."]
  E19("E19: Pilot batch has lower FSR (more gDNA) than validation batch.")
  C12["C12: Batches within one study differ."]
  E20("E20: Two Reggiardo batches differ in FSR.")
  C13["C13: Exonic-read fraction and strandedness agree with FSR."]
  E21("E21: FER and strandedness computed for all datasets.")
  K7>"K7: One dataset disagrees between proxies."]
  C14["C14: The disagreement may reflect real unspliced transcripts."]
  A5{{"A5: Thresholds defining gDNA-free batches, given without justification."}}
  C15["C15: Library diversity varies a lot across datasets."]
  A6{{"A6: Library diversity is taken as a proxy of information content."}}
  E22("E22: EB libraries are diverse, like tissue.")
  E23("E23: Whole-transcriptome cfRNA libraries are much less diverse.")
  K8>"K8: High diversity in gDNA-contaminated sets is an artefact, so NG80 alone can mislead."]
  E24("E24: NG80 correlates with Shannon entropy (R=0.73) and Gini (R=-1).")
  C16["C16: NG80 is better than entropy and Gini: bounded and intuitive."]
  C17["C17: Protocol category sets the biotype composition."]
  E25("E25: EB libraries are mostly mRNA.")
  E26("E26: WRR libraries are mostly noncoding.")
  E27("E27: Random-primed tissue libraries also have much srpRNA.")
  C18["C18: Low diversity of whole-transcriptome libraries is caused by abundant ncRNAs."]
  E28("E28: NP80/NG80 near one for capture libraries.")
  E29("E29: NP80/NG80 higher for WRR.")
  C19["C19: Six blood cell types make up most cfRNA."]
  E30("E30: Six cell types give 69% of cfRNA.")
  X5[["X5: Earlier work found hematopoietic origin too."]]
  C20["C20: Cell-type mix differences come from pre-analytics, not phenotype."]
  E31("E31: Cell-type clusters follow collection centre.")
  C21["C21: Centrifugation differences between sites caused the platelet difference."]
  E32("E32: Platelet RNA share differs between the two sites.")
  X6[["X6: Earlier work linked centrifugation to platelet RNA."]]
  E33("E33: Erythrocyte signal suggests hemolysis.")
  K9>"K9: One dataset clusters by phenotype (platelets 8.9% vs 55.8%)."]
  C22["C22: The Zhu difference is probably technical."]
  K10>"K10: A biological cause in Zhu cannot be excluded."]
  C23["C23: Library diversity drives most variation."]
  E34("E34: NG80 correlates with PC1.")
  C24["C24: gDNA contamination is the second driver."]
  E35("E35: FSR correlates with PC2.")
  E36("E36: PCA groups samples by study (PC1+PC2 68.35%).")
  E37("E37: Datasets of one lab cluster together.")
  C25["C25: Protocols strongly shape cfRNA profiles."]
  E38("E38: Healthy-only samples still cluster by lab and protocol.")
  C26["C26: Batch effects dominate even among healthy donors."]
  E39("E39: Regressing out NG80 and FSR does not bring back phenotype clusters.")
  C27["C27: Platelet RNA share shapes profiles."]
  E40("E40: Platelet fraction tracks the PCA, less than NG80 or FSR.")
  E41("E41: Microbial fraction does not track the PCA.")
  E42("E42: Removing non-human reads leaves gene abundances nearly unchanged.")
  C28["C28: Microbial reads do not distort human gene quantification."]
  K11>"K11: Below 100 bp fragments the agreement drops (r=0.61)."]
  E43("E43: Agreement r=0.61 for short vs 0.96 for long fragments.")
  C29["C29: Short-fragment loss comes from Kraken2 misclassifying human reads."]
  E44("E44: cfRNA spread in PCA exceeds that of 29 ENCODE tissues from 4 people.")
  C30["C30: The spread is mainly technical."]
  E45("E45: VPA: protocol category explains the most variance.")
  C31["C31: Protocol category is the primary determinant."]
  E46("E46: VPA: phenotype explains almost nothing.")
  E47("E47: Sequencing depth still explains variance after TPM.")
  C32["C32: TPM does not remove depth effects."]
  E48("E48: In gDNA-free plasma, PC1 still splits by protocol and lab.")
  E49("E49: Phenotypes do not separate.")
  C33["C33: Filtering bad samples does not fix lack of standardization."]
  C34["C34: Process samples uniformly within a study."]
  C35["C35: EB is best for known protein-coding genes."]
  K12>"K12: All three EB datasets share one lab workflow."]
  C36["C36: DNase, not capture, determines a gDNA-free library."]
  E50("E50: Figure 6 scores each dataset's share of high-quality libraries.")
  C37["C37: Double DNase gives the best non-EB libraries."]
  C38["C38: WRR suits exploratory and microbial work."]
  X7[["X7: Depletion of abundant RNAs, from other studies, is needed with WRR."]]
  C39["C39: In-silico removal of unspliced reads is impractical."]
  C40["C40: WRO not recommended."]
  K13>"K13: Only one WRO dataset, possibly contaminated."]
  C41["C41: Custom protocols not recommended."]
  C42["C42: Fragments of at least 100 bp needed for microbial profiling."]
  D1["D1: Technical variables, not biology, shape cfRNA profiles."]
  D2["D2: Technical heterogeneity exceeds tissue-to-tissue variation."]
  D3["D3: First systematic study at this scale."]
  X8[["X8: Earlier studies already stressed technical factors."]]
  D4["D4: cfRNA's low amount and degradation make it prone to contamination."]
  D5["D5: gDNA contamination biases gene quantification, shown first at scale."]
  D6["D6: Microbial reads barely affect human profiles."]
  D7["D7: Microbial contamination can confound microbial-signature studies."]
  D8["D8: NG80 proposed as diversity metric."]
  D9["D9: Few abundant RNAs dominate cfRNA libraries."]
  D10["D10: Platelet RNA influences profiles."]
  D11["D11: The technical biases can be controlled."]
  K14>"K14: Retrospective filtering helps much less."]
  D12["D12: Only standardization can give robust biomarkers."]
  K15>"K15: Better batch correction was not tested."]
  K16>"K16: Standardizing is hard in practice."]
  E1 --> C1
  E2 --> C1
  E3 --> C1
  X1 --> C1
  C1 --> R5
  E4 --> C2
  E5 --> C2
  E6 --> C2
  K1 -.-> C2
  K2 -.-> C2
  E4 --> C3
  C2 --> R4
  C3 --> R4
  E7 --> C4
  K3 -.-> C4
  C4 --> R8
  K4 -.-> R5
  E8 --> C6
  E9 --> C6
  E10 --> C6
  E10 --> C5
  C6 --> C5
  E12 --> C7
  E13 --> C7
  K5 --> C7
  A2 --> C7
  C7 --> D7
  C5 --> D4
  E14 --> C8
  X2 --> C8
  C8 --> C42
  E11 --> C38
  A3 --> C9
  E17 --> A3
  E15 --> C9
  E16 --> C9
  C13 --> C9
  E21 --> C13
  K7 --> C13
  E18 --> C10
  X4 --> C10
  A4 --> C10
  K6 --> C10
  C10 --> C36
  C9 --> C36
  E19 --> C11
  E12 --> C11
  C11 --> D4
  C9 --> D4
  E20 --> C12
  E19 --> C12
  C12 --> C25
  A5 --> C33
  E22 --> C15
  E23 --> C15
  K8 -.-> C15
  A6 --> D9
  C15 --> D9
  C18 --> D9
  E25 --> C17
  E26 --> C17
  E27 --> C17
  C17 --> C18
  E28 --> C18
  E29 --> C18
  E24 --> D8
  C16 --> D8
  D8 --> R5
  D9 --> R5
  C17 --> C31
  E30 --> C19
  X5 --> C19
  C19 --> R5
  E31 --> C20
  C21 --> C20
  E33 --> C20
  E32 --> C21
  X6 --> C21
  K9 --> C20
  K10 --> C22
  C20 --> R1
  C20 --> D1
  E34 --> C23
  E35 --> C24
  X3 --> C24
  E36 --> C25
  E37 --> C25
  E38 --> C26
  E39 --> D12
  E39 --> D1
  E40 --> C27
  C27 --> D10
  C21 --> D10
  E41 --> C28
  E42 --> C28
  K11 --> C28
  E43 --> C29
  X2 --> C29
  E43 --> C42
  C29 --> C42
  C28 --> D6
  E44 --> C30
  E44 --> D2
  D2 --> R3
  E45 --> C31
  E46 --> R1
  E47 --> C32
  E48 --> C33
  E49 --> C33
  E49 --> R1
  C26 --> R1
  C23 --> R2
  C24 --> R2
  C31 --> R2
  C25 --> D1
  C26 --> D1
  C30 --> D1
  C32 --> D1
  D1 --> R2
  C24 --> D5
  D5 --> R2
  D4 --> R5
  D6 --> R5
  D7 --> R5
  D10 --> R2
  C25 --> C34
  C31 --> C34
  C2 --> C34
  E22 --> C35
  E23 --> C35
  E18 --> C35
  E50 --> C35
  K12 -.-> C35
  E50 --> C37
  E50 --> C41
  E14 --> C41
  A1 --> C40
  K13 -.-> C40
  X7 -.-> C38
  C34 --> R7
  C35 --> R7
  C36 --> R7
  C37 --> R7
  C38 --> R7
  C39 --> R7
  C40 --> R7
  C41 --> R7
  C42 --> R7
  C34 --> R5
  C35 --> R5
  C42 --> R5
  D3 --> R5
  X8 -.-> D3
  C4 --> D3
  D12 --> R7
  C33 --> D12
  K15 --> D12
  K16 -.-> D12
  C36 --> D11
  C34 --> D11
  K14 -.-> D11
  D11 --> R6
  D1 --> R6
  E10 --> C38
  linkStyle 24 stroke:#c0392b,stroke-width:2px
  linkStyle 38 stroke:#c0392b,stroke-width:2px
  linkStyle 42 stroke:#c0392b,stroke-width:2px
  linkStyle 78 stroke:#c0392b,stroke-width:2px
  linkStyle 79 stroke:#c0392b,stroke-width:2px
  linkStyle 95 stroke:#c0392b,stroke-width:2px
  linkStyle 156 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class R1,R2,R3,R4,R5,R6,R7,R8 root
  class A1,C10,C11,C16,C17,C18,C20,C21,C22,C23,C24,C25,C26,C27,C29,C3,C30,C31,C32,C36,C37,C39,C40,C6,C7,C8,D1,D10,D12,D3,D4,D7,D8,E10,E12,E13,E14,E15,E16,E17,E18,E19,E20,E21,E25,E26,E27,E28,E29,E31,E32,E33,E34,E35,E36,E37,E38,E39,E4,E40,E43,E44,E45,E47,E50,E8,E9,K10,K15,R2,R7 flagged
```
