# Finding check: paper.md

This check read 77 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 77 of them quote the manuscript word for word and give every required field, so they go on to the report. The 77 findings that passed fall into 28 groups that share text, a group label or a near-identical concern. Of 26 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for eLife: major revision. The study fits eLife’s genomics and aging scope, and the comparative observations warrant a revised Research Article. The main conclusions need a reproducible analysis of batch, overlap and group stability, calibrated gene selection and direct survival contrasts, with predictive and causal claims narrowed wherever the design cannot establish them. It rests on EV-1, EV-4, EV-5, EV-6, EV-8, EV-9, EV-10, EV-11, EV-13, EV-15, EV-18, EV-21 and EV-24. Of those, the defence refuted EV-6 and adjudication narrowed EV-8, EV-9, EV-11, EV-13, EV-15, EV-18 and EV-21: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for eLife: major revision. The central comparison needs evidence that the expression groups and overlaps survive the choice of controls, processing batches and clustering method. A substantial Research Article remains feasible with analyses of the existing panel and narrower claims about pathway dependence, prediction and the effect of the C08F11.7 transgene. It rests on SK-1, SK-2, SK-3, SK-5, SK-7, SK-8, SK-9, SK-10, SK-11 and SK-15. Of those, adjudication narrowed SK-1, SK-3, SK-9, SK-10 and SK-11: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for eLife: major revision. The three-group interpretation needs a comparison that accounts for reproductive state, study batches and the matched wild-type references, with a reproducible analysis of the signed expression patterns. The data could support a valuable comparative study if the authors also resolve the gene selection and correlation analyses and limit the claims of prediction, pathway dependence and gene-specific sufficiency to the evidence. It rests on FP-3, FP-4, FP-5, FP-7, FP-8, FP-9, FP-11, FP-12, FP-14 and FP-18. Of those, the defence refuted FP-3 and adjudication narrowed FP-4, FP-11, FP-12, FP-14 and FP-18: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, EV-2, SK-2, FP-2 and FP-4, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G1).
In Results, Magnitude of lifespan extension, Figures 1I, 2C–D and 4C–D, and Methods, Strains, the manuscript reads "Further, we found that daf-2 worms had the greatest magnitude of lifespan [...] different conditions in which worms are developed at 25°C until adulthood)." (line 25).
In Methods, Heatmap generation and Differential gene expression and enrichment analysis, Figure 4A,B and Figure S28, the manuscript reads "Heatmaps comparing gene expression across all of the long-lived mutants reveal [...] three distinct longevity groups ([Figure 4A,B](#fig4); [Figure S28](#figs28))." (line 49).
In Discussion, second paragraph and Methods, RNA sequencing through Heatmap generation, the manuscript reads "This research extends previous single mutant transcriptomic studies by [...] in order to facilitate direct comparison by reducing technical variation." (line 101).
In Methods, RNA sequencing and Bioinformatic Analysis through Heatmap generation, and Figures 5A and 6A, the manuscript reads "When experiments spanned two sequencing batches, the model included a batch term to account for this source of variation." (line 151).
In Methods, Strains and RNA isolation, Figure S6A–D, the manuscript reads "Figure S6. Transcriptomic analysis of long-lived glp-1 mutants. (A) Principal [...] analysis plot. (B) Heatmap comparing gene expression to wild-type (WT) worms." (line 217).
Finding EV-1 reports something missing from Methods, RNA sequencing and Bioinformatic Analysis through Heatmap generation, and Figures 5A and 6A; the referee looked in RNA sequencing and Bioinformatic Analysis (three GEO series), Read mapping and expression level estimation, Differential gene expression and enrichment analysis, Heatmap generation, Figures 5A and 6A legends and Data availability and Table S1 link (spreadsheet unavailable here).
Finding EV-2 reports something missing from Results, Magnitude of lifespan extension, Figures 1I, 2C–D and 4C–D, and Methods, Strains; the referee looked in Figure 1I legend and Results on lifespan ranking, Figure 2C–D strain key, Figure 4C–D and Figure S6 legends, Strains, RNA isolation and Differential gene expression and enrichment analysis and Tables S1 and S3 links (spreadsheets unavailable here).
Finding SK-2 reports something missing from Discussion, second paragraph and Methods, RNA sequencing through Heatmap generation; the referee looked in Methods, Strains, RNA isolation, RNA sequencing and Bioinformatic Analysis, Read mapping and expression level estimation, Differential gene expression and enrichment analysis, Heatmap generation, Figures 1I, 4A–B and 5A–6A, legends, Figures S1–S9, S19–S25 and S28, legends only and Data availability and Additional files, Table S1 (linked spreadsheet not supplied).
Finding FP-2 reports something missing from Methods, Strains and RNA isolation, Figure S6A–D; the referee looked in Methods, Strains, RNA isolation and Differential gene expression and enrichment analysis, Figure 1I and Figure S6 legends, Figure 4C,D and Figures 5A and 6A legends and Data availability and Table S1 link (workbook unavailable).
Finding FP-4 reports something missing from Methods, Heatmap generation and Differential gene expression and enrichment analysis, Figure 4A,B and Figure S28; the referee looked in Methods, RNA sequencing and Bioinformatic Analysis through Heatmap generation, Figure 4A,B, Figures 5A and 6A, Figures S1–S9 and S28 legends, Discussion, comparison under the same conditions and temporal variation and Data availability.
Finding EV-1 states the concern as follows. The authors report clustering by batch and mutant background, but give no map of the libraries, batches and wild-type controls used for each mutant. A batch term in some DESeq2 contrasts does not establish that the joint heatmap, lifespan correlations or one-way comparisons using 18 wild-type replicates separate strain from sequencing series.
The defence pass verdict is confirmed for EV-1, EV-2, SK-2, FP-2 and FP-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-4, SK-7 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G2).
In Results, Figure 2A–B and Table S3, counts of correlated genes, the manuscript reads "Using this analysis, we found that there are 853 genes whose expression levels [...] correlated with longevity when FUdR is present ([Figure 2A](#fig2); Table S3)." (line 35).
In Results, Figure 2A–B and Discussion, second paragraph, the manuscript reads "Throughout the genome there were 853 genes positively correlated with lifespan [...] and 1459 genes positively correlated with lifespan on plates with 25 µM FUdR." (line 37).
In Results, Figure 2A–D and Methods, Statistical Analysis, the manuscript reads "Individual genes exhibited R-squared values as high as 0.901 (p=0.0004) for [...] or 0.833 (p=0.0028) for negatively correlated genes ([Figure 2D](#fig2))." (line 39).
Finding EV-4 reports something missing from Results, Figure 2A–B and Discussion, second paragraph; the referee looked in Results, Expression of specific single genes, Figure 2A–D legend, Differential gene expression and enrichment analysis, Statistical Analysis and Table S3 link (spreadsheet unavailable here).
Finding SK-7 reports something missing from Results, Figure 2A–B and Table S3, counts of correlated genes; the referee looked in Results, Magnitude of lifespan extension differs between long-lived mutants and Expression of specific single genes at young adulthood is highly correlated with longevity, Figure 2A–D legend, Methods, Lifespan, Differential gene expression and enrichment analysis and Statistical Analysis and Additional files, Table S3 (linked spreadsheet not supplied).
Finding FP-7 reports something missing from Results, Figure 2A–D and Methods, Statistical Analysis; the referee looked in Results, Expression of specific single genes at young adulthood, Figure 2A–D legend, Methods, Differential gene expression and enrichment analysis and Statistical Analysis and Table S3 link (workbook unavailable).
Finding EV-4 states the concern as follows. The text moves from differentially expressed genes to a genome-wide search without defining the tested set or the cutoff for counting a correlation. The 0.01 false discovery rate applies to mutant versus wild-type expression, leaving the number of chance associations across genes and the two lifespan conditions unknown.
The defence pass verdict is confirmed for EV-4, SK-7 and FP-7.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-5, SK-8 and FP-8, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Discussion, second paragraph and Figure 2C–D, the manuscript reads "Combined, these results suggest that gene expression at young adulthood can be predictive of lifespan." (line 37).
In Results, Figure 2C–D, and Discussion, first two paragraphs, the manuscript reads "The expression of these genes can be used as a predictor of longevity." (line 101).
Finding SK-8 reports something missing from Discussion, second paragraph and Figure 2C–D; the referee looked in Results, Expression of specific single genes at young adulthood is highly correlated with longevity, Figure 2A–D legend, Discussion, second paragraph, Methods, Lifespan, RNA isolation and Statistical Analysis and Additional files, Table S3 (linked spreadsheet not supplied).
Finding EV-5 states the concern as follows. The strongest associations were selected and evaluated in the same small panel of long-lived genotypes. Relating their expression to two lifespan series reuses genotypes and does not measure prediction error for a new strain or an individual worm.
The defence pass verdict is confirmed for EV-5, SK-8 and FP-8.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 4. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-6, SK-5 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G4).
In Results, Figure 3 and Figure S27, and Methods, Overlap analysis and Overlap between gene sets, the manuscript reads "To determine the significance of each overlap, we compared the observed number [...] [Figure S26](#figs26)) and downregulated genes ([Figure S26](#figs26),S27)." (line 43).
In Results, pairwise overlap, Figure 3 and Figure S27, Methods, Overlap analysis, the manuscript reads "All of the long-lived mutants showed a significant degree of overlap with [...] mutants suggesting that shared common pathways are promoting longevity." (line 45).
Finding EV-6 reports something missing from Results, Figure 3 and Figure S27, and Methods, Overlap analysis and Overlap between gene sets; the referee looked in Results on pairwise overlap, Figure 3 and Figure S27 legends, Differential gene expression and enrichment analysis, Overlap analysis and Overlap between gene sets and Table S1 link (spreadsheet unavailable here).
Finding SK-5 reports something missing from Results, Figure 3 and Figure S27, pairwise overlap tests; the referee looked in Results, Highly significant degree of overlap in differentially expressed genes between pairs of long-lived mutants, Methods, Differential gene expression and enrichment analysis, Overlap analysis and Overlap between gene sets, Figures 3, S26 and S27 legends and Additional files, Table S1 (linked spreadsheet not supplied).
Finding FP-5 reports something missing from Results, pairwise overlap, Figure 3 and Figure S27, Methods, Overlap analysis; the referee looked in Methods, Differential gene expression and enrichment analysis, Overlap analysis and Overlap between gene sets, Figures 3, 5A, 6A, S26 and S27 legends, Results, Highly significant degree of overlap and Table S1 link (workbook unavailable).
Finding SK-5 states the concern as follows. Uniform random lists need not reproduce the overlap of null differential-expression lists. Genotypes may share unusually detectable genes, and if a wild-type estimate is reused, an error in it moves both mutant contrasts in the same direction even in the absence of shared regulation.
The defence pass verdict is refuted for EV-6 and confirmed for SK-5 and FP-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 5. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-8 and SK-3, written by two simulated referees (evidence-statistics and skeptic; group G5).
In Results, Figure 4A–B and Figure S28, whole heat map, the manuscript reads "Heatmaps comparing gene expression across all of the long-lived mutants reveal [...] three distinct longevity groups ([Figure 4A,B](#fig4); [Figure S28](#figs28))." (line 49).
In Results, Figure 4A–B and Figure S28, and Methods, Heatmap generation, the manuscript reads "A. **A heat map comparing eight of the nine-long lived mutants indicates that the mutants cluster into two groups based on gene expression.**" (line 51).
Finding EV-8 reports something missing from Results, Figure 4A–B and Figure S28, and Methods, Heatmap generation; the referee looked in Results on the three longevity groups, Figure 4A–B and Figure S28 legends, Read mapping and expression level estimation, Heatmap generation, Weighted Venn diagrams and UpSetR plots and Discussion on ife-2.
Finding SK-3 reports something missing from Results, Figure 4A–B and Figure S28, whole heat map; the referee looked in Results, Long-lived genetic mutants segregate into three distinct longevity groups based on gene expression, Figure 4A–B and Figure S28 legends, Methods, Heatmap generation, Weighted Venn diagrams and Statistical Analysis and Discussion, paragraph beginning “At the same time”.
Finding EV-8 states the concern as follows. The per-comparison rlog transform does not explain assembly of the joint matrix, choice of genes, scaling, distance, linkage or the three-way cut. The text gives no robustness check for the ife-2 group under resampling or alternative feature choices.
The defence pass verdict is confirmed for EV-8 and SK-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-9, SK-4 and FP-10, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Results, Figure 4C,D, and Table S4 description, the manuscript reads "Genes that are downregulated in group 2 worms (eat-2, osm-5) show a much [...] (daf-2, nuo-6, isp-1, glp-1) than with genes downregulated in group 1 worms." (line 51).
In Results, Figure 4C–D, comparison of the opposing signatures, the manuscript reads "Interestingly, some groups of genes upregulated in group 1 were found to be [...] 2 mutants osm-5 and eat-2, while only 2 are also downregulated in group 2." (line 53).
Finding EV-9 reports something missing from Results, Figure 4C–D and paragraph reporting the 507 and 498 genes; the referee looked in Group membership in Figure 4A and Figure S28, Figure 4C–D legend and associated counts, Results describing Table S4 (spreadsheet unavailable here) and Overlap analysis and Overlap between gene sets.
Finding EV-9 states the concern as follows. The four-strain selection rule, full six-strain denominators and concordant versus opposing counts, and effects in clk-1 and sod-2 are unavailable. The strength of opposition for the full group cannot be inferred from the four-strain counts.
The defence pass verdict is confirmed for EV-9 and downgraded for SK-4 and FP-10.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-11, SK-1, SK-20, SK-21 and FP-11, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G7).
In Figures 5A,B and 6A,B, Discussion, group-specific pathways, and Conclusions, the manuscript reads "These results suggest that group 1 longevity mutants rely on the DAF-16 stress [...] pathway to promote longevity while group 2 mutants utilize other pathways." (line 57).
In Figure 6A–B, ATFS-1 target expression and reliance on the mitochondrial unfolded protein response, the manuscript reads "These results suggest that group 1 longevity mutants rely on the mitoUPR pathway to promote longevity while group 2 and group 3 mutants utilize other pathways." (line 61).
In Discussion, opening paragraph and paragraphs on innate immunity and translation, the manuscript reads "Genes involved in metabolism, immunity, translation and stress resilience were found to be central regulators of longevity." (line 99).
In Discussion on group differences and Conclusions, interpreting Figures 5A–B and 6A–B, the manuscript reads "Moreover, the observation that many genes that are upregulated in group 1 [...] the same pathways can be modulated in opposite directions to increase lifespan." (line 105).
Finding EV-11 states the concern as follows. The opposing target profiles do not establish that either direction causes the longevity advantage. Group-specific dependence on DAF-16 or the mitoUPR would require evidence that counteracting the inferred change selectively reduces that advantage relative to treated WT.
The defence pass verdict is confirmed for EV-11, SK-1, SK-20, SK-21 and FP-11.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 8. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-10, EV-29, SK-9 and FP-9, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G8).
In Figures 5B, 6B and S29, Results on pathway targets and References 38 and 58, the manuscript reads "A heat map of the top 61 high confidence ATFS-1 target genes from Soo et al. [...] (mitoUPR) pathway in group 1 mutants but not in group 2 or group 3 mutants." (line 61).
In Results, transcription factor analysis, and Figure S31, the manuscript reads "There were 33 transcription factors that were found to be significantly [...] group 2 longevity mutants, while only 5 are modulated in the same direction." (line 267).
Finding EV-10 reports something missing from Results, transcription factor analysis, and Figure S31; the referee looked in Results describing inference and motif enrichment, Figure S31 legend, Methods from Read mapping through Overlap between gene sets and Statistical Analysis and Table S5 link (spreadsheet unavailable here).
Finding EV-29 reports something missing from Figures 5B, 6B and S29, Results on pathway targets and References 38 and 58; the referee looked in Results on DAF-16 and ATFS-1, Figures 5B, 6B and S29 legends, Heatmap generation, References, including 38 and 58 and Additional files and figure index (no gene lists or images supplied here).
Finding SK-9 reports something missing from Results, transcription factor analysis and Figure S31, Venn diagram; the referee looked in Results, transcription factor inference and motif enrichment paragraphs, Figures 5B, 6B, S29–S31 legends, Methods, Differential gene expression and enrichment analysis through Statistical Analysis and Additional files, Table S5 (linked spreadsheet not supplied).
Finding FP-9 reports something missing from Results, transcription factor analysis, Figure S31; the referee looked in Results, two paragraphs on transcription factor inference and motif enrichment, Figure S31 legend, Methods, RNA sequencing and Bioinformatic Analysis through Overlap between gene sets and Statistical Analysis and Table S5 link (workbook unavailable).
Finding EV-10 states the concern as follows. Promoter motif enrichment alone cannot assign activation or repression, and the analysis gives no reproducible rule for combining it with expression inference or combining strains within each group. The two direction categories account for 30 of 33 factors, leaving three unclassified in the text.
The defence pass verdict is confirmed for EV-10, EV-29, SK-9 and FP-9.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-13, SK-10 and FP-12, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G9).
In Abstract and Results, Figure 7A–C and Figures S33–S34, the manuscript reads "There were 196 genes that were found to be significantly upregulated in six or [...] immunity, defense and metabolism ([Figure 7B](#fig7), [Figure S33](#figs33))." (line 71).
Finding EV-13 states the concern as follows. The Results assign enrichment to genes up in at least seven strains, and the Abstract discusses genes down in at least six. The discrepancies with Figure 7 remain unresolved without the actual input lists, reasons for different cutoffs, eligible background, term counts and adjusted results for each set.
The defence pass verdict is confirmed for EV-13, SK-10 and FP-12.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-18, SK-11, SK-14, FP-14 and FP-15, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G10).
In Results, RNAi screen heading and interpretation of the seven follow-up knockdowns, the manuscript reads "Individual genes that are modulated in the majority of long-lived mutants are required for lifespan extension and resistance to stress" (line 75).
In Results, Figures 8B–C, 9B–D and S38, and Discussion on general pro-longevity factors, the manuscript reads "We found that RNAi targeting all of these genes decreased lifespan in both [...] and not specifically required for the extended longevity of nuo-6 worms." (line 79).
In Results, Figure 9B–D and Discussion, paragraph beginning “While our data identify”, the manuscript reads "Surprisingly, we found that RNAi targeting each of these genes did not decrease [...] in a trend towards decreased lifespan in eat-2 worms ([Figure 9C,D](#fig9))." (line 85).
In Figure 9A–D and Discussion, interpretation of the three follow-up genes, the manuscript reads "(B) Knockdown of C08F11.7, ugt-62 or K05C4.9 did not decrease the longevity of group 1 daf-2 mutants." (line 87).
Finding EV-18 reports something missing from Results, Figures 8B–C, 9B–D and S38, and Discussion on general pro-longevity factors; the referee looked in RNAi Results on nuo-6, wild type and the three other strains, Figures 8B–C, 9B–D and S38 legends, Targeted RNAi lifespan screen and Statistical Analysis and Discussion on general effects and knockdown efficiency.
Finding EV-18 states the concern as follows. Whether any of the seven knockdowns preferentially reduces the nuo-6 survival advantage, or the three finalists affect groups differently, remains open. The text lacks matched genotype-by-treatment estimates and intervals relative to empty vector and evidence of comparable depletion across backgrounds.
The defence pass verdict is confirmed for EV-18, SK-11, FP-14 and FP-15 and downgraded for SK-14.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-15, EV-16, SK-22 and FP-13, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G11).
In Results, initial RNAi screen, Figures S35–S36 and Figure 8, the manuscript reads "Among the genes tested in daf-2 mutants, we found that the majority of RNAi [...] found that modestly increased or decreased longevity ([Figure S35](#figs35))." (line 79).
In Results, selection of seven and then three genes, Figure S37 and Methods, Targeted RNAi lifespan screen, the manuscript reads "To compare the results of the RNAi lifespan screen across trials, weighted [...] as (mortality – mortality of EV)/(mortality of daf-16 RNAi – mortality of EV)." (line 279).
Finding EV-15 reports something missing from Results, selection of seven and then three genes, Figure S37 and Methods, Targeted RNAi lifespan screen; the referee looked in Results on weighted mortality and selection relative to DC2.5, Figure S37 legend, Targeted RNAi lifespan screen and Lifespan and Statistical Analysis.
Finding EV-16 reports something missing from Results, initial RNAi screen, Figures S35–S36 and Figure 8; the referee looked in Figures S35–S38 legends, Results and Figure 8 legend, Targeted RNAi lifespan screen and Statistical Analysis and Discussion on positive hits and retesting.
Finding SK-22 reports something missing from Figure S37, weighted mortality and Results, selection of candidates for Figure 8; the referee looked in Results, targeted RNAi screen, selection of seven and then three genes, Methods, Targeted RNAi lifespan screen and Statistical Analysis and Figures S35–S38 and 8 legends.
Finding FP-13 reports something missing from Targeted RNAi lifespan screen, Figures S35–S37 and Results, selection of hits; the referee looked in Methods, Lifespan, Targeted RNAi lifespan screen and Statistical Analysis, Results, RNAi screen and prioritization of three genes and Figure 8 and Figures S35–S38 legends (plots unavailable).
Finding EV-15 states the concern as follows. The rule for advancing seven hits, mortality endpoint, time origin and treatment of removals in the screen are unspecified. Without trial-level control values, unscaled effects, scores, aggregation rules and direct survival contrasts, the sensitivity of both selection rounds to small control differences remains unclear.
The defence pass verdict is confirmed for EV-15, SK-22 and FP-13 and downgraded for EV-16.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 12. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-21, EV-22, EV-23 and FP-21, written by two simulated referees (evidence-statistics and practitioner; group G12).
In Figures 8B–C, 9B–D, 10A–G and S38, and Methods, Statistical Analysis, the manuscript reads "(B) We confirmed that these genes decrease lifespan in nuo-6 worms. (C) Knocking down these genes was also found to decreased wild-type lifespan." (line 81).
In Methods, Lifespan, and Figure 1A–I, the manuscript reads "Worms with internal hatching or externalization of internal organs were removed from the study." (line 135).
In Methods, Lifespan and Targeted RNAi lifespan screen, and Figures S35–S37, the manuscript reads "The resulting eggs were placed on RNAi plates to start the lifespan study." (line 179).
Finding EV-21 reports something missing from Figures 8B–C, 9B–D, 10A–G and S38, and Methods, Statistical Analysis; the referee looked in Figure 1, Figures 8–10 and Figures S35–S38 legends, Lifespan and Targeted RNAi lifespan screen, Heat, pathogen, osmotic, paraquat and anoxia assay Methods, Statistical Analysis and Data availability.
Finding EV-22 reports something missing from Methods, Lifespan, and Figure 1A–I; the referee looked in Lifespan and Statistical Analysis, Results, Magnitude of lifespan extension, Figure 1A–I legend and RNAi and overexpression lifespan legends and Data availability.
Finding FP-21 reports something missing from Methods, Lifespan, adult survival in the absence of FUdR; the referee looked in Methods, Lifespan, Targeted RNAi lifespan screen and Statistical Analysis, Results, Magnitude of lifespan extension and Figure 1A–I and Figure 10A–D legends.
Finding EV-21 states the concern as follows. The independent runs and plates behind each Figure 8 and S38 confirmation, any reuse of screened animals or controls, and trial-specific effect estimates are unresolved. The follow-up analyses do not specify how trial, plate or shared-control dependence entered the uncertainty estimates.
The defence pass verdict is confirmed for EV-21, EV-22 and FP-21 and downgraded for EV-23.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 13. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-24, SK-15 and FP-18, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G13).
In Results, Figure 10A–C and E–G, single transgenic strains, the manuscript reads "In measuring the lifespan of these strains, we found that overexpression of [...] and K05C4.9 overexpression decreased lifespan ([Figure 10C](#fig10))." (line 91).
In Results, Figure 10A–G and Methods, Strains, the manuscript reads "(A) Overexpression (OE) of C08F11.7 significantly increased lifespan, while overexpression of ugt-62 (B) or K05C4.9 (C) decreased longevity." (line 93).
Finding EV-24 reports something missing from Figure 10A–G, Methods, Strains, and Results on ubiquitous overexpression; the referee looked in Strains, Results, Overexpression of individual upregulated genes, Figure 10A–G legend and Discussion of lifespan and stress phenotypes.
Finding SK-15 reports something missing from Results, Figure 10A–C and E–G, single transgenic strains; the referee looked in Methods, Strains, Lifespan and stress assays, Results, Overexpression of individual upregulated genes can increase stress resistance and lifespan, Figure 10A–I legend and genotypes and Discussion, RNAi follow-up and overexpression paragraph.
Finding FP-18 reports something missing from Results, Figure 10A–G and Methods, Strains; the referee looked in Methods, Strains and Lifespan, Results, Overexpression of individual upregulated genes can increase stress resistance and lifespan, Figure 10A–I legend and Discussion, interpretation of K05C4.9 dosage.
Finding EV-24 states the concern as follows. Each gene is represented by one listed integration with its own promoter and mCherry marker configuration, compared with wild type. Repeating survival assays on the same line cannot separate a gene effect from its insertion, marker or background, particularly for C08F11.7, the only single construct reported to extend life.
The defence pass verdict is confirmed for EV-24, SK-15 and FP-18.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 14. An optional concern raised by 1 of 3 simulated referees

