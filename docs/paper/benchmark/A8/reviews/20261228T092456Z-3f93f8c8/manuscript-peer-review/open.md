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
