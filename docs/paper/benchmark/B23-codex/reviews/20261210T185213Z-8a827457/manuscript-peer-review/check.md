# Finding check: paper.md

This check read 69 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 68 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. 1 is not yet a finding, because 1 failed the check and 0 could not be checked. The 68 findings that passed fall into 45 groups that share text, a group label or a near-identical concern. Of 15 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for npj Precision Oncology: major revision. The survival associations warrant a revised Article if the authors reconstruct a locked evaluation, establish what the score adds to simple clinical predictors, and bring the clinical claims into line with the retrospective and preclinical evidence. The treated cohorts and RT4/T24 experiments do not establish that treatment effects vary with SRPI. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-15, EV-18, EV-23 and EV-24.
- A simulated referee (skeptic), for npj Precision Oncology: reject. The Article centers on using tumor differences to guide prognosis and treatment, yet independent performance of the fixed score and its added value over clinical predictors remain unclear. The ICI analyses lack a treatment comparison, and the dasatinib experiments confound risk group with cell-line identity, leaving the central treatment-selection claim unsupported. It rests on SK-1, SK-3, SK-4, SK-8 and SK-11. Of those, has not yet met the contract SK-11: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for npj Precision Oncology: major revision. The prognostic analysis could support a precision oncology Article if the score can be reproduced and its contribution beyond clinical factors can be established. The checkpoint inhibitor and dasatinib results warrant narrower claims unless the authors can establish differential treatment benefit and score-specific drug sensitivity. It rests on FP-1, FP-2, FP-3, FP-7, FP-13 and FP-14.

## Groups

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-16, written by one simulated referee (skeptic; group G1).
In Introduction, opening and final paragraphs, the manuscript reads "**With the increasing use of ICIs in BC, it is becoming imperative to understand why some tumors are not responsive to ICIs**^[3]^." (line 9).
Finding SK-16 reports something missing from Introduction, opening and final paragraphs; the referee looked in Title and Abstract, Introduction, all three paragraphs and Discussion, closing summary.
Finding SK-16 states the concern as follows. The Introduction motivates ICI nonresponse and identifies the clustering and prognostic score, but leaves the intended user, clinical setting, decision and current failure for the prognostic score and broader drug recommendations unstated. The rationale asks why tumors fail to respond, whereas this study evaluates associations with scores and outcomes.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-10, written by one simulated referee (evidence-statistics; group G2).
In Results, Stemness indices in BC, Fig. 1a, the manuscript reads "Of the five stemness indices, the mRNA expression-based stemness index (mRNAsi) was significantly associated with the prognosis of BC (Fig. 1a)." (line 19).
Finding EV-10 reports something missing from Results, Stemness indices in BC, Fig. 1a; the referee looked in Results, Stemness indices in BC and Fig. 1a legend, Methods, Computation of stemness indices and Methods, Statistical analysis.
Finding EV-10 states the concern as follows. mRNAsi is the reported winner of five survival comparisons. The log-rank legend and the nominal 0.05 threshold in Methods leave unclear whether the association survives correction for this screening step.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-8, SK-5 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Results, Identification of stemness subtypes in BC, Fig. 2a–c, and Methods, Unsupervised consensus clustering, the manuscript reads "We then performed consensus clustering based on the 189 mRNAsi-related genes (Supplementary Data 2)." (line 23).
Finding EV-8 states the concern as follows. The Methods define clustering inputs as enrichment scores for 29 immune signatures and 218 DEGs, which the Results describe as found after the two subtypes were formed. The two accounts cannot establish whether immune information helped define the groups later reported to differ in immunity.

