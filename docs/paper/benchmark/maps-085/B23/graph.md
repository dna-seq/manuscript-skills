```mermaid
flowchart BT
  R1["R1: Two stemness subtypes differ in prognosis, function, genomics and immunity."]
  R2["R2: High-SRPI patients respond poorly to immunotherapy."]
  R3["R3: High-SRPI patients are less sensitive to chemotherapy, FGFR and EGFR inhibitors."]
  R4["R4: Dasatinib is the most promising agent for high-SRPI patients."]
  R5["R5: SRPI predicts prognosis and therapy options in bladder cancer."]
  R6["R6: SRPI validated in two external datasets."]
  R7["R7: Insight into stemness classification of BC."]
  R8["R8: SRPI is a promising biomarker for prognosis and therapy."]
  R9["R9: SRPI separates clinical, genomic, immune and molecular characteristics."]
  R10["R10: High-SRPI patients may benefit from dasatinib."]
  K15>"K15: Dasatinib benefit needs further study."]
  C1["C1: mRNAsi alone of five indices tracks prognosis."]
  E1("E1: Survival curves by high/low group for each stemness index.")
  E1b("E1b: mRNAsi higher in neuroendocrine-like subtypes.")
  E1c("E1c: Higher mRNAsi goes with earlier stage.")
  C1d["C1d: mRNAsi, not methylation-based indices, relates to prognosis."]
  E2a("E2a: Clustering on 189 mRNAsi-related genes.")
  M218("M218: Methods: clustering on immune signatures and 218 DEGs.")
  E2k("E2k: k = 2 is optimal.")
  E2b("E2b: PCA separates the two subtypes.")
  C2a["C2a: Two stemness clusters."]
  C2["C2: Subtype 2 lives longer."]
  E2("E2: Survival curves by cluster.")
  E2d("E2d: Subtype 1 is high-immunity, high grade and stage.")
  E3a("E3a: Subtype 1 genes in cancer pathways.")
  E3b("E3b: 24 pathways differ by ssGSEA.")
  C3["C3: Enriched pathways may explain subtype 1's poor prognosis."]
  E4c("E4c: Subtype 1 has higher TMB.")
  E4a("E4a: TP53 mutated more in subtype 1.")
  E4b("E4b: FGFR3 mutated more in subtype 2.")
  K4>"K4: Several genes do not differ."]
  C4g["C4g: Immunogenicity and genomic differences cause the survival difference."]
  E5a("E5a: Subtype 1 has fewer CD8+ and helper T cells.")
  E5b("E5b: Checkpoint genes up in subtype 1.")
  C5a["C5a: Subtypes may differ in immunogenicity."]
  C5b["C5b: Immune escape may occur in subtype 1."]
  C6["C6: SRPI is prognostic in two external sets."]
  E6a("E6a: Training set: low-risk lives longer (HR 3.19).")
  E6b("E6b: Training AUCs about 0.7.")
  E6e("E6e: Internal testing set holds up.")
  E6c("E6c: External HR 2.79.")
  E6d("E6d: External HR 1.82.")
  C6m["C6m: SRPI is an independent prognostic factor."]
  E6f("E6f: Uni- and multivariate Cox models.")
  CN["CN: A new prognostic index."]
  E16b("E16b: Nine genes track progression and prognosis.")
  C7["C7: SRPI classifies as well as established systems."]
  E7a("E7a: Low-risk has more stroma-rich tumours.")
  E7b("E7b: Low-risk has more Ba/Sq tumours.")
  E7d("E7d: Low-risk has more luminal-infiltrated tumours.")
  E7c("E7c: High-risk has more low-immunity tumours.")
  C7i["C7i: Low-risk-enriched subtypes respond better to immunotherapy."]
  Ci7a[["Ci7a: CheckMate 275: basal tumours benefit."]]
  Ci7b[["Ci7b: IMvigor210: luminal-infiltrated benefit."]]
  E8c("E8c: High-risk has lower TMB and TNB.")
  E8d("E8d: Risk score falls with checkpoint genes.")
  E8e("E8e: High-risk has less stroma and immune cells.")
  E8f("E8f: High-risk has fewer T cells.")
  E8g("E8g: High-risk has higher T cell exclusion.")
  K8>"K8: T cell dysfunction does not differ."]
  E8h("E8h: High-risk has higher TIDE.")
  E8i("E8i: High-risk more often immune-desert.")
  E8k("E8k: More predicted responders in low-risk.")
  E8a("E8a: Observed ICI responses by risk group, IMvigor210.")
  E8b("E8b: Observed ICI responses by risk group, GSE176307.")
  E8j("E8j: Low-risk lives longer under ICI.")
  C8b["C8b: More ICI responders in the low-risk group."]
  C8a["C8a: SRPI may determine an immune profile and select ICI patients."]
  C8d["C8d: High-risk patients benefit less from immunotherapy."]
  K8i>"K8i: Few immunotherapy patients; needs validation."]
  C9["C9: High-risk less sensitive to chemotherapy and FGFR/EGFR inhibitors."]
  E9("E9: Estimated IC50 by risk group.")
  K9>"K9: Patient drug sensitivity is predicted, not measured."]
  C10["C10: Dasatinib ranks first among candidates."]
  E10b("E10b: Screen yields 16 candidate compounds.")
  E10a("E10a: Dasatinib found in all three screens.")
  E10c("E10c: Dasatinib target up in tumours and tied to OS.")
  A10{{"A10: Target fold change and OS link mark a good drug."}}
  Ci10a[["Ci10a: Literature on dasatinib in BC."]]
  Ci10b[["Ci10b: Earlier repurposing screens."]]
  Ci10c[["Ci10c: Phase II neoadjuvant trial."]]
  E10d("E10d: Src high in bladder and BC.")
  E10e("E10e: Src higher in Asian patients.")
  C10s["C10s: Asian patients more likely to benefit."]
  E11a("E11a: Dasatinib kills BC cell lines; 5637 most sensitive.")
  E11d("E11d: RT4 low-risk, T24 high-risk.")
  E11b("E11b: Dasatinib cuts colony formation.")
  K11>"K11: No effect on apoptosis."]
  E11c("E11c: Xenografts treated with dasatinib.")
  C11["C11: Dasatinib hits high-risk cells harder."]
  C12["C12: High-risk patients resist standard therapies and may benefit from dasatinib."]
  C15["C15: SFK inhibitors may work in BC."]
  Ci15a[["Ci15a: Src drives EMT in other cancers."]]
  E15("E15: Src high in urothelium and BC.")
  Ci15b[["Ci15b: Dasatinib plus anti-PD1 in mouse models."]]
  K12>"K12: Phase III prostate trial failed."]
  K13>"K13: Lung cancer trial weaker than standard."]
  Ci14[["Ci14: Some trial patients responded."]]
  C14["C14: A sensitive subpopulation may exist."]
  C13["C13: SRPI may select dasatinib patients."]
  K14>"K14: Better models needed for dasatinib."]
  C16["C16: SRPI is clinically applicable."]
  A16{{"A16: Secreted proteins are easy clinical biomarkers."}}
  Ci16a[["Ci16a: CXCL13 predicts ICI response."]]
  Ci16b[["Ci16b: CXCL9 is a BC biomarker."]]
  Ci16c[["Ci16c: EFEMP1 knockdown in mice."]]
  E16("E16: Low CXCL13/CXCL9 means high risk and worse prognosis.")
  E17("E17: Nine genes tied to immune cells and EMT.")
  C17["C17: Genes may explain EMT and TIME."]
  K1>"K1: Needs larger validation."]
  A1{{"A1: Samples suffice."}}
  K2>"K2: Needs more diverse cohorts."]
  E1 --> C1
  E1b --> C1
  C1 --> C1d
  C1d --> R7
  E2a --> C2a
  M218 --> C2a
  E2k --> C2a
  E2b --> C2a
  C2a --> R1
  C2a --> R7
  E2 --> C2
  C2 --> R1
  E2d --> R1
  E3a --> C3
  E3b --> C3
  C3 --> R1
  E4c --> C4g
  E4a --> C4g
  E4b --> C4g
  K4 -.-> C4g
  E5a --> C5a
  E5b --> C5a
  E5b --> C5b
  E5a --> C5b
  C5a --> C4g
  C4g --> R1
  C5b --> R1
  E6a --> C6
  E6b --> C6
  E6e --> C6
  E6c --> C6
  E6d --> C6
  E6f --> C6m
  C6 --> R6
  C6 --> R5
  C6m --> R5
  C6 --> R8
  C6 --> CN
  K1 --> R5
  K2 -.-> R5
  E7a --> C7
  E7b --> C7
  E7d --> C7
  E7c --> C7
  E7a --> C7i
  Ci7a --> C7i
  Ci7b --> C7i
  C7 --> R9
  C7i --> C8d
  E8c --> C8a
  E8d --> C8a
  E8e --> C8a
  E8f --> C8a
  E8g --> C8a
  K8 -.-> C8a
  E8h --> C8a
  E8i --> C8a
  E8k --> C8b
  E8a --> C8b
  E8b --> C8b
  E8j --> C8b
  C8b --> C8a
  C8a --> C8d
  C8b --> C8d
  C8d --> R2
  K8i --> R2
  C8a --> R9
  E8c --> R9
  C8b --> R5
  C8b --> R8
  E9 --> C9
  K9 -.-> C9
  C9 --> R3
  C9 --> R5
  C9 --> R8
  C9 --> C12
  C8d --> C12
  E10b --> C10
  E10a --> C10
  E10c --> C10
  A10 --> C10
  Ci10a --> C10
  Ci10b --> C10
  Ci10c --> C10
  E10d --> C10
  E10e --> C10s
  E11d --> C11
  E11b --> C11
  E11c --> C11
  K11 -.-> C11
  E11a --> C12
  C11 --> C12
  C10 --> C12
  C10 --> R4
  C12 --> R4
  C12 --> R10
  Ci15a --> C15
  E15 --> C15
  Ci15b --> C15
  C15 --> R10
  Ci14 --> C14
  C14 --> C13
  C13 --> R10
  K12 --> R10
  K13 --> R10
  K14 --> R10
  K15 --> R10
  A16 --> C16
  Ci16a --> C16
  Ci16b --> C16
  Ci16c --> C16
  E16 --> C16
  E16b --> C16
  C16 --> R8
  E17 --> C17
  C17 --> R9
  linkStyle 38 stroke:#c0392b,stroke-width:2px
  linkStyle 65 stroke:#c0392b,stroke-width:2px
  linkStyle 103 stroke:#c0392b,stroke-width:2px
  linkStyle 104 stroke:#c0392b,stroke-width:2px
  linkStyle 105 stroke:#c0392b,stroke-width:2px
  linkStyle 106 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class R1,R2,R3,R4,R5,R6,R7,R8,R9,R10 root
  class C13,C14,C15,C17,C3,C4g,C6,C7,C8a,C8d,CN,Ci14,E15,E16,E17,E1c,E2a,E3a,E3b,E4a,E4b,E4c,E5a,E5b,E7a,E7b,E7c,E7d,E8a,E8b,E8c,E8d,E8e,E8f,E8g,E8h,E8i,E8j,E8k,K14,K15,K8i,M218,R10,R2,R6 flagged
```
