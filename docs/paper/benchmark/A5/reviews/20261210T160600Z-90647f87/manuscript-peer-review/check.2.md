# Finding check: paper.md

This check read 53 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 53 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 53 findings that passed fall into 30 groups that share text, a group label or a near-identical concern. Of 13 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for eLife: major revision (on the journal's form: "Reviewed Preprint: public review with eLife Assessment (significance: valuable; strength of evidence: incomplete)"). The resource is worth having, but eLife's Tools and Resources policy requires deposited major datasets, deposited code and full methods and reagent detail. The in-house data, the versioned code, the LLM specification and the statistical and cell-line reporting are all missing, and the MCM7 case-study claims overstate what the reported analyses support. It rests on SW-1, SW-2, SW-3, SW-4, SW-5, SW-7, SW-8, SW-11, SW-12, SW-14, SW-15 and SW-16.
- A simulated referee (skeptic), for eLife: major revision (on the journal's form: "Reviewed Preprint (no accept/reject); revision advised"). The resource is in scope and worth having, but the Tools and Resources article must let users deploy and trust it. That requires the in-house data and code to be deposited, the cell-line reporting to meet eLife policy, and the case study either benchmarked against proliferation and known GIST biology or narrowed to an illustration. It rests on SK-1, SK-2, SK-3, SK-4, SK-6, SK-7, SK-8, SK-13, SK-14 and SK-15.
- A simulated referee (practitioner), for eLife: major revision (on the journal's form: "Major revision"). The resource itself is valuable and its curation logic is sound, but the MCM7 demonstration, which is the paper's evidence that the resource generates trustworthy hypotheses, rests on confounded comparisons, unreported sample sizes, undocumented module methods and an in vitro section that does not meet the journal's cell-line reporting requirement; in eLife's terms I would call the resource valuable and the present strength of evidence incomplete, and these are the concerns that would move it. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7, FP-9, FP-10, FP-11, FP-12 and FP-17.

## Groups

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-14, written by one simulated referee (skeptic; group G1).
In Results 2.1-2.2; Discussion, paragraphs 2-4, the manuscript reads "We therefore designed dbGIST not only as a repository, but as an LLM-enhanced practical resource for target exploration and cross-dataset validation in GIST." (line 15).
Finding SK-14 reports something missing from Results 2.1-2.2; Discussion, paragraphs 2-4; the referee looked in Title, Abstract, Results 2.1.1, Results 2.2, Discussion and Conclusion.
Finding SK-14 states the concern as follows. The title and introduction promise 'cross-dataset validation', but the only demonstration is one gene chosen without a stated procedure (SK-2). The paper does not show that the curated resource recovers established GIST biology (e.g., KIT versus PDGFRA versus SDH-deficient expression differences, known DOG1/KIT expression) or that cross-cohort results agree beyond chance. Without such a benchmark, the reader cannot tell whether the harmonisation and clinical-label curation are correct.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-1, written by one simulated referee (software-methods; group G2).
In Results 2.1.1; Methods 4.1; Data availability, the manuscript reads "[...] and clinical annotation availability; **the resulting cohort manifests, and inclusion/exclusion records are provided in [Supplementary Tables S1-S3**](#supp3)." (line 23).
Finding SW-1 reports something missing from Results 2.1.1; Methods 4.1; Data availability; the referee looked in Results 2.1.1, Methods 4.1, Data availability, Additional files (Supplementary Methods, Supplementary Tables: listed but not supplied to this referee) and figures/index.md.
Finding SW-1 states the concern as follows. The main text never lists the datasets that make up the 1,991 samples. It gives no accessions with release or download dates, no per-dataset sample counts and no count of datasets screened and excluded. Everything is deferred to Supplementary Tables S1-S3, which I could not inspect, so I cannot check what the database holds against its stated sources.

### 3. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-12 and SK-2, written by two simulated referees (skeptic and software-methods; group G3).
In Results 2.2; Results 2.2.4, the manuscript reads "we selected MCM7 (Minichromosome Maintenance Complex Component 7), a key [...] initiation and cell cycle progression, as a representative query gene" (line 43).
Finding SK-2 reports something missing from Results 2.2, paragraph 1; Abstract; the referee looked in Abstract, Introduction, final paragraph, Results 2.2, Methods 4.5 and Discussion, paragraph 4.
Finding SW-12 states the concern as follows. The abstract calls MCM7 a 'resource-derived candidate', but the text says it was selected, without a rule (a screen, a ranking, a threshold) that derived it from dbGIST. The same issue applies to C6-ceramide, which is highlighted from a drug panel of unstated size without correction for the number of compounds tested.

### 4. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-11 and FP-14, written by two simulated referees (practitioner and software-methods; group G4).
In Figure 3 legend, panel C; Results 2.2.1, the manuscript reads "(C) MCM7 expression across NIH risk groups in four independent transcriptomic cohorts." (line 49).
Finding SW-11 states the concern as follows. The legend says panel C shows four transcriptomic cohorts (and panel E four), but the text reports three significant cohorts for each without naming the fourth or giving its result. Results that did not reach significance appear to be left out of the text.

### 5. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-10, SK-1, SK-4, SK-7, FP-6, FP-7, FP-9, SK-9, SK-11 and SK-12, written by three simulated referees (practitioner, skeptic and software-methods; group G5).
In Results 2.2.1; Figure 3H, the manuscript reads "(H) **MCM7 expression by imatinib response and ROC analysis for distinguishing imatinib-resistant from imatinib-naive cases in GSE132542**." (line 49).
In Results 2.2.1, paragraph 2; Fig. 3B-F; Results 2.2.5, Fig. 7A, the manuscript reads "Together, these cohort-level findings nominate MCM7 as a clinically relevant, [...] with risk, survival, metastatic status, and treatment-response phenotypes." (line 51).
In Results 2.2.4; Figure 6D, the manuscript reads "dbGIST also identified a positive correlation between MCM7 and MEP [...] cell abundance estimated by deconvolution across independent cohorts" (line 75).
In Results 2.2.5, final paragraph; Methods 4.8; Fig. 7G, H, J, K, the manuscript reads "**Wound-healing assays further indicated reduced migratory potential after MCM7 depletion** ([Fig." (line 83).
Finding SW-10 states the concern as follows. The legend describes the comparison as resistant versus treatment-naive. The text calls it 'imatinib-response analyses' and 'discriminatory performance for resistance'. Resistant versus naive confounds resistance with treatment exposure and disease stage, so it is a different contrast from resistant versus sensitive.

### 6. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-3 and FP-4, written by two simulated referees (practitioner and skeptic; group G6).
In Results 2.2.1, paragraph 2; Fig. 3C and 3E, the manuscript reads "Elevated MCM7 levels in high-risk patients were observed in three independent [...] cohorts (GSE136755: p = 0.017; E-MTAB-373: p = 0.0081; GSE47911: p = 0.038)" (line 51).
Finding FP-4 reports something missing from Results 2.2.1 and 2.2.4; Figure 3 and Figure 6 legends; the referee looked in Results 2.2.1, Results 2.2.4, Figure 3 legend, Figure 4 legend, Figure 6 legend, Methods 4.5 and Data availability.
Finding SK-3 states the concern as follows. The legend of Fig. 3C says MCM7 is shown 'across NIH risk groups in four independent transcriptomic cohorts' and Fig. 3E shows 'four transcriptomic cohorts', but the text reports p-values for only three in each. The fourth cohort, which was presumably non-significant, goes unreported. Reporting only the significant cohorts, with no correction across the many cohort × phenotype tests, overstates how consistent the evidence is.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings SK-5, FP-8 and SW-9, written by three simulated referees (practitioner, skeptic and software-methods; group G7).
In Results 2.2.1, paragraph 2; Fig. 3I, the manuscript reads "**In a transcriptomic dataset derived from tumor-associated macrophages isolated from GIST tissues, MCM7 yielded an AUC of 1.0 in this cohort** ([Fig." (line 51).
Finding SK-5 states the concern as follows. Perfect separation by one gene, in macrophages (a cell type not expected to express the tumour's proliferation programme), is the kind of result that comes from very small groups, from a label confounded with batch or patient, or from a mislabelled sample. The paper gives no group sizes, no confidence interval and no check that rules out any of these.

### 8. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-13 and FP-5, written by two simulated referees (practitioner and software-methods; group G8).
In Results 2.2.4; Methods 4.5; Figure 6, the manuscript reads "**Drug-response analyses use pharmacogenomic prediction models trained on large public drug-screening resources**, with derived results cached in the platform for [...]" (line 71).
Finding SW-13 reports something missing from Results 2.2.4; Methods 4.5; Figure 6; the referee looked in Results 2.2.4, Methods 4.5 and Figure 6 legend.
Finding SW-13 states the concern as follows. The paper names neither the drug-response prediction method (for example oncoPredict or pRRophetic) nor its training resource and version (GDSC or CTRP release). The deconvolution tools are given only as 'xCell, CIBERSORT, and related tools', and the cancer-immunity-cycle scoring method is not named.

### 9. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-17, written by one simulated referee (practitioner; group G9).
In Results 2.2.5; Methods 4.6-4.10, the manuscript reads "We then established MCM7-knockdown models in two GIST cell lines, GIST-T1 and GIST-882, using specific siRNAs." (line 79).
Finding FP-17 reports something missing from Results 2.2.5; Methods 4.6-4.10; the referee looked in Results 2.2.5, Methods 4.6, Methods 4.7, Methods 4.8, Methods 4.9, Methods 4.10 and Figure 7 legend.
Finding FP-17 states the concern as follows. The in vitro work tests only proliferation and scratch closure in two imatinib-sensitive KIT-mutant lines; neither the imatinib-resistance phenotype nor the nominated compound C6-ceramide is tested, although both are presented as resource-derived findings in the Abstract.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-15, written by one simulated referee (software-methods; group G10).
In Methods 4.6-4.10; Figure 7 legend, the manuscript reads "Statistical significance: P < 0.05; P < 0.01; P < 0.001." (line 81).
Finding SW-15 reports something missing from Methods 4.6-4.10; Figure 7 legend; the referee looked in Methods 4.6-4.10, Results 2.2.5 and Figure 7 legend.
Finding SW-15 states the concern as follows. Figure 7 shows significance stars, but the paper gives no number of replicates, does not say whether they were biological or technical repeats, and names no statistical test anywhere for the CCK-8, wound-healing or qRT-PCR data. A reader cannot judge whether the knockdown phenotypes were reproduced.

### 11. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-5 and SK-13, written by two simulated referees (skeptic and software-methods; group G11).
In Discussion, paragraph 5; Results 2.1.2, the manuscript reads "The conversational AI assistant fundamentally transforms the user experience by [...] results, for instance, explaining the clinical implications of a survival curve" (line 95).
Finding SW-5 reports something missing from Discussion, paragraph 5; Results 2.1.2; the referee looked in Results 2.1.2, Results 2.1.3, Methods 4.4, Discussion and Figure 2 legend.
Finding SW-5 states the concern as follows. The paper does not evaluate the LLM's interpretations at all. It reports no set of test queries, no reference answers, no rate of wrong or unsupported statements with a denominator, and no comparison with the model used without dbGIST context. Plain-language explanations of the 'clinical implications' of results are exactly where an unchecked model can mislead the non-expert users it targets.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-12, written by one simulated referee (practitioner; group G12).
In Methods 4.1, Pre-processing, the manuscript reads "Genomic cohorts were harmonized to a common mutation-annotation framework centered on the MSK-IMPACT convention." (line 107).
Finding FP-12 reports something missing from Methods 4.1, Pre-processing; the referee looked in Methods 4.1, Methods 4.3, Methods 4.4, Methods 4.5, Data availability and Results 2.1.1.
Finding FP-12 states the concern as follows. No genome build, variant-annotation tool or transcript set (VEP/ANNOVAR version, GENCODE/RefSeq release) is given for the genomics module, and no reference-database versions or dates are given for the gene-set, deconvolution, drug and non-coding RNA resources. KIT and PDGFRA exon numbering depends on the transcript chosen, so GIST mutation annotations cannot be compared across cohorts without it.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-4, written by one simulated referee (software-methods; group G13).
In Methods 4.4; Results 2.1.2, the manuscript reads "The platform also includes an optional AI-assisted interpretation layer that [...] and guided query support without altering the underlying statistical results." (line 125).
Finding SW-4 reports something missing from Methods 4.4; Results 2.1.2; the referee looked in Methods 4.4, Results 2.1.2, Discussion paragraph 5, Figure 2 legend and References 26-27, 32.
Finding SW-4 states the concern as follows. The paper does not name the language model behind the chatbot and interpretation panel. It also gives no version or snapshot, provider or hosting, system prompts, decoding settings, or what context (figure, result table) the model receives. Reference 26 (DeepSeek-R1) is cited but never stated to be the deployed model.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-8, written by one simulated referee (software-methods; group G14).
In Results 2.2.1-2.2.4; Methods 4.5; Figures 3, 6, the manuscript reads "[...] comparisons are visualized with boxplots or violin plots and **tested with paired or non-parametric procedures according to study design and group structure**." (line 129).
Finding SW-8 reports something missing from Results 2.2.1-2.2.4; Methods 4.5; Figures 3, 6; the referee looked in Results 2.2.1, Results 2.2.4, Methods 4.5, Figure 3 legend and Figure 6 legend.
Finding SW-8 states the concern as follows. None of the reported p-values comes with the test used or the number of samples per group. 'Paired or non-parametric procedures' does not name a test, so a reader cannot regenerate the Figure 3 and Figure 6 statistics from the stated inputs.

### 15. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-7, SK-6 and FP-10, written by three simulated referees (practitioner, skeptic and software-methods; group G15).
In Methods 4.5; Results 2.2.1; Figure 3B, the manuscript reads "**Survival associations are evaluated by Kaplan-Meier analysis with cutpoint-based dichotomization and log-rank testing**, and drug-response associations are [...]" (line 129).
Finding SW-7 states the concern as follows. The paper does not say how the cutpoint is chosen: median, fixed quantile, or an optimised cutpoint such as maximally selected rank statistics. If it is optimised, the log-rank p-values in Fig. 3B (p = 0.011 OS, p = 0.0012 PFS) are anticonservative and need correction. The cohort, sample size and number of events behind Fig. 3B are also not stated.

### 16. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-14, SK-8 and FP-1, written by three simulated referees (practitioner, skeptic and software-methods; group G16).
In Methods 4.6, the manuscript reads "**The human gastrointestinal stromal tumor (GIST) cell lines GIST-T1 and GIST-882 were cultured in their respective recommended media** supplemented with 10% fetal [...]" (line 135).
Finding SW-14 reports something missing from Methods 4.6; the referee looked in Methods 4.6, Methods 4.7-4.10, Results 2.2.5 and Figure 7 legend.
Finding SK-8 reports something missing from Methods 4.6-4.10; Fig. 7 legend; the referee looked in Methods 4.6 Cell culture and transfection, Methods 4.7-4.10, Fig. 7 legend, Results 2.2.5 and Data availability.
Finding FP-1 reports something missing from Methods 4.6, Cell culture and transfection; the referee looked in Methods 4.6, Methods 4.7-4.10, Results 2.2.5, Figure 7 legend and Data availability.
Finding SW-14 states the concern as follows. The paper does not state the source of GIST-T1 and GIST-882, whether their identity was authenticated (and by what method), or their mycoplasma testing status.

### 17. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-16, written by one simulated referee (software-methods; group G17).
In Methods 4.6, 4.9, 4.10, the manuscript reads "[...] gene silencing experiments, **cells were transfected with specific small interfering RNAs (siRNAs) using Lipofectamine 2000 reagent** (Life Technologies, USA), [...]" (line 135).
Finding SW-16 reports something missing from Methods 4.6, 4.9, 4.10; the referee looked in Methods 4.6, Methods 4.9, Methods 4.10 and Figure 7 legend.
Finding SW-16 states the concern as follows. The paper gives no siRNA sequences, does not say how many independent siRNAs were used, and gives no siRNA concentration. It also omits qPCR primer sequences, qPCR chemistry and the quantification method, and antibody suppliers and catalogue numbers. With a single siRNA, off-target effects cannot be ruled out as the cause of the phenotype.

### 18. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G18).
In Methods 4.6; Figure 7 legend, the manuscript reads "Non-targeting siRNAs served as negative controls. All siRNAs were designed and synthesized by Sangon Biotech (China)." (line 135).
Finding FP-2 states the concern as follows. The number of independent MCM7 siRNAs, their sequences, the transfection dose and the number of biological replicates per panel are not given, and no rescue is shown. A proliferation phenotype from a single siRNA cannot be separated from a seed-mediated off-target effect, which is the field's standard concern for RNAi phenotypes.

### 19. A major concern raised by 2 of 3 simulated referees

It comes from findings FP-3 and SW-17, written by two simulated referees (practitioner and software-methods; group G19).
In Methods 4.8, Wound healing assay; Results 2.2.5, the manuscript reads "The wound width was measured again after 48 hours of incubation to quantify cell migration." (line 143).
Finding FP-3 states the concern as follows. MCM7 is a replication-licensing factor and its knockdown reduces proliferation in the same cells (Fig. 7F, I), so a 48 h scratch-closure deficit is expected from fewer cells alone; no proliferation-blocking control (mitomycin C or serum starvation) or normalisation to cell number is reported, which is the standard guard for this assay.

### 20. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-2 and FP-11, written by two simulated referees (practitioner and software-methods; group G20).
In Data availability; Discussion, paragraphs 5-6, the manuscript reads "**Key code components are hosted on GitHub** ([https://github.com/FuLab-ZhaoSun/dbGIST](https://github.com/FuLab-ZhaoSun/dbGIST))." (line 159).
Finding SW-2 reports something missing from Data availability; Discussion, paragraphs 5-6; the referee looked in Data availability, Discussion, Methods 4.4 and Conclusion.
Finding SW-2 states the concern as follows. Only 'key code components' are released, to a moving GitHub repository. The paper names no tagged release, archive DOI or licence for the code or the curated data, and no database version number or release date. A reader cannot tell which version of the platform produced Figures 3-7, or whether a query run later will return the same result.

### 21. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-3 and SK-15, written by two simulated referees (skeptic and software-methods; group G21).
In Data availability; Methods 4.2-4.3, the manuscript reads "**In-house proteomic and single-cell transcriptomic data were generated under institutional ethics approval** 2024-KY-1592-001 and 2024-KY-2222-02 and with written [...]" (line 159).
Finding SW-3 reports something missing from Data availability; Methods 4.2-4.3; the referee looked in Data availability, Methods 4.2, Methods 4.3 and Results 2.1.1.
Finding SK-15 reports something missing from Data availability; the referee looked in Data availability, Methods 4.2, Methods 4.3, Results 2.1.1 and workspace (Supplementary Methods and Tables not supplied).
Finding SW-3 states the concern as follows. The paper gives no repository accession (for example PRIDE/iProX for the mass spectrometry, GEO/GSA-Human for the single-cell data) for the three in-house ZZU-GIST cohorts. These are the new primary data in the resource and the 'independent context for cross-dataset validation'. The paper states no restriction that would justify withholding them.

### 22. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-15, written by one simulated referee (practitioner; group G22).
In Abstract, the manuscript reads "[...] scattered across small cohorts and **is not represented as a dedicated disease project in major cancer genomics resources**, limiting reproducible target [...]" (line 5).
Finding FP-15 states the concern as follows. The motivating gap is stated more strongly than the authors' own Methods support: cBioPortal is listed among the repositories from which they retrieved GIST data, and the genomics module is built on the MSK-IMPACT convention, so GIST cohorts are in fact available as dedicated studies in at least one major resource. Readers need the gap stated as what those resources do not provide (harmonised multi-omics with curated GIST clinical annotation).

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-20, written by one simulated referee (software-methods; group G23).
In Results 2.1.1; Results 2.1.3; Results 2.2.2, the manuscript reads "**The three in-house ZZU-GIST cohorts add pathologically confirmed proteomic and single-cell transcriptomic data** to the public collection, providing both a [...]" (line 27).
Finding SW-20 states the concern as follows. The text names the in-house cohorts inconsistently: 'ZZU-GIST cohort', 'ZZU-Cohort1', 'ZZU-Cohort 2' and 'ZZU-Cohort3' in the text, and 'ZZU-GIST' in the Figure 4 legend. Module counts also disagree ('eight core analytical modules' and 'six omics-focused sub-pages'). A reader cannot map each result to its cohort or module with certainty.

### 24. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-13, written by one simulated referee (practitioner; group G24).
In Results 2.2.2, the manuscript reads "These proliferative clusters included malignant cells and actively cycling T cells, both characterized by elevated proliferation markers such as MKI67." (line 57).
Finding FP-13 states the concern as follows. Clusters of 'cycling T cells' in solid tumour scRNA-seq are a common artefact of doublets between proliferating tumour cells and lymphocytes, and of ambient RNA from high-expressing tumour cells; no per-cluster doublet score or ambient-RNA correction is reported to exclude this.

### 25. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-16, written by one simulated referee (practitioner; group G25).
In Discussion, MCM7 case study paragraph, the manuscript reads "Across transcriptomic, proteomic, clinical, and single-cell contexts, MCM7 was [...] response-related phenotypes, adverse survival, and proliferative cell states" (line 93).
Finding FP-16 states the concern as follows. The closest recent single-cell work on imatinib resistance in GIST, which defines tumour-cell states and a macrophage niche associated with imatinib response, is not engaged, so it is unclear whether the MCM7-high proliferative state corresponds to one of those published states or conflicts with them.

### 26. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-6, written by one simulated referee (software-methods; group G26).
In Discussion, paragraph 5, the manuscript reads "This significantly lowers the barrier for clinicians and wet-lab researchers, [...] dataset for insights without relying on specialized bioinformatics support." (line 95).
Finding SW-6 states the concern as follows. This is a claim about users, but the paper reports no user study, usage log, task-completion measure or feedback that would support it.

### 27. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-19, written by one simulated referee (software-methods; group G27).
In Discussion, paragraph 6; Data availability, the manuscript reads "**Future versions of dbGIST will expand cohort coverage, improve API documentation**, incorporate emerging modalities such as spatial transcriptomics when [...]" (line 97).
Finding SW-19 states the concern as follows. The API is a headline access route, but the paper gives no endpoint list, input and output schema or example call. It exposes only 'selected' derived results, and the Discussion admits the documentation needs improving. It is unclear whether the harmonised per-cohort expression matrices and curated clinical tables can be downloaded in bulk.

### 28. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-18, written by one simulated referee (software-methods; group G28).
In Methods 4.3; Results 2.2.2; Figure 4, the manuscript reads "Batch-effect assessment was performed by comparing analyses with and without Harmony integration." (line 121).
Finding SW-18 reports something missing from Methods 4.3; Results 2.2.2; Figure 4; the referee looked in Methods 4.3, Results 2.2.2, Figure 4 legend and Supplementary Methods 1.4.4 and 2.4 (not supplied).
Finding SW-18 states the concern as follows. The main text gives no single-cell QC thresholds (gene count, UMI, mitochondrial fraction), doublet tool, number of variable genes, PCs, clustering resolution, Seurat version or annotation markers. It also does not say whether the UMAPs and cell-type labels in Figure 4 come from the Harmony-integrated or the unintegrated object. These choices determine the 'proliferative clusters' in which MCM7 is reported.

### 29. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding SK-16, written by one simulated referee (skeptic; group G29).
In Results 2.1.1; Methods 4.1, the manuscript reads "[...] transcriptomic data to the public collection, **providing both a resource-building component and an independent context for cross-dataset validation** ([Fig." (line 27).
Finding SK-16 reports something missing from Results 2.1.1; Methods 4.1; the referee looked in Results 2.1.1, Methods 4.1, Methods 4.2, Discussion, paragraph 3 and workspace (Supplementary Tables S1-S3 not supplied).
Finding SK-16 states the concern as follows. The paper does not report checking for patients or samples shared across cohorts: between public GEO/ArrayExpress series that re-deposit the same tumours, or between the ZZU in-house cohorts and published proteomic studies from the same hospital. If samples overlap, the 'independent' replications in Fig. 3 count the same patients more than once.

### 30. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding SK-10, written by one simulated referee (skeptic; group G30).
In Results 2.2.2, paragraph 2; Fig. 4J-M, the manuscript reads "dbGIST further linked MCM7 expression in tumor cells to clinically relevant [...] NIH risk grade, recurrence status, mitotic index, and imatinib resistance" (line 57).
Finding SK-10 states the concern as follows. The paper does not say how many patients fall in each clinical group in GSE162115 and GSE254762, or whether the tests in Fig. 4J-M treat cells or patients as the unit. If cells are the unit, thousands of cells from a few patients give very small p-values that reflect differences between patients, not between clinical groups.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (skeptic) wrote down 8 criteria; 6 led to a finding.
- A simulated referee (software-methods) wrote down 7 criteria; 7 led to a finding.

## Prior work named in findings

- **FP-15** names cBioPortal for Cancer Genomics (Cerami et al., Cancer Discovery 2012), cited in this manuscript's Methods as a data source, https://doi.org/10.1158/2159-8290.CD-12-0095. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-16** names Su M et al., IGF2-associated tumor cells and APOE-positive macrophages define an imatinib resistance-associated niche in gastrointestinal stromal tumors, Gastric Cancer 2026, https://doi.org/10.1007/s10120-026-01802-2. Its identifier resolved to this work (checked by literature.md).
- **FP-16** names Li Z et al., Targeting the SETD2-FTO-KIT pathway as a pharmacological strategy for TKI-refractory GIST, Acta Pharmaceutica Sinica B 2026, https://doi.org/10.1016/j.apsb.2026.07.016. Its identifier resolved to this work (checked by literature.md).