It comes from findings EV-12 and EV-30, written by one simulated referee (evidence-statistics; group G14).
In Results, comparison with published profiles, Figures S19–S25 and Table S2, the manuscript reads "In each case, we observed a highly significant degree of overlap ([Figure S19](#figs19)-[S25](#figs25))." (line 31).
In Results, comparison with aging, and Figure S32, the manuscript reads "Interestingly, group 1 longevity mutants exhibited a greater number of [...] direction as genes that are modulated during aging ([Figure S32](#figs32))." (line 67).
Finding EV-12 reports something missing from Results, comparison with aging, and Figure S32; the referee looked in Results describing aging and Table S6, Figure S32 legend, Methods, Overlap analysis through Overlap between gene sets, Reference 39 and Table S6 link (spreadsheet unavailable here).
Finding EV-30 reports something missing from Results, comparison with published profiles, Figures S19–S25 and Table S2; the referee looked in Results immediately before Figure 2, Figures S19–S25 legends, Overlap analysis and Overlap between gene sets and Additional files, Table S2 link (spreadsheet unavailable here).
Finding EV-12 states the concern as follows. The age contrast, source list, jointly eligible genes and four overlap counts per strain are unspecified. Without expectations preserving the directional totals, an excess beyond list composition cannot be assessed.
The defence pass verdict is downgraded for EV-12 and confirmed for EV-30.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 15. An uncertain concern raised by 2 of 3 simulated referees