### 4. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-9 and SK-6, written by two simulated referees (evidence-statistics and skeptic; group G4).
In Results, Identification of stemness subtypes in BC, Fig. 2b, and Methods, Unsupervised consensus clustering, the manuscript reads "The most optimized classification was obtained when k = 2 (Fig. 2a–c), based on [...] the area under the CDF curve for different values of k (Supplementary Fig. 1)." (line 23).
Finding EV-9 states the concern as follows. If survival helped choose k as stated here, the log-rank test on the same patients is conditioned on a favorable choice. The Methods put the survival analysis after selection using clustering diagnostics, so the role of survival in model selection is unresolved.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-12, written by one simulated referee (evidence-statistics; group G5).
In Results, Stemness subtypes with distinct genomic and TIME patterns, Fig. 3c–f, the manuscript reads "TP53 was the most frequently mutated gene in subtype 1 (54%), with a [...] mutation frequency in subtype 2 compared to subtype 1 (p = 0.045) (Fig. 3c)." (line 29).
Finding EV-12 reports something missing from Results, Stemness subtypes with distinct genomic and TIME patterns, Fig. 3c–f; the referee looked in Results, Stemness subtypes with distinct genomic and TIME patterns and Fig. 3 legend, Methods, Data acquisition and processing and Methods, Statistical analysis.
Finding EV-12 states the concern as follows. The nominal TP53 p-value is close to the stated threshold, and the paragraph reports comparisons for many genes without defining the tested family or giving adjusted results. With even two tests a Bonferroni-adjusted TP53 p-value would be 0.09.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-31, written by one simulated referee (evidence-statistics; group G6).
In Results, Development and validation of the SRPI, and Methods, Construction of SRPI, the manuscript reads "To address the collinearity effect among DEGs, genes were removed if the Pearman correlation coefficient was greater than 0.85 between any two genes." (line 35).
Finding EV-31 states the concern as follows. The Results do not define the correlation statistic and describe a positive threshold, whereas Methods describe an absolute threshold. Neither gives a rule for choosing which gene to keep when a pair passes the filter, so the reduction to 22 candidates cannot be reproduced.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-1, written by one simulated referee (skeptic; group G7).
In Results, Development and validation of the SRPI, paragraphs 1–2 and Fig. 4c–d legend, the manuscript reads "Subsequently, 268 samples from the BLCA dataset were randomly selected at a ratio of 3:2 as the training set." (line 35).
Finding SK-1 states the concern as follows. The reported sequence puts subtype derivation and screening of 218 candidate genes before the BLCA split, and the Results say that survival informed the choice of cluster count. No test-exclusion audit is reported, so the internal test AUC may reflect feature selection informed by held-out patients and potentially their outcomes.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-32, written by one simulated referee (evidence-statistics; group G8).
In Results, Development and validation of the SRPI, and Methods, Construction of SRPI, the manuscript reads "Meanwhile, to reduce the false positive rate of the regression model and [...] genes with a Mean Decrease Gini greater than 1.5 (Supplementary Fig. 2d)." (line 35).
Finding EV-32 reports something missing from Results, Development and validation of the SRPI, and Methods, Construction of SRPI; the referee looked in Results, Development and validation of the SRPI, Methods, Construction of SRPI and Methods, Statistical analysis.
Finding EV-32 states the concern as follows. The importance cutoff and intersection with LASSO are presented as improving accuracy, but the rationale for 1.5 and evidence that the extra selection stage improves performance are absent. An importance cutoff alone cannot establish fewer false positives.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-3, EV-5, SK-3 and SK-4, written by two simulated referees (evidence-statistics and skeptic; group G9).
In Results, Development and validation of the SRPI, Fig. 4e–h and paragraph 2, the manuscript reads "Patients were classified into the low-risk group and the high-risk group based on the optimal cutoff value of 0.61078738." (line 37).
Finding EV-3 reports something missing from Results, Development and validation of the SRPI, Fig. 4e–h and paragraph 2; the referee looked in Results, Development and validation of the SRPI, Methods, Construction of SRPI and Methods, Prediction of immunotherapy response.
Finding EV-5 reports something missing from Results, Development and validation of the SRPI, Fig. 4c–h; the referee looked in Results, Stemness indices in BC, Results, Development and validation of the SRPI, Methods, Construction of SRPI and Methods, Statistical analysis.
Finding SK-3 reports something missing from Results, Development and validation of the SRPI, paragraph 2; the referee looked in Results, Development and validation of the SRPI, paragraphs 1–2 and Fig. 4 legend, Methods, Data acquisition and processing, Methods, Construction of SRPI, Methods, Prediction of immunotherapy response and Methods, Statistical analysis.
Finding SK-4 reports something missing from Results, Development and validation of the SRPI, paragraph 2; the referee looked in Results, Development and validation of the SRPI, paragraph 2 and Fig. 4 legend, Methods, Construction of SRPI, Methods, Statistical analysis and Discussion, paragraphs on clinical use and limitations.
Finding EV-3 states the concern as follows. The cutoff derivation and its use in each validation and treatment cohort are unspecified. Reoptimizing cutoffs against cohort outcomes would make survival separation optimistic and would evaluate different rules across cohorts.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-1, written by one simulated referee (evidence-statistics; group G10).
In Results, Development and validation of the SRPI, paragraphs 1–2 and Fig. 4c–d, the manuscript reads "The SRPI still displayed reliable predictive ability for 1-year, 3-year, and 5-year OS rates in the internal testing set (Fig. 4c, d)." (line 37).
Finding EV-1 states the concern as follows. The described order puts subtype discovery, differential expression and correlation filtering before the BLCA split. Since the clustering solution was selected partly using survival curves, internal-test outcomes could have influenced the upstream feature set.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G11).
In Results, Development and validation of the SRPI, Fig. 4e–h, the manuscript reads "**Furthermore, the performance and robust prognostic value of the SRPI was also validated in two independent testing sets** (GSE31684: HR, 2.79 (95% CI, [...]" (line 37).
Finding FP-2 reports something missing from Results, Development and validation of the SRPI, Fig. 4e–h; the referee looked in Results, Development and validation of the SRPI and Fig. 4 legend, Results, Correlation between the SRPI and BC molecular subtypes, Methods, Construction of SRPI and Methods, Statistical analysis.
Finding FP-2 states the concern as follows. The external results quoted in the text establish risk-group survival separation. The reported multivariable association with age and clinical stage does not establish that the score improves prediction over those variables in a new cohort.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-35, written by one simulated referee (evidence-statistics; group G12).
In Results, Correlation between the SRPI and immune profiles, Fig. 5a–b, the manuscript reads "Firstly, high-risk patients had lower TMB and TNB compared to low-risk patients [...] that patients in the high-risk group may exhibit worse responses to ICIs^[25]^." (line 45).
Finding EV-35 reports something missing from Results, Correlation between the SRPI and immune profiles, Fig. 5a–b; the referee looked in Results, Correlation between the SRPI and BC molecular subtypes, Results, Correlation between the SRPI and immune profiles and Fig. 5a–b legend, Methods, Data acquisition and processing and Methods, Statistical analysis.
Finding EV-35 states the concern as follows. The Wilcoxon comparisons do not account for the differences in molecular subtype and tumor purity reported for the risk groups. Different mutation-detection sensitivity or subtype composition could produce the TMB and TNB pattern used to support the ICI interpretation.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-14, written by one simulated referee (evidence-statistics; group G13).
In Methods, Analysis of TIME and immune infiltration, and Results, Supplementary Fig. 7e–f, the manuscript reads "**Fourthly, we applied six algorithms (CIBERSORT, TIMER, quanTIseq, xCELL, mMCP, TIP) to quantify immune-infiltration cells** and found that the high-risk group [...]" (line 45).
Finding EV-14 states the concern as follows. The Methods list EPIC where the Results list TIP and do not give the mode or output type used for each method. Relative fractions and abundance scores carry different interpretations, making the reported six-way corroboration difficult to reproduce.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-13, written by one simulated referee (evidence-statistics; group G14).
In Results, Stemness subtypes with distinct genomic and TIME patterns, Fig. 3g–h, and Correlation between the SRPI and immune profiles, Fig. 5c–d and Supplementary Fig. 7, the manuscript reads "The risk score of SRPI was negatively correlated with the infiltrated CD8+ T cells based on the six algorithms (Supplementary Fig. 7f)." (line 45).
Finding EV-13 reports something missing from Results, Stemness subtypes with distinct genomic and TIME patterns, Fig. 3g–h, and Correlation between the SRPI and immune profiles, Fig. 5c–d and Supplementary Fig. 7; the referee looked in Results, Stemness subtypes with distinct genomic and TIME patterns, Results, Correlation between the SRPI and BC molecular subtypes, Results, Correlation between the SRPI and immune profiles, Methods, Analysis of TIME and immune infiltration and Methods, Statistical analysis.
Finding EV-13 states the concern as follows. Both the score and deconvolution use bulk expression, and the risk groups differ in tumor purity and molecular subtype. Shared expression inputs or sample composition can generate concordance across methods without demonstrating the claimed differences in immune infiltration or intrinsic immunogenicity.

