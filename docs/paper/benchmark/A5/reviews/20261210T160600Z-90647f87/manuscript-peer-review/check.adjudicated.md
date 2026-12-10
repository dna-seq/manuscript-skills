# Finding check: paper.md

This check read 53 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 53 of them quote the manuscript word for word and give every required field, so they go on to the report. The 53 findings that passed fall into 23 groups that share text, a group label or a near-identical concern. Of 13 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for eLife: major revision (on the journal's form: "Reviewed Preprint: public review with eLife Assessment (significance: valuable; strength of evidence: incomplete)"). The resource is worth having, but eLife's Tools and Resources policy requires deposited major datasets, deposited code and full methods and reagent detail. The in-house data, the versioned code, the LLM specification and the statistical and cell-line reporting are all missing, and the MCM7 case-study claims overstate what the reported analyses support. It rests on SW-1, SW-2, SW-3, SW-4, SW-5, SW-7, SW-8, SW-11, SW-12, SW-14, SW-15 and SW-16. Of those, adjudication narrowed SW-1, SW-2, SW-3, SW-4, SW-5, SW-7, SW-8, SW-11, SW-12 and SW-16: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for eLife: major revision (on the journal's form: "Reviewed Preprint (no accept/reject); revision advised"). The resource is in scope and worth having, but the Tools and Resources article must let users deploy and trust it. That requires the in-house data and code to be deposited, the cell-line reporting to meet eLife policy, and the case study either benchmarked against proliferation and known GIST biology or narrowed to an illustration. It rests on SK-1, SK-2, SK-3, SK-4, SK-6, SK-7, SK-8, SK-13, SK-14 and SK-15. Of those, adjudication narrowed SK-1, SK-2, SK-3, SK-4, SK-6, SK-7, SK-13, SK-14 and SK-15: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for eLife: major revision (on the journal's form: "Major revision"). The resource itself is valuable and its curation logic is sound, but the MCM7 demonstration, which is the paper's evidence that the resource generates trustworthy hypotheses, rests on confounded comparisons, unreported sample sizes, undocumented module methods and an in vitro section that does not meet the journal's cell-line reporting requirement; in eLife's terms I would call the resource valuable and the present strength of evidence incomplete, and these are the concerns that would move it. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7, FP-9, FP-10, FP-11, FP-12 and FP-17. Of those, adjudication narrowed FP-2, FP-4, FP-5, FP-6, FP-7, FP-9, FP-10, FP-11, FP-12 and FP-17: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-14, written by one simulated referee (skeptic; group G1).
In Results 2.1-2.2; Discussion, paragraphs 2-4, the manuscript reads "We therefore designed dbGIST not only as a repository, but as an LLM-enhanced practical resource for target exploration and cross-dataset validation in GIST." (line 15).
Finding SK-14 reports something missing from Results 2.1-2.2; Discussion, paragraphs 2-4; the referee looked in Title, Abstract, Results 2.1.1, Results 2.2, Discussion and Conclusion.
Finding SK-14 states the concern as follows. No positive-control or benchmark analysis showing that dbGIST recovers established GIST biology (e.g. KIT/PDGFRA/SDH-deficient subtype differences, DOG1/KIT expression) or that cross-cohort results agree beyond chance is reported; the only cross-dataset demonstration is the single MCM7 case study, selected without a stated procedure.
The defence pass verdict is confirmed for SK-14.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-1, written by one simulated referee (software-methods; group G2).
In Results 2.1.1; Methods 4.1; Data availability, the manuscript reads "[...] and clinical annotation availability; **the resulting cohort manifests, and inclusion/exclusion records are provided in [Supplementary Tables S1-S3**](#supp3)." (line 23).
Finding SW-1 reports something missing from Results 2.1.1; Methods 4.1; Data availability; the referee looked in Results 2.1.1, Methods 4.1, Data availability, Additional files (Supplementary Methods, Supplementary Tables: listed but not supplied to this referee) and figures/index.md.
Finding SW-1 states the concern as follows. The main text itself lists no constituent dataset with accession, platform, access date or sample count, and gives no count of datasets screened and excluded; everything is deferred to Supplementary Tables S1-S3, which were not supplied to this panel, so the 1,991 samples and 37 centres cannot be checked against their sources.
The defence pass verdict is confirmed for SW-1.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-8, SW-11, SK-3, SK-16, FP-4 and FP-14, written by three simulated referees (practitioner, skeptic and software-methods; group G3).
In Results 2.1.1; Methods 4.1, the manuscript reads "[...] transcriptomic data to the public collection, **providing both a resource-building component and an independent context for cross-dataset validation** ([Fig." (line 27).
In Figure 3 legend, panel C; Results 2.2.1, the manuscript reads "(C) MCM7 expression across NIH risk groups in four independent transcriptomic cohorts." (line 49).
In Results 2.2.1, paragraph 2; Fig. 3C and 3E, the manuscript reads "Elevated MCM7 levels in high-risk patients were observed in three independent [...] cohorts (GSE136755: p = 0.017; E-MTAB-373: p = 0.0081; GSE47911: p = 0.038)" (line 51).
In Results 2.2.1-2.2.4; Methods 4.5; Figures 3, 6, the manuscript reads "[...] comparisons are visualized with boxplots or violin plots and **tested with paired or non-parametric procedures according to study design and group structure**." (line 129).
Finding SW-8 reports something missing from Results 2.2.1-2.2.4; Methods 4.5; Figures 3, 6; the referee looked in Results 2.2.1, Results 2.2.4, Methods 4.5, Figure 3 legend and Figure 6 legend.
Finding SK-16 reports something missing from Results 2.1.1; Methods 4.1; the referee looked in Results 2.1.1, Methods 4.1, Methods 4.2, Discussion, paragraph 3 and workspace (Supplementary Tables S1-S3 not supplied).
Finding FP-4 reports something missing from Results 2.2.1 and 2.2.4; Figure 3 and Figure 6 legends; the referee looked in Results 2.2.1, Results 2.2.4, Figure 3 legend, Figure 4 legend, Figure 6 legend, Methods 4.5 and Data availability.
Finding SW-8 states the concern as follows. The main text names no specific test for any panel of Figures 3 or 6, gives no sidedness and no n per group; the detail is deferred entirely to Supplementary Methods Section 2, which was not supplied, and no software or version is named in the main text.
The defence pass verdict is confirmed for SW-8, SW-11, SK-3, FP-4 and FP-14 and downgraded for SK-16.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 4. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-12 and SK-2, written by two simulated referees (skeptic and software-methods; group G4).
In Results 2.2; Results 2.2.4, the manuscript reads "we selected MCM7 (Minichromosome Maintenance Complex Component 7), a key [...] initiation and cell cycle progression, as a representative query gene" (line 43).
Finding SK-2 reports something missing from Results 2.2, paragraph 1; Abstract; the referee looked in Abstract, Introduction, final paragraph, Results 2.2, Methods 4.5 and Discussion, paragraph 4.
Finding SW-12 states the concern as follows. The Abstract and Results 2.2.1 nevertheless describe MCM7 as a 'resource-derived candidate' and Results 2.2.5 as a 'dbGIST-derived prioritization', while no screen, ranking or threshold that derived it is described; for C6-ceramide, the number of compounds tested and any multiplicity adjustment are not reported.
The defence pass verdict is confirmed for SW-12 and SK-2.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 5. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-10, SK-4 and FP-7, written by three simulated referees (practitioner, skeptic and software-methods; group G5).
In Results 2.2.1; Figure 3H, the manuscript reads "(H) **MCM7 expression by imatinib response and ROC analysis for distinguishing imatinib-resistant from imatinib-naive cases in GSE132542**." (line 49).
Finding SW-10 states the concern as follows. The groups compared in Fig. 3H are stated only in the legend and not in the Results text, which calls the result 'discriminatory performance for resistance'; no n per group is given and the confounding of resistance with treatment exposure and stage is not discussed anywhere.
The defence pass verdict is confirmed for SW-10, SK-4 and FP-7.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-9, SK-5 and FP-8, written by three simulated referees (practitioner, skeptic and software-methods; group G6).
In Results 2.2.1, paragraph 2; Fig. 3I, the manuscript reads "**In a transcriptomic dataset derived from tumor-associated macrophages isolated from GIST tissues, MCM7 yielded an AUC of 1.0 in this cohort** ([Fig." (line 51).
Finding SW-9 states the concern as follows. An AUC of 1.0 is reported without the number of samples per class. Perfect separation is expected by chance in very small groups, so this value cannot be read as evidence of discrimination unless n and a confidence interval are given.
The defence pass verdict is confirmed for SW-9, SK-5 and FP-8.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 7. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-1, SK-7, FP-9 and FP-17, written by two simulated referees (practitioner and skeptic; group G7).
In Results 2.2.1, paragraph 2; Fig. 3B-F; Results 2.2.5, Fig. 7A, the manuscript reads "Together, these cohort-level findings nominate MCM7 as a clinically relevant, [...] with risk, survival, metastatic status, and treatment-response phenotypes." (line 51).
In Results 2.2.5; Methods 4.6-4.10, the manuscript reads "We then established MCM7-knockdown models in two GIST cell lines, GIST-T1 and GIST-882, using specific siRNAs." (line 79).
In Results 2.2.5, final paragraph; Fig. 7F, I, the manuscript reads "These experiments provide biological support for the dbGIST-derived [...] how the resource can generate experimentally testable target hypotheses." (line 83).
Finding FP-17 reports something missing from Results 2.2.5; Methods 4.6-4.10; the referee looked in Results 2.2.5, Methods 4.6, Methods 4.7, Methods 4.8, Methods 4.9, Methods 4.10 and Figure 7 legend.
Finding SK-1 states the concern as follows. The paper shows the MCM7-MKI67 correlation but never tests whether MCM7 adds information beyond MKI67 or mitotic count: no MKI67 or other proliferation-gene baseline is run through the same analyses, and no model adjusted for mitotic count or MKI67 is reported, while the text still nominates MCM7 as 'a clinically relevant, resource-derived candidate'.
The defence pass verdict is confirmed for SK-1, SK-7, FP-9 and FP-17.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-10, written by one simulated referee (skeptic; group G8).
In Results 2.2.2, paragraph 2; Fig. 4J-M, the manuscript reads "dbGIST further linked MCM7 expression in tumor cells to clinically relevant [...] NIH risk grade, recurrence status, mitotic index, and imatinib resistance" (line 57).
Finding SK-10 states the concern as follows. Cell counts are given but patient counts per clinical group in GSE162115 and GSE254762 are not, and neither the text, the Fig. 4 legend nor Methods 4.5 states whether the Fig. 4J-M comparisons treat cells or patients as the unit of analysis or reports a pseudobulk test.
The defence pass verdict is confirmed for SK-10.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-14, SW-15, SW-16, SK-8, FP-1 and FP-2, written by three simulated referees (practitioner, skeptic and software-methods; group G9).
In Methods 4.6-4.10; Figure 7 legend, the manuscript reads "Statistical significance: P < 0.05; P < 0.01; P < 0.001." (line 81).
In Methods 4.6, the manuscript reads "**The human gastrointestinal stromal tumor (GIST) cell lines GIST-T1 and GIST-882 were cultured in their respective recommended media** supplemented with 10% fetal [...]" (line 135).
Finding SW-14 reports something missing from Methods 4.6; the referee looked in Methods 4.6, Methods 4.7-4.10, Results 2.2.5 and Figure 7 legend.
Finding SW-15 reports something missing from Methods 4.6-4.10; Figure 7 legend; the referee looked in Methods 4.6-4.10, Results 2.2.5 and Figure 7 legend.
Finding SW-16 reports something missing from Methods 4.6, 4.9, 4.10; the referee looked in Methods 4.6, Methods 4.9, Methods 4.10 and Figure 7 legend.
Finding SK-8 reports something missing from Methods 4.6-4.10; Fig. 7 legend; the referee looked in Methods 4.6 Cell culture and transfection, Methods 4.7-4.10, Fig. 7 legend, Results 2.2.5 and Data availability.
Finding FP-1 reports something missing from Methods 4.6, Cell culture and transfection; the referee looked in Methods 4.6, Methods 4.7-4.10, Results 2.2.5, Figure 7 legend and Data availability.
Finding SW-15 states the concern as follows. Figure 7 shows significance stars, but the paper gives no number of replicates, does not say whether they were biological or technical repeats, and names no statistical test anywhere for the CCK-8, wound-healing or qRT-PCR data. A reader cannot judge whether the knockdown phenotypes were reproduced.
The defence pass verdict is confirmed for SW-14, SW-15, SW-16, SK-8, FP-1 and FP-2.
As proposed, it needs new work from the authors or is a question for the chosen journal, at the cost of a change of wording.

### 10. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-17, SK-9 and FP-3, written by three simulated referees (practitioner, skeptic and software-methods; group G10).
In Results 2.2.5, final paragraph; Methods 4.8; Fig. 7G, H, J, K, the manuscript reads "**Wound-healing assays further indicated reduced migratory potential after MCM7 depletion** ([Fig." (line 83).
In Methods 4.8; Figure 7 legend, panels H and K, the manuscript reads "The wound width was measured again after 48 hours of incubation to quantify cell migration." (line 143).
Finding SW-17 states the concern as follows. The Methods describe measurement at 0 and 48 h only, while the Figure 7 legend shows 'Representative wound-healing images at 0, 24, and 48 h'; the serum or proliferation-block conditions during the assay are not stated, and the manuscript nowhere reconciles the two time-point descriptions.
The defence pass verdict is confirmed for SW-17, SK-9 and FP-3.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 11. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-5, SW-6 and SK-13, written by two simulated referees (skeptic and software-methods; group G11).
In Discussion, paragraph 5; Results 2.1.2, the manuscript reads "The conversational AI assistant fundamentally transforms the user experience by [...] results, for instance, explaining the clinical implications of a survival curve" (line 95).
Finding SW-5 reports something missing from Discussion, paragraph 5; Results 2.1.2; the referee looked in Results 2.1.2, Results 2.1.3, Methods 4.4, Discussion and Figure 2 legend.
Finding SW-5 states the concern as follows. No evaluation of the assistant's interpretations is reported: no test queries, no reference answers, no error rate with a denominator and no comparison against the model without dbGIST context, while Discussion paragraph 5 still says it 'fundamentally transforms the user experience by automating the interpretation of analytical results'.
The defence pass verdict is confirmed for SW-5, SW-6 and SK-13.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-4, written by one simulated referee (software-methods; group G12).
In Methods 4.4; Results 2.1.2, the manuscript reads "The platform also includes an optional AI-assisted interpretation layer that [...] and guided query support without altering the underlying statistical results." (line 125).
Finding SW-4 reports something missing from Methods 4.4; Results 2.1.2; the referee looked in Methods 4.4, Results 2.1.2, Discussion paragraph 5, Figure 2 legend and References 26-27, 32.
Finding SW-4 states the concern as follows. The main text names no language model, version or snapshot, provider or hosting, no system prompts or decoding settings, and does not say what context is passed to the model; reference 26 (DeepSeek-R1) is cited in the Introduction and Discussion but never stated to be the deployed model.
The defence pass verdict is confirmed for SW-4.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 13. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-7, SK-6 and FP-10, written by three simulated referees (practitioner, skeptic and software-methods; group G13).
In Methods 4.5; Results 2.2.1; Figure 3B, the manuscript reads "**Survival associations are evaluated by Kaplan-Meier analysis with cutpoint-based dichotomization and log-rank testing**, and drug-response associations are [...]" (line 129).
Finding SW-7 states the concern as follows. The cutpoint rule (median, fixed quantile or optimised) is not stated in the main text, no corrected p-value or continuous model is offered, and Fig. 3B's cohort is identified only as 'the proteomics cohort' with no n and no event counts.
The defence pass verdict is confirmed for SW-7, SK-6 and FP-10.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 14. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-13, written by one simulated referee (practitioner; group G14).
In Results 2.2.2, the manuscript reads "These proliferative clusters included malignant cells and actively cycling T cells, both characterized by elevated proliferation markers such as MKI67." (line 57).
Finding FP-13 states the concern as follows. No per-cluster doublet score, no canonical T-cell marker evidence for the cycling cluster, and no ambient-RNA correction step (e.g. SoupX or CellBender) is reported, so doublets or ambient tumour RNA are not excluded as the source of the 'actively cycling T cells' assertion.
The defence pass verdict is downgraded for FP-13.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 15. An optional concern raised by 3 of 3 simulated referees

It comes from findings SW-13, SK-11 and FP-5, written by three simulated referees (practitioner, skeptic and software-methods; group G15).
In Results 2.2.4; Methods 4.5; Figure 6, the manuscript reads "**Drug-response analyses use pharmacogenomic prediction models trained on large public drug-screening resources**, with derived results cached in the platform for [...]" (line 71).
In Results 2.2.4, paragraph 2; Fig. 6D-F, the manuscript reads "[...] the drug-sensitivity module, **C6-ceramide showed a consistent negative correlation with MCM7 expression across multiple datasets** (GSE136755: r = -0.43, p = [...]" (line 75).
Finding SW-13 reports something missing from Results 2.2.4; Methods 4.5; Figure 6; the referee looked in Results 2.2.4, Methods 4.5 and Figure 6 legend.
Finding SW-13 states the concern as follows. No drug-response prediction method or training resource and release is named, 'related tools' leaves the deconvolution set open, and the cancer-immunity-cycle scoring method is not named; versions and parameters appear nowhere in the main text.
The defence pass verdict is confirmed for SW-13, SK-11 and FP-5.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 16. An optional concern raised by 2 of 3 simulated referees

It comes from findings SK-12 and FP-6, written by two simulated referees (practitioner and skeptic; group G16).
In Results 2.2.4, paragraph 2; Fig. 6D, the manuscript reads "dbGIST also identified a positive correlation between MCM7 and MEP [...] cell abundance estimated by deconvolution across independent cohorts" (line 75).
Finding SK-12 states the concern as follows. The result is reported without any caveat that a deconvolution score for a progenitor population implausible in GIST tissue may reflect shared cell-cycle genes, and no analysis removing cell-cycle genes or adjusting for MKI67 is presented.
The defence pass verdict is confirmed for SK-12 and FP-6.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 17. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-18 and FP-12, written by two simulated referees (practitioner and software-methods; group G17).
In Methods 4.1, Pre-processing, the manuscript reads "Genomic cohorts were harmonized to a common mutation-annotation framework centered on the MSK-IMPACT convention." (line 107).
In Methods 4.3; Results 2.2.2; Figure 4, the manuscript reads "Batch-effect assessment was performed by comparing analyses with and without Harmony integration." (line 121).
Finding SW-18 reports something missing from Methods 4.3; Results 2.2.2; Figure 4; the referee looked in Methods 4.3, Results 2.2.2, Figure 4 legend and Supplementary Methods 1.4.4 and 2.4 (not supplied).
Finding FP-12 reports something missing from Methods 4.1, Pre-processing; the referee looked in Methods 4.1, Methods 4.3, Methods 4.4, Methods 4.5, Data availability and Results 2.1.1.
Finding SW-18 states the concern as follows. The main text gives no threshold values (gene count, UMI, mitochondrial fraction), no doublet tool, no number of variable genes or PCs, no clustering resolution, no Seurat version and no annotation markers, and does not state whether the Figure 4 UMAPs and labels come from the Harmony-integrated or unintegrated object; all of this is deferred to Supplementary Methods 1.4.4 and 2.4, which were not supplied.
The defence pass verdict is confirmed for SW-18 and FP-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Then the writing

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-15, written by one simulated referee (practitioner; group G18).
In Abstract, the manuscript reads "[...] scattered across small cohorts and **is not represented as a dedicated disease project in major cancer genomics resources**, limiting reproducible target [...]" (line 5).
Finding FP-15 states the concern as follows. cBioPortal is listed in Methods 4.1 and Data availability as a repository from which GIST data were retrieved, and Methods 4.1 harmonises genomic cohorts 'to a common mutation-annotation framework centered on the MSK-IMPACT convention', which the Abstract's blanket statement that GIST 'is not represented as a dedicated disease project in major cancer genomics resources' does not acknowledge or qualify.
The defence pass verdict is confirmed for FP-15.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-20, written by one simulated referee (software-methods; group G19).
In Results 2.1.1; Results 2.1.3; Results 2.2.2, the manuscript reads "**The three in-house ZZU-GIST cohorts add pathologically confirmed proteomic and single-cell transcriptomic data** to the public collection, providing both a [...]" (line 27).
Finding SW-20 states the concern as follows. Methods 4.2 defines ZZU-Cohort 1 and 2 as the proteomic cohorts, and Results 2.2.2 names ZZU-Cohort3 as the single-cell cohort, but the formatting of the names varies ('ZZU-Cohort1', 'ZZU-Cohort 2', 'ZZU-Cohort3', 'ZZU-GIST cohort', 'ZZU-GIST' in the Fig. 4 legend) and no n is given for any of them; the module counts 'eight core analytical modules' (Results 2.1.3) and 'six omics-focused sub-pages' (Results 2.1.2) are stated without being reconciled.
The defence pass verdict is confirmed for SW-20.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-19, written by one simulated referee (software-methods; group G20).
In Discussion, paragraph 6; Data availability, the manuscript reads "**Future versions of dbGIST will expand cohort coverage, improve API documentation**, incorporate emerging modalities such as spatial transcriptomics when [...]" (line 97).
Finding SW-19 states the concern as follows. No endpoint list, input/output schema or example call is given anywhere, and the manuscript does not say whether harmonised per-cohort expression matrices and curated clinical tables can be downloaded in bulk or in what format.
The defence pass verdict is confirmed for SW-19.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 21. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-2 and FP-11, written by two simulated referees (practitioner and software-methods; group G21).
In Data availability; Discussion, paragraphs 5-6, the manuscript reads "**Key code components are hosted on GitHub** ([https://github.com/FuLab-ZhaoSun/dbGIST](https://github.com/FuLab-ZhaoSun/dbGIST))." (line 159).
Finding SW-2 reports something missing from Data availability; Discussion, paragraphs 5-6; the referee looked in Data availability, Discussion, Methods 4.4 and Conclusion.
Finding SW-2 states the concern as follows. No tagged release, archive DOI, licence, database version number or release date is given for either the code or the curated data, so the version of the platform that produced Figures 3-7 cannot be identified; 'Key code components are hosted on GitHub' remains the only code statement.
The defence pass verdict is confirmed for SW-2 and FP-11.
As proposed, it needs new work from the authors, at the cost of new data or experiments.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

### 22. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-3 and SK-15, written by two simulated referees (skeptic and software-methods; group G22).
In Data availability; Methods 4.2-4.3, the manuscript reads "**In-house proteomic and single-cell transcriptomic data were generated under institutional ethics approval** 2024-KY-1592-001 and 2024-KY-2222-02 and with written [...]" (line 159).
Finding SW-3 reports something missing from Data availability; Methods 4.2-4.3; the referee looked in Data availability, Methods 4.2, Methods 4.3 and Results 2.1.1.
Finding SK-15 reports something missing from Data availability; the referee looked in Data availability, Methods 4.2, Methods 4.3, Results 2.1.1 and workspace (Supplementary Methods and Tables not supplied).
Finding SW-3 states the concern as follows. No accession is given in the main text for the in-house proteomic or single-cell data, and the Data availability statement promises 'Dataset-level accession information' only within Supplementary Methods and Tables, which were not supplied; no access conditions or consent-based restriction are stated.
The defence pass verdict is confirmed for SW-3 and SK-15.
As proposed, it needs new work from the authors, at the cost of new data or experiments.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

## Dropped

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-16, written by one simulated referee (practitioner; group G23).
In Discussion, MCM7 case study paragraph, the manuscript reads "Across transcriptomic, proteomic, clinical, and single-cell contexts, MCM7 was [...] response-related phenotypes, adverse survival, and proliferative cell states" (line 93).
Finding FP-16 states the concern as follows. The closest recent single-cell work on imatinib resistance in GIST, which defines tumour-cell states and a macrophage niche associated with imatinib response, is not engaged, so it is unclear whether the MCM7-high proliferative state corresponds to one of those published states or conflicts with them.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (practitioner): major concerns: FP-4 (concern 3), FP-14 (concern 3), FP-7 (concern 5), FP-8 (concern 6), FP-9 (concern 7), FP-17 (concern 7), FP-1 (concern 9), FP-2 (concern 9), FP-3 (concern 10), FP-10 (concern 13) and FP-11 (concern 21); minor concerns: FP-13 (concern 14), FP-5 (concern 15), FP-6 (concern 16), FP-12 (concern 17) and FP-15 (concern 18); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-14 (concern 1), SK-3 (concern 3), SK-16 (concern 3), SK-2 (concern 4), SK-4 (concern 5), SK-5 (concern 6), SK-1 (concern 7), SK-7 (concern 7), SK-10 (concern 8), SK-8 (concern 9), SK-9 (concern 10), SK-13 (concern 11), SK-6 (concern 13) and SK-15 (concern 22); minor concerns: SK-11 (concern 15) and SK-12 (concern 16); questions for the authors: none.
- A simulated referee (software-methods): major concerns: SW-1 (concern 2), SW-8 (concern 3), SW-11 (concern 3), SW-12 (concern 4), SW-10 (concern 5), SW-9 (concern 6), SW-14 (concern 9), SW-15 (concern 9), SW-16 (concern 9), SW-17 (concern 10), SW-5 (concern 11), SW-6 (concern 11), SW-4 (concern 12), SW-7 (concern 13), SW-2 (concern 21) and SW-3 (concern 22); minor concerns: SW-13 (concern 15), SW-18 (concern 17), SW-20 (concern 19) and SW-19 (concern 20); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (skeptic) wrote down 8 criteria; 6 led to a finding.
- A simulated referee (software-methods) wrote down 7 criteria; 7 led to a finding.

## Prior work named in findings

- **FP-15** names cBioPortal for Cancer Genomics (Cerami et al., Cancer Discovery 2012), cited in this manuscript's Methods as a data source, https://doi.org/10.1158/2159-8290.CD-12-0095. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-16** names Su M et al., IGF2-associated tumor cells and APOE-positive macrophages define an imatinib resistance-associated niche in gastrointestinal stromal tumors, Gastric Cancer 2026, https://doi.org/10.1007/s10120-026-01802-2. Its identifier resolved to this work (checked by literature.md).
- **FP-16** names Li Z et al., Targeting the SETD2-FTO-KIT pathway as a pharmacological strategy for TKI-refractory GIST, Acta Pharmaceutica Sinica B 2026, https://doi.org/10.1016/j.apsb.2026.07.016. Its identifier resolved to this work (checked by literature.md).