It comes from findings EV-25 and SK-16, written by two simulated referees (evidence-statistics and skeptic; group G15).
In Figure 10D and Results on combined overexpression, the manuscript reads "(D) Overexpression of C08F11.7 and ugt-62 combined increased lifespan to a greater extent than either gene alone." (line 93).
Finding EV-25 reports something missing from Figure 10D and Results on combined overexpression; the referee looked in Overexpression Results, Figure 10A–D legend, Strains, Lifespan and Statistical Analysis and figures/index.md, Figure 10 (legend only).
Finding SK-16 reports something missing from Results, Figure 10D, double versus single overexpression; the referee looked in Results, Overexpression of individual upregulated genes can increase stress resistance and lifespan, Figure 10A–D legend, sample sizes and test description and Methods, Lifespan and Statistical Analysis.
Finding EV-25 states the concern as follows. The text does not identify a matched double-versus-C08F11.7 or double-versus-ugt-62 test, a trial-adjusted survival difference or its uncertainty. An incremental benefit remains unverified.
The defence pass verdict is downgraded for EV-25 and SK-16.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 16. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-19, written by one simulated referee (skeptic; group G16).
In Abstract, last sentence, the manuscript reads "Overall, the shared longevity genes identified in this work offer potential targets to promote healthy aging and decrease age-onset disease." (line 5).
Finding SK-19 states the concern as follows. The Abstract closes on possible health and disease applications without explicitly stating that age-related function and disease outcomes were not tested. The ugt-62 line shows why longer survival in selected challenges cannot establish a general health benefit.
The defence pass verdict is downgraded for SK-19.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 17. An optional concern raised by 3 of 3 simulated referees