### 15. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-36, written by one simulated referee (evidence-statistics; group G15).
In Results, Correlation between the SRPI and immune profiles, Supplementary Figs. 5k–l and 6, the manuscript reads "In addition, the proportion of predicted immunotherapy responders in IMvigor210 [...] l). These results were further validated in BLCA cohort (Supplementary Fig. 6)." (line 45).
Finding EV-36 states the concern as follows. SRPI and TIDE are computed from bulk expression in both cohorts, so shared expression signals can reproduce the association in BLCA without validating observed response there.

### 16. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-16, written by one simulated referee (evidence-statistics; group G16).
In Results, Correlation between the SRPI and immune profiles, Fig. 5e and 5g, the manuscript reads "The SRPI was found to have predictive value for ICIs, with the low-risk group included more patients who achieved CR or PR after treatment of ICIs (Fig. 5e, g)." (line 45).
Finding EV-16 reports something missing from Results, Correlation between the SRPI and immune profiles, Fig. 5e and 5g; the referee looked in Results, Correlation between the SRPI and BC molecular subtypes, Results, Correlation between the SRPI and immune profiles and Fig. 5 legend, Methods, Prediction of immunotherapy response and Methods, Statistical analysis.
Finding EV-16 states the concern as follows. The Fisher comparisons are unadjusted. Because SRPI tracks molecular and immune subtype, response imbalances could reflect case mix or established response correlates instead of additional information from SRPI.

