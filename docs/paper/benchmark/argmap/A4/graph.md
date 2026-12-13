```mermaid
flowchart BT
  R1["R1: Technical factors, not donor phenotype, drive most cfRNA transcriptome variation."]
  R2["R2: Variation among plasma cfRNA samples is larger than variation across many human tissue"]
  R3["R3: Pre-analytical factors are often confounded with phenotype, threatening biomarker stud"]
  R4["R4: The study is a comprehensive benchmark of cfRNA-Seq methods with evidence-based guidel"]
  R5["R5: The dominant technical factors are controllable, which gives a path to reproducible cf"]
  D1["D1: The cfRNA landscape is shaped overwhelmingly by technical variables, not biology."]
  D2["D2: First systematic study of technical variation in cfRNA-Seq at this scale with a unifor"]
  D3["D3: Low concentration and degradation of cfRNA make it susceptible to human and microbial "]
  D4["D4: Human gDNA contamination strongly biases gene quantification (shown first, at scale)."]
  D5["D5: Microbial reads barely affect human gene abundances."]
  D6["D6: cfRNA libraries tend to be dominated by a few likely uninformative RNA species."]
  D7["D7: Platelet RNA contamination significantly influences cfRNA profiles."]
  D8["D8: Most technical biases are controllable."]
  D9["D9: Only experimental standardization can give robust cfRNA biomarkers."]
  D10["D10: Technical noise is embedded at many levels, so regression does not remove it."]
  Q1["Q1: The findings hold for long RNAs only."]
  E0("E0: 2,166 cfRNA-Seq samples from 15 studies plus an in-house set were reanalysed.")
  E0b("E0b: 2,356 samples in all, reference sets included.")
  X1[["X1: Earlier work also flagged technical factors."]]
  X2[["X2: Earlier evaluations were limited to miRNAs or a few genes by PCR."]]
  X3[["X3: cfRNA is unstable, scarce and fragmented (cited)."]]
  C1["C1: Protocols differ widely across and within studies."]
  E1("E1: Centrifugation steps, speed and time vary.")
  E2("E2: One dataset used oligo-dT priming, the rest random priming.")
  E3("E3: Several studies skipped DNase treatment.")
  C2["C2: Protocol parameters are often under-reported."]
  A1{{"A1: Oligo-dT priming is unsuitable for degraded cfRNA."}}
  C3["C3: Phenotype is sometimes confounded with pre-analytical variables."]
  E4("E4: In Reggiardo, cancer and healthy samples came from different providers (V = 1.0).")
  E5("E5: Collection center partly confounded with phenotype in Chen (0.6) and Toden (0.8).")
  E6("E6: Read length and centrifugation also confounded with phenotype in some studies.")
  E7("E7: Moufarrej balanced phenotype across sites and protocols.")
  C4["C4: Reported disease differences may come from processing differences."]
  E8("E8: Collection center unreported in 8 of 14 datasets.")
  Q2["Q2: Confounding was scored against a three-level phenotype label."]
  C5["C5: All samples went through one pipeline."]
  X4[["X4: nf-core/rnaseq is best practice (cited)."]]
  Q3["Q3: Settings were adapted per dataset."]
  C6["C6: Mapping rate depends on protocol category."]
  E9("E9: WRR libraries map worse than tissue libraries.")
  E10("E10: EB libraries map as well as tissue.")
  E11("E11: Two cohorts of one protocol map at 31% vs 87%.")
  C7["C7: Low mapping is mostly due to microbial reads."]
  E12("E12: Human read fraction 97% in tissue vs 77% in WRR.")
  E13("E13: Non-human reads in WRR are mostly microbial.")
  E14("E14: EB (and WRO) libraries have few microbial reads.")
  C8["C8: Custom protocols' unclassified reads may come from short fragments."]
  E15("E15: Custom libraries hold many unclassified reads.")
  K1["K1: Microbial differences could be protocol, lab contamination or true biology."]
  C9["C9: Microbial fraction differences reflect lab contamination."]
  E16("E16: Pilot 52% vs validation 6.4% microbial reads.")
  A2{{"A2: Both cohorts mix phenotypes, so biology is unlikely to explain the gap."}}
  E17("E17: Microbial fraction differs between Moufarrej sites and Chen centers.")
  X5[["X5: gDNA contamination is a known problem (cited)."]]
  A3{{"A3: Fraction of spliced reads is an inverse proxy for gDNA."}}
  E18("E18: Pure cfDNA has near-zero FSR, validating the proxy.")
  C10["C10: No DNase treatment goes with high gDNA."]
  E19("E19: Datasets without DNase have FSR near 0.8%.")
  E20("E20: EB and WRO datasets have little gDNA.")
  C11["C11: EB libraries are gDNA-free because of DNase, not capture."]
  A4{{"A4: Exome capture cannot tell cDNA from gDNA."}}
  E21("E21: Two of three EB studies report DNase.")
  K2["K2: The third EB study does not report DNase."]
  A5{{"A5: Toden probably used DNase too (shared lab origin)."}}
  E22("E22: Batch effect in FSR within Reggiardo.")
  E23("E23: Pilot cohort has more gDNA (FSR 18.8% vs 32.3%).")
  C12["C12: The pilot cohort's RNA was degraded, inflating gDNA and microbes."]
  C13["C13: FER and strandedness agree with FSR."]
  K3["K3: Decruyenaere disagrees between proxies."]
  C14["C14: Decruyenaere holds small unspliced transcripts."]
  E24("E24: Batches with FSR ' 10% or FER ' 75% are called gDNA-free.")
  A6{{"A6: Library diversity measures information content."}}
  C15["C15: Library diversity differs by protocol: high in EB, low in whole-transcriptome cfRNA."]
  E25("E25: EB NG80 about 2,571, like tissue.")
  E26("E26: Whole-transcriptome cfRNA NG80 about 261.")
  C16["C16: High NG80 in gDNA-contaminated sets is an artifact."]
  E27("E27: gDNA-contaminated sets have high NG80, like cfDNA.")
  C17["C17: NG80 is better than entropy or Gini."]
  E28("E28: NG80 correlates with Shannon (R=0.73) and Gini (R=-1).")
  C18["C18: Protocol category dictates biotype composition."]
  E29("E29: mRNA fraction 91.8% in EB vs 21.0% in WRR.")
  E30("E30: srpRNAs abound in WRR, absent in capture libraries.")
  E31("E31: rRNA is a small fraction (2.4%).")
  C19["C19: WRO libraries are mRNA-rich because of oligo-dT priming."]
  E32("E32: Tissue random-primed libraries also hold much srpRNA.")
  C20["C20: Low diversity in whole-transcriptome sets is caused by abundant ncRNAs."]
  E33("E33: NP80/NG80 ratio 1.03 in EB vs 2.68 in WRR.")
  C21["C21: Six hematopoietic cell types dominate cfRNA."]
  E34("E34: Six cell types give 69% of cfRNA.")
  X6[["X6: Matches earlier reports."]]
  C22["C22: Cell-type composition varies by pre-analytical factors, not phenotype."]
  E35("E35: Clusters in Chen and Flomics follow collection center.")
  C23["C23: Centrifugation differences caused the platelet RNA difference between sites."]
  E36("E36: Platelet RNA differs between the two Moufarrej sites.")
  X7[["X7: Earlier work links platelet RNA to centrifugation."]]
  C24["C24: Reggiardo shows hemolysis."]
  K4("K4: Zhu samples cluster by phenotype (platelets 8.9% vs 55.8%).")
  K5["K5: The Zhu difference might be biological."]
  C25["C25: Protocols strongly shape cfRNA profiles."]
  E37("E37: Samples cluster by study and protocol in PCA.")
  E38("E38: PC1 and PC2 capture 68.35% (42.89% + 22.46%).")
  E39("E39: Healthy-only samples still cluster by lab and protocol.")
  C26["C26: Library diversity is the main driver of variation."]
  E40("E40: NG80 correlates with PC1.")
  C27["C27: gDNA contamination is the second driver."]
  E41("E41: FSR correlates with PC2.")
  E42("E42: Regressing out NG80 and FSR does not bring back phenotype clusters.")
  C28["C28: Platelet fraction matters, less than gDNA or diversity."]
  E43("E43: PCA coloured by platelet fraction.")
  C29["C29: Microbial reads do not distort human gene counts."]
  E44("E44: Microbial fraction shows no pattern in PCA.")
  E45("E45: Removing non-human reads leaves abundances nearly unchanged (r=0.96).")
  K6("K6: Short-fragment samples correlate only r=0.61.")
  C30["C30: Short-fragment instability is Kraken2 misassignment."]
  E46("E46: gDNA-free cfRNA spreads more in PCA than 29 tissues.")
  C31["C31: High variability is technical."]
  C32["C32: Protocol category is the main determinant of variance."]
  E47("E47: VPA: BPC, NG80, FSR and dataset explain much; phenotype negligible.")
  Q4["Q4: Variables collinear with BPC or dataset were dropped from the VPA."]
  E48("E48: Depth still explains variance after TPM.")
  E49("E49: In 1,586 gDNA-free plasma samples PC1 still separates protocols and labs.")
  E50("E50: Phenotypes intermix within technical clusters.")
  C33["C33: Filtering contaminated samples is not enough."]
  C34["C34: Process samples uniformly within a study; otherwise randomize."]
  C35["C35: Report gDNA proxies such as FSR."]
  C36["C36: Use EB for known protein-coding genes."]
  E51("E51: Figure 6 scores the share of high-quality libraries per dataset.")
  Q5["Q5: EB protects against gDNA only with DNase."]
  C37["C37: DNase treatment determines a gDNA-free library."]
  C38["C38: Use WRR for exploratory work."]
  C39["C39: Depleting rRNA and srpRNA is required to fix WRR diversity."]
  X8[["X8: Depletion used elsewhere."]]
  C40["C40: Double DNase gives the best non-EB libraries."]
  E52("E52: The in-house Flomics set used two DNases.")
  C41["C41: Removing unspliced reads in silico is impractical."]
  A7{{"A7: Unspliced-read removal loses data and single-exon genes."}}
  C42["C42: Avoid WRO."]
  Q6["Q6: Only one WRO dataset, possibly contaminated."]
  C43["C43: Avoid custom protocols."]
  C44["C44: EFL '= 100 bp is required for taxonomic profiling."]
  Q7["Q7: Bias can be reduced prospectively, or retrospectively by filters to a lesser extent."]
  K7["K7: Standardization is hard in practice."]
  E1 --> C1
  E2 --> C1
  E3 --> C1
  C2 --> C1
  E8 --> C2
  A1 --> C42
  E4 --> C3
  E5 --> C3
  E6 --> C3
  E7 -.-> C3
  Q2 -.-> C3
  E8 --> C3
  E4 --> C4
  C3 --> R3
  C4 --> R3
  X4 --> C5
  Q3 -.-> C5
  Q1 -.-> C5
  C5 --> D2
  E0 --> D2
  E0b --> D2
  X1 -.-> D2
  X2 --> D2
  E9 --> C6
  E10 --> C6
  E11 --> C6
  E12 --> C7
  E13 --> C7
  E14 --> C7
  E15 --> C8
  K1 --> C9
  E16 --> C9
  A2 --> C9
  E17 --> C9
  C7 --> D3
  C9 --> D3
  X5 --> C10
  A3 --> C10
  E18 --> A3
  E19 --> C10
  E20 --> C10
  A4 --> C11
  E21 --> C11
  K2 --> C11
  A5 --> C11
  E20 --> C11
  C11 --> C37
  C10 --> C37
  E22 -.-> C10
  E23 --> C12
  E16 --> C12
  C12 --> D3
  X3 --> D3
  K3 --> C13
  C13 --> E24
  A3 --> E24
  C10 --> C27
  A6 --> C15
  E25 --> C15
  E26 --> C15
  E27 --> C16
  C16 -.-> C15
  E28 --> C17
  E29 --> C18
  E30 --> C18
  E32 --> C18
  C19 --> C18
  E31 -.-> C18
  E33 --> C20
  C18 --> C20
  C20 --> D6
  C15 --> D6
  C17 --> D6
  E34 --> C21
  X6 --> C21
  E35 --> C22
  C23 --> C22
  C24 --> C22
  E36 --> C23
  X7 --> C23
  K4 --> C22
  K5 -.-> K4
  C23 --> D7
  C28 --> D7
  E43 --> C28
  E40 --> C28
  E41 --> C28
  C22 --> D1
  E37 --> C25
  E38 --> C25
  E39 --> C25
  E40 --> C26
  E41 --> C27
  C15 --> C26
  C26 --> C25
  C27 --> C25
  E42 --> D10
  E42 --> C25
  C27 --> D4
  E44 --> C29
  E45 --> C29
  K6 --> C29
  C29 --> D5
  E46 --> C31
  C31 --> R2
  E46 --> R2
  E47 --> C32
  Q4 -.-> C32
  E48 -.-> C32
  E49 --> C33
  E50 --> C33
  C25 --> R1
  C26 --> R1
  C27 --> R1
  C32 --> R1
  C33 --> R1
  C25 --> D1
  C32 --> D1
  C31 --> D1
  Q1 -.-> D1
  C25 --> C34
  C3 --> C34
  C27 --> C35
  E25 --> C36
  E20 --> C36
  E51 --> C36
  Q5 -.-> C36
  C37 --> Q5
  C15 --> C39
  C20 --> C39
  X8 --> C39
  E52 --> C40
  E51 --> C40
  A7 --> C41
  Q6 -.-> C42
  E51 --> C43
  K6 --> C44
  C30 --> C44
  C8 --> C44
  C34 --> R4
  C35 --> R4
  C36 --> R4
  C37 --> R4
  C38 --> R4
  C39 --> R4
  C40 --> R4
  C41 --> R4
  C42 --> R4
  C43 --> R4
  C44 --> R4
  C1 --> R4
  C5 --> R4
  Q1 -.-> R4
  Q7 --> D8
  C37 --> D8
  C33 --> D8
  E42 --> D8
  K7 --> D8
  D8 --> R5
  R1 --> R5
  E42 --> D9
  D10 --> D9
  C33 --> D9
  linkStyle 11 stroke:#c0392b,stroke-width:2px
  linkStyle 25 stroke:#c0392b,stroke-width:2px
  linkStyle 30 stroke:#c0392b,stroke-width:2px
  linkStyle 43 stroke:#c0392b,stroke-width:2px
  linkStyle 53 stroke:#c0392b,stroke-width:2px
  linkStyle 80 stroke:#c0392b,stroke-width:2px
  linkStyle 101 stroke:#c0392b,stroke-width:2px
  linkStyle 155 stroke:#c0392b,stroke-width:2px
  linkStyle 156 stroke:#c0392b,stroke-width:2px
  linkStyle 157 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class R1,R2,R3,R4,R5,D1,D2,D3,D4,D5,D6,D7,D8,D9,D10 root
  class A1,A7,C10,C11,C12,C14,C16,C18,C19,C20,C22,C23,C26,C27,C29,C3,C31,C32,C36,C37,C39,C4,C40,C41,C42,C5,C7,C8,C9,D10,D3,D4,D5,D7,D8,E12,E13,E14,E15,E16,E17,E18,E19,E20,E21,E23,E25,E26,E27,E29,E30,E32,E33,E36,E4,E40,E41,E42,E43,E46,E51,E52,E8,K4,K7,R2,X4 flagged
```