It comes from findings EV-20, SK-12 and FP-24, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G17).
In Results, heading immediately before Figure 8, and Figure 10E–I, the manuscript reads "Individual genes that are modulated in the majority of long-lived mutants are required for lifespan extension and resistance to stress" (line 75).
Finding EV-20 reports something missing from Results, heading immediately before Figure 8, and Figure 10E–I; the referee looked in RNAi Results and Figures 8B–C, 9B–D and S35–S38, Overexpression Results and Figure 10E–I and Targeted RNAi lifespan screen and stress assay Methods.
Finding EV-20 states the concern as follows. The RNAi experiments measure lifespan, while the stress experiments test overexpression. Improved survival of an overexpression strain under a challenge cannot show that the endogenous gene is required for stress resistance.
The defence pass verdict is confirmed for EV-20, SK-12 and FP-24.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 18. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-19 and FP-16, written by two simulated referees (evidence-statistics and practitioner; group G18).
In Figure 9C, corresponding Results and Discussion, paragraph beginning “While our data”, the manuscript reads "[...] **while RNAi targeting K05C4.9 significantly decreased ife-2 lifespan and resulted in a trend towards decreased lifespan in eat-2 worms ([Figure 9C,D](#fig9)).**" (line 85).
In Discussion, paragraph on C08F11.7, ugt-62 and K05C4.9, Figure 9C, the manuscript reads "(C) Knockdown of C08F11.7 or ugt-62 but not K05C4.9 decreased lifespan in group 2 eat-2 mutants." (line 87).
Finding EV-19 states the concern as follows. The collective description in the Discussion still overstates the eat-2 result. The supplied text gives no effect estimate or interval for K05C4.9 in that strain.
The defence pass verdict is confirmed for EV-19 and FP-16.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-19, written by one simulated referee (practitioner; group G19).
In Results, Figure 10A,F, and Discussion, C08F11.7 stress resistance, the manuscript reads "[...] enhanced in worms overexpressing C08F11.7 or ugt-62. **(F) C08F11.7 OE worms also showed enhanced resistance to bacterial pathogens (P. aeruginosa strain PA14).**" (line 93).
Finding FP-19 states the concern as follows. The legend and Discussion still generalize to bacterial pathogen resistance. A matched comparison of challenged and unchallenged survival effects is missing, and this single-strain assay does not separate exposure, tolerance and pathogen control.
The defence pass verdict is downgraded for FP-19.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 20. An optional concern raised by 3 of 3 simulated referees