### 17. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-18, written by one simulated referee (skeptic; group G17).
In Results, Correlation between the SRPI and immune profiles, paragraph 1 and Fig. 5c–d, the manuscript reads "Taken together, these results implied that **the SRPI may determine a specific immune profile and could help select the right patients for immunotherapy.**" (line 45).
Finding SK-18 states the concern as follows. The score includes immune-associated transcripts such as CXCL9 and CXCL13 and uses the same bulk expression data as the deconvolution and TIDE algorithms, so agreement could reflect leukocyte abundance or overlapping features. The supplied text reports multiple algorithms and ESTIMATE scores but no independent check that separates this explanation from a tumor stemness association.

### 18. A major concern raised by 3 of 3 simulated referees

It comes from findings SK-9, EV-17 and FP-12, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G18).
In Results, Correlation between the SRPI and immune profiles, Fig. 5f and 5h–i legend, the manuscript reads "Kaplan–Meier curve for overall survival (h) and progression-free survival (i) of the low-risk group and high-risk group in IMvigor210 cohort (Log-rank test)." (line 45).
Finding SK-9 states the concern as follows. The legend already attributes an OS curve to IMvigor210 in panel f, and panel g switches to GSE176307 before panels h and i are attributed to IMvigor210 again. Cohort identity for the second OS comparison and the PFS comparison is unclear from the supplied text, so the apparent evidence across two cohorts could include repeated results from one.

### 19. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-18, SK-10 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G19).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 5j–l, the manuscript reads "Sensitivity analysis revealed that the high-risk group was less sensitive to [...] used chemotherapeutic agents, FGFR inhibitors, and EGFR inhibitors (Fig. 5j–l)." (line 49).
Finding EV-18 states the concern as follows. These comparisons use inferred sensitivity from cell-line-trained models. No corresponding observed treatment responses in the bladder cancer patients are presented, so the analyses cannot establish that the group is clinically resistant.

### 20. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-20, written by one simulated referee (evidence-statistics; group G20).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 6b–h, the manuscript reads "Then, we used Spearman correlation analysis between AUC value and risk score of [...] coefficient (R < −0.15 for CTRP and PRISM, or R < −0.25 for GDSC) (Fig. 6b)." (line 49).
Finding EV-20 states the concern as follows. The two filters select on related summaries of the same expression-derived predictions over hundreds of drugs per database. Database-specific cutoffs, with no rationale or stability analysis, leave unclear whether dasatinib's intersection is robust or typical of selection in a noisy screen.

### 21. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-21, written by one simulated referee (evidence-statistics; group G21).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 6i–k, the manuscript reads "A higher fold change value and a more significant correlation with OS indicated a greater potential for the candidate agent in BC treatment." (line 51).
Finding EV-21 states the concern as follows. A target's tumor-versus-normal expression and association with overall survival do not measure dependency on that target or therapeutic response. These criteria cannot establish a clinical ranking of the candidates.

### 22. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-12, written by one simulated referee (skeptic; group G22).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Figs. 6c–k, the manuscript reads "[...] high-risk BC patients due to the following reasons: (1) **It was screened from all three datasets**; (2) The target gene of dasatinib was upregulated in BC [...]" (line 51).
Finding SK-12 reports something missing from Results, Identification of potential therapeutic agents for high-risk BC patients, Figs. 6c–k; the referee looked in Results, Identification of potential therapeutic agents for high-risk BC patients, screening paragraphs and Fig. 6 legend, Methods, Data acquisition and processing and Methods, Drug sensitivity analysis.
Finding SK-12 states the concern as follows. Convergence across three screens could reflect shared cell-line identities or lineage composition in the training data and reuse of the same tumor expression inputs to derive and compare imputed drug response. The article reports removing duplicate and blank data, but gives no cross-resource cell-line overlap or identifier-match audit, or test of whether the result persists within bladder lineage.

