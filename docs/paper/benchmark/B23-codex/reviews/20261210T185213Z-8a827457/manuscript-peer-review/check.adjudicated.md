# Finding check: paper.md

This check read 70 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 70 of them quote the manuscript word for word and give every required field, so they go on to the report. The 70 findings that passed fall into 26 groups that share text, a group label or a near-identical concern. Of 15 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for npj Precision Oncology: major revision. The survival associations warrant a revised Article if the authors reconstruct a locked evaluation, establish what the score adds to simple clinical predictors, and bring the clinical claims into line with the retrospective and preclinical evidence. The treated cohorts and RT4/T24 experiments do not establish that treatment effects vary with SRPI. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-15, EV-18, EV-23 and EV-24. Of those, adjudication narrowed EV-1, EV-2, EV-3, EV-15, EV-18 and EV-23: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for npj Precision Oncology: reject. The Article centers on using tumor differences to guide prognosis and treatment, yet independent performance of the fixed score and its added value over clinical predictors remain unclear. The ICI analyses lack a treatment comparison, and the dasatinib experiments confound risk group with cell-line identity, leaving the central treatment-selection claim unsupported. It rests on SK-1, SK-3, SK-4, SK-8 and SK-11. Of those, adjudication narrowed SK-1, SK-3, SK-8 and SK-11: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for npj Precision Oncology: major revision. The prognostic analysis could support a precision oncology Article if the score can be reproduced and its contribution beyond clinical factors can be established. The checkpoint inhibitor and dasatinib results warrant narrower claims unless the authors can establish differential treatment benefit and score-specific drug sensitivity. It rests on FP-1, FP-2, FP-3, FP-7, FP-13 and FP-14. Of those, adjudication narrowed FP-1, FP-2, FP-3, FP-7, FP-13 and FP-14: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-2, EV-3, EV-4, EV-5, EV-6, SK-2, SK-3, SK-4, SK-16, SK-17, FP-2, FP-3 and FP-13, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G1).
In Introduction, opening and final paragraphs, the manuscript reads "**With the increasing use of ICIs in BC, it is becoming imperative to understand why some tumors are not responsive to ICIs**^[3]^." (line 9).
In Results, Development and validation of the SRPI, Fig. 4e–h and paragraph 2, the manuscript reads "Patients were classified into the low-risk group and the high-risk group based on the optimal cutoff value of 0.61078738." (line 37).
In Discussion, paragraph on the nine hub genes, the manuscript reads "Hence, the SRPI is clinically applicable and can be used as biomarkers for predicting prognosis and drug response." (line 65).
In Methods, Data acquisition and processing and Results, Fig. 4e–h, the manuscript reads "[...] **the TPM values of RNA-Seq and robust multichip analysis (RMA) values of microarray were log2 transformed and normalized using the “limma” package in R.**" (line 77).
In Methods, Construction of SRPI, paragraph 1, the manuscript reads "[...] with an absolute correlation of 0.85, we selected a total of 22 DEGs as an input variables, and **the status of stemness subtypes was chosen as the outcome.**" (line 93).
Finding EV-3 reports something missing from Results, Development and validation of the SRPI, Fig. 4e–h and paragraph 2; the referee looked in Results, Development and validation of the SRPI, Methods, Construction of SRPI and Methods, Prediction of immunotherapy response.
Finding EV-4 reports something missing from Methods, Data acquisition and processing and Results, Fig. 4e–h; the referee looked in Methods, Data acquisition and processing, Methods, Construction of SRPI, Results, Development and validation of the SRPI and Supplementary Data 4 (cited, unavailable in workspace).
Finding EV-5 reports something missing from Results, Development and validation of the SRPI, Fig. 4c–h; the referee looked in Results, Stemness indices in BC, Results, Development and validation of the SRPI, Methods, Construction of SRPI and Methods, Statistical analysis.
Finding EV-6 reports something missing from Discussion, paragraph on the nine hub genes; the referee looked in Results, Development and validation of the SRPI, Methods, Construction of SRPI, Methods, Statistical analysis and Discussion.
Finding SK-3 reports something missing from Results, Development and validation of the SRPI, paragraph 2; the referee looked in Results, Development and validation of the SRPI, paragraphs 1–2 and Fig. 4 legend, Methods, Data acquisition and processing, Methods, Construction of SRPI, Methods, Prediction of immunotherapy response and Methods, Statistical analysis.
Finding SK-4 reports something missing from Results, Development and validation of the SRPI, paragraph 2; the referee looked in Results, Development and validation of the SRPI, paragraph 2 and Fig. 4 legend, Methods, Construction of SRPI, Methods, Statistical analysis and Discussion, paragraphs on clinical use and limitations.
Finding SK-16 reports something missing from Introduction, opening and final paragraphs; the referee looked in Title and Abstract, Introduction, all three paragraphs and Discussion, closing summary.
Finding FP-2 reports something missing from Results, Development and validation of the SRPI, Fig. 4e–h; the referee looked in Results, Development and validation of the SRPI and Fig. 4 legend, Results, Correlation between the SRPI and BC molecular subtypes, Methods, Construction of SRPI and Methods, Statistical analysis.
Finding FP-3 reports something missing from Methods, Data acquisition and processing and Construction of SRPI; the referee looked in Methods, Data acquisition and processing, Methods, Construction of SRPI, Results, Development and validation of the SRPI and Methods, Prediction of immunotherapy response.
Finding EV-2 states the concern as follows. Which outcome and model family were used at each selection stage and in the final LASSO fit, and how were survival times and censoring used, if at all?
The defence pass verdict is confirmed for EV-2, EV-3, EV-4, EV-5, EV-6, SK-2, SK-3, SK-4, SK-16, SK-17, FP-2, FP-3 and FP-13.
As proposed, it needs new work from the authors or is an ethics, consent or privacy question for manuscript-policy-fit, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from findings EV-10 and EV-12, written by one simulated referee (evidence-statistics; group G2).
In Results, Stemness indices in BC, Fig. 1a, the manuscript reads "Of the five stemness indices, the mRNA expression-based stemness index (mRNAsi) was significantly associated with the prognosis of BC (Fig. 1a)." (line 19).
In Results, Stemness subtypes with distinct genomic and TIME patterns, Fig. 3c–f, the manuscript reads "TP53 was the most frequently mutated gene in subtype 1 (54%), with a [...] mutation frequency in subtype 2 compared to subtype 1 (p = 0.045) (Fig. 3c)." (line 29).
Finding EV-10 reports something missing from Results, Stemness indices in BC, Fig. 1a; the referee looked in Results, Stemness indices in BC and Fig. 1a legend, Methods, Computation of stemness indices and Methods, Statistical analysis.
Finding EV-12 reports something missing from Results, Stemness subtypes with distinct genomic and TIME patterns, Fig. 3c–f; the referee looked in Results, Stemness subtypes with distinct genomic and TIME patterns and Fig. 3 legend, Methods, Data acquisition and processing and Methods, Statistical analysis.
Finding EV-10 states the concern as follows. mRNAsi is the reported winner of five survival comparisons. The log-rank legend and the nominal 0.05 threshold in Methods leave unclear whether the association survives correction for this screening step.
The defence pass verdict is confirmed for EV-10 and EV-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-8, SK-5 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Results, Identification of stemness subtypes in BC, Fig. 2a–c, and Methods, Unsupervised consensus clustering, the manuscript reads "We then performed consensus clustering based on the 189 mRNAsi-related genes (Supplementary Data 2)." (line 23).
Finding EV-8 states the concern as follows. Which features actually entered the clustering, what exact sequence and seed were used, and was immune separation assessed with measures independent of those inputs?
The defence pass verdict is confirmed for EV-8, SK-5 and FP-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 4. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-1, EV-9, SK-1 and SK-6, written by two simulated referees (evidence-statistics and skeptic; group G4).
In Results, Identification of stemness subtypes in BC, Fig. 2b, and Methods, Unsupervised consensus clustering, the manuscript reads "The most optimized classification was obtained when k = 2 (Fig. 2a–c), based on [...] the area under the CDF curve for different values of k (Supplementary Fig. 1)." (line 23).
In Results, Development and validation of the SRPI, paragraphs 1–2 and Fig. 4c–d legend, the manuscript reads "Subsequently, 268 samples from the BLCA dataset were randomly selected at a ratio of 3:2 as the training set." (line 35).
In Results, Development and validation of the SRPI, paragraphs 1–2 and Fig. 4c–d, the manuscript reads "The SRPI still displayed reliable predictive ability for 1-year, 3-year, and 5-year OS rates in the internal testing set (Fig. 4c, d)." (line 37).
Finding EV-1 states the concern as follows. Were internal-test cases excluded from all upstream data-dependent steps, including choice of index and survival-informed cluster count?
The defence pass verdict is confirmed for EV-1, EV-9, SK-1 and SK-6.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from findings EV-30, EV-31 and EV-32, written by one simulated referee (evidence-statistics; group G5).
In Results, Development and validation of the SRPI, and Methods, Construction of SRPI, the manuscript reads "To address the collinearity effect among DEGs, genes were removed if the Pearman correlation coefficient was greater than 0.85 between any two genes." (line 35).
In Methods, Computation of stemness indices, the manuscript reads "The stemness signature was identified using the one-class logistic regression (OCLR) machine-learning algorithm^[34]^." (line 81).
Finding EV-30 reports something missing from Methods, Computation of stemness indices; the referee looked in Abstract, Methods, Data acquisition and processing, Methods, Computation of stemness indices and Methods, Differential expression analysis.
Finding EV-32 reports something missing from Results, Development and validation of the SRPI, and Methods, Construction of SRPI; the referee looked in Results, Development and validation of the SRPI, Methods, Construction of SRPI and Methods, Statistical analysis.
Finding EV-30 states the concern as follows. Were the OCLR weights fitted or imported, what exact weights and matching genes were used, and which reference samples defined the 0–1 scaling?
The defence pass verdict is confirmed for EV-30 and EV-31 and downgraded for EV-32.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-11, EV-13, EV-35, SK-7, SK-18 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Results, Correlation between the SRPI and immune profiles, Fig. 5a–b, the manuscript reads "Firstly, high-risk patients had lower TMB and TNB compared to low-risk patients [...] that patients in the high-risk group may exhibit worse responses to ICIs^[25]^." (line 45).
In Results, Identification of stemness subtypes in BC, Fig. 2b and 2d, and Discussion, the manuscript reads "These two subtypes also had distinct intrinsic tumor immunogenicity and genomic alterations, resulting in different survival outcomes." (line 59).
Finding EV-11 reports something missing from Results, Identification of stemness subtypes in BC, Fig. 2b and 2d, and Discussion; the referee looked in Results, Identification of stemness subtypes in BC, Results, Development and validation of the SRPI, Methods, Statistical analysis and Discussion.
Finding EV-13 reports something missing from Results, Stemness subtypes with distinct genomic and TIME patterns, Fig. 3g–h, and Correlation between the SRPI and immune profiles, Fig. 5c–d and Supplementary Fig. 7; the referee looked in Results, Stemness subtypes with distinct genomic and TIME patterns, Results, Correlation between the SRPI and BC molecular subtypes, Results, Correlation between the SRPI and immune profiles, Methods, Analysis of TIME and immune infiltration and Methods, Statistical analysis.
Finding EV-35 reports something missing from Results, Correlation between the SRPI and immune profiles, Fig. 5a–b; the referee looked in Results, Correlation between the SRPI and BC molecular subtypes, Results, Correlation between the SRPI and immune profiles and Fig. 5a–b legend, Methods, Data acquisition and processing and Methods, Statistical analysis.
Finding EV-11 states the concern as follows. Does subtype predict survival after stage and grade adjustment, and can the observed molecular differences explain the survival separation?
The defence pass verdict is confirmed for EV-11, EV-13, EV-35, SK-7, SK-18 and FP-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-15, EV-16, SK-8 and FP-1, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G7).
In Results, Correlation between the SRPI and immune profiles, Fig. 5e and 5g, the manuscript reads "The SRPI was found to have predictive value for ICIs, with the low-risk group included more patients who achieved CR or PR after treatment of ICIs (Fig. 5e, g)." (line 45).
In Results, Correlation between the SRPI and immune profiles, Fig. 5e–i, and Discussion, the manuscript reads "These results suggest that high-risk patients are less likely to benefit from [...] rates (CR/PR) in two BC cohorts receiving ICIs (IMvigor210 and GSE176307)." (line 61).
Finding EV-16 reports something missing from Results, Correlation between the SRPI and immune profiles, Fig. 5e and 5g; the referee looked in Results, Correlation between the SRPI and BC molecular subtypes, Results, Correlation between the SRPI and immune profiles and Fig. 5 legend, Methods, Prediction of immunotherapy response and Methods, Statistical analysis.
Finding EV-15 states the concern as follows. Does SRPI modify the benefit of ICIs relative to an appropriate alternative treatment?
The defence pass verdict is confirmed for EV-15, EV-16, SK-8 and FP-1.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 8. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-18, SK-10 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G8).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 5j–l, the manuscript reads "Sensitivity analysis revealed that the high-risk group was less sensitive to [...] used chemotherapeutic agents, FGFR inhibitors, and EGFR inhibitors (Fig. 5j–l)." (line 49).
Finding EV-18 states the concern as follows. Are the model-estimated differences borne out by observed patient responses to the named drugs?
The defence pass verdict is confirmed for EV-18, SK-10 and FP-6.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-20 and SK-12, written by two simulated referees (evidence-statistics and skeptic; group G9).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 6b–h, the manuscript reads "Then, we used Spearman correlation analysis between AUC value and risk score of [...] coefficient (R < −0.15 for CTRP and PRISM, or R < −0.25 for GDSC) (Fig. 6b)." (line 49).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Figs. 6c–k, the manuscript reads "[...] high-risk BC patients due to the following reasons: (1) **It was screened from all three datasets**; (2) The target gene of dasatinib was upregulated in BC [...]" (line 51).
Finding SK-12 reports something missing from Results, Identification of potential therapeutic agents for high-risk BC patients, Figs. 6c–k; the referee looked in Results, Identification of potential therapeutic agents for high-risk BC patients, screening paragraphs and Fig. 6 legend, Methods, Data acquisition and processing and Methods, Drug sensitivity analysis.
Finding EV-20 states the concern as follows. The two filters select on related summaries of the same expression-derived predictions over hundreds of drugs per database. Database-specific cutoffs, with no rationale or stability analysis, leave unclear whether dasatinib's intersection is robust or typical of selection in a noisy screen.
The defence pass verdict is confirmed for EV-20 and SK-12.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-21 and FP-10, written by two simulated referees (evidence-statistics and practitioner; group G10).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 6i–k, the manuscript reads "A higher fold change value and a more significant correlation with OS indicated a greater potential for the candidate agent in BC treatment." (line 51).
In Fig. 7a–j and Discussion, dasatinib rationale, the manuscript reads "Src, the target of dasatinib, is highly expressed in bladder urothelium and is upregulated in BC tissues (Fig. 7a–e)." (line 53).
Finding FP-10 reports something missing from Fig. 7a–j and Discussion, dasatinib rationale; the referee looked in Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7 legend, panels a–j, Methods, BC cell lines and cell viability assay, Methods, Colony forming assay, Methods, Apoptosis assay and Methods, Animal experiments.
Finding EV-21 states the concern as follows. How do the candidates compare on observed therapeutic response or target dependence in the intended population?
The defence pass verdict is confirmed for EV-21 and FP-10.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 11. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-22 and SK-14, written by two simulated referees (evidence-statistics and skeptic; group G11).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7b and 7d, the manuscript reads "Notably, BC tissues had the highest expression of Src across 33 types of [...] a higher likelihood of benefitting from dasatinib for BC patients in Asia." (line 53).
Finding EV-22 states the concern as follows. The group comparison measures bulk SRC expression, with no dasatinib outcomes by group. The result cannot show greater benefit or establish that a recorded race category represents patients treated in Asia.
The defence pass verdict is confirmed for EV-22 and SK-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 12. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-23, EV-24, EV-33, SK-11 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G12).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7f–g, the manuscript reads "Then, dasatinib was experimentally shown to have a potent anti-cancer effect for BC, and 5637 cells were most sensitive to dasatinib treatment (Fig. 7f)." (line 53).
Finding EV-24 reports something missing from Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7h–j; the referee looked in Results, Fig. 7h–j legend, Methods, Colony forming assay, Methods, Apoptosis assay, Methods, Animal experiments and Methods, Statistical analysis.
Finding EV-33 reports something missing from Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7f–g; the referee looked in Results, Fig. 7f–g and citing paragraph, Methods, BC cell lines and cell viability assay and Supplementary Data 8 (cited, unavailable in workspace).
Finding EV-23 states the concern as follows. Does the dasatinib response generalize to independent models within each SRPI group, where group can be distinguished from line identity?
The defence pass verdict is confirmed for EV-23, EV-24, EV-33, SK-11 and FP-7.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-29, written by one simulated referee (evidence-statistics; group G13).
In Results, Fig. 7g, and Methods, BC cell lines and cell viability assay, the manuscript reads "g BC cell lines were assigned to the low-risk group and high-risk group based on the transcriptome data from four independent datasets." (line 53).
Finding EV-29 reports something missing from Results, Fig. 7g, and Methods, BC cell lines and cell viability assay; the referee looked in Results, Identification of potential therapeutic agents for high-risk BC patients, Methods, Data acquisition and processing, Methods, BC cell lines and cell viability assay and Supplementary Data 7 and 8 (cited, unavailable in workspace).
Finding EV-29 states the concern as follows. The four cell-line transcriptome datasets and the rule for resolving inconsistent scores across datasets are not specified in the supplied text. Results point to Supplementary Data 8, whereas Methods point to Supplementary Data 7, so the provenance of the experimental risk assignments is uncertain.
The defence pass verdict is confirmed for EV-29.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 14. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-27 and FP-14, written by two simulated referees (evidence-statistics and practitioner; group G14).
In Results, Fig. 7f and 7h–i, and Methods, cell assay sections, the manuscript reads "h Colony formation assay for T24 and RT4 cells treated with 10 μM of dasatinib for 48 h (Kruskal–Wallis test, p < 0.001)." (line 53).
Finding EV-27 reports something missing from Results, Fig. 7f and 7h–i, and Methods, cell assay sections; the referee looked in Results, Fig. 7f and 7h–i legends, Methods, BC cell lines and cell viability assay, Methods, Colony forming assay, Methods, Apoptosis assay and Methods, Statistical analysis.
Finding EV-27 states the concern as follows. The independent culture runs and technical wells are not distinguished for the functional assays. If wells from one run were treated as independent, the reported tests and the rank of cell-line sensitivities can overstate precision.
The defence pass verdict is confirmed for EV-27 and downgraded for FP-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 15. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-25 and SK-13, written by two simulated referees (evidence-statistics and skeptic; group G15).
In Methods, Animal experiments and Results, Fig. 7j, the manuscript reads "j T24 and RT4 cell-derived xenograft model, and mice were treated with dasatinib (30 mg/kg/day) or vehicle." (line 53).
In Methods, Animal experiments, and Results, Fig. 7j legend, the manuscript reads "Once the tumors were palpable (volume about 80 mm^3^), mice were treated with dasatinib (30 mg/kg/day) or vehicle by oral gavage." (line 135).
Finding EV-25 reports something missing from Methods, Animal experiments and Results, Fig. 7j; the referee looked in Methods, Animal experiments, Methods, Statistical analysis and Results, Fig. 7j legend.
Finding SK-13 reports something missing from Methods, Animal experiments, and Results, Fig. 7j legend; the referee looked in Methods, Animal experiments, Methods, Statistical analysis, Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7j legend and Discussion, limitations paragraph.
Finding EV-25 states the concern as follows. The mouse-level allocation, counts and analysis of weekly tumor volumes are unspecified. Baseline imbalances or treating repeated measurements as independent could distort the growth effect and its precision.
The defence pass verdict is confirmed for EV-25 and SK-13.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 16. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-19 and FP-15, written by two simulated referees (evidence-statistics and practitioner; group G16).
In Methods, Drug sensitivity analysis, and Results, Fig. 6c–h, the manuscript reads "**Gene expression data and their corresponding drug IC50 values for cancer cell lines were collected** from the Genomics of Drug Sensitivity in Cancer (GDSC2 [...]" (line 77).
In Methods, Drug sensitivity analysis and Results, Fig. 5j–l and Fig. 6c–h, the manuscript reads "“**pRRophetic” R package was used to predict the drug sensitivity of each sample.**" (line 115).
Finding EV-19 reports something missing from Methods, Drug sensitivity analysis and Results, Fig. 5j–l and Fig. 6c–h; the referee looked in Methods, Data acquisition and processing, Methods, Drug sensitivity analysis and Results, Fig. 5j–l and Fig. 6c–h legends.
Finding FP-15 reports something missing from Methods, Drug sensitivity analysis, and Results, Fig. 6c–h; the referee looked in Methods, Data acquisition and processing, Methods, Drug sensitivity analysis, Results, Identification of potential therapeutic agents for high-risk BC patients and Fig. 6 legend.
Finding EV-19 states the concern as follows. Which response labels, transformations and model settings produced each IC50 or AUC prediction for each panel and resource?
The defence pass verdict is confirmed for EV-19 and FP-15.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 17. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-26 and FP-8, written by two simulated referees (evidence-statistics and practitioner; group G17).
In Results, Fig. 7h and Methods, Colony forming assay, the manuscript reads "Phosphate-buffered saline was used as a control." (line 127).
Finding EV-26 reports something missing from Results, Fig. 7h and Methods, Colony forming assay; the referee looked in Methods, BC cell lines and cell viability assay, Methods, Colony forming assay and Results, Fig. 7h legend.
Finding EV-26 states the concern as follows. The dasatinib solvent and final vehicle concentration are unspecified. If the treatment contains a different vehicle, differences in clonogenic growth cannot be attributed to dasatinib alone.
The defence pass verdict is confirmed for EV-26 and FP-8.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Then the writing

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-34, written by one simulated referee (evidence-statistics; group G18).
In Results, Correlation between the SRPI and BC molecular subtypes, Supplementary Fig. 3g, the manuscript reads "Overall, we found the SRPI had a good classification ability comparable to the established classification systems (Supplementary Fig. 3g)." (line 41).
Finding EV-34 reports something missing from Results, Correlation between the SRPI and BC molecular subtypes, Supplementary Fig. 3g; the referee looked in Results, Correlation between the SRPI and BC molecular subtypes, Methods, Prediction of molecular subtypes of BC and Supplementary Fig. 3g (cited, unavailable in workspace).
Finding EV-34 states the concern as follows. The preceding comparisons show enrichment of molecular labels within the risk groups. The text defines no classification target or performance measure, so it is unclear what was comparable and whether the same samples and task were used.
The defence pass verdict is downgraded for EV-34.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-14, written by one simulated referee (evidence-statistics; group G19).
In Methods, Analysis of TIME and immune infiltration, and Results, Supplementary Fig. 7e–f, the manuscript reads "**Fourthly, we applied six algorithms (CIBERSORT, TIMER, quanTIseq, xCELL, mMCP, TIP) to quantify immune-infiltration cells** and found that the high-risk group [...]" (line 45).
Finding EV-14 states the concern as follows. Which six methods were actually used in Supplementary Fig. 7e–f, and what versions, modes and CD8 output scales were used?
The defence pass verdict is confirmed for EV-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 20. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-28 and FP-9, written by two simulated referees (evidence-statistics and practitioner; group G20).
In Results, Identification of potential therapeutic agents for high-risk BC patients, Fig. 7i, the manuscript reads "Treatment with dasatinib significantly inhibited the growth of BC cell lines but did not affect cell apoptosis." (line 53).
Finding EV-28 states the concern as follows. How large an apoptosis effect remains compatible with the data for each line at the tested dose and time?
The defence pass verdict is confirmed for EV-28.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 21. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G21).
In Results, Identification of potential therapeutic agents, neoadjuvant trial statement, the manuscript reads "**Recently, a phase II trial demonstrated the safety and effectiveness of dasatinib in the neoadjuvant therapy of muscle-invasive BC (MIBC)**^[30]^." (line 53).
Finding FP-11 states the concern as follows. The trial named by the manuscript description used feasibility as its primary endpoint and reported target engagement. The supplied draft claims effectiveness but provides no outcome substantiating efficacy.
The defence pass verdict is confirmed for FP-11.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 22. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-7, written by one simulated referee (evidence-statistics; group G22).
In Methods, Data acquisition and processing and Construction of SRPI, the manuscript reads "In the BLCA dataset, we randomly selected 268 samples at a ratio of 3:2 to serve as the training set." (line 93).
Finding EV-7 states the concern as follows. Subtracting the stated 165 and 93 validation cases from the stated total of 661 leaves 403 BLCA cases, of whom 268 would be about 66.5%, rather than 60%. The internal test population and denominators therefore cannot be reconstructed from the stated counts.
The defence pass verdict is confirmed for EV-7.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 23. An optional concern raised by 3 of 3 simulated referees

