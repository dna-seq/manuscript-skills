```mermaid
flowchart BT
  C1["C1: dbGIST brings together harmonized data from 37 centres and 1,991 samples, with verifie"]
  C2["C2: GIST omics data are scattered and no major cancer genomics resource has a GIST project"]
  C3["C3: The platform runs association, survival, enrichment, immune, drug and single-cell anal"]
  C4["C4: The LLM interface helps users navigate and interpret results."]
  C5["C5: In the MCM7 case study, dbGIST tied a candidate it derived to clinical features, cell "]
  C6["C6: dbGIST is a traceable, interoperable resource for GIST target exploration."]
  C7["C7: dbGIST is established as an integrated GIST resource with verified diagnoses and curat"]
  C8["C8: The LLM layer improves navigation and interpretation and does not touch the statistics"]
  C9["C9: The MCM7 case shows dbGIST can generate testable target hypotheses."]
  C10["C10: Results can be explored on the web and reused through public APIs."]
  C11["C11: Cohort-level organization lets users compare cohorts without losing each dataset's sc"]
  E1("E1: Public datasets were screened against eligibility and annotation criteria.")
  E2("E2: The collection holds 1,991 samples from 37 centres, three cohorts in-house.")
  E3("E3: Clinical variables were hand-curated into controlled labels.")
  E4("E4: Transcriptomic and single-cell data were reprocessed from raw files where possible.")
  C12["C12: The in-house cohorts add data and an independent validation context."]
  E5("E5: In-house cases were confirmed by pathologists.")
  E6("E6: A TCGA screen found no dedicated GIST cohort.")
  R1[["R1: Cited work: GIST is underrepresented in TCGA and ICGC."]]
  R2[["R2: Cited work: existing GIST datasets are dispersed and unevenly annotated."]]
  C13["C13: dbGIST fills the gap left by consortia without a GIST cohort."]
  C14["C14: Within-cohort analysis keeps harmonization limits explicit."]
  E7("E7: Statistics are per dataset; cross-cohort views are displays only.")
  E8("E8: Z-scores are used only for display.")
  C15["C15: The LLM layer is meant to help access and leaves numbers untouched."]
  E9("E9: The interface has an LLM module that explains figures and answers follow-up questions.")
  E10("E10: Numbers come from fixed analytical modules, not the LLM.")
  C16["C16: The AI assistant transforms the user experience by automating interpretation."]
  C17["C17: The assistant lets non-specialists mine the data without bioinformatics help."]
  C18["C18: The authors built a scalable, transferable framework for domain research platforms."]
  C19["C19: The framework may transfer to other rare cancers."]
  R3[["R3: Cited work: an LLM layer improves usability for non-bioinformaticians."]]
  R4[["R4: Cited (DeepSeek-R1): the LLM framework transforms the user experience."]]
  A1{{"A1: The assistant's guidance is effective for users with little computational skill."}}
  X1["X1: Limitation: the LLM layer needs ongoing maintenance and monitoring."]
  X2["X2: Limitation: the literature AI functions are no substitute for checking the literature."]
  X3["X3: Limitation: public datasets are uneven and phosphoproteomics is thin."]
  C20["C20: Modules return per-cohort outputs from precomputed data, not LLM statistics."]
  E11("E11: The platform has eight core analytical modules.")
  E12("E12: A public API exposes selected results and plot data.")
  X4["X4: API documentation is still to be improved."]
  C21["C21: MCM7, a known replication regulator, was chosen as the query gene."]
  R5[["R5: Cited work: MCM7 regulates replication initiation and the cell cycle."]]
  X5["X5: MCM7 has no genomic or phosphoproteomic signal in the resource."]
  C22["C22: Cohort findings make MCM7 a clinically relevant candidate."]
  E13("E13: High MCM7 protein went with worse OS and PFS in one proteomic cohort.")
  E14("E14: Survival uses a dichotomizing cutpoint and log-rank tests.")
  C23["C23: MCM7 tracks NIH risk class."]
  E15("E15: MCM7 was higher in high-risk patients in three transcriptomic cohorts.")
  E16("E16: The figure shows MCM7 by NIH risk in four transcriptomic cohorts.")
  E17("E17: The in-house proteomic cohort agreed.")
  C24["C24: MCM7 is higher in metastatic or recurrent tumours."]
  E18("E18: Three transcriptomic datasets show the metastasis difference.")
  E19("E19: The figure shows metastasis groups in four transcriptomic cohorts.")
  E20("E20: MCM7 rises with mitotic index in two cohorts.")
  E21("E21: MCM7 is higher in malignant than benign samples in one cohort.")
  C25["C25: MCM7 is higher in imatinib-resistant cases and discriminates resistance."]
  E22("E22: The ROC compares resistant with imatinib-naive cases in GSE132542.")
  E23("E23: In macrophages from GIST, MCM7 separated response groups with AUC 1.0.")
  C26["C26: MCM7 marks proliferative clusters in all three single-cell cohorts."]
  E24("E24: Three single-cell cohorts after QC.")
  E25("E25: The MCM7-high clusters are malignant and cycling T cells, MKI67-high.")
  C27["C27: MCM7 in tumour cells tracks risk, recurrence, mitoses and resistance."]
  E26("E26: Each tumour-cell trait was tested in one single-cell cohort.")
  C28["C28: The single-cell module connects expression with cell states and clinical data across "]
  C29["C29: MCM7-high samples carry a reproducible proliferative signature."]
  E27("E27: GSEA in GSE136755 shows proliferation pathways in MCM7-high samples.")
  E28("E28: Genes correlated with MCM7 are enriched for cell-cycle processes.")
  E29("E29: Proteins correlated with MCM7 are enriched for DNA replication.")
  E30("E30: No strong link to antigen release or presentation.")
  E31("E31: MCM7 correlates negatively with cytotoxic T and NK cell estimates.")
  E32("E32: MCM7 correlates with estimated MEP abundance.")
  C30["C30: C6-ceramide is a candidate compound for MCM7-high GIST."]
  E33("E33: Predicted C6-ceramide response correlates negatively with MCM7 in four datasets.")
  E34("E34: Drug responses are predicted by models trained on other screens.")
  C31["C31: MCM7 expression goes with proliferation."]
  E35("E35: MCM7 correlates with MKI67 across cohorts.")
  E36("E36: siRNA lowered MCM7 protein and mRNA.")
  C32["C32: Knocking down MCM7 reduces proliferation in two GIST lines."]
  E37("E37: CCK-8 assays after knockdown in both lines.")
  C33["C33: Knocking down MCM7 reduces migration."]
  E38("E38: Wound-healing images and quantification after knockdown.")
  C34["C34: The cell experiments back the resource's prioritization of MCM7."]
  C35["C35: MCM7 associates with risk, resistance, survival and proliferation across data types."]
  C36["C36: Perturbation supports a role of MCM7 in proliferation."]
  E2 --> C1
  E5 --> C1
  E6 --> C2
  R1 --> C2
  R2 --> C2
  C2 --> C13
  C13 --> C6
  C1 --> C7
  E1 --> C7
  E3 --> C7
  E4 --> C7
  E1 --> C11
  E7 --> C11
  E7 --> C14
  E8 --> C14
  C11 --> C6
  C14 --> C7
  E5 --> C12
  C12 --> C1
  X3 --> C1
  X3 --> C6
  E11 --> C20
  E7 --> C20
  C20 --> C3
  C3 --> C6
  E12 --> C10
  C10 --> C6
  X4 -.-> C10
  E9 --> C15
  E10 --> C15
  C15 --> C4
  C15 --> C8
  E10 --> C20
  R3 --> C4
  R4 --> C16
  A1 --> C17
  C16 --> C17
  C16 --> C8
  C17 --> C8
  C18 --> C19
  X1 --> C8
  X2 --> C4
  X2 --> C16
  R5 --> C21
  X5 -.-> C5
  E13 --> C22
  E14 -.-> E13
  E15 --> C23
  E16 --> C23
  E17 --> C23
  E18 --> C24
  E19 --> C24
  E20 --> C22
  E21 --> C22
  E22 --> C25
  E23 --> C25
  C23 --> C22
  C24 --> C22
  C25 --> C22
  C21 --> C22
  E24 --> C26
  E25 --> C26
  E26 --> C27
  C26 --> C28
  C27 --> C28
  E27 --> C29
  E28 --> C29
  E29 --> C29
  E33 --> C30
  E34 -.-> E33
  E35 --> C31
  E36 --> C32
  E37 --> C32
  E36 --> C33
  E38 --> C33
  C31 --> C34
  C32 --> C34
  C33 --> C34
  C32 --> C36
  C22 --> C35
  C26 --> C35
  C29 --> C35
  C35 --> C5
  C34 --> C5
  C36 --> C5
  C35 --> C9
  C34 --> C9
  C28 --> C3
  C9 --> C6
  linkStyle 19 stroke:#c0392b,stroke-width:2px
  linkStyle 20 stroke:#c0392b,stroke-width:2px
  linkStyle 40 stroke:#c0392b,stroke-width:2px
  linkStyle 41 stroke:#c0392b,stroke-width:2px
  linkStyle 42 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class C1,C2,C3,C4,C5,C6,C7,C8,C9,C10 root
  class A1,C10,C15,C16,C17,C2,C21,C25,C4,C8,E10,E12,E15,E16,E18,E19,E22,E23,E30,E31,E32,E6,E9,R4,R5,X1,X2 flagged
```