It comes from findings EV-17, SK-13 and FP-22, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G20).
In Conclusions, Results on RNAi selection and Discussion on unconfirmed knockdown, the manuscript reads "While most individual differentially expressed genes do not exhibit a [...] expressed genes can affect both lifespan and stress resistance individually." (line 125).
Finding EV-17 states the concern as follows. The Conclusions extend a result for selected clones to all differentially expressed genes. A reconciled denominator and the fraction without a detected effect in each assigned background are missing.
The defence pass verdict is downgraded for EV-17 and confirmed for SK-13 and FP-22.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 21. An optional concern raised by 2 of 3 simulated referees

It comes from findings FP-3 and EV-28, written by two simulated referees (evidence-statistics and practitioner; group G21).
In Methods, RNA isolation, and Discussion, growth and biosynthesis versus defense and repair, the manuscript reads "Briefly, pre-fertile young adult worms were washed three times in M9 buffer and frozen in TRIZOL." (line 139).
Finding FP-3 reports something missing from Methods, RNA isolation, and Discussion, growth and biosynthesis versus defense and repair; the referee looked in Introduction, mutant pathways, Methods, Strains, Lifespan, RNA isolation and Heatmap generation, Results, Long-lived genetic mutants segregate into three distinct longevity groups and Figure S32 legend and Table S6 link (workbook unavailable).
Finding EV-28 reports something missing from Methods, RNA isolation, Introduction on germline ablation, and Results on group 1 target expression; the referee looked in Introduction describing the glp-1 model, RNA isolation and expression level estimation, Results on DAF-16 and ATFS-1 profiles and Figures 4C–D, 5A–B, 6A–B and S6 legends.
Finding EV-28 states the concern as follows. The whole-animal comparison includes a germline-deficient mutant. Loss of a tissue can lower its transcripts and increase the relative abundance of somatic transcripts without any increase in transcription within those cells, which complicates assigning glp-1 target changes to pathway activation.
The defence pass verdict is refuted for FP-3 and confirmed for EV-28.
As proposed, it can be fixed in the text, at the cost of a change of wording.
The paper answers it, but far from the claim, so a referee may misread it the same way: bring the answer next to the claim it qualifies.