It comes from findings EV-17, SK-9 and FP-12, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G23).
In Results, Correlation between the SRPI and immune profiles, Fig. 5h–i, the manuscript reads "Kaplan–Meier curve for overall survival (h) and progression-free survival (i) of the low-risk group and high-risk group in IMvigor210 cohort (Log-rank test)." (line 45).
Finding EV-17 states the concern as follows. Are both additional endpoints actually from IMvigor210 as labeled, and why is IMvigor210 overall survival attributed to both panels f and h?
The defence pass verdict is downgraded for EV-17, SK-9 and FP-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

## Answered by the paper (refuted by the defence pass)

### 24. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-36, written by one simulated referee (evidence-statistics; group G24).
In Results, Correlation between the SRPI and immune profiles, Supplementary Figs. 5k–l and 6, the manuscript reads "In addition, the proportion of predicted immunotherapy responders in IMvigor210 [...] l). These results were further validated in BLCA cohort (Supplementary Fig. 6)." (line 45).
Finding EV-36 states the concern as follows. SRPI and TIDE are computed from bulk expression in both cohorts, so shared expression signals can reproduce the association in BLCA without validating observed response there.
The defence pass verdict is refuted for EV-36.

### 25. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-15, written by one simulated referee (skeptic; group G25).
In Introduction, final paragraph, and Discussion, paragraph 1, the manuscript reads "We also constructed a novel stemness-related prognostic index (SRPI) that was highly prognostic in multiple cohorts." (line 13).
Finding SK-15 states the concern as follows. The word “novel” leaves the unit of novelty unclear, whether it is the fitted nine-gene score, the modeling method or stemness-based bladder cancer prognostication. The Discussion credits Malta et al. (reference 34) with the upstream OCLR-based stemness indices, while the supplied sources leave any broader priority claim unverified.
The defence pass verdict is refuted for SK-15.