### 23. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-10, written by one simulated referee (practitioner; group G23).
In Fig. 7a–j and Discussion, dasatinib rationale, the manuscript reads "Src, the target of dasatinib, is highly expressed in bladder urothelium and is upregulated in BC tissues (Fig. 7a–e)." (line 53).
Finding FP-10 reports something missing from Fig. 7a–j and Discussion, dasatinib rationale; the referee looked in Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7 legend, panels a–j, Methods, BC cell lines and cell viability assay, Methods, Colony forming assay, Methods, Apoptosis assay and Methods, Animal experiments.
Finding FP-10 states the concern as follows. Total Src RNA or protein abundance does not establish kinase activity or target dependence. Dasatinib inhibits multiple kinases, and the reported growth endpoints do not establish that the differential effects are attributable to SFK inhibition.

### 24. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-22 and SK-14, written by two simulated referees (evidence-statistics and skeptic; group G24).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7b and 7d, the manuscript reads "Notably, BC tissues had the highest expression of Src across 33 types of [...] a higher likelihood of benefitting from dasatinib for BC patients in Asia." (line 53).
Finding EV-22 states the concern as follows. The group comparison measures bulk SRC expression, with no dasatinib outcomes by group. The result cannot show greater benefit or establish that a recorded race category represents patients treated in Asia.

### 25. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-33, written by one simulated referee (evidence-statistics; group G25).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7f–g, the manuscript reads "Then, dasatinib was experimentally shown to have a potent anti-cancer effect for BC, and 5637 cells were most sensitive to dasatinib treatment (Fig. 7f)." (line 53).
Finding EV-33 reports something missing from Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7f–g; the referee looked in Results, Fig. 7f–g and citing paragraph, Methods, BC cell lines and cell viability assay and Supplementary Data 8 (cited, unavailable in workspace).
Finding EV-33 states the concern as follows. The viability result identifies 5637 as the most sensitive line, but the Results only identify the SRPI groups of RT4 and T24 in prose. The evidence as described does not establish whether the best responder or other sensitive lines follow the proposed SRPI pattern.

### 26. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G26).
In Results, Identification of potential therapeutic agents, neoadjuvant trial statement, the manuscript reads "**Recently, a phase II trial demonstrated the safety and effectiveness of dasatinib in the neoadjuvant therapy of muscle-invasive BC (MIBC)**^[30]^." (line 53).
Finding FP-11 states the concern as follows. The paper uses this trial to prioritize dasatinib but supplies no bladder cancer efficacy endpoint, observed effect, comparator, or precision. The cited phase II trial is outside the supplied literature search, so the result and the meaning of effectiveness are unverified here.

### 27. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-23, written by one simulated referee (evidence-statistics; group G27).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7g–j, the manuscript reads "According to the results, we selected RT4 as the low-risk group, and T24 as the high-risk group (Fig. 7g)." (line 53).
Finding EV-23 states the concern as follows. SRPI group is completely confounded with cell-line identity in the functional comparisons. More wells or mice from these lines can improve estimates for RT4 and T24 but cannot determine whether high-SRPI tumors generally respond better.

### 28. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-24 and FP-7, written by two simulated referees (evidence-statistics and practitioner; group G28).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7h–j, the manuscript reads "The inhibitory effect of dasatinib on high-risk cells was more significant than that on low-risk cells (Fig. 7h–j)." (line 53).
Finding EV-24 reports something missing from Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7h–j; the referee looked in Results, Fig. 7h–j legend, Methods, Colony forming assay, Methods, Apoptosis assay, Methods, Animal experiments and Methods, Statistical analysis.
Finding EV-24 states the concern as follows. The stated tests do not show whether the treatment effect itself differs between T24 and RT4. A smaller p-value in one line can reflect precision or baseline growth rather than a larger effect.

### 29. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-29, written by one simulated referee (evidence-statistics; group G29).
In Results, Fig. 7g, and Methods, BC cell lines and cell viability assay, the manuscript reads "g BC cell lines were assigned to the low-risk group and high-risk group based on the transcriptome data from four independent datasets." (line 53).
Finding EV-29 reports something missing from Results, Fig. 7g, and Methods, BC cell lines and cell viability assay; the referee looked in Results, Identification of potential therapeutic agents for high-risk BC patients, Methods, Data acquisition and processing, Methods, BC cell lines and cell viability assay and Supplementary Data 7 and 8 (cited, unavailable in workspace).
Finding EV-29 states the concern as follows. The four cell-line transcriptome datasets and the rule for resolving inconsistent scores across datasets are not specified in the supplied text. Results point to Supplementary Data 8, whereas Methods point to Supplementary Data 7, so the provenance of the experimental risk assignments is uncertain.

