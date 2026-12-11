# Simulated review of Penumbria for eLife Tools and Resources

The methods referee, critical reader and microscopy practitioner each recommend **major revision**. The most useful first step is to reconstruct the comparison from existing runs. New measurements would be needed to keep claims about physical correction and downstream biological accuracy if the authors have no direct tests.

The panel used the requested article type and the plugin’s eLife entry, consulted 11 December 2026 (recorded author guidance at https://reviewer.elifesciences.org/author-guide/journal-policies). Because the entry lacked a reviewer form, the panel used its own four choices for advice to the authors. No editorial decision is predicted. The recorded abstract length is advisory, and I could verify no binding desk barrier.

The methods referee also considered software reproducibility because the contribution depends on a trained pipeline. Three fresh Codex sessions read the manuscript, then a fourth tested each anonymized concern against it. I reused the integrity, citation and reporting checks of 11 December. A five-referee panel could add a figure specialist and a reader arguing for publication once the missing materials are available.

## Part 1 — Referee reports

### Referee 1 — Experimental design and statistics

**Major revision.** I need a reconstructable benchmark with identified data, comparable tuning and paired results to judge the advantage. The defence located the shared folds and validation search, narrowing my concern to assignments, selection and comparative budgets.

The authors combine distance prediction with watershed segmentation, a recurrent backbone and two additional modules. I find the Parhyale comparison particularly useful. Results says “StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements”, a distinction an average hides.

**Major concerns**

1. Results says “The baseline methods were trained with their recommended settings” and later “We therefore report Cellpose-SAM zero-shot performance.” I understand the reason for switching on Platy-CBG. I need to know which data drove that decision and how the competitors were tuned. Methods refers to “a confidence threshold c” without defining the cell statistic or search objective (EV-1, EV-2, EV-16).
2. Training gives “different folds for each dataset”. Show me the specimens behind each one and how the seven cubes map to “6 annotated images” in Data availability. Without that information I cannot judge independence or reproduce the dataset (EV-3, EV-4).
3. In Evaluation, “the number of true positives” depends on how conflicting overlaps are assigned. Figure 2 gives “one standard deviation across images”, which leaves paired uncertainty open. I would like to see the absolute values underlying the lead and the smallest ablation gain (EV-5, EV-6, EV-11).
4. The Abstract’s “state-of-the-art accuracy” extends past two alternatives. The reported “strong boundary accuracy” also leaves membrane measurements untested. Scope both claims to the comparison unless direct evidence is available (EV-7, EV-20).
5. Discussion describes “a learnable correction for optical aberrations”. Specify how the spectrum becomes real input and how correction was assessed. Scaled Grid GeoCaps reports a gain “in combination with this regularization”, which cannot isolate routing (EV-10, EV-12, EV-17).

**Minor concerns**

Table 2’s “higher -> better” needs absolute scores beside the retention ratio. Core Architecture invokes “our own experiments” and says “FRN significantly reduces false positives”. I could not find matched backbone or normalization comparisons. The Discussion’s “This loss of resolution explains” and Results’ “appears connected to the SAM-based release” require controlled contrasts for causal interpretation (EV-8, EV-9, EV-13, EV-14, EV-15).

**Questions.** Which revision corresponds to “Code is available” in Code availability? How much time and intervention does “easily and quickly trained” in the Abstract entail (EV-18, EV-19)?

### Referee 2 — Claims and competing explanations

**Major revision.** The comparison needs auditable partitions, settings and paired results. The defence correctly identified “training entirely from scratch” in the Introduction and a rounded gain. My remaining objection concerns how far the authors extend that comparison.

I see a useful combination of regression, seeded reconstruction and learned features. The authors distinguish inherited ideas from their proposed adaptation in Design choices, and Results candidly reports “We replicated this failure on multiple machines.”

**Major concerns**

1. Results’ “recommended settings” and Training’s “3 times on different folds” leave the selection history unclear. Which data informed the modules and the Platy choice? Table 2’s “average percentage difference” also needs a denominator and order of averaging (SK-1, SK-2, SK-3).
2. The Abstract claims “state-of-the-art accuracy” and “seven volumes”. Two comparators support a limited ranking, and Data availability’s “6 annotated images” leaves the release population ambiguous (SK-4, SK-5).
3. Discussion’s “learnable correction for optical aberrations” could reflect spectral regularization. Adaptive Optical Preprocessing specifies a “learned phase mask” without defining conjugate symmetry or real conversion. Those choices can change the resulting filter (SK-6, SK-7).
4. Scaled Grid GeoCaps reports a “15% performance increase” for a combination. I could not identify a fixed-hint control or split counts by size. The Abstract’s “membrane dynamics or protein localization” would require evidence about those endpoints (SK-8, SK-9).

**Minor concerns**

The Discussion’s “lack of axial coherence” and Core Architecture’s “optimal normalization choice” go beyond the contrasts shown. Results’ “first method to match StarDist-3D” and Methods’ “first instance of using a learnable Zernike phase mask” need a defined comparison history (SK-10, SK-11, SK-12, SK-13).

**Question.** How long did the zebrafish training and tuning take, given the Abstract’s “easily and quickly trained” (SK-15)?

### Referee 3 — Microscopy practice

**Major revision.** A laboratory needs a consistent account of the released volumes and independent samples. The defence clarified that the large-object result includes regularization, leaving the contribution of routing open.

I would consider the method for labelled volumes. I appreciate the practical attention to “Euclidean-distance-weighted feathering” in Training and Inference and the threshold crossover in Results. The reported Mouse Skull gain makes the precise configuration particularly important.

**Major concerns**

1. Discussion names “membrane dynamics and protein localization”. A nuclear label can be accurate while the membrane remains misplaced. Design choices says the layer “corrects optical aberrations”, yet the phase operation alone does not demonstrate restored image information. Show direct measurements or narrow both claims (FP-1, FP-2).
2. Training reports “different folds” and Data availability lists “6 annotated images”. How many fish and acquisitions produced the seven cubes? Adjacent regions from one volume would give a different test from new specimens (FP-6, FP-7).
3. The Abstract’s “state-of-the-art accuracy” leaves out closely related approaches such as EmbedSeg, already cited in Evaluation. Scaled Grid GeoCaps claims “effectively reducing split errors” without split counts. A tile cannot directly supply context beyond its input (FP-8, FP-9).
4. Results gives “recommended settings” and Evaluation counts “true positives”. I need the anisotropy handling, validation choices and matching rule to interpret those scores (FP-5, FP-10).

**Minor concerns**

Discussion’s “downsampling the image by a factor of 4” needs to distinguish an input change from a coarser prediction grid. A failure replicated “on multiple machines” in Results still leaves software and training differences open (FP-3, FP-4).

**Question.** Which spacing, grid and ray settings were actually used on Mouse Skull?

## Part 2 — What to fix, in order

### Fix now: the science and the evidence

1. **The split unit determines whether the test is independent.** (Major) The manuscript reads “Each algorithm is run 3 times on different folds for each dataset.”. Referees 1, 2 and 3 credit shared folds. Without volume ancestry or a record of what informed model selection, related crops or repeated development decisions could inflate test performance. (EV-4, SK-2, FP-6) Publish the assignment by specimen, acquisition and crop, including which data informed design and stopping. Describe any reused evaluation data as exploratory.
2. **The comparator protocol changes on Platy-CBG.** (Major) The manuscript reads “We therefore report Cellpose-SAM zero-shot performance.”. Referees 1, 2 and 3 could see the disclosed switch but could not trace the ranking to matched settings. The Figure 2 legend distinguishes modes without identifying each Table 2 entry. (EV-1, EV-2, SK-1, FP-5) Tabulate both modes and their paired outcomes, version, resizing, augmentation, thresholds, tuning budget and selection rule. State exactly which runs underlie the headline.
3. **Matching and averaging choices can change the ranking.** (Major) The manuscript reads “MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives.”. Referees 1, 2 and 3 point out that a merged prediction may clear 0.1 overlap with several objects. A pooled score weights crowded volumes differently from an image mean. (EV-5, SK-3, FP-10) Give the assignment rule, empty case, threshold grid, averaging order and relative gain formula with a worked Mouse Skull example.
4. **The five postprocessing choices cannot be replayed.** (Major) The manuscript reads “Finally, we threshold each cell obtained via this pipeline against a confidence threshold c.”. Referee 1 could locate the validation search but could not tell how a cell earns its confidence or which seed rule generated the benchmark. (EV-16) Define the statistic, objective, search spaces, chosen settings by fold and how Optuna selected between seed procedures.
5. **The precision of paired gains remains unknown.** (Major) The manuscript reads “Shaded regions indicate one standard deviation across images.”. Referee 1 distinguishes between-image variation from the uncertainty of a difference. The phase gain starts at 0.11%, and thresholds reuse the same images. (EV-6, EV-11) Qualify the gains as descriptive or reanalyse paired predictions at the independent sampling unit. This choice is yours.
   1. Report observed differences without a stability claim.
   2. Estimate paired variation across independent acquisitions and show each fold.
6. **The ranking covers two comparator families.** (Major) The manuscript reads “a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy”. All three referees question the leap to field-wide superiority. Separate training within four datasets leaves transfer open. The paper itself names EmbedSeg and a closely related watershed approach. (EV-20, SK-4, FP-8) Restrict the ranking to the tested settings or expand the benchmark on common splits. This choice is yours.
   1. Describe the four trained comparisons and the Parhyale tie.
   2. Benchmark a relevant additional method and test held-out modalities if claiming transfer.
7. **The phase operation stops at a complex spectrum.** (Major) The manuscript reads “During training, we randomly mask individual frequency components with probability p.”. Referees 1 and 2 could not reconstruct how the spectrum becomes real model input. Taking magnitude or discarding an imaginary component changes the operation. (EV-17, SK-7) Give the three-dimensional basis convention, frequency coordinates, inverse transform, real-output rule, conjugate pairing and dropout probability.
8. **A better mask does not establish optical recovery.** (Major) The manuscript reads “This layer corrects optical aberrations such as tilt or defocus”. All three referees see an alternative explanation in ordinary filtering or regularization. A segmentation score does not measure recovery of a known distortion. (EV-10, SK-6, FP-2) Describe a learned filter or test it against known aberrations. This choice is yours.
   1. Report the filter as an empirical segmentation component.
   2. Test recovery under calibrated perturbations against a matched filter with dropout held fixed.
9. **Routing and training hints change together.** (Major) The manuscript reads “the SGG layer, in combination with this regularization, led to a 15% performance increase”. All three referees distinguish the combined Mouse Skull result from the specific claim about fewer splits in large objects. A crop also limits the context the layer can use. (EV-12, SK-8, FP-9) Attribute the result to the package or separate the effects using the same baseline. This choice is yours.
   1. Report only the measured combined contrast.
   2. Vary hints and routing separately and count splits by size relative to the tile.
10. **Nuclear overlap cannot establish membrane accuracy.** (Major) The manuscript reads “Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization.”. All three referees note that high overlap can hide a local displacement. Nuclear annotations do not define a cell surface. (EV-7, SK-9, FP-1) Frame the applications as future uses or validate them directly. This choice is yours.
   1. Limit the finding to instance overlap.
   2. Measure surface errors against appropriate labels and test how they affect the intended biological measurement.
11. **The backbone comparison has no visible matched result.** (Optional) The manuscript reads “our own experiments confirm that it consistently yields a measurable improvement across datasets”. Referee 1 found that the ablation already starts from U-vixLSTM. The contribution of that choice over a plain U-Net remains unclear. (EV-9) Cite the matched comparison with targets and postprocessing held constant or describe the backbone as a design choice.
12. **The false-positive reduction cannot be attributed to normalization alone.** (Optional) The manuscript reads “We observe that FRN significantly reduces false positives”. Referees 1 and 2 note that crop selection and confidence filtering also target bright background. (EV-15, SK-11) Describe the batch-size rationale and qualify the effect unless matched counts are available.

### Then the writing

13. **The cause of baseline errors remains open.** (Optional) The manuscript reads “This loss of resolution explains why StarDist-3D scores tend to drop off at higher IoU thresholds”. All three referees distinguish a coarse prediction grid from decimating the input. Neither the effect of resolution nor the role of axial coherence was isolated. (EV-13, SK-10, FP-3) Specify the actual grid and resampling and present the explanations as hypotheses.
14. **The Platy failure cannot be traced to a release.** (Optional) The manuscript reads “The behavior appears connected to the SAM-based release rather than the Cellpose approach generally.”. Referees 1 and 3 note that repeats across computers address hardware dependence. The historical comparison changes more than the version. (EV-14, FP-4) Keep the failure description tied to the configurations tested and qualify the version hypothesis.
15. **Relative retention can favor a uniformly poor method.** (Optional) The manuscript reads “H/L indicates consistency over all IoU-thresholds (higher -> better).”. Referee 1 notes that constant scores of 0.2 yield a ratio of 1, above 0.8 divided by 0.9 even though both absolute scores are worse. (EV-8) Interpret retention alongside absolute scores and justify the two ranges.
16. **GPU inference uses an auxiliary seed rule.** (Optional) The manuscript reads “permitting end-to-end GPU inference”. Referee 2 found the threshold substitution in Methods but readers could associate the shortcut with the headline benchmark. (SK-14) Bring that condition into the Abstract and identify the measured path in Table 2.
17. **Training effort has no measured time.** (Optional) The manuscript reads “on which Penumbria can be easily and quickly trained”. Referees 1 and 2 found hardware names and an iteration ceiling but no elapsed cost with tuning. (EV-19, SK-15) Report an observed end-to-end time with the input size or omit the speed judgment.

### Also found, belongs to other checks

- **The release description changes units and count.** (Major) The manuscript reads “6 annotated images of confocal h2bgcamp neurons in zebrafish.”. All three referees reproduce the integrity audit’s concern about seven volumes versus six images. The reporting audit also found no dataset locator. (EV-3, SK-5, FP-7) Supply a linked image-to-volume manifest and account for all 1,543 labels. (manuscript-integrity-check takes it.)
- **Two priority statements exceed the documented search.** (Optional) The manuscript reads “this is the first method to match StarDist-3D on Parhyale”. Referee 2 echoes the citation audit on both the tie and the proposed phase mask. The comparison and architecture remain reportable without the historical claims. (SK-12, SK-13) State the contributions directly or document the search and definition of equivalence. (manuscript-reference-check takes it.)
- **The implementation needs a fixed release.** (Optional) The manuscript reads “Our method is implemented in Python using PyTorch.”. Referee 1 and the reporting audit found a repository link without the revision and environment used. (EV-18) Archive the tested configuration and link it to the benchmark. (manuscript-reporting-check takes it.)

### Not checked

- Tables and illustrations: Only captions were supplied. It leaves open: Scores, masks and curves could not be inspected.
- Supplement and software: No local PDF or repository. It leaves open: Baseline details, additional controls and code behaviour remain uncertain.
- Live venue rules and sources: External access restricted. It leaves open: The reviewer form and full-text relevance of related work remain open.

## What this review did not have

The three referees and defender used the same Codex model (gpt-6.3-astra). Their briefs restricted reading to separate copies. The launcher used temporary copies under the parent sandbox. The child sessions relied on instructions for their reading boundary. The practitioner received 42 topic-search records through 2025. All recommendations are simulations.

Crossref confirmed the identity of EmbedSeg (https://doi.org/10.1016/j.media.2022.102523). Relevance here rests on the manuscript’s own description. The search supplied records for Guo, Liu and Zhou, but separate identifier resolution for those uncited papers fell outside the blind review. No verdict depends on their results. The review did not run code or include dedicated figure or ethics audits. Those checks would need the original materials and information about specimen collection.

The [separate assessment of the argument map](map-assessment.md) distinguishes the extra questions and false alarms from the referees’ findings.
