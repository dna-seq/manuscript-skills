# Simulated eLife review of plasma cell-free RNA workflows

The statistics referee, the critical reader and the field specialist each recommend **major revision** for the requested eLife Research Article. The strongest result is the documented imbalance between collection sites and clinical groups. The main obstacle is identifying which libraries, donors and comparisons support the claim about phenotype.

The panel used the installed [journal profile](https://reviewer.elifesciences.org/author-guide/editorial-process) checked on 15 November 2026. Its length guidance is advisory. No reviewer form was available, so the recommendations use the panel’s scale and do not predict an editorial decision. The methods referee received questions on genomics, benchmarking and human cohorts because the study compares sequencing workflows across clinical groups. The review draws on the 11 December 2026 integrity audit. An expanded panel could add two whole-paper reviews focused on claims and reproducibility.

## Part 1. The referees’ reports

### Referee 1. Statistical evidence and reproducibility

**Major revision.** I would reconsider after seeing which samples entered the model and how much the phenotype estimate changes within studies. The defence narrowed my concerns about the plasma subsets, DNA proxies and short fragments because the authors already report those checks. The main model still needs its own accounting.

**Summary and strengths.** Reprocessing heterogeneous libraries together makes the differences among studies visible. I particularly value the concrete example in Results where site “was completely confounded in the Reggiardo study” and the contrasting balanced cohort.

**Major concerns**

1. Methods state “The analysis was done on the full cohort of 2,356 samples.” How did the model accommodate 66 unknown phenotypes and platelet estimates available only for selected libraries? Show actual fitted rows and the effect of excluding reference materials.
2. The Abstract says “the donor phenotype typically explains a negligible fraction”. A common effect across diagnoses can miss opposing disease-specific shifts. Show within-study estimates and how laboratory overlap affects the protocol ranking.
3. Results say “the primary driver of cell-free transcriptome variation was library diversity”. A dominant biological transcript can move both the diversity statistic and the expression profile. Compare models before and after adding expression-derived predictors.
4. Results compare variation “across 29 different tissues sampled from 4 individuals”. Plot ranges depend on sample numbers and the axes selected. Compare dispersion at matched sample sizes while respecting repeated donors.
5. Results classify “dataset batches with a median FSR > 10% or FER > 75%” as free of genomic DNA. Short unspliced RNA and exonic DNA complicate both proxies. Report threshold sensitivity and distinguish individual from batch status.
6. Recommendations describe “double DNase treatment as a highly effective approach”. Processing steps vary together. Compare complete workflows and explain why the Discussion equates diversity with “actual biomarker information content”.
7. Results attribute variation to “pre-analytical variables rather than donor phenotype”. Site and phenotype overlap in Chen. Show a within-site contrast before separating their effects.
8. Recommendations say “regardless of fragment length” and require “at least 100 bp”. Profile correlation falls to 0.61 in short libraries and cannot quantify taxonomy errors. Show gene-specific changes and limit the cutoff to the comparison performed.

**Minor concerns and questions.** In Results, “68.35% of the total variation” disagrees with the components. Which output supplied the total? Does “50.2 +/- 26.6%” refer only to classified nonhuman reads? Clarify whether “2,166 cfRNA-Seq samples” in the Abstract includes serum, and reconcile “version 3.8.1” in Methods with reference 31. The pilot’s “varying contamination levels” could also reflect endogenous RNA loss.

### Referee 2. Interpretation and alternative explanations

**Major revision.** The paper can support a useful synthesis if it distinguishes what happened in this collection from conclusions about how plasma assays generally behave. The authors already acknowledge several competing explanations. I narrowed my concerns about filtering and cell fractions to the conclusions that remain too broad after those qualifications.

**Summary and strengths.** The combination of a metadata audit and common processing is useful. Results explicitly acknowledge that “information about the collection center was not specified in 8 of the 14 datasets”. That precision should carry into the main conclusions.

**Major concerns**

1. The Abstract describes a “controlled comparison of experimental workflows”. Harmonized computation leaves laboratory, protocol and material intertwined. The pooled “negligible fraction” for phenotype needs estimates within comparable cohorts, including the sample exclusions implicit in “Only gDNA-free cfRNA-Seq datasets were analyzed” in Methods.
2. In Results, “library diversity is itself mainly driven by technical variables” presumes the source of a statistic derived from the response. Show how the model behaves without those summaries. The comparison with “29 different tissues” also needs a measure beyond the pooled projection.
3. The Results say DNA controls are “confirming the metric’s validity”. They establish one endpoint. The exception of “high FER but low FSR” shows why the reverse inference is unsafe. The recommendation for “double DNase treatment” likewise needs an isolated contrast.
4. The Discussion’s “actual biomarker information content” would require an outcome beyond read concentration. Even the DNA controls have high diversity. Give coding coverage at comparable depth or restrict the interpretation.
5. The Results claim “microbial sequences do not skew human gene quantification”. Shared errors can survive both analyses. The Recommendations’ “at least 100 bp” split does not establish a transition in taxonomic accuracy.
6. The Discussion calls standardization “the only reliable path”. Failure to recover clusters after adjusting two covariates cannot rule out other corrections or sparse signatures. In Results, differences “between the two Moufarrej collection sites” also leave the centrifugation effect unresolved.

**Minor concerns and questions.** Which groups make up “healthy controls (N=979)” in Results before and after filtering? Correct the discrepancy in “68.35%” against the analysis output. In Discussion, replace “the first to systematically investigate” with the particular synthesis this paper adds.

### Referee 3. Plasma RNA profiling

**Major revision.** I would use this work to choose what to monitor in a study. I would hesitate to choose a preparation method from the scores alone. The authors distinguish capture chemistry from digestion. After the defence I narrowed my concerns to what the quality scores and filtering comparisons can establish.

**Summary and strengths.** This comparison brings common long RNA processing to a diverse set of studies. The Results’ paired comparison of “‘human-only’ and ‘unfiltered’ gene abundances” is especially informative because each sample serves as its own comparator.

**Major concerns**

1. Results use “a median FSR > 10% or FER > 75%”. A near-zero splice fraction in DNA gives no clean RNA baseline for each chemistry. The Methods’ “at least one base of overlap” can count captured DNA as exonic. Show the distributions underlying these labels.
2. Recommendations favor “double DNase treatment”. The in-house samples also differ in extraction and sequencing. Report performance of the combination unless a matched contrast identifies the second treatment’s contribution.
3. Results say “a faithful proxy to a library’s information content”. Removing abundant molecules can raise diversity even when fewer coding genes remain measurable. Give absolute coding breadth alongside the ratios or keep the claim about relative abundance.
4. Methods say “platelet contribution” enters the full model. How were fractions obtained for excluded libraries? The Results’ “primary determinant” could reflect the DNA category or a common laboratory. Restrict the comparison to plasma and show independent study support.
5. The Abstract says plasma variation “exceeds that found across a wide range of human tissues”. Quantify that contrast outside the two displayed axes or describe the display alone.
6. Results attribute a “mean: 48.32 +/- 22.99%” tissue fraction to priming. Length-normalized abundance of three short genes can differ sharply from their share of fragments. Give the count fraction before inferring sequencing burden.
7. Recommendations call 100 bases “a requirement for cfRNA-Seq studies involving phylogenetic profiling”. Two wrong microbial labels can yield the same filtered human profile. The Discussion’s “both human and microbial gDNA” also needs molecular identification beyond taxonomic assignment.

**Minor concerns and questions.** In Methods, how did “mapped and deduplicated reads” reach the matrix used for diversity? Show which duplicates were removed. The Results’ “custom protocols” combine assays with different target lengths. Limit the guidance to long RNA recovery.