### 30. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-27 and FP-14, written by two simulated referees (evidence-statistics and practitioner; group G30).
In Results, Fig. 7f and 7h–i, and Methods, cell assay sections, the manuscript reads "h Colony formation assay for T24 and RT4 cells treated with 10 μM of dasatinib for 48 h (Kruskal–Wallis test, p < 0.001)." (line 53).
Finding EV-27 reports something missing from Results, Fig. 7f and 7h–i, and Methods, cell assay sections; the referee looked in Results, Fig. 7f and 7h–i legends, Methods, BC cell lines and cell viability assay, Methods, Colony forming assay, Methods, Apoptosis assay and Methods, Statistical analysis.
Finding EV-27 states the concern as follows. The independent culture runs and technical wells are not distinguished for the functional assays. If wells from one run were treated as independent, the reported tests and the rank of cell-line sensitivities can overstate precision.

### 31. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-25, written by one simulated referee (evidence-statistics; group G31).
In Methods, Animal experiments and Results, Fig. 7j, the manuscript reads "j T24 and RT4 cell-derived xenograft model, and mice were treated with dasatinib (30 mg/kg/day) or vehicle." (line 53).
Finding EV-25 reports something missing from Methods, Animal experiments and Results, Fig. 7j; the referee looked in Methods, Animal experiments, Methods, Statistical analysis and Results, Fig. 7j legend.
Finding EV-25 states the concern as follows. The mouse-level allocation, counts and analysis of weekly tumor volumes are unspecified. Baseline imbalances or treating repeated measurements as independent could distort the growth effect and its precision.

### 32. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-11, SK-7 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G32).
In Results, Identification of stemness subtypes in BC, Fig. 2b and 2d, and Discussion, the manuscript reads "These two subtypes also had distinct intrinsic tumor immunogenicity and genomic alterations, resulting in different survival outcomes." (line 59).
Finding EV-11 reports something missing from Results, Identification of stemness subtypes in BC, Fig. 2b and 2d, and Discussion; the referee looked in Results, Identification of stemness subtypes in BC, Results, Development and validation of the SRPI, Methods, Statistical analysis and Discussion.
Finding EV-11 states the concern as follows. Subtype 1 is enriched for later stage and higher grade, which can account for an unadjusted survival difference. The reported multivariable Cox analysis is for SRPI and does not establish a subtype association independent of case mix or a causal role for the molecular differences.

### 33. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-15, SK-8 and FP-1, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G33).
In Results, Correlation between the SRPI and immune profiles, Fig. 5e–i, and Discussion, the manuscript reads "These results suggest that high-risk patients are less likely to benefit from [...] rates (CR/PR) in two BC cohorts receiving ICIs (IMvigor210 and GSE176307)." (line 61).
Finding EV-15 states the concern as follows. Both ICI cohorts contain treated patients only. Associations with observed response or survival within treated cohorts do not show whether the benefit of ICIs relative to an alternative differs by SRPI.

### 34. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-6 and SK-17, written by two simulated referees (evidence-statistics and skeptic; group G34).
In Discussion, paragraph on the nine hub genes, the manuscript reads "Hence, the SRPI is clinically applicable and can be used as biomarkers for predicting prognosis and drug response." (line 65).
Finding EV-6 reports something missing from Discussion, paragraph on the nine hub genes; the referee looked in Results, Development and validation of the SRPI, Methods, Construction of SRPI, Methods, Statistical analysis and Discussion.
Finding EV-6 states the concern as follows. Hazard ratios and discrimination do not establish whether the SRPI can provide accurate absolute survival probabilities for individual patients or support a clinical decision at its proposed cutoff.

### 35. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-4 and FP-3, written by two simulated referees (evidence-statistics and practitioner; group G35).
In Methods, Data acquisition and processing and Results, Fig. 4e–h, the manuscript reads "[...] **the TPM values of RNA-Seq and robust multichip analysis (RMA) values of microarray were log2 transformed and normalized using the “limma” package in R.**" (line 77).
Finding EV-4 reports something missing from Methods, Data acquisition and processing and Results, Fig. 4e–h; the referee looked in Methods, Data acquisition and processing, Methods, Construction of SRPI, Results, Development and validation of the SRPI and Supplementary Data 4 (cited, unavailable in workspace).
Finding FP-3 reports something missing from Methods, Data acquisition and processing and Construction of SRPI; the referee looked in Methods, Data acquisition and processing, Methods, Construction of SRPI, Results, Development and validation of the SRPI and Methods, Prediction of immunotherapy response.
Finding EV-4 states the concern as follows. The cross-platform transformation is underspecified. Different probe-to-gene mappings or cohort-dependent normalization can change the scale of the weighted score and which patients cross a common cutoff.

