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

## Part 2. What to fix, in order

### Fix now: the science and the evidence

1. **Identify the libraries that entered the variance model.** (Major) The manuscript reads “The analysis was done on the full cohort of 2,356 samples.”. Referees 1 (1), 2 (1) and 3 (4) could not reconcile the Methods with missing phenotype and restricted platelet estimates. The resulting exclusions could remove entire protocol groups. (EV-1, SK-2, FP-4) Publish the fitted sample list, missing-value handling and per-group counts. Reconcile the fitted model with Figure 5G before interpreting it.
2. **The pooled variance ranking does not establish typical effects within studies.** (Major) The manuscript reads “the donor phenotype typically explains a negligible fraction”. Referees 1 (2), 2 (1) and 3 (4) recognize the healthy-control analysis. The Abstract still generalizes across studies where specimen, laboratory and protocol can coincide, and separate diseases can have opposing effects. (EV-2, EV-3, SK-1, FP-5) Limit the ranking to this pooled model or estimate effects in plasma cohorts with overlapping processing. This choice is yours.
   1. Describe the fitted collection and give numerical variance shares without extrapolating to individual diseases.
   2. Report within-study contrasts and intervals, with plasma-only fits and sensitivity to leaving out laboratories.
3. **Expression-derived predictors can absorb biology.** (Major) The manuscript reads “the primary driver of cell-free transcriptome variation was library diversity”. Referees 1 (3) and 2 (2) note that the correction preserves fitted disease coefficients. In Results the same expression data supply both diversity and the outcome, so association alone cannot identify noise. (EV-4, SK-3) Call these associations or compare successive models. This choice is yours.
   1. Describe correlation with expression summaries and avoid assigning all shared variation to technical causes.
   2. Fit recorded variables first and show how adding diversity and predicted cell fractions changes the estimates.
4. **The comparison of plasma and tissue spread depends on the projection.** (Major) The manuscript reads “across 29 different tissues sampled from 4 individuals”. Referees 1 (4), 2 (2) and 3 (5) find the Results compare unequal collections on two pooled axes. Repeated tissue donors and the larger plasma sample complicate visual ranges. (EV-5, SK-4, FP-6) Describe the visible plot or estimate group dispersion directly. This choice is yours.
   1. Restrict the statement to the first two displayed components and remove the attribution to technical noise.
   2. Compare distances in a common expression space with balanced sample counts and resampling by donor and study.
5. **A batch passing either proxy cannot certify each library’s purity.** (Major) The manuscript reads “dataset batches with a median FSR > 10% or FER > 75%”. Referees 1 (5), 2 (3) and 3 (1) credit the DNA control and the acknowledged unspliced RNA exception. Results still treat selected libraries as clean even though fragment length and capture change both measurements. (EV-7, SK-5, FP-1) Name the selection by its measured criteria or validate the purity interpretation. This choice is yours.
   1. Describe proxy-selected samples, report exclusions and distinguish batch medians from individual quality.
   2. Calibrate the proxies separately by workflow and show how alternative filters change the conclusions.
6. **The comparison cannot isolate the added value of a second digestion.** (Major) The manuscript reads “double DNase treatment as a highly effective approach”. Referees 1 (6), 2 (3) and 3 (2) note that Figure 1 labels the Toden assumption as speculation. Recommendations treat it as known, and the in-house procedure also differs in several other steps. (EV-8, SK-6, FP-2) Report the performance of each complete workflow or isolate the incremental effect. This choice is yours.
   1. Keep Toden unknown and present the observed pass counts for each workflow with denominators.
   2. Provide a matched comparison that changes only the treatment contrast in question.
7. **A more even library need not recover more informative markers.** (Major) The manuscript reads “actual biomarker information content”. Referees 1 (6), 2 (4) and 3 (3) welcome the coding-only ratio. The Discussion still infers marker utility from relative diversity, which can rise after depletion alone. (EV-9, SK-7, FP-3) Keep the interpretation descriptive or evaluate the proposed ranking against its intended outcome. This choice is yours.
   1. Report composition, spell out the Figure 6 rule with parentheses and give threshold sensitivity.
   2. Compare absolute coding breadth at matched usable depth and measure reproducible marker recovery for a biomarker claim.
8. **Global agreement can conceal changes in individual genes.** (Major) The manuscript reads “regardless of fragment length”. Referees 1 (8) and 2 (5) credit the paired analysis. The Recommendations overlook the short-fragment median correlation of 0.61 and uncertainty about which reads filtering removed. (EV-11, SK-8) Report agreement by length or quantify gene-specific deviations. This choice is yours.
   1. Restrict the claim to observed profile correlations and specify how unclassified reads were handled.
   2. Compare gene-level shifts by abundance, length and microbial fraction against matched random read removal.
9. **The length split does not measure taxonomic accuracy.** (Major) The manuscript reads “at least 100 bp as a requirement”. Referees 1 (8), 2 (5) and 3 (7) point out that the Recommendations infer a boundary from a test of human count agreement. Mislabeling one microbe as another could leave that outcome unchanged. (EV-12, SK-9, FP-8) Describe the split as analytical or supply direct accuracy evidence. This choice is yours.
   1. Define effective fragment length and explain the choice of split without prescribing a universal minimum.
   2. Test reads of known origin across lengths within comparable protocols.
