# Simulated review for eLife · Research Article

The methods referee, the critical reader and the field practitioner each recommend **major revision**. The strongest result is a concrete warning for study design. In one series, knowing the provider identifies whether a sample came from a patient or a control. The largest uncertainty concerns how much of the variation in plasma the protocol itself explains. Resolving it takes an analysis of comparable plasma samples, with an explicit account of which donors and laboratories contribute to each contrast.

For this eLife Research Article, the panel used the local catalogue’s [editorial guidance](https://reviewer.elifesciences.org/author-guide/editorial-process) from 15 November and [journal policies](https://reviewer.elifesciences.org/author-guide/journal-policies) from 15 October 2026. Its flexible length guidance raised no firm obstacle. The catalogue supplied no specific reviewer questionnaire. Reviewers used the panel’s recommendation scale for this simulation. It cannot predict an editorial decision.

Three fresh Codex sessions read the manuscript. A fourth looked for answers to every concern on the authors’ behalf. Because this benchmark combines public human datasets and analysis software, the methods review covered genomics, software and human data. The critical reader tested the strongest interpretations and the practitioner examined the advice a laboratory would take away. The checks of arithmetic, reporting and references and the separate argument reading on 12 December informed the final assessment. Numbers in parentheses identify each referee’s concerns (methods EV, critical reader SK, practitioner FP).

## Part 1. The referees’ reports

### Referee 1 · Genomics methods and statistics

**Major revision.** I would reconsider the headline result after seeing who entered the model and which protocol and disease contrasts the design permits. The authors already show a restricted plasma projection, so my remaining question concerns the fitted variance components.

**What works.** The common reference in Methods, “GRCh38 coupled with the GENCODE v39 annotation”, removes one avoidable difference across studies. I also appreciate the check on metadata in Results. In Reggiardo, “pancreatic cancer and healthy samples originated from two different providers”. That is useful even if the size of the processing effect cannot be recovered.

**Major concerns**

1. Results describe the fit “across the entire cohort”, yet Methods say “Only gDNA-free cfRNA-Seq datasets were analyzed” for the platelet predictor. How were its other values obtained? Figure 5G needs an analysis population distinct from the 2,356 libraries in the projection. Neither a study effect nor the exclusion of some references in a different analysis resolves the overlap of protocol and laboratory (EV-1 to EV-3).
2. The Figure 5 legend orders factors by “median variance explained”. The typical gene need not represent the total variance claimed in Results. I also cannot infer the disease contrast within a comparable population from this pooled measure, particularly with repeated donors, unknown phenotype and expression-derived predictors. A cloud in two dimensions cannot establish greater dispersion “across 29 different tissues” in Results either (EV-4 to EV-7, EV-23).
3. I welcome the DNA controls. Their “near-zero FSR” in Results leaves the reverse inference uncertain for selected, fragmented RNA. The rule in Figure 6 also changes the unit from batch to library. Treatment and the coding breadth of capture both need comparisons that hold other steps fixed. The “actual biomarker information content” in Discussion remains unmeasured (EV-10 to EV-14, EV-26).
4. The paired comparison in Methods uses “the Pearson correlation coefficient”. This can remain high despite large changes in individual genes. Which reads survived, which genes changed and what justifies a requirement for taxonomic accuracy? Likewise, a change in relative microbial abundance cannot by itself locate the source. In the cellular analysis, site changes with handling and the available markers change with assay (EV-15 to EV-20, EV-27).

**Minor concerns and questions.** The Results give “68.35% of the total variation”, which conflicts with the two components. Do the two mentions of “healthy controls (N=979)” refer to the same samples? Please account for the study exclusions, the family of Chen tests and the correlations after correction. The release in Methods, “version 3.8.1”, differs from the citation (EV-8, EV-9, EV-21, EV-22, EV-24, EV-25).

### Referee 2 · Critical reading of the conclusions

**Major revision.** There is a useful synthesis here if the strongest conclusions are tied to the comparisons actually made. The authors acknowledge biological alternatives in Zhu and discuss the limitations of correction. The remaining issue is how far the general conclusions extend beyond those qualifications.

**What works.** I value the attempt in Methods to “identify replicates and merge their FASTQs”. The DNA libraries provide an informative extreme. The observation in Results that “datasets from the same laboratory (Chen, Tao, Zhu) clustered together” also points directly to a constraint on interpretation.

**Major concerns**

1. The Abstract says “the donor phenotype typically explains a negligible fraction”. A pooled partition across different materials cannot settle the typical effect within studies. Even after fixing the sample list, the grouping of protocols by study and inclusion of predictors computed from expression leave several explanations open. The claim that plasma spread “exceeds that found across a wide range of human tissues” needs a quantitative comparison with uncertainty (SK-1 to SK-5).
2. In Results, “high FER but low FSR” shows why a batch passing one criterion cannot establish DNA purity. Figure 6 leaves it unclear whether the diversity requirement applies to both routes through the rule. Neither a favorable ratio nor a successful run of a complete protocol establishes the marginal value of a second digestion or a larger yield of informative targets (SK-6 to SK-9).
3. Although Results say centrifugation differences “led to a significant disparity”, site changes at the same time. The authors also acknowledge “genuine biological differences” as a possible source of microbial reads. What excludes those differences later? In Recommendations the phrase “regardless of fragment length” is particularly difficult to reconcile with the lower correlation in short libraries (SK-10 to SK-13).
4. Discussion concludes that standardization is “the only reliable path”. Unsuccessful adjustment for two summaries leaves other corrections and more targeted disease signals open (SK-14).

**Minor concerns and questions.** In Discussion, what qualifies as “such a comprehensive scale” for both claims to priority? In Methods, does “bringing the total to 2,799” already include selected references? Check the cumulative PCA fraction and give the unrounded association behind the Results phrase “Gini index (*R*=-1, [Supplementary fig. 4B](#supp4))”. A rounded estimate is plausible (SK-15 to SK-18).

### Referee 3 · Plasma RNA studies in practice

**Major revision.** For a laboratory choosing an assay, the most useful comparison would show how many intended targets each workflow recovers at a common read budget. The paper already distinguishes coding targets from exploratory uses. What remains unclear is how much of the apparent advantage reflects selection of those targets in the first place.

**What works.** The Results say that phenotype “was completely confounded in the Reggiardo study”. I would use that example when planning recruitment. The caution that the authors “cannot conclusively rule out a genuine biological signal” in Zhu also deserves to travel with the recommendations. Comparing each sample with its own filtered version makes much better use of the available data than comparing two unrelated sets of libraries.

**Major concerns**

1. Results use “gDNA-free plasma samples (N=1,586)”. I would want to know whether each sample passed a test or merely belonged to a passing batch. Why would exon coverage alone exclude DNA in capture data? Reggiardo also illustrates the distinction between preferential recovery and the guarantee in Results, “excluding gDNA at the priming step”. The data support describing a complete workflow, including the regimen in Flomics (FP-1, FP-2, FP-10, FP-20).
2. The Abstract describes a “controlled comparison”. Common processing is useful, but a model including different specimens, incompletely measured predictors and expression-derived summaries does not isolate a protocol effect in plasma. Nor would I choose against a targeted study because the leading components fail to separate disease groups. The comparison with tissues depends on repeated sampling of only four people (FP-3 to FP-7).
3. I cannot convert the Results label “protein-coding fragments” into a sequencing budget from TPM shares. I need absolute coding breadth, the treatment of shared reads and the path from duplicate handling to the counts. Recommendations say “We cannot recommend custom protocols”. Which fragment targets would that advice cover (FP-8, FP-9, FP-11, FP-12, FP-18)?
4. In Discussion, the label “both human and microbial gDNA” goes beyond relative assignments. In Recommendations, “at least 100 bp” would change how I order sequencing. A comparison of correlations does not tell me the error rate of taxonomic calls. Similarly, a difference in predicted platelet contribution between sites depends on which markers each assay can recover (FP-13 to FP-17).

**Minor questions.** Do the 15 published studies include the reference selections in the total in Methods? Where do the materials described as “Ibarra buffy coat” and “Ibarra serum” enter the comparisons (FP-19)?