### 36. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-15, written by one simulated referee (practitioner; group G36).
In Methods, Drug sensitivity analysis, and Results, Fig. 6c–h, the manuscript reads "**Gene expression data and their corresponding drug IC50 values for cancer cell lines were collected** from the Genomics of Drug Sensitivity in Cancer (GDSC2 [...]" (line 77).
Finding FP-15 reports something missing from Methods, Drug sensitivity analysis, and Results, Fig. 6c–h; the referee looked in Methods, Data acquisition and processing, Methods, Drug sensitivity analysis, Results, Identification of potential therapeutic agents for high-risk BC patients and Fig. 6 legend.
Finding FP-15 states the concern as follows. The workflow introduces IC50 as the collected response label and then screens predictions reported as dose–response AUC. The description does not identify the actual training endpoint per dataset or how the fits were transferred to bladder tumors, so the apparent agreement across screens cannot be reconstructed.

### 37. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-30, written by one simulated referee (evidence-statistics; group G37).
In Methods, Computation of stemness indices, the manuscript reads "The stemness signature was identified using the one-class logistic regression (OCLR) machine-learning algorithm^[34]^." (line 81).
Finding EV-30 reports something missing from Methods, Computation of stemness indices; the referee looked in Abstract, Methods, Data acquisition and processing, Methods, Computation of stemness indices and Methods, Differential expression analysis.
Finding EV-30 states the concern as follows. The text does not say whether OCLR weights were imported or fitted for this study, or identify the samples or reference weights used for the fit. It also leaves unclear which sample set determines the 0–1 scaling, so the input index for downstream discovery cannot be rebuilt from the stated steps.

### 38. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-7, written by one simulated referee (evidence-statistics; group G38).
In Methods, Data acquisition and processing and Construction of SRPI, the manuscript reads "In the BLCA dataset, we randomly selected 268 samples at a ratio of 3:2 to serve as the training set." (line 93).
Finding EV-7 states the concern as follows. Subtracting the stated 165 and 93 validation cases from the stated total of 661 leaves 403 BLCA cases, of whom 268 would be about 66.5%, rather than 60%. The internal test population and denominators therefore cannot be reconstructed from the stated counts.

### 39. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-2, SK-2 and FP-13, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G39).
In Methods, Construction of SRPI, paragraph 1, the manuscript reads "[...] with an absolute correlation of 0.85, we selected a total of 22 DEGs as an input variables, and **the status of stemness subtypes was chosen as the outcome.**" (line 93).
Finding EV-2 states the concern as follows. The only explicitly named development outcome is subtype membership. The Results describe prognostic gene selection, but the outcomes for the individual selection stages and the final LASSO fit are unclear, so the reader cannot tell whether the coefficients estimate subtype membership or survival risk.

### 40. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-19, written by one simulated referee (evidence-statistics; group G40).
In Methods, Drug sensitivity analysis and Results, Fig. 5j–l and Fig. 6c–h, the manuscript reads "“**pRRophetic” R package was used to predict the drug sensitivity of each sample.**" (line 115).
Finding EV-19 reports something missing from Methods, Drug sensitivity analysis and Results, Fig. 5j–l and Fig. 6c–h; the referee looked in Methods, Data acquisition and processing, Methods, Drug sensitivity analysis and Results, Fig. 5j–l and Fig. 6c–h legends.
Finding EV-19 states the concern as follows. The text starts from cell-line IC50 values, defines AUC as the screening endpoint, and labels the Fig. 5 estimates IC50. It does not map each dataset and panel to the response actually fitted and transformed, so the group comparisons and screen cannot be reconstructed.

### 41. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-26 and FP-8, written by two simulated referees (evidence-statistics and practitioner; group G41).
In Results, Fig. 7h and Methods, Colony forming assay, the manuscript reads "Phosphate-buffered saline was used as a control." (line 127).
Finding EV-26 reports something missing from Results, Fig. 7h and Methods, Colony forming assay; the referee looked in Methods, BC cell lines and cell viability assay, Methods, Colony forming assay and Results, Fig. 7h legend.
Finding EV-26 states the concern as follows. The dasatinib solvent and final vehicle concentration are unspecified. If the treatment contains a different vehicle, differences in clonogenic growth cannot be attributed to dasatinib alone.