10. **Taxonomic matches do not identify the microbial template or its source.** (Major) The manuscript reads “both human and microbial gDNA”. Referee 1 (minor concerns) and Referee 3 (7) note the Results already discuss loss of endogenous RNA. That loss can inflate microbial proportions without introducing contamination. The Discussion also assigns the template to DNA without independent evidence. (EV-16, FP-9) Describe sequences classified as microbial and retain alternative biological, handling and compositional explanations.
11. **Site and centrifugation vary together.** (Major) The manuscript reads “differences in centrifugation protocols (double vs single centrifugation) between the two Moufarrej collection sites”. Referees 1 (7) and 2 (6) recognize the balanced phenotype allocation. It cannot separate handling differences between sites or convert relative platelet signatures into absolute contamination. (EV-10, SK-11) Report predicted relative differences by site and reserve attribution for comparisons with within-site overlap.
12. **One correction analysis cannot establish that all alternatives fail.** (Major) The manuscript reads “experimental standardization is the only reliable path”. Referee 2 (6) notes that the Discussion leaves advanced correction for future work. Failure to restore visible clusters does not measure reproducibility of sparse disease signatures. (SK-10) Keep the advice on balancing samples and state exactly which adjustment failed on which outcome.
13. **The abundance fraction and the share of reads have different denominators.** (Major) The manuscript reads “The high srpRNA fraction observed in the ENCODE bulk tissue data”. Referee 3 (6) notes that Methods define length-normalized abundance, but Results link it to priming and count-based diversity. The three short RNAs could represent a much smaller fraction of fragments. (FP-7) Label the 48.32% as a share of transcripts per million and qualify the priming explanation. Show fragment shares to quantify sequencing burden.
14. **Trace duplicate handling through to the matrix used for diversity.** (Major) The manuscript reads “mapped and deduplicated reads”. Referee 3 (minor concerns) found two deduplication branches in Methods. Neither description establishes whether Salmon received the filtered transcriptome records. This can change the central diversity comparison. (FP-10) Document each input file, exclusion of marked records and assigned count denominator from the execution logs.

### Then the writing

15. **Restate the long RNA scope where readers choose protocols.** (Optional) The manuscript reads “We cannot recommend custom protocols at this time”. Referee 3 (minor concerns) notes that the Discussion already limits the analysis to long RNA. The standalone Recommendations can still be read as judging recovery of short fragments by both Giráldez methods. (FP-11) Repeat that scope in the recommendation and distinguish the intended targets of the two arms.

### Also found, belongs to other checks

- **The specimen counts need a common accounting.** (Major) The manuscript reads “including healthy controls (N=979)”. Referees 1 and 2 (minor concerns) found that 979 + 739 + 572 = 2,290, matching all materials less 66 unknowns. Methods separately exclude serum and buffy coat for correction. The integrity audit also found that the starting pool needs clarification. (EV-13, SK-12) Give the flow by specimen and analysis and identify the controls behind each occurrence of 979. (manuscript-integrity-check takes it.)
- **The two displayed components sum to 65.35%.** (Major) The manuscript reads “captured 68.35% of the total variation”. Referees 1 and 2 (minor concerns) and the integrity audit found that 42.89% + 22.46% differs from the stated total by three percentage points. (EV-6, SK-13) Verify the components and total together against Figure 5A and its fitted output. (manuscript-integrity-check takes it.)
- **Give the base for every microbial percentage.** (Optional) The manuscript reads “excluding Kraken2-unclassified reads”. Referee 1 (minor concerns) reads 50.2% as conditional on nonhuman reads. The reporting check cannot compare that share with 77.4% human or the capture group without a common base. (EV-15) Give the precise read set for each percentage and show the joint microbial and unmapped fraction if using it to explain mapping loss. (manuscript-reporting-check takes it.)
- **Specify what the synthesis adds.** (Optional) The manuscript reads “ours is the first to systematically investigate this issue”. Referee 2 (minor concerns) notes the Discussion acknowledges earlier technical studies. The reference audit found no reproducible priority search. (SK-14) Describe the combination of harmonized processing and metadata analysis without claiming priority. (manuscript-reference-check takes it.)

### Before submission, once the code is final

16. **Pin the release that produced the results.** (Optional) The manuscript reads “pipeline (version 3.8.1”. Referee 1 (minor concerns) and the integrity audit found that Methods and [reference 31](https://doi.org/10.5281/zenodo.14537300) name different releases. (EV-14) Reconcile 3.8.1 with 3.18.0 using execution records and archive the matching configurations and code.

### Not checked

- Figure images and supplementary records: Only captions and links were supplied. It leaves open: Plots and sample assignments could not be inspected.
- Independent reproduction: Analysis files were outside the blind review. It leaves open: Model estimates and code behavior remain unverified.
- Reviewer form and full source texts: External reading was restricted. It leaves open: Current eLife questions and full citation support remain open.

## What this review did not have

Three referees and a defender ran in fresh Codex sessions on GPT-6.3-astra. Their briefs limited reading to separate copies. Codex did not enforce that read boundary. The argument mapper worked separately. The reviewers had captions without the six images or linked supplements. They could not inspect the fitted objects, donor records or code, or verify consent and privacy arrangements.

The practitioner received 29 records from two topic searches through 2025. All seven distinct prior-work identifiers raised in review matched the bibliography. The checker failed to match two abbreviated names, but the titles and identifiers match [the extracellular RNA comparison](https://doi.org/10.1038/s41467-025-58607-7) and [the reporting study](https://doi.org/10.1002/1878-0261.13647). Full article support and current journal requirements remain unverified. No recommendation depends on an external priority judgment.

The separate argument map raised two practical questions beyond the panel’s list. In the Abstract, how often could site imbalance be assessed given missing metadata? In the Discussion, distinguish likely logistical barriers from problems measured in these studies. The [map review](map-only.md) explains the remaining questions and which ones the text already answers.