### 22. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-17, written by one simulated referee (practitioner; group G22).
In Methods, Strains and Targeted RNAi lifespan screen, Figures 8B,C and 9A–D, the manuscript reads "To identify differentially expressed genes that can affect lifespan [...] in daf-2 or nuo-6 mutants and the resulting effect on lifespan was quantified." (line 81).
Finding FP-17 reports something missing from Methods, Strains and Targeted RNAi lifespan screen, Figures 8B,C and 9A–D; the referee looked in Methods, Strains, Lifespan, RNA isolation and Targeted RNAi lifespan screen, Figures 8, 9 and S35–S38 legends and Discussion, innate immunity and explanations for negative RNAi results.
Finding FP-17 states the concern as follows. The transcriptional ranking comes from OP50-fed worms, while the RNAi plates are identified by clone library without specifying the bacterial host or whether the candidate inductions persist on empty-vector food. This matters for an immunity and metabolism signature because Das et al. (2025) found 26 E. coli mutants that extended worm lifespan and linked these diets to oxidative stress and the mitochondrial unfolded protein response.
The defence pass verdict is confirmed for FP-17.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-14, written by one simulated referee (evidence-statistics; group G23).
In Methods, Targeted RNAi lifespan screen, Results on clone selection and Figures S35–S36, the manuscript reads "We found that several of these clones did not grow after two attempts leaving [...] these clones were tested in daf-2 mutants and 63 were tested in nuo-6 mutants." (line 179).
Finding EV-14 states the concern as follows. The 52 daf-2 and 63 nuo-6 allocations account for 115 of the 116 clones reported as tested. No candidate-level record reconciles library availability, growth, strain assignment, completed initial assays, exclusions and retests.
The defence pass verdict is confirmed for EV-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 24. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-26 and FP-20, written by two simulated referees (evidence-statistics and practitioner; group G24).
In Methods, Paraquat assay, and Results, Figure 10G, the manuscript reads "To assess chronic oxidative stress resistance, day 1 adult worms were placed in [...] with 4 mM Paraquat and 100 µL FUdR, prepared 3 days before the experiment" (line 195).
Finding EV-26 reports something missing from Methods, Paraquat assay, and Results, Figure 10G; the referee looked in Lifespan and Paraquat assay, Bacterial pathogen stress assay and Anoxia assay for the other FUdR regimens and Figure 10G legend and associated Results.
Finding FP-20 reports something missing from Methods, Paraquat assay; the referee looked in Methods, Lifespan, Bacterial pathogen stress assay, Paraquat assay and Anoxia assay and Figure 10G legend and citing Results paragraph.
Finding EV-26 states the concern as follows. The paraquat method gives a volume of FUdR without a stock concentration or medium volume, so the final co-exposure cannot be recovered. The other protocols use different FUdR regimens and the 25 µM statement concerns lifespan assays.
The defence pass verdict is confirmed for EV-26 and FP-20.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

