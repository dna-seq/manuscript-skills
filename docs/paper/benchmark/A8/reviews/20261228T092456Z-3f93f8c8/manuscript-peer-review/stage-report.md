# Simulated review of an eLife Research Article

The statistics referee, the critical reader and the worm biologist each recommend **major revision**. The most persuasive result is the contrast between expression profiles in long-lived strains. The authors can present that observation now. A stronger account of distinct mechanisms depends on whether the pattern survives matched comparisons and whether pathway activity explains the survival advantage.

The authors chose eLife. I used the plugin’s [editorial guide entry](https://reviewer.elifesciences.org/author-guide/editorial-process) from 15 November and [journal policies](https://reviewer.elifesciences.org/author-guide/journal-policies) from 15 October, consulted on 28 December 2026. The reviewer form was unavailable. The four choices from acceptance to rejection belong to the simulation. These recommendations do not predict an eLife assessment.

Three separate Codex sessions reviewed this draft. Of 77 points, 64 held up, 11 warranted less weight and two rested on mistaken premises. The 75 retained points form 28 findings. A fourth looked for answers in the manuscript without seeing the recommendations. The panel used genomics questions relevant to worm expression profiles and considered software as it affects the viewer. A five-referee panel would add two independent readings.

## Part 1 · Referee reports

### Desk screen

The study fits the recorded aging and genomics scope. I found no verified submission barrier. The [author guide](https://reviewer.elifesciences.org/author-guide/editorial-process) says “The abstract would normally be 150–200 words.” This Abstract has 297. The main text is about 4,985 words after the stated exclusions, within the suggested 5,000. The [integrity report](../manuscript-integrity-check/stage-report.md) explains the counts.

### Referee 1 · Evidence and statistics

**Major revision.** The panel comparison warrants a Research Article if the design and statistical contrasts support the principal claims. The authors’ account of normalization and their qualifications about specificity narrow my concerns, and Figure 3 speaks of multiple partners per strain, leaving the majority claim to the Abstract.

I see particular value in measuring longevity without FUdR to match the profiling conditions, and in following seven selected genes into wild type as well as a mutant. The data could separate expression patterns common to long-lived worms from those associated with particular strains.

#### Major concerns

1. Methods says “the model included a batch term” for two-batch comparisons. I cannot tell which controls enter the joint analysis or how the three sequencing series align with strain. The per-comparison transformation in Heatmap generation leaves the pooled matrix and cluster cut unclear. In Results the “three distinct longevity groups” include a singleton. The “507 genes commonly upregulated” comparison then drops two members of the largest group.
2. In Figure 2, “853 genes positively correlated with lifespan” is a screen result without an identifiable selection threshold or adjustment in Statistical Analysis. Both conditions reuse strains. The Discussion’s “predictor of longevity” needs performance outside the selection panel.
3. The Results count “33 of the same transcription factors” but explain only 25 opposite and five concordant calls. I cannot recover signed activity from motifs. The conclusion “to achieve long life” also requires evidence of dependence. Figure 7B’s “6 or more” becomes “seven or more” for enrichment in Results.
4. Results defines “a weighted mortality score” without enough information to reproduce the first seven choices. Small differences between controls could dominate the ranking. A decrease “in both *nuo-6* and wild-type worms” leaves the change in the mutant advantage unknown. The “log-rank test” in Statistical Analysis tells me little about shared controls or plates behind the confirmation trials.
5. The Abstract’s “was sufficient to enhance stress resistance and extend lifespan” needs a way to separate a gene effect from its particular transgenic background.

#### Minor concerns

In Methods, “pre-fertile young adult worms” can differ in tissue composition. The Results’ “highly significant degree of overlap” with previous datasets and “same direction” as aging both depend on list construction. Figure S27 refers to “upregulated genes” in a downregulated comparison. The screen assignments leave one clone unexplained, the heading includes “resistance to stress” without a corresponding loss test, and the Conclusions extend the screen to “most individual differentially expressed genes”. The Discussion should preserve the “trend” for K05C4.9 in Results. At release, “online for everyone” needs a traceable dataset.

#### Questions for the authors

Which temperature-matched N2 libraries entered the comparison with glp-1? What pairs and test produced “R-squared values as high as 0.901” in Figure 2? When did adult survival begin, and how were animals “removed from the study” in Methods counted? Does Figure 10D compare the double directly against each single line? What final concentration does “100 µL FUdR” denote in Methods?

### Referee 2 · Alternative explanations

**Major revision.** The paper would retain substantial value with a tighter account of the conditions that support the grouping. The later acknowledgment that the authors “do not yet know” each gene’s contribution narrows my concern about causal interpretation, but the Conclusions still imply dependence.

The Introduction explains why cross-study comparisons are difficult. I particularly appreciate the authors reporting unexpected directions, including reductions in lifespan in two overexpression lines. A comparison that preserves those exceptions could be more informative than a single model of longevity.

#### Major concerns

1. I read “under the same experimental conditions” in Discussion against three GEO series in Methods. I need to see that matched contrasts retain the separation. The “three distinct longevity groups” in Results could be two sets and a mixed profile. The Abstract’s “most pairs” is hard to assess if controls recur and genes differ in detectability.
2. “Opposing Gene Expression Programs Define Distinct Aging Strategies” in the title goes beyond clustering. Figure 6 says the group 1 mutants “rely on the mitoUPR” even though earlier interventions concern particular strains. A motif analysis cannot establish which way a regulator acts. In Results, “only 5 are modulated in the same direction” leaves three of 33 unclassified.
3. I cannot interpret “1459 genes” in Figure 2 without a screen-wide error rate and the influence of daf-2. The same panel selected the genes described as “a predictor of longevity” in Discussion. In Figure 7 the “362 genes” and the Abstract’s “62 downregulated” could both be correct, but which set supports the translation inference?
4. Results says the seven shortened life in “both *nuo-6* and wild-type worms.” That leaves a preferential requirement open. Similarly, Figure 10 identifies particular insertions, so I would reserve the Abstract’s “sufficient” for an effect separable from the line.

#### Minor concerns

The heading “required for lifespan extension and resistance to stress” includes an untested endpoint. Methods reports “116 clones” while the two allocations sum to 115. The Discussion compresses the eat-2 responses, and the absence of a decrease in daf-2 depends on effective perturbation. Figure S37’s “weighted mortality” needs a measurement time. Figure S27’s “upregulated genes” denominator needs checking. In Discussion, separate enrichment from the functional roles described in [earlier stress work](https://doi.org/10.1111/acel.13740) and [translation work](https://doi.org/10.1111/j.1474-9726.2006.00266.x). The Abstract’s “potential targets” are a hypothesis about unmeasured outcomes.

#### Questions for the authors

Why do the reversal counts in Results use four strains? In Figure 2 could the values be signed correlations with ten observations? In Figure 10 was the combination tested against each single, and which records settle the “C07F11.7” label?

### Referee 3 · Worm biology

**Major revision.** I would be interested in a comparison anchored to the appropriate controls, with a clear separation between expression and function. My concern about two opposing allocations to growth and defense fell away on rereading the Discussion, which proposes a shared shift.

The drug-free lifespan series is a strength, and the separate glp-1 comparator shows why the choice of baseline matters. The most useful experimental observation may be that induction and sensitivity to knockdown do not track one another across strains.

#### Major concerns

1. Methods reports three series through the GEO links and describes a transformation “For each dataset”. I cannot recover the matrix behind Figure S28 or determine which wild-type observations were reused. This matters for both the grouping and the “significant overlap” claimed in the Abstract.
2. In Results, “each individual gene” is compared with two lifespan series. I need the numbers of independent pairs, thresholds and correction across genes before I can interpret the overlap. Figure 2’s “predictive of lifespan” concerns averages across strains. [Isogenic prediction](https://doi.org/10.1038/s41467-024-53887-x) and [classification across datasets](https://doi.org/10.1111/acel.70193) are different tasks.
3. Results says “25 are modulated in different directions”. Without the underlying signed calls and handling of conflicts I cannot evaluate that result. Induction, regulator activity and genetic requirement are different questions. Figure 7B’s “196 genes” also need a direct link to the input used for the enrichment claim.
4. The RNAi heading says “required for lifespan extension” even though the same seven treatments shortened wild-type survival. The relative loss of the mutant advantage is the comparison I need. Figure 10A’s “significantly increased lifespan” is interesting, but I cannot isolate C08F11.7 from the other features of the line.

#### Minor concerns

Figure S27’s “only a significant overlap” for eat-2 conflicts with the statement about daf-2. The Figure 4 comparison of “507 genes” excludes two strains. The screen does not represent “most individual differentially expressed genes” in Conclusions. Effective depletion in Figure 9 is uncertain, and Results correctly calls the K05C4.9 finding a “trend”. I would separate the RNAi heading from the stress results and describe Figure 10F’s “enhanced resistance” as longer survival under challenge. Please verify the Figure 10G name and the exposure denoted by “100 µL FUdR” in Methods.

#### Questions for the authors

Which contemporaneous values underlie the two lifespan baselines, and which N2 libraries match glp-1? A [historical lifespan comparison](https://doi.org/10.1038/366461a0) and a [glp-1 study](https://doi.org/10.1016/j.jbc.2025.110893) give context only. How did the Figure S37 score handle timing, ties and small denominators? Which bacterial background was used on “RNAi plates”, and how were removals handled by trial?

## Part 2 · What to fix, in order

The fastest revision separates strain-level observations from hypotheses. The analyses below test whether the group differences survive the way strains were measured and selected. Referee 1 reviewed statistics, Referee 2 challenged the interpretation and Referee 3 reviewed the worm experiments. The numbered codes in parentheses identify each referee’s original point in the full record.

### Fix now: the science and the evidence

1. **Opposing expression leaves the mechanism open.** (Major) The manuscript reads “modulate the same genetic pathways in opposite directions to achieve long life” (Conclusions and Figures 5–6). All three referees distinguish DAF-16 and mitoUPR targets from dependence. The cited interventions concern particular strains. Shared immunity and translation signatures alone cannot establish a shift from growth to defense. (EV-11, SK-1, SK-20, SK-21, FP-11) Decide how far the mechanistic claim should reach. This choice is yours.
   1. Name strains with induction and prior evidence for dependence separately. Leave DAF-16 involvement in group 2 open and make alternative strategies a hypothesis from title through Discussion.
   2. For opposing causal roles, verify the reversal and show that reversing the proposed changes selectively reduces the survival advantage over matched wild type (WT) in each group.
2. **Study and temperature could separate strains before biology does.** (Major) The manuscript reads “the model included a batch term” (Methods, differential expression). All three referees need to know which contrasts the three series permit. Figure 1I supplies a survival control for glp-1, but the RNA comparator remains unclear. (EV-1, SK-2, FP-4, EV-2, FP-2) Identify the comparisons that can support a joint analysis. This choice is yours.
   1. Map libraries, biological replicates, collection and sequencing batches, temperature and N2 reuse. Qualify inseparable contrasts as joint effects. Check dataset independence before using the [glp-1(e2141ts) comparison](https://doi.org/10.1016/j.jbc.2025.110893) as context.
   2. Use within-batch, matched-N2 contrasts on common genes and repeat S28, targets and correlations without glp-1. Assess whether ife-2 still forms a separate group. Show series, temperature-matched N2 and replicate subsets.
3. **A mixed profile in one strain may explain the third group.** (Major) The manuscript reads “reveal that the long-lived mutants cluster into three distinct longevity groups” (Results, Figure 4 and Figure S28). Figure 4A describes two groups among eight. Referees 1 and 2 could not recover how the separate rlog transformations led to the nine-strain matrix and three groups in S28. (EV-8, SK-3) Define the matrix, feature selection, scaling, distance, linkage and cut. This choice is yours.
   1. Describe two contrasting sets and the mixed ife-2 profile in this panel.
   2. Compare two and three groups under replicate resampling, alternative features and distances sensitive to profile shape.
4. **Four strains carry the quantitative argument for a six-strain group.** (Major) The manuscript reads “of the 507 genes commonly upregulated” (Results, Figure 4C–D). All three referees recognise the example is explicit. The four named strains account for the 188 and 258 reversals, leaving clk-1 and sod-2 outside the calculation. (EV-9, SK-4, FP-10) Explain the selection and specify the scope of the counts. This choice is yours.
   1. Keep the counts explicitly exploratory and name the four strains.
   2. Give the full six-by-two comparison using Table S4 if applicable, denominators, both directions and effect sizes for the omitted strains.
5. **Shared controls can inflate apparent agreement.** (Major) The manuscript reads “most pairs of long-lived mutants exhibited a significant overlap” (Abstract and Results, Figure 3). Referees 2 and 3 need a reference distribution that respects joint detectability, list sizes, batch and shared N2 estimates. Several partners per strain need not amount to most of 36 pairs. (SK-5, FP-5) Report observed and expected counts, test tails and the number of significant pairs by direction. This choice is yours.
   1. Describe intersections in jointly testable genes and qualify their significance.
   2. Use disjoint controls where feasible or exchangeable within-batch permutations preserving control reuse. Adjust across pairs and directions.
6. **A motif cannot supply the sign of a regulatory effect.** (Major) The manuscript reads “33 of the same transcription factors were implicated in group 1 and group 2 longevity mutants” (Results, Figures 5–6 and S31). All three referees need the rule for combining signed calls across strains. Of 33 shared factors, three fall outside the 25 opposite and five concordant calls. (EV-10, SK-9, FP-9, EV-29) Give the intersection, inference software, motif source, promoter window, background, cutoffs, target IDs, ranking and exclusions. This choice is yours.
   1. Report unsigned enrichment where direction is uncertain.
   2. Show per-strain signs and group consensus including conflicts, with a sensitivity check across eligible DAF-16 and ATFS-1 targets beyond the displayed ranks.
7. **The number of selected genes depends on an unspecified screen.** (Major) The manuscript reads “853 genes whose expression levels are positively correlated” (Results, Figure 2A–B). All three referees distinguish differential expression from testing correlations across strains. Both FUdR analyses use the same genotypes. (EV-4, SK-7, FP-7) Give paired summaries, independent n, eligible genes, model, signs and threshold by condition. This choice is yours.
   1. Describe the calls and their intersection as exploratory.
   2. Report multiplicity-adjusted counts, influence of daf-2 and overlap after repeating selection with both lifespan labels permuted together across comparable strains.
8. **The same strains supply discovery and apparent performance.** (Major) The manuscript reads “can be used as a predictor of longevity” (Discussion, lifespan). All three referees see a strain-level association. Individual prognosis and classification of treatments address different questions. (EV-5, SK-8, FP-8) Choose the intended prediction target. This choice is yours.
   1. Describe the associations within the panel.
   2. Hold out whole genotypes across both conditions, including daf-2. Select genes within training folds and compare errors to the training mean with uncertainty. Individual prognosis needs individual pairs.
9. **The functional interpretation needs the list actually tested.** (Major) The manuscript reads “Among the genes upregulated in seven or more long-lived mutants” (Results and Figure 7B). All three referees distinguish nested counts from the unresolved choice of enrichment input. The Abstract’s 62 genes could be a subset of 362. (EV-13, SK-10, FP-12) Identify each Table S7 list, cutoff, justification, term counts, eligible background and adjusted results. This choice is yours.
   1. Tie each conclusion to its tested list, including any result restricted to the 362-gene list.
   2. For a common six-mutant claim, show enrichment on the 196 and 62 alongside results at five and seven.
10. **Shortening under RNAi in both backgrounds leaves selective dependence open.** (Major) The manuscript reads “decreased lifespan in both *nuo-6* and wild-type worms” (Results, Figures 8–9). All three referees note that two separate tests cannot measure a difference in treatment effects. A negative daf-2 result also depends on effective depletion. (EV-18, SK-11, SK-14, FP-14, FP-15) Decide whether the claim is about the observed response or preferential requirement. This choice is yours.
   1. Name the affected backgrounds, preserve the two supported eat-2 decreases and qualify the null observations for the three finalists.
   2. Estimate the change in the nuo-6 advantage over wild type (WT) under RNAi relative to empty vector for all seven, with matched trial intervals on a stated scale. Compare the finalists across strains with evidence of comparable depletion. To attribute the effect to induction, distinguish a return to wild-type expression from stronger depletion.
11. **One transgenic line cannot isolate the effect of gene dosage.** (Major) The manuscript reads “Upregulation of at least some of these genes was sufficient” (Abstract and Figure 10). All three referees note that the named constructs differ in promoter and marker. Only the C08F11.7 single line is reported to live longer. (EV-24, SK-15, FP-18) Decide which effect to claim. This choice is yours.
   1. Report the named line’s lifespan and challenge outcomes, leaving sufficiency as a hypothesis.
   2. Provide expression measurements and evidence separating the gene from background, insertion and marker effects, such as independent lines with matched controls.
12. **The ranking could change with scoring time and control separation.** (Major) The manuscript reads “we calculated a weighted mortality score for each gene” (Results and Figure S37). All three referees found the ratio. Its denominator shrinks when daf-16 and empty-vector mortality converge. The later explanation for choosing three does not explain the first seven. (EV-15, EV-16, SK-22, FP-13) Show time origin, scoring window, censoring, control values, unscaled effects, scores, aggregation, ties and both selection rules by trial. This choice is yours.
   1. Label the screen exploratory and identify independent retests and selected examples.
   2. Report adjusted results across primary tests and compare ranks at nearby times and with direct survival contrasts, accounting for small or zero denominators.
13. **Independence and survival time are unclear in the follow-up comparisons.** (Major) The manuscript reads “For lifespan and survival analyses, a log-rank test was used.” (Methods, lifespan and screen). Referees 1 and 3 need the risk sets. Starting RNAi exposure as eggs leaves adult entry uncertain. Plate effects, shared controls and removals can change the intervals and ordering. (EV-21, EV-22, EV-23, FP-21) Separate screen from confirmation animals, define entry and pre-adult losses and list removals by cause, time and arm. This choice is yours.
   1. Give trial effects and intervals, identifying single runs and limiting adult claims to documented adult follow-up.
   2. Account for plate, trial and reused controls in combined estimates. Where removals differ materially, compare censoring at removal with counting events as failures.
14. **The double line’s incremental benefit remains uncertain.** (Could not be checked) The manuscript reads “to a greater extent than either gene alone” (Figure 10D). Referees 1 and 2 found no direct contrast with each single line. The legend does not establish that the lines were tested together. (EV-25, SK-16) Identify the comparable trials. This choice is yours.
   1. Report the observed ordering within the respective experiments.
   2. Give trial-adjusted estimates and intervals for the double-versus-C08F11.7 and double-versus-ugt-62 contrasts.
15. **The reference lists determine what counts as concordance.** (Optional) The manuscript reads “we observed a highly significant degree of overlap” (Results, Figures S19–25 and aging). Referee 1 could not reconstruct the earlier lists or the age contrast. List direction and size affect expected agreement. (EV-12, EV-30) Specify each source, contrast, extraction, mapping, duplicates and eligible universe. This choice is yours.
   1. Report raw directional intersections and list sizes only.
   2. Give adjusted tests and the four age-direction counts per strain against expectations preserving each directional total.

### Then the writing

16. **Whole-worm proportions can change when a tissue is absent.** (Optional) The manuscript reads “Briefly, pre-fertile young adult worms were washed” (Methods, RNA isolation). Referee 1 notes that germline deficiency could increase the relative somatic signal in glp-1. (EV-28) Limit interpretation to whole-animal abundance, specify the collection landmark and discuss tissue composition. A check excluding strongly tissue-specific transcripts could test sensitivity.
17. **The RNAi screen covers a selected subset.** (Optional) The manuscript reads “most individual differentially expressed genes do not exhibit a detectable effect” (Conclusions). All three referees find that the conclusion extends beyond the available clones and assigned backgrounds. (EV-17, SK-13, FP-22) After reconciling counts, report the fraction with and without a detected effect by strain, retaining uncertainty about knockdown and clone identity.
18. **The loss-of-function screen concerns lifespan.** (Optional) The manuscript reads “required for lifespan extension and resistance to stress” (Results, RNAi heading). All three referees found the stress outcomes in the overexpression section. Those outcomes cannot show a requirement. (EV-20, SK-12, FP-24) Name the RNAi survival screen in the heading and keep the stress phenotypes with the transgenic lines.
19. **The collective wording loses a reported exception.** (Optional) The manuscript reads “but does decrease the lifespan” (Discussion, Figure 9C). Referees 1 and 3 found a trend for K05C4.9 in eat-2. (EV-19, FP-16) Name C08F11.7 and ugt-62 as the supported decreases and give the inconclusive K05C4.9 estimate and interval separately.
20. **The dietary context may change between profiling and screening.** (Could not be checked) The manuscript reads “The resulting eggs were placed on RNAi plates” (Methods, targeted screen). Referee 3 could not match the clone and empty-vector food to OP50. [Das and colleagues](https://doi.org/10.1038/s44318-025-00634-7) give a reason to consider diet. (FP-17) Identify the bacterial backgrounds. Report any existing expression comparison on control food or limit the survival inference to the screening diet.
21. **Survival under challenge leaves the source of the benefit uncertain.** (Optional) The manuscript reads “enhanced resistance to bacterial pathogens” (Figure 10F). Referee 3 distinguishes baseline longevity, exposure, tolerance and pathogen control. (FP-19) Report longer survival on PA14 and leave pathogen specificity open without a direct comparison to the baseline survival effect.
22. **The measured outcomes stop at worm survival and stress.** (Optional) The manuscript reads “decrease age-onset disease” (Abstract). Referee 2 recognises that the disease application is tentative. (SK-19) Keep disease as motivation and end with the named line and measured outcomes. Leave age-related function and disease for future tests.

### Also found, belongs to other checks

- **The illustrative fits need verification against the paired observations.** (Could not be checked) The manuscript reads “R-squared values as high as 0.901” (Figure 2C–D). All three referees question the inputs. The integrity review reproduces both p-values with ten pairs and signed r, although the legend lists nine colours and Results gives R². (EV-3, SK-6, FP-1) Reconcile the statistics using study records. (manuscript-integrity-check takes it.) This choice is yours.
   1. Identify the model, n, degrees of freedom, signed r, R², adjustments and paired scales if they reproduce the examples.
   2. Recalculate from the strain values, including the [earlier series](https://doi.org/10.1111/acel.13740). Identify the contemporaneous wild type (N2) and check matched relative extension by temperature and FUdR with and without glp-1.
- **Figure S27 needs a worked pair.** (Optional) The manuscript reads “Significantly downregulated genes (p<0.01) were compared between each pair of long-lived mutants.” (Figure S27). All three referees question the percentage. The integrity review also identifies incompatible descriptions of the eat-2 and daf-2 result. (EV-7, FP-6, EV-31, SK-18) Verify both downregulated set sizes, intersection, background and p-value. Reconcile calls and distinguish the focal percentage from the Jaccard union denominator. (manuscript-integrity-check takes it.)
- **The strain counts total 115.** (Optional) The manuscript reads “leaving 116 clones” (Methods, RNAi screen). Referee 1 and the integrity review found one missing allocation in 52+63. (EV-14) Track all 196 through availability, growth, strain, first assay, exclusions, completion and retesting. (manuscript-integrity-check takes it.)
- **The assay and construct names differ.** (Could not be checked) The manuscript reads “C07F11.7 OE and *ugt-62* OE worms” (Figure 10G). Referees 2 and 3 and the integrity review distinguish C07F11.7 from C08F11.7. (SK-17, FP-23) Match scoring sheets and curve labels to PHX6868/sybIs6868 and restrict the attribution to verified challenges. (manuscript-integrity-check takes it.)
- **The reported volume leaves the exposure unknown.** (Optional) The manuscript reads “100 µL FUdR” (Methods, paraquat). Referees 1 and 3 raise a further methods question for the reporting review. (EV-26, FP-20) Give the final FUdR concentration from the study record and state whether WT and transgenic animals had the same exposure. (manuscript-reporting-check takes it.)
- **The combined viewer output lacks a fixed reference.** (Optional) The manuscript reads “The tool is online for everyone to use” (Discussion, online tool). Referee 1 and the reporting review could identify the series but could not trace a displayed comparison to a release. (EV-27) At release, identify archived matrices, sample metadata, statistics, mappings, settings and scripts or supply a versioned snapshot with a persistent identifier. (manuscript-reporting-check takes it.)

### Looked at and set aside

- Figure 3 does not itself claim a majority of pairs: It says multiple partners per mutant. The Abstract does say most pairs. The independent concern about the reference distribution remains in the review.
- The Discussion does not assign opposite growth and defense allocations to the two groups: It proposes a shared shift. The separate concern about tissue composition in whole-worm RNA remains.

### Not checked

- Plots, tables, analysis files and accessions: The local manuscript supplied legends and links only. It leaves open: Tables or source files might answer some questions and the plotted values and underlying analyses remain unverified.
- The current reviewer form, full source papers and a comprehensive priority search: The blind review used the plugin’s venue records, cited metadata and permitted topic search. It leaves open: Journal-specific questions, prior study details and exhaustive novelty remain uncertain.

## What this review did not have

The package contains 48 legends, with no figure images or Tables S1–7 to inspect. Reviewers could not rerun code, inspect accessions, verify viewer results or audit individual survival records. A separate figure inspection would require the panels. The practitioner had 39 topic-search records. All eight prior-work identifiers resolved, but that does not verify each paper’s detailed methods. The [reference review](../manuscript-reference-check/stage-report.md) gives the limits of source coverage.

All referees and the defender ran in fresh Codex sessions using the same model, gpt-6.3-astra. The launcher restricted returned files and used separate copies. Read isolation depended on the briefs. No referee needed a coordinator substitute. The independent map was used only during adjudication. The [comparison of its eight findings](map-review.md) explains why the suggestion about unique pathways in eat-2 stands separately. Its first session could not read local files under the no-command instruction, so a new session received the same method and paper inline. A different model family would add three further readings plus a defence pass.

The [adjudicated record](findings.adjudicated.json) preserves each request, its evidence and the response. The [reporting review](../manuscript-reporting-check/README.md) lists the separate checks of study reporting and access.
