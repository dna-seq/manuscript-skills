```mermaid
flowchart BT
  C0["C0: dbGIST is a GIST-specific resource that makes scattered GIST omics evidence searchable"]
  C6["C6: GIST has no dedicated project in the big cancer genomics resources, and its omics data"]
  C1["C1: The resource harmonizes data from 37 centres and 1,991 samples across five omics layer"]
  C2["C2: The platform runs cohort-level clinical, survival, enrichment, immune, drug and single"]
  C3["C3: The LLM interface helps users navigate and interpret the analyses."]
  C4["C4: In the MCM7 case study the resource tied one candidate gene to clinical phenotypes, pr"]
  C5["C5: dbGIST is a traceable, interoperable resource for target exploration in GIST."]
  C7["C7: dbGIST is established as a resource of public and in-house cohorts with verified diagn"]
  C8["C8: The LLM layer improves navigation and interpretation and leaves the statistics untouch"]
  C9["C9: The MCM7 case shows the resource can generate testable target hypotheses."]
  R1["R1: Cohort-level, provenance-aware organisation lets users compare cohorts without pooling"]
  R2["R2: The LLM layer is meant to make the platform accessible and does not change any result."]
  R3["R3: Modules compute from curated objects, not from the LLM."]
  R4["R4: MCM7 is nominated as a candidate tied to risk, survival, metastasis and imatinib respo"]
  R5["R5: The single-cell module links a gene to cell states and clinical traits across cohorts."]
  R6["R6: MCM7-high samples carry a reproducible proliferative signature."]
  R7["R7: C6-ceramide is nominated as a candidate compound for MCM7-high GIST."]
  R9["R9: MCM7 expression goes with proliferation in patient cohorts."]
  R8["R8: Knockdown experiments support the resource's prioritisation of MCM7."]
  D1["D1: dbGIST fills the gap left by the lack of a GIST cohort in the big consortia."]
  D2["D2: The chatbot transforms the user experience by automating interpretation."]
  D3["D3: The assistant lowers the barrier for clinicians and bench scientists."]
  D4["D4: Knockdown supports a role of MCM7 in GIST cell proliferation."]
  D5["D5: The authors built a framework transferable to other diseases."]
  E25("E25: The collection spans five omics layers from 37 centres and 1,991 samples.")
  E22("E22: Public datasets were screened for eligibility, with manifests and inclusion records i")
  E24("E24: Three in-house cohorts add pathology-confirmed proteomic and single-cell data.")
  E23("E23: A screen of TCGA sarcoma categories found no GIST cohort.")
  E28("E28: The clinical variables per dataset are summarised.")
  E26("E26: Eight analysis modules are listed.")
  E29("E29: Public API endpoints expose selected results; no endpoint list or example is shown.")
  E30("E30: Every number came from the predefined modules, not the LLM.")
  E27("E27: The interface has an AI panel that explains results; shown as screenshots, no user ev")
  E31("E31: Key code components are on GitHub.")
  E1("E1: High MCM7 protein goes with worse OS and PFS (p = 0.011, 0.0012).")
  E2("E2: MCM7 is higher in high-risk patients in three transcriptomic cohorts.")
  E2b("E2b: The legend says the risk panel holds four transcriptomic cohorts.")
  E3("E3: The in-house proteomic cohort shows the same (p = 0.024).")
  E4("E4: MCM7 is higher in metastatic or recurrent tumours in three datasets.")
  E4b("E4b: The legend says the metastasis panel holds four transcriptomic cohorts.")
  E5("E5: MCM7 rises with mitotic count in two cohorts.")
  E6("E6: MCM7 is higher in malignant than benign histology (p = 0.022).")
  E7("E7: MCM7 is higher in imatinib-resistant cases, AUC 0.87.")
  E8("E8: In a macrophage dataset MCM7 separates response with AUC 1.0; group sizes not given.")
  E9("E9: The three single-cell cohorts give 31,870, 55,429 and 60,437 cells after QC.")
  E10("E10: MCM7 is enriched in proliferating clusters in all three single-cell cohorts.")
  E11("E11: In tumour cells MCM7 tracks NIH risk, recurrence, mitotic index and imatinib resistan")
  E12("E12: GSEA in one transcriptomic dataset shows G2M and mitotic spindle sets in MCM7-high sa")
  E13("E13: Genes correlated with MCM7 are enriched for cell division.")
  E14("E14: Proteins correlated with MCM7 are enriched for DNA replication.")
  E15("E15: MCM7 correlates negatively with estimated cytotoxic T and NK cells.")
  E16("E16: MCM7 correlates with estimated MEP abundance (r = 0.41, 0.37).")
  E17("E17: Predicted C6-ceramide response correlates negatively with MCM7 in four datasets.")
  E18("E18: MCM7 correlates with MKI67 across cohorts.")
  E19("E19: siRNA lowers MCM7 protein and mRNA in both cell lines.")
  E20("E20: Knockdown reduces proliferation (CCK-8) in both lines.")
  E21("E21: Knockdown reduces wound closure.")
  Q3[["Q3: TCGA and ICGC under-represent GIST '12, 13'."]]
  Q4[["Q4: Existing GIST datasets are scattered and unevenly annotated '16-18'."]]
  Q1[["Q1: Other work says an LLM layer can make platforms more usable '24, 25'."]]
  Q5[["Q5: Plain-language explanation of results, as in DrBioRight 2.0 '32'."]]
  A1{{"A1: Drug sensitivity in GIST tissue is predicted by models trained on public screening dat"}}
  K1>"K1: The case study uses only the layers where MCM7 was measured; genomics and phosphoprote"]
  K2>"K2: Public datasets differ in size, platform, clinical variables and raw data."]
  K3>"K3: Phosphoproteomics covers less than the other layers."]
  K4>"K4: The literature AI functions do not replace checking the literature by hand."]
  K5>"K5: The LLM layer needs continued maintenance and monitoring."]
  K6>"K6: Cross-cohort displays are visual only; tests stay within each cohort, with no pooled i"]
  K7>"K7: The MCM7-high clusters include cycling T cells, not only tumour cells."]
  K8>"K8: Literature retrieval gave only background for choosing MCM7."]
  K9>"K9: MCM7 was selected as a representative query gene, a known replication regulator '28'."]
  Q3 --> C6
  Q4 --> C6
  E23 --> C6
  Q3 --> D1
  E23 --> D1
  E25 --> C1
  E28 --> C1
  E24 --> C1
  E22 --> R1
  E25 --> R1
  E22 --> C7
  E24 --> C7
  C1 --> C7
  R1 --> C5
  E29 --> C5
  E26 --> C2
  R3 --> C2
  E30 --> R3
  C1 --> C0
  C2 --> C0
  E29 --> C0
  C6 --> C0
  D1 --> C5
  C9 --> C5
  E27 --> C3
  Q1 --> C3
  D2 --> C8
  E27 --> D2
  Q5 --> D2
  D2 --> D3
  R2 --> C8
  E30 --> R2
  E31 --> D5
  K4 -.-> C3
  K5 --> C8
  K8 -.-> C4
  E1 --> R4
  E2 --> R4
  E2b --> R4
  E3 --> R4
  E4 --> R4
  E4b --> R4
  E5 --> R4
  E6 --> R4
  E7 --> R4
  E8 --> R4
  R4 --> C4
  E9 --> R5
  E10 --> R5
  E11 --> R5
  K7 -.-> R5
  R5 --> C4
  E12 --> R6
  E13 --> R6
  E14 --> R6
  K6 -.-> R6
  R6 --> C9
  E17 --> R7
  A1 --> R7
  R7 --> C9
  E18 --> R9
  R9 --> R8
  E19 --> R8
  E20 --> R8
  E21 --> R8
  E20 --> D4
  E19 --> D4
  R8 --> C4
  R8 --> C9
  R4 --> C9
  K1 -.-> C4
  K9 -.-> C4
  K2 --> C1
  K3 -.-> C2
  linkStyle 34 stroke:#c0392b,stroke-width:2px
  linkStyle 72 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class C0,C6,C1,C2,C3,C4,C5,C7,C8,C9 root
  class C3,C8,D2,D3,D5,E15,E16,E2,E23,E27,E29,E2b,E30,E31,E4,E4b,K5 flagged
```
