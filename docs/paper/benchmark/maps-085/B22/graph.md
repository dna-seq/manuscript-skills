```mermaid
flowchart BT
  RT["RT: The patient's CARS1 variants are loss-of-function variants."]
  RB["RB: CARS1 mutations are implicated in a multisystem disease."]
  RP["RP: The patient has this list of eight phenotypes."]
  RG["RG: The patient is compound heterozygous for two CARS1 missense variants."]
  RY["RY: In yeast, p.Arg341His is hypomorphic and p.Arg370Trp causes complete loss of function."]
  RS["RS: The variants are pathogenic; this is the second report of pathogenic CARS1 variants."]
  RH["RH: The case adds a new allele and new phenotypes to CARS1-associated disease."]
  RC["RC: The expanded phenotype is consistent with other ARS-associated recessive disease."]
  RD["RD: The data support that depleted ARS function leads to the recessive disease phenotypes."]
  CL1["CL1: The proband has developmental delay."]
  CG1["CG1: Exome sequencing found biallelic CARS1 variants, c.1022G'A and c.1108C'T."]
  CG2["CG2: The variants hit residues that may matter for enzyme function."]
  CF1["CF1: Average CARS1 activity is lower in patient fibroblasts than in controls."]
  CY0["CY0: Human CARS1 can replace yeast CRS1, so the assay reads CARS1 function."]
  CY1["CY1: p.Arg341His is a hypomorphic allele in the yeast model."]
  CY2["CY2: p.Arg370Trp is a complete loss-of-function allele in the yeast model."]
  CDF["CDF: Functional data support partial loss of function for p.Arg341His and complete loss fo"]
  CN["CN: One of the two variants is known and one is new."]
  CB["CB: The proband shares brittle hair with earlier CARS1 patients."]
  CP["CP: The proband shares further phenotypes with earlier CARS1 patients."]
  CO["CO: The proband's other phenotypes are new for CARS1 but known for other tRNA synthetases."]
  E1("E1: Late walking and speech.")
  E2("E2: Speech and fine motor skills are still delayed.")
  E3("E3: Weight and height far below the mean at 7 years.")
  E4("E4: Brittle hair, Babinski reflexes and ataxic gait on examination at 2 years 9 months.")
  E5("E5: Laboratory findings: liver enzymes, lipids, albumin, glucose, thyroid.")
  E6("E6: Failure to thrive and liver signs at 3 months.")
  E7("E7: Two generalized seizures by 6 years 9 months.")
  E8("E8: Sanger sequencing confirms both variants, heterozygous.")
  E9("E9: Each parent carries one of the variants.")
  E10("E10: Arg341 is conserved in all six species, Arg370 in three vertebrates.")
  E11("E11: Both variants lie in the catalytic domain.")
  E12("E12: Both variants are rare in gnomAD.")
  E13("E13: No homozygotes in gnomAD.")
  E14("E14: The domain diagram sets the new variant apart from the described ones.")
  E15("E15: Average CARS1 charging activity in patient cells against a control line, 37%.")
  E16("E16: The internal control enzyme, GARS1, was at 80% of control.")
  E17("E17: No growth without CARS1.")
  E18("E18: Wild-type human CARS1 rescues growth.")
  E19("E19: p.Arg341His supports less growth than wild type.")
  E20("E20: p.Arg370Trp supports no growth.")
  E21("E21: Spot densitometry against wild type, both variants p adj ' 0.0001.")
  T1[["T1: Kuo et al. 2019: the first CARS1 disease report."]]
  T2[["T2: ARS recessive-disease variants are loss-of-function."]]
  T3[["T3: Earlier CARS1 patients showed similar activity levels."]]
  T4[["T4: p.Arg341His was hypomorphic in the earlier study."]]
  T5[["T5: Brittle hair is also described with AARS1 and MARS1 variants."]]
  T6[["T6: Table 2: other synthetases whose patients show each laboratory phenotype."]]
  T7[["T7: All ARSs are tied to recessive multisystem disease."]]
  K1>"K1: The enzyme measurements varied widely."]
  K2>"K2: The enzyme difference is not statistically significant."]
  K3>"K3: Whether the mutant proteins charge tRNA poorly is still open."]
  K4>"K4: At present the neurological examination is normal."]
  K5>"K5: The liver enzymes have normalised."]
  K6>"K6: Brain MRI is normal."]
  K7>"K7: The brother, with anomalies of his own, is not genotyped."]
  K8>"K8: The phenotype differences from earlier cases are unexplained."]
  K9>"K9: Brittle hair is said to remain unique to CARS1 patients."]
  K10>"K10: The loss-of-function readings hold in the yeast system."]
  E1 --> CL1
  E2 --> CL1
  CL1 --> RP
  E3 --> RP
  E4 --> RP
  E5 --> RP
  E6 --> RP
  K4 --> RP
  K5 -.-> RP
  K6 -.-> RP
  RP --> RT
  E8 --> CG1
  E9 --> CG1
  K7 -.-> CG1
  CG1 --> RG
  E10 --> CG2
  E11 --> CG2
  E12 --> CG2
  E13 --> CG2
  E15 --> CF1
  E16 --> CF1
  T3 --> CF1
  K1 --> CF1
  K2 --> CF1
  E17 --> CY0
  E18 --> CY0
  CY0 --> CY1
  CY0 --> CY2
  E19 --> CY1
  E21 --> CY1
  T4 --> CY1
  E20 --> CY2
  E21 --> CY2
  CY1 --> RY
  CY2 --> RY
  CY1 --> CDF
  CY2 --> CDF
  T4 --> CDF
  CDF --> RT
  CF1 --> RT
  K3 --> RT
  K10 -.-> RT
  T1 --> RB
  CG1 --> RS
  CG2 --> RS
  CDF --> RS
  CB --> RS
  CP --> RS
  T1 --> RS
  T2 --> RS
  E14 --> CN
  T1 --> CN
  CN --> RH
  CO --> RH
  E5 --> CO
  T6 --> CO
  K8 -.-> RH
  E4 --> CB
  T1 --> CB
  T5 --> CB
  CL1 --> CP
  E6 --> CP
  E7 --> CP
  T1 --> CP
  CO --> RC
  T7 --> RC
  K9 --> RC
  CDF --> RD
  CF1 --> RD
  T2 --> RD
  linkStyle 7 stroke:#c0392b,stroke-width:2px
  linkStyle 22 stroke:#c0392b,stroke-width:2px
  linkStyle 23 stroke:#c0392b,stroke-width:2px
  linkStyle 40 stroke:#c0392b,stroke-width:2px
  linkStyle 66 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class RT,RB,RP,RG,RY,RS,RH,RC,RD root
  class CF1,CG1,E2,E6,K1,K2,K3,K4,K9,RB,RC,RG,RP,RT flagged
```