### 25. An optional concern raised by 3 of 3 simulated referees

It comes from findings EV-7, EV-31, SK-18 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G25).
In Figure S27, percentages above the bars, Figure 3 and Methods, Overlap between gene sets, the manuscript reads "Degree of overlap of significantly downregulated genes between pairs of [...] genes for the strain indicated in the graph title on top of each graph." (line 259).
Finding EV-7 states the concern as follows. The legend excludes daf-2 from the significant eat-2 overlaps while including eat-2 among all significant daf-2 overlaps. The same two lists and background must give the same Fisher test when the strain order is reversed, even if the percentages differ.
The defence pass verdict is confirmed for EV-7, EV-31, SK-18 and FP-6.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 26. An uncertain concern raised by 3 of 3 simulated referees

It comes from findings EV-3, SK-6 and FP-1, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G26).
In Results, Magnitude of lifespan extension, Figure 1A–I and Figure 2C,D, the manuscript reads "Further, we found that daf-2 worms had the greatest magnitude of lifespan [...] different conditions in which worms are developed at 25°C until adulthood)." (line 25).
In Results, Expression of specific single genes, Figure 2C–D and Methods, Statistical Analysis, the manuscript reads "Individual genes exhibited R-squared values as high as 0.901 (p=0.0004) for [...] or 0.833 (p=0.0028) for negatively correlated genes ([Figure 2D](#fig2))." (line 39).
Finding EV-3 reports something missing from Results, Expression of specific single genes, Figure 2C–D and Methods, Statistical Analysis; the referee looked in Results and Figure 2C–D legend, Lifespan, Differential gene expression and enrichment analysis, Statistical Analysis and Table S3 link (spreadsheet unavailable here).
Finding FP-1 reports something missing from Results, Magnitude of lifespan extension, Figure 1A–I and Figure 2C,D; the referee looked in Results, first two subsections, Figure 1A–I and Figure 2C,D legends (images unavailable), Methods, Lifespan and Statistical Analysis and Table S3 link (workbook unavailable).
Finding EV-3 states the concern as follows. Figure 2 lists nine strains, but the expression and lifespan summaries, number of independent pairs and correlation test are unspecified. Assuming one pair per strain, a two-sided Pearson test gives p ≈ 0.0000925 and 0.000594 for the reported R² values, respectively, so the reported p-values need another explanation.
The defence pass verdict is confirmed for EV-3, SK-6 and FP-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 27. An uncertain concern raised by 2 of 3 simulated referees