### 42. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-13, written by one simulated referee (skeptic; group G42).
In Methods, Animal experiments, and Results, Fig. 7j legend, the manuscript reads "Once the tumors were palpable (volume about 80 mm^3^), mice were treated with dasatinib (30 mg/kg/day) or vehicle by oral gavage." (line 135).
Finding SK-13 reports something missing from Methods, Animal experiments, and Results, Fig. 7j legend; the referee looked in Methods, Animal experiments, Methods, Statistical analysis, Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7j legend and Discussion, limitations paragraph.
Finding SK-13 states the concern as follows. The xenograft experiment reports a vehicle arm and an approximate starting size but gives no within-line allocation method or balance at treatment initiation. An imbalance in starting tumor burden or time to engraftment could account for apparent differences in growth under drug.

### 43. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-15, written by one simulated referee (skeptic; group G43).
In Introduction, final paragraph, and Discussion, paragraph 1, the manuscript reads "We also constructed a novel stemness-related prognostic index (SRPI) that was highly prognostic in multiple cohorts." (line 13).
Finding SK-15 states the concern as follows. The word “novel” leaves the unit of novelty unclear, whether it is the fitted nine-gene score, the modeling method or stemness-based bladder cancer prognostication. The Discussion credits Malta et al. (reference 34) with the upstream OCLR-based stemness indices, while the supplied sources leave any broader priority claim unverified.

### 44. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-34, written by one simulated referee (evidence-statistics; group G44).
In Results, Correlation between the SRPI and BC molecular subtypes, Supplementary Fig. 3g, the manuscript reads "Overall, we found the SRPI had a good classification ability comparable to the established classification systems (Supplementary Fig. 3g)." (line 41).
Finding EV-34 reports something missing from Results, Correlation between the SRPI and BC molecular subtypes, Supplementary Fig. 3g; the referee looked in Results, Correlation between the SRPI and BC molecular subtypes, Methods, Prediction of molecular subtypes of BC and Supplementary Fig. 3g (cited, unavailable in workspace).
Finding EV-34 states the concern as follows. The preceding comparisons show enrichment of molecular labels within the risk groups. The text defines no classification target or performance measure, so it is unclear what was comparable and whether the same samples and task were used.

### 45. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-28 and FP-9, written by two simulated referees (evidence-statistics and practitioner; group G45).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7i, the manuscript reads "Treatment with dasatinib significantly inhibited the growth of BC cell lines but did not affect cell apoptosis." (line 53).
Finding EV-28 states the concern as follows. The apoptosis panel is labeled nonsignificant, which leaves open effects that the experiment could not detect at the tested dose and time. The text interprets a null test as absence of an effect.

## Not yet findings

Each of these needs a verbatim quote, the missing fields or a checked identifier before it can go further. None has been dropped.

- **SK-11**, raised by a simulated referee (skeptic), failed. It quotes "Experimental evidence that dasatinib can be used to treat BC patients in SRPI high-risk group." from Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7 title and panels f–j. The quote does not occur word for word in paper.md.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 6 criteria; 6 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **FP-15**, raised by a simulated referee (practitioner), reads "The workflow introduces IC50 as the collected response label and then screens predictions reported as dose–response AUC. The description does not identify the [...]" The quote occurs 2 times in paper.md, so the section named in the finding decides which passage is meant (the first is at line 77).

## Prior work named in findings

- **SK-15** names Malta et al., reference 34 in the manuscript, multi-platform OCLR stemness indices, with no identifier. Its identity is not confirmed, because it has no identifier.
- **FP-1** names Novacescu et al., Predictors of Benefit from Immune Checkpoint Inhibitors in Urothelial Carcinoma of the Bladder, 2026, https://doi.org/10.3390/cancers18213581. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-6** names Pezzicoli et al., Genomic Profiling and Molecular Characterisation of Metastatic Urothelial Carcinoma, 2024, https://doi.org/10.3390/medicina60040585. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-9** names Ho et al., Dasatinib induces apoptosis and autophagy by suppressing the PI3K/Akt/mTOR pathway in bladder cancer cells, 2024, https://doi.org/10.4111/icu.20240250. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-11** names Phase II neoadjuvant dasatinib study in muscle-invasive bladder cancer, manuscript reference 30, with no identifier. Its identity is not confirmed, because it has no identifier.
- **FP-14** names Sprycel (dasatinib) US prescribing information, section 12.3 Pharmacokinetics, with no identifier. Its identity is not confirmed, because it has no identifier.