### 26. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-19, written by one simulated referee (skeptic; group G26).
In Methods, BC cell lines and cell viability assay, the manuscript reads "RT4 and T24 cell lines were selected as the models of the low-risk group and high-risk group, respectively." (line 123).
Finding SK-19 states the concern as follows. The four transcriptome datasets report scores for named lines, and the supplied methods give no authentication result linking those profiles to the experimental cultures.
The defence pass verdict is refuted for SK-19.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (evidence-statistics): major concerns: EV-2 (concern 1), EV-3 (concern 1), EV-4 (concern 1), EV-5 (concern 1), EV-6 (concern 1), EV-10 (concern 2), EV-12 (concern 2), EV-8 (concern 3), EV-1 (concern 4), EV-9 (concern 4), EV-30 (concern 5), EV-31 (concern 5), EV-32 (concern 5), EV-11 (concern 6), EV-13 (concern 6), EV-35 (concern 6), EV-15 (concern 7), EV-16 (concern 7), EV-18 (concern 8), EV-20 (concern 9), EV-21 (concern 10), EV-22 (concern 11), EV-23 (concern 12), EV-24 (concern 12), EV-33 (concern 12), EV-29 (concern 13), EV-27 (concern 14), EV-25 (concern 15), EV-19 (concern 16), EV-26 (concern 17) and EV-7 (concern 22); minor concerns: EV-34 (concern 18), EV-14 (concern 19), EV-28 (concern 20) and EV-17 (concern 23); questions for the authors: none.
- A simulated referee (practitioner): major concerns: FP-2 (concern 1), FP-3 (concern 1), FP-13 (concern 1), FP-4 (concern 3), FP-5 (concern 6), FP-1 (concern 7), FP-6 (concern 8), FP-10 (concern 10), FP-7 (concern 12), FP-15 (concern 16), FP-8 (concern 17) and FP-11 (concern 21); minor concerns: FP-14 (concern 14) and FP-12 (concern 23); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-2 (concern 1), SK-3 (concern 1), SK-4 (concern 1), SK-16 (concern 1), SK-17 (concern 1), SK-5 (concern 3), SK-1 (concern 4), SK-6 (concern 4), SK-7 (concern 6), SK-18 (concern 6), SK-8 (concern 7), SK-10 (concern 8), SK-12 (concern 9), SK-14 (concern 11), SK-11 (concern 12) and SK-13 (concern 15); minor concerns: SK-9 (concern 23); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 6 criteria; 6 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **FP-13**, raised by a simulated referee (practitioner), reads "Which outcomes and model families produced the final weights and each preceding selection, and was the deployed score trained on subtype labels or censored [...]" The finding asks for what the field or the journal expects (replication, more samples, an external cohort, a standard analysis) without saying where that expectation is written (norm_source): quote venue.md, name the reporting guideline and its item or the domain question, or mark it as this referee's own expectation. (source of the expectation).
- The concern of **FP-15**, raised by a simulated referee (practitioner), reads "Which endpoint and transformation were fitted in each resource, and what training panels and prediction settings produced the bladder tumor estimates?" The quote occurs 2 times in paper.md, so the section named in the finding decides which passage is meant (the first is at line 77).

## Prior work named in findings

- **SK-15** names Malta et al., Machine Learning Identifies Stemness Features Associated with Oncogenic Dedifferentiation, https://doi.org/10.1016/j.cell.2018.03.034. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-1** names Novacescu et al., Predictors of Benefit from Immune Checkpoint Inhibitors in Urothelial Carcinoma of the Bladder, 2026, https://doi.org/10.3390/cancers18213581. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-6** names Pezzicoli et al., Genomic Profiling and Molecular Characterisation of Metastatic Urothelial Carcinoma, 2024, https://doi.org/10.3390/medicina60040585. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-9** names Ho et al., Dasatinib induces apoptosis and autophagy by suppressing the PI3K/Akt/mTOR pathway in bladder cancer cells, 2024, https://doi.org/10.4111/icu.20240250. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-11** names Hahn et al., Neoadjuvant dasatinib for muscle-invasive bladder cancer with tissue analysis of biologic activity, https://doi.org/10.1016/j.urolonc.2015.08.005. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-14** names Sprycel (dasatinib) US prescribing information, section 12.3 Pharmacokinetics, with no identifier. Its identity is not confirmed, because it has no identifier.