It comes from findings SK-17 and FP-23, written by two simulated referees (practitioner and skeptic; group G27).
In Figure 10G, paraquat survival, the manuscript reads "(G) Resistance to oxidative stress (4 mM paraquat) was increased in C07F11.7 OE and ugt-62 OE worms." (line 93).
Finding SK-17 states the concern as follows. Figure 10G names C07F11.7, and the supplied material contains no scoring record or plotted curve label that ties this assay to PHX6868/sybIs6868.
The defence pass verdict is confirmed for SK-17 and FP-23.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

## Before submission, once the code is final

### 28. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-27, written by one simulated referee (evidence-statistics; group G28).
In Discussion, online expression viewer, Methods, RNA sequencing and Bioinformatic Analysis, and Data availability, the manuscript reads "The tool is online for everyone to use and can generate graphs comparing gene [...] observed are statistically significant and provide access to the raw data." (line 121).
Finding EV-27 reports something missing from Discussion, online expression viewer, Methods, RNA sequencing and Bioinformatic Analysis, and Data availability; the referee looked in Discussion, mutant comparison viewer, RNA sequencing and Bioinformatic Analysis through Heatmap generation, Data availability (GSE179825, GSE93724, GSE110984), Additional files, Tables S1–S7 links only and Workspace file inventory and figures/index.md.
Finding EV-27 states the concern as follows. The three GEO series and live viewer are identified, but the supplied text does not point to a fixed version of the combined expression matrix, sample annotations and statistical results used by the viewer. With only links to the tables here, I could not establish whether the displayed values and significance calls can be regenerated from a particular release.
The defence pass verdict is confirmed for EV-27.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (evidence-statistics): major concerns: EV-1 (concern 1), EV-2 (concern 1), EV-4 (concern 2), EV-5 (concern 3), EV-8 (concern 5), EV-9 (concern 6), EV-11 (concern 7), EV-10 (concern 8), EV-29 (concern 8), EV-13 (concern 9), EV-18 (concern 10), EV-15 (concern 11), EV-16 (concern 11), EV-21 (concern 12), EV-22 (concern 12), EV-23 (concern 12) and EV-24 (concern 13); minor concerns: EV-12 (concern 14), EV-30 (concern 14), EV-20 (concern 17), EV-19 (concern 18), EV-17 (concern 20), EV-28 (concern 21), EV-14 (concern 23), EV-26 (concern 24), EV-7 (concern 25), EV-31 (concern 25) and EV-27 (concern 28); questions for the authors: EV-25 (concern 15) and EV-3 (concern 26).
- A simulated referee (practitioner): major concerns: FP-2 (concern 1), FP-4 (concern 1), FP-7 (concern 2), FP-8 (concern 3), FP-5 (concern 4), FP-10 (concern 6), FP-11 (concern 7), FP-9 (concern 8), FP-12 (concern 9), FP-14 (concern 10), FP-15 (concern 10), FP-13 (concern 11), FP-21 (concern 12) and FP-18 (concern 13); minor concerns: FP-24 (concern 17), FP-16 (concern 18), FP-19 (concern 19), FP-22 (concern 20), FP-20 (concern 24) and FP-6 (concern 25); questions for the authors: FP-17 (concern 22), FP-1 (concern 26) and FP-23 (concern 27).
- A simulated referee (skeptic): major concerns: SK-2 (concern 1), SK-7 (concern 2), SK-8 (concern 3), SK-5 (concern 4), SK-3 (concern 5), SK-4 (concern 6), SK-1 (concern 7), SK-20 (concern 7), SK-21 (concern 7), SK-9 (concern 8), SK-10 (concern 9), SK-11 (concern 10), SK-14 (concern 10), SK-22 (concern 11) and SK-15 (concern 13); minor concerns: SK-19 (concern 16), SK-12 (concern 17), SK-13 (concern 20) and SK-18 (concern 25); questions for the authors: SK-16 (concern 15), SK-6 (concern 26) and SK-17 (concern 27).

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 5 led to a finding.

## Prior work named in findings

- **SK-20** names Soo, Traa, Rudich (2023), Genetic basis of enhanced stress resistance in long-lived mutants highlights key role of innate immunity in determining longevity, ref. 27, https://doi.org/10.1111/acel.13740. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-20** names Pan et al. (2007), Inhibition of mRNA translation extends lifespan in Caenorhabditis elegans, ref. 40, https://doi.org/10.1111/j.1474-9726.2006.00266.x. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-1** names Kenyon et al. (1993), A C. elegans mutant that lives twice as long as wild type, manuscript ref. 1, https://doi.org/10.1038/366461a0. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-2** names Wu QY et al. (2025), Histone deacetylase HDA-5 regulates lipid metabolism through H4K5 and H4K8 acetylation in Caenorhabditis elegans, https://doi.org/10.1016/j.jbc.2025.110893. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-3** names Kaushik N et al. (2025), Temporal transcriptomic profiling reveals distinct age-associated gene expression signatures in gonads under reduced insulin/IGF-1 signaling in Caenorhabditis elegans, https://doi.org/10.1186/s12964-025-02510-7. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-8** names Kong et al. (2024), ELO-6 expression predicts longevity in isogenic populations of Caenorhabditis elegans, manuscript ref. 44, https://doi.org/10.1038/s41467-024-53887-x. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-8** names Lee SJ et al. (2025), T-CLASS: An Online Tool for the Identification and Classification of Aging and Senescence Using Transcriptome Data, manuscript ref. 55, https://doi.org/10.1111/acel.70193. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-17** names Das P et al. (2025), Iron-deplete diet enhances Caenorhabditis elegans lifespan via oxidative stress response pathways, https://doi.org/10.1038/s44318-025-00634-7. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
