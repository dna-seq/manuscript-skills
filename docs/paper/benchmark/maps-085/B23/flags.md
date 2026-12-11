# The argument map's flags

112 nodes, 116 links. Root claims: 10; median depth 3, deepest 5. 19 flags.

| Root | Depth | Evidence |
|---|---|---|
| R1 | 3 | 13 |
| R2 | 4 | 12 |
| R3 | 2 | 1 |
| R4 | 5 | 21 |
| R5 | 2 | 11 |
| R6 | 2 | 5 |
| R7 | 3 | 6 |
| R8 | 2 | 12 |
| R9 | 3 | 16 |
| R10 | 5 | 22 |

## single-support (2)

- Every line of evidence for this root claim passes through C8d; if it falls, the claim has none.
  - R2 (Abstract): "who had a poor response to immunotherapy"
  - C8d (Discussion): "These results suggest that high-risk patients are less likely to benefit from immunotherapy"
- Every line of evidence for this root claim passes through C6; if it falls, the claim has none.
  - R6 (Abstract): "We further validated SRPI using two independent datasets"
  - C6 (Results): "the performance and robust prognostic value of the SRPI was also validated in two independent testing sets"

## causal-from-observation (5)

- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C3 (Results): "These results from GO and KEGG enrichment analysis may explain the poor prognosis of subtype 1"
  - E3a (Results): "Genes upregulated in subtype 1 were functionally annotated as cancer-related signalings"
  - E3b (Results): "we found that a total of 24 pathways were differentially enriched between the two subtypes"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C4g (Discussion): "These two subtypes also had distinct intrinsic tumor immunogenicity and genomic alterations, resulting in different survival outcomes"
  - E4a (Results): "TP53 was the most frequently mutated gene in subtype 1 (54%), with a significantly lower mutation frequency in subtype 2 compared to subtype 1"
  - E4b (Results): "the proportion of patients with FGFR3 mutations in subtype 2 was significantly higher than those in subtype 1"
  - E4c (Results): "subtype 1 tend to have a higher TMB than those in subtype 2"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C8a (Results): "these results implied that the SRPI may determine a specific immune profile and could help select the right patients for immunotherapy"
  - E8a (Results): "populations in the two risk groups from IMvigor210 cohort"
  - E8b (Results): "populations in the two risk groups from GSE176307 cohort"
  - E8c (Results): "high-risk patients had lower TMB and TNB compared to low-risk patients"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C8d (Discussion): "These results suggest that high-risk patients are less likely to benefit from immunotherapy"
  - E7a (Results): "the low-risk group contained more stroma-rich tumors"
  - E8a (Results): "populations in the two risk groups from IMvigor210 cohort"
  - E8b (Results): "populations in the two risk groups from GSE176307 cohort"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - C15 (Discussion): "These results suggest that the SFK inhibitor might be effective in targeting BC"
  - E15 (Discussion): "Notably, Src is expressed at high levels in urothelial tissues, and bladder urothelial carcinoma shows the elevated expression of Src"

## novel-without-search (1)

- A novelty claim with no citation of the closest prior work under it.
  - CN (Introduction): "We also constructed a novel stemness-related prognostic index (SRPI) that was highly prognostic in multiple cohorts"

## comparison-one-sided (1)

- The claim compares SRPI, established classification systems, but no evidence under it measured SRPI, established classification systems.
  - C7 (Results): "Overall, we found the SRPI had a good classification ability comparable to the established classification systems"
  - E7a (Results): "the low-risk group contained more stroma-rich tumors"
  - E7b (Results): "the low-risk group contained more Ba/Sq tumors"
  - E7c (Results): "the high-risk group contained more low-immunity tumors and fewer high-immunity tumors"

## discussion-only (2)

- The only evidence for this claim is first stated in the Discussion.
  - C15 (Discussion): "These results suggest that the SFK inhibitor might be effective in targeting BC"
  - E15 (Discussion): "Notably, Src is expressed at high levels in urothelial tissues, and bladder urothelial carcinoma shows the elevated expression of Src"
- The only evidence for this claim is first stated in the Discussion.
  - C17 (Discussion): "further investigation of these genes may help explain the relationship between EMT and TIME"
  - E17 (Discussion): "the screened nine genes are associated not only with tumor-infiltrating immune cells but also with the activation of the EMT pathway"

## citation-only (2)

- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C14 (Discussion): "suggesting that there is a potential subpopulation of patients with high sensitivity to this drug"
  - Ci14 (Discussion): "Although dasatinib alone showed modest efficacy in many clinical trials, partial response and stable diseases have been observed"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C13 (Discussion): "The SRPI established in this study may help select the right patients for dasatinib treatment"
  - Ci14 (Discussion): "Although dasatinib alone showed modest efficacy in many clinical trials, partial response and stable diseases have been observed"

## not-shown (2)

- The paper reports this measurement but shows no figure, table or number for it.
  - M218 (Methods): "and 218 DEGs"
- The paper reports this measurement but shows no figure, table or number for it.
  - E16 (Discussion): "patients with lower expression of CXCL13 or CXCL9 have a higher risk score of SRPI and a worse prognosis in IMvigor210 cohort"

## unanswered-attack (2)

- The paper states this against the claim and does not answer it: K8i (Discussion): "since there are limited BC patients who received immunotherapy alone, the SRPI should be further validated in immunotherapy cohorts".
  - R2 (Abstract): "who had a poor response to immunotherapy"
  - K8i (Discussion): "since there are limited BC patients who received immunotherapy alone, the SRPI should be further validated in immunotherapy cohorts"
- The paper states this against the claim and does not answer it: K14 (Discussion): "more robust models (such as spontaneous tumor model, orthotopic or patient-derived xenograft model) are needed to assess the real effect of dasatinib"; K15 (Discussion): "but further studies are needed to clarify this point".
  - R10 (Discussion): "BC patients with high SRPI risk score may benefit from dasatinib treatment"
  - K14 (Discussion): "more robust models (such as spontaneous tumor model, orthotopic or patient-derived xenograft model) are needed to assess the real effect of dasatinib"
  - K15 (Discussion): "but further studies are needed to clarify this point"

## conflicting-quantity (1)

- 'genes used for consensus clustering' is given as 189 genes (E2a) and as 218 genes (M218), which differ by more than rounding.
  - E2a (Results): "We then performed consensus clustering based on the 189 mRNAsi-related genes"
  - M218 (Methods): "and 218 DEGs"

## unlinked (1)

- The paper states this but the map ties it to no claim.
  - E1c (Results): "Patients with higher mRNAsi had significantly earlier clinical stages (I/II)"
