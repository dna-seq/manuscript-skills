# Simulated peer review: Penumbria (version 1)

Simulated as a Tools and Resources paper at eLife (Reviewed Preprint), all three referees recommend major revision. The tool, its full-range evaluation and the new zebrafish dataset are seen as useful, and the high-overlap advantage over StarDist-3D and Cellpose-SAM is the result most likely to survive. The headline claims are not yet supported as written: it is not stated that the test volumes stayed out of tuning, Penumbria was tuned per dataset while the baselines ran at recommended settings, the obvious pipeline baseline and EmbedSeg are missing, one of the four Cellpose-SAM comparisons is against an untrained model, and the two new layers are not shown to help beyond run-to-run noise. New work is needed for the baselines, the tuning of the baselines, the spread over runs and the ablations; for the claims about aberration correction, generality and downstream uses, narrowing the wording is the cheaper alternative.

**The journal and the panel.** eLife is the journal named in the request, with the article type Tools and Resources. The referees were told what the plugin's catalogue records about eLife (abstract and main-text length, section order, the AI-use rule; read from eLife's author guide on 2026-10-15 and 2026-11-15). eLife's guidelines for reviewers could not be read for this review, so the referees gave the usual four recommendations (accept, minor revision, major revision, reject) rather than eLife's own assessment terms. Three simulated referees read the paper, each in its own fresh Claude Code session started for it alone, with no access to the authors' setup or to each other: an expert on benchmarks, evidence and reproducibility, with the reviewer questions for software and methods papers loaded because the paper presents and benchmarks a tool (evidence-statistics); a hard expert reader (skeptic); and a supportive one (champion). A fourth fresh session, the defender, then checked every concern against the paper without knowing who raised it. A five-referee panel (adding a claims-and-novelty reader and a reproducibility reader) can be run on request.

These are simulated referees sharing one model; their recommendations are not a prediction of the editor's decision.

## Part 1: the referees' reports

### Before review: the editor's desk screen

No rule eLife's editors check on arrival, as recorded, stops this draft. The Abstract has about 261 words where eLife's author guide says "The abstract would normally be 150–200 words."; that is a recommendation, listed under the journal below.

### Referee 1: benchmarks, evidence and reproducibility

**Recommendation:** Major revision (on the form: "Major revision"). A Tools and Resources paper can rest on a useful tool and dataset without strict superiority, but the superiority, mechanism and generality claims as written need a fair, complete benchmark with simple baselines, uncertainty and proper ablations, or must be narrowed; the resource also needs an archived version and a consistent description. Three of the concerns this recommendation rests on were narrowed by the closer reading: the paper does assert a comparison with plain U-Nets in its Methods (but shows no numbers), Table 3 may hold fold-level spread for the Zernike layer (it could not be read), and the Results do claim eccentric shapes (though every dataset is a nuclear label).

**Summary.** The authors present Penumbria, a 3D segmentation pipeline that regresses a rescaled distance transform with a U-vixLSTM network, adds a learnable Zernike phase layer, a multi-scale capsule-style routing layer and Filter Response Normalization, and recovers instances by Optuna-tuned h-dome and watershed post-processing; they also release an annotated zebrafish dataset. On four 3D nuclear datasets they report higher scores than Cellpose-SAM and StarDist-3D, with gains of up to 38%. The full-overlap-curve evaluation on shared folds is a good basis, but the comparison does not yet support the headline claims, and the ablations of the two new modules report effects mostly within the authors' own noise margin, or only in a sentence.

**Strengths.**
- The full curve over overlap thresholds shows where each method gains and loses, as the Results do: "StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements".
- The failure of a comparator is disclosed and checked rather than dropped: "We replicated this failure on multiple machines."
- The new dense, low-signal 3D dataset is a resource in its own right: "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes".

**Major concerns.**
1. In the Results (Platynereis), "We therefore report Cellpose-SAM zero-shot performance." A model trained on the dataset is compared with one that never saw it, yet the Abstract counts this dataset toward "outperforms Cellpose-SAM on all four". I would ask for a trained Cellpose (the earlier version that EmbedSeg trained on this dataset) or for the Abstract to count three datasets.
2. The benchmark has no baseline that separates the architecture from the pipeline, and no EmbedSeg, although "Among these datasets, two were provided by [[12]]: Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG." The Methods say "our own experiments confirm" that U-vixLSTM beats plain U-Nets, but show no numbers. A plain 3D U-Net with the same target, post-processing and tuning, and EmbedSeg on the same folds, would let a reader attribute the gains; otherwise "state-of-the-art" should become "outperforms Cellpose-SAM and StarDist-3D".
3. "The baseline methods were trained with their recommended settings (supplementary Material)." Penumbria gets up to 120,000 iterations, 300 Optuna trials over five post-processing parameters, z-upsampling and eight-fold test-time augmentation; the main text does not say whether the baselines' thresholds were tuned on the same validation images or whether they used test-time augmentation.
4. The Zernike indices were kept because they "produced the most consistent improvements", and the Scaled Grid GeoCaps layer was built for the Mouse Skull "outlier"; the paper does not say on which images these choices were made. If on the folds later reported as test results, the 15% and 38.1% Mouse Skull numbers are optimistic. The datasets were "selected to probe the limits of existing methods", with no selection rule.
5. "Each algorithm is run 3 times on different folds for each dataset." The Results say the runs use "the same data folds"; the number of training, validation and test volumes per fold is never given, and the standard deviation is "across all images", not across runs.
6. "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to +1.45% in Parhyale." The paper's own noise margin is 0.5%, and no spread over runs or test is given, so "robust" and "small but consistent" are not shown.
7. "While we do not provide a formal improvement table for this tuning, we found that the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset". One of the two named contributions rests on one sentence, yet the Discussion says ablations "demonstrated" it.
8. In the Discussion, "the inclusion of a Global Zernike Layer at the input stage provides a learnable correction for optical aberrations". Nothing tests it: no data with known aberrations, no learned coefficients, no control with a generic learnable filter of the same size.
9. Every dataset is a nuclear label (three "Nuclei" sets and H2B-GCaMP in zebrafish), so "general-purpose" and "morphologically distinct cell populations" are not tested on membrane-labelled or non-convex whole cells.
10. "on which Penumbria can be easily and quickly trained": no training or inference time, memory or desktop-versus-cluster comparison is reported, and the end-to-end GPU pipeline in the Abstract is, by the Methods, "an auxiliary result".
11. The dataset is "seven volumes" in the Abstract and Methods but "6 annotated images of confocal h2bgcamp neurons in zebrafish." in Data availability, with no accession, licence or annotation protocol.

**Minor concerns.**
1. "We observe that FRN significantly reduces false positives" and "more effectively than other normalization methods" have no data behind them.
2. "To our knowledge, this is the first method to match StarDist-3D on Parhyale" rests on two comparators and no survey of published results.
3. The high-to-low ratio is read as "higher performance consistency", though a method that detects poorly at low overlap scores higher on it.
4. The code is a moving repository with no release, versions, seeds or fold files: "Code is available at [...] under a non-commercial license."
5. Several parameters (the spectral-dropout probability "p", the routing layer's scales and strides, the early-stopping rule, the Optuna ranges) are not given, and the target constants "-2.0 and +20.0 [...] -5.0" and the 20% hint rate have no stated reason.

### Referee 2: a hard expert reader

**Recommendation:** Major revision (on the form: "Major revision"). The tool and dataset could be valuable, but the comparative claim needs a demonstrably clean test split and an equal tuning budget for the baselines, the gains need attributing (or not) to the new modules against a plain distance-transform and watershed baseline, and the Abstract must be narrowed to what four nuclear-label datasets show. The closer reading narrowed three of the concerns it rests on (the asserted U-Net comparison, possible fold-level spread in Table 3, the claim of eccentric shapes), without answering them.

**Summary.** The authors claim a general-purpose, state-of-the-art 3D segmentation tool that beats Cellpose-SAM and matches or beats StarDist-3D on four 3D datasets with up to 38% higher scores, and they release an annotated zebrafish dataset. The pipeline is sensible and the dataset useful, but the chain from data to headline is weak at three points: it is not clear that test volumes were kept out of tuning, Penumbria receives per-dataset optimisation the baselines do not, and the largest gain comes from the dataset the new module was designed around. The Abstract claims generality, aberration correction and downstream biological uses that were not tested.

**Strengths.**
- Every method runs on the same folds with repeated runs: "Each algorithm is run 3 times on different folds for each dataset."
- The main limitation against pretrained generalist tools is stated: "Penumbria’s effectiveness depends on the availability of training data".
- The new dataset is useful in its own right: "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons".

**Major concerns.**
1. "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." Read literally, validation and test are the same folds, and the post-processing is tuned "on the validation images". No sentence says the test volumes were unseen during early stopping, Optuna tuning and the choice of Zernike indices. If they were not, Penumbria's scores are tuned on the test set.
2. The baselines ran "with their recommended settings", while Penumbria gets per-dataset tuning and test-time augmentation; StarDist-3D's and Cellpose-SAM's thresholds are tunable on the same images, and the paper does not say whether they were.
3. The strongest alternative explanation for the gains is the established pipeline the paper builds on ("Our method is most similar to the work carried out by Scherr et al"), not the backbone or the new modules; neither a plain 3D U-Net with the same target and post-processing nor EmbedSeg is benchmarked.
4. The Zernike gains of 0.11-1.45% carry no test against run-to-run variation, and there is no ablation table for the routing layer, the label hints or FRN, so the claim that the new modules contribute measurably is unsupported.
5. The Abstract says the layer "learns Zernike-parameterized phase corrections in the frequency domain to deal with optical aberrations such as defocus and tilt". No experiment shows it; a phase applied to the Fourier transform of a recorded intensity image is not the pupil-plane phase where defocus acts; and the Methods name the modes "longitudinal shift, defocus, and primary spherical aberration", not tilt.
6. "a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy across morphologically distinct cell populations" rests on four nuclear-label datasets and two comparators.
7. "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." No such analysis is done; this is the sentence a rejection letter would quote.
8. The datasets were chosen as "each difficult enough to avoid saturation yet capable of exposing specific contextual weaknesses", and the modules were then designed around specific datasets; the 38% headline is on the dataset the routing layer was built for. No dataset untouched during development is reported.
9. On Platynereis the trained Penumbria is compared with "Cellpose-SAM zero-shot performance", yet the Abstract counts it among the four.
10. Spread is "across all images" only, with no interval on the percentage leads, so the Parhyale tie at 0.443 and the 9.5% Platynereis gain cannot be judged against run-to-run noise.
11. "easily and quickly trained" has no time or cost behind it.
12. The dataset count differs ("6 annotated images" against "seven labeled image cubes") and no accession is given.

**Minor concerns.**
1. The Parhyale priority claim rests on no survey of published results.
2. "the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline" is too broad: learned phase masks appear in end-to-end computational optics (Sitzmann et al. 2018, https://doi.org/10.1145/3197517.3201333).
3. "This loss of resolution explains why StarDist-3D scores tend to drop off at higher IoU thresholds" is an explanation no experiment tests, and the same holds for the Cellpose explanation.

### Referee 3: a supportive reader

**Recommendation:** Major revision (on the form: "Major revision"). A useful tool and dataset with a fair core benchmark, but as a Tools and Resources paper it must make the released dataset obtainable and back the routing layer with its ablation; the tuning of the baselines bears on the size of the headline margin.

**Summary.** The authors present a natively 3D segmentation pipeline benchmarked against StarDist-3D and Cellpose-SAM on four 3D nuclear datasets, with a newly annotated zebrafish dataset. The benchmark design is sound in its essentials (shared folds, three runs, full overlap curves, public datasets) and is reported with welcome candour, including a tie with StarDist-3D on Parhyale; the high-overlap advantage looks like the result most likely to survive scrutiny. Several claims (membrane dynamics, non-convex shapes, optical correction, priority of the Zernike layer) should be narrowed to what the nuclear benchmarks show. Most of this can be addressed with existing data and text changes.

**Strengths.**
- The tie is reported plainly and explained: "On Parhyale, Penumbria ties StarDist-3D at a mean mAP of 0.443, with complementary profiles".
- The training crop sampler is a reusable practice: "we designed a dynamic crop sampling scheme that alternates between object-centered crops, random image locations, unusually bright background patches, and unusually dark foreground patches".
- Practical adoption is considered: "to ensure it performs as well on a lab desktop as on an HPC".
- The order of the ablations is stated: "Note that the ablation was carried out against vanilla U-vixLSTM, while the SGG layer was ablated with the inclusion of the Zernike layer."

**Major concerns.**
1. "6 annotated images of confocal h2bgcamp neurons in zebrafish. Good for benchmarking and training models." The dataset is one of the paper's two resources, but there is no repository, accession or licence, and the count disagrees with the Abstract's seven volumes.
2. The routing layer's only evidence is the sentence "While we do not provide a formal improvement table for this tuning [...]", while the Discussion says ablations "demonstrated" its value. A table parallel to Table 3 is needed.
3. "The baseline methods were trained with their recommended settings (supplementary Material)." If only Penumbria's thresholds were tuned, part of the margin may be tuning rather than model; StarDist-3D has its own threshold optimisation.
4. On Platynereis the comparison is with "Cellpose-SAM zero-shot performance"; the explanation is reasonable and candid, but the Abstract does not carry the caveat.
5. "Shaded regions indicate one standard deviation across images." Spread across runs is not given, so a tie and a 9.5% gain cannot be read against run-to-run variation.
6. All datasets are nuclear stains; membrane-labelled cells and non-convex shapes are not tested, and no downstream analysis is shown.
7. "This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain": no experiment shows it, and the gain could come from extra learnable filtering and spectral dropout.

**Minor concerns.**
1. "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." This is the matching accuracy used by StarDist, not mean average precision, and the abbreviation alternates between "MaP" and "mAP".
2. "First, Penumbria handles initial cell detection well, as seen in the high scores at lower IoU thresholds." On Parhyale StarDist-3D leads there; the high-overlap advantage is the defensible one.
3. The Zernike priority claim should be narrowed to its use as an input module for segmentation, citing learned phase-mask work (for example DeepSTORM3D, https://doi.org/10.1038/s41592-020-0853-5).

## Part 2: what to fix, in order

The closer reading answered none of the concerns outright: of 45 concerns it checked, it partly answered 12 (each is narrowed below) and found no answer for 33. One more, that the tables and figures were missing, was set aside because only this review's copy lacked them.

### Fix now: the science and the evidence

1. **It is not stated that the test volumes were kept out of every tuning step, and the split is described two ways.** Raised by Referee 2 (major concern 1) and Referee 1 (major concern 5). Read literally, validation and test are the same folds, and the post-processing is tuned on the validation images; the Results say the runs use “the same data folds” and the Methods “different folds”. No volume counts per role are given. The closer reading found no sentence that settles it. A paragraph in Methods fixes the description: the folds, the volumes per role and dataset, and that test volumes were never used for early stopping, Optuna tuning or choosing the Zernike modes. If they were, this needs new analysis on a disjoint test split, and every number in the Abstract follows from it.

2. **Penumbria was tuned per dataset while the baselines ran at their recommended settings.** Raised by Referee 1 (major concern 3), Referee 2 (major concern 2) and Referee 3 (major concern 3). Penumbria gets 300 Optuna trials over five post-processing parameters, dataset-specific upsampling and eight-fold test-time augmentation; whether StarDist-3D's and Cellpose-SAM's own thresholds were tuned on the same validation images is not said in the main text (the supplement holding the settings was not available to this review). If the baselines were tuned the same way, a table in Methods saying so closes it. If not, this needs new runs: the baselines' thresholds optimised on the same validation images (StarDist-3D has its own optimiser), or Penumbria also reported with untuned post-processing.

3. **One of the four Cellpose-SAM comparisons is against an untrained model, but the Abstract counts it.** Raised by Referee 1 (major concern 1), Referee 2 (major concern 9) and Referee 3 (major concern 4). On Platynereis, fine-tuned Cellpose-SAM failed and its zero-shot result is reported, yet the Abstract says Penumbria “outperforms Cellpose-SAM on all four”. The paper itself notes that EmbedSeg trained an earlier Cellpose on this dataset without the failure. The narrower claim costs a sentence: say in the Abstract and Introduction that the fourth comparison is with zero-shot Cellpose-SAM. The alternative is new work: train the earlier Cellpose on Platynereis and report it. This choice is yours.

4. **The benchmark lacks the baseline that separates architecture from pipeline, and EmbedSeg.** Raised by Referee 1 (major concern 2) and Referee 2 (major concern 3). A plain 3D U-Net with the same distance-transform target, watershed post-processing and tuning is the simplest method that could do the job, and the Methods assert (“our own experiments confirm”) a comparison with U-Nets without numbers. EmbedSeg (https://doi.org/10.1016/j.media.2022.102523, resolved) published results on two of the four datasets and is not compared. The closer reading confirmed the assertion exists, and that no numbers back it. The narrower claim: replace “state-of-the-art” with “outperforms Cellpose-SAM and StarDist-3D on four datasets” and drop the credit to the backbone. The new work: add the pipeline baseline and EmbedSeg on the same folds. This choice is yours.

5. **The spread over the three runs is never reported, so no lead can be read against retraining noise.** Raised by Referee 2 (major concern 10), Referee 3 (major concern 5) and Referee 1 (major concern 5). The Parhyale tie at 0.443 and the 9.5% gain on Platynereis are single averages; the spread given is across images, and the test-set sizes are unknown. This uses runs already made: report each method's mean and spread over the three runs per dataset, and an interval on each percentage lead (a paired bootstrap over test images would do).

6. **The new modules were designed on the benchmark datasets, and the largest gain is on the dataset one was built for.** Raised by Referee 1 (major concern 4) and Referee 2 (major concern 8). The Zernike modes were kept because they gave “the most consistent improvements”, the routing layer “specifically addresses” Mouse Skull, and the label hints were added for Parhyale; the 38.1% headline is on Mouse Skull. The paper does not say on which images these choices were made, nor whether any dataset was tried and dropped. The narrower claim: state that the modules were developed on these datasets, report the median gain beside the maximum in the Abstract, and give the selection rule. The new work: evaluate the frozen model on one public 3D dataset not used during development. This choice is yours.

7. **The Zernike layer's gains are within the paper's own noise margin, and the other components are not ablated.** Raised by Referee 1 (major concern 6) and Referee 2 (major concern 4). The routing-layer section treats 0.5% as noise, so at least the zebrafish gain is noise; FRN and the label hints are never ablated. The closer reading found that Table 3 may hold fold-level spread for the Zernike layer, which this review could not see. This uses runs already made, or needs a few more: one ablation table with spread over runs, each component removed in turn (Zernike, routing layer, label hints, FRN) on all four datasets, and “robust” replaced by what the spread shows.

8. **The routing layer, one of the two named contributions, has no ablation table.** Raised by Referee 1 (major concern 7) and Referee 3 (major concern 2). The Discussion says ablations “demonstrated” its value “(Online Methods)”, a section the paper does not have. Add the table (with and without the layer, with and without the label hints, on all four datasets, with spread over runs) and point the Discussion to it; this probably uses runs the authors have.

9. **That the Zernike layer corrects optical aberrations is asserted, not shown.** Raised by Referee 1 (major concern 8), Referee 2 (major concern 5) and Referee 3 (major concern 7). There are no data with known aberrations, no learned coefficients and no control with a generic learnable filter; a phase applied to the spectrum of a recorded intensity image is not the pupil-plane phase where defocus acts; and the Abstract's “tilt” is not among the Methods' modes. The narrower claim costs a few sentences: describe the layer as a learnable frequency-domain filter parameterised by Zernike modes, inspired by aberration correction. The new work: a test with synthetic known aberrations and the learned coefficients per dataset. This choice is yours.

10. **All four datasets are nuclear labels, so “general-purpose” cell segmentation is untested.** Raised by Referee 1 (major concern 9), Referee 2 (major concern 6) and Referee 3 (major concern 6). Three datasets are nuclei and the zebrafish set is H2B-GCaMP, a nuclear label. The closer reading found that the Results do describe eccentric shapes, but not membrane-labelled or non-convex whole cells. The narrower claim: “3D nuclear segmentation” in the title-level claims. The new work: one membrane-labelled or whole-cell 3D dataset in the benchmark. This choice is yours.

11. **The Abstract claims downstream biological uses that no analysis tests.** Raised by Referee 2 (major concern 7). The evidence is the matching score at strict overlap on nuclear masks; no membrane or localisation measurement is made. A sentence fixes it: move it to the Discussion as a prospect (“could support”), out of the Abstract.

12. **“Easily and quickly trained” and the desktop claim have no measurement behind them.** Raised by Referee 1 (major concern 10) and Referee 2 (major concern 11). No training or inference time, memory use or desktop-versus-cluster comparison is given, and the end-to-end GPU pipeline the Abstract mentions is an auxiliary variant whose results are in the supplement. The narrower claim is to remove “easily and quickly”; the cheap new work is to report wall-clock training, tuning and inference time and peak memory per dataset on the RTX 4090 and the A100, which the authors can read from their logs. This choice is yours.

13. **Several parameters needed to rebuild the model are missing, and some constants have no stated reason.** Raised by Referee 1 (minor concern 5). Missing: the dropout probability p, the routing layer's scales, strides, dilations and routing iterations, the early-stopping rule and the Optuna ranges; the target constants (-2.0, +20.0, -5.0) and the 20% hint rate have no reason (the integrity check lists the same). A hyperparameter table in Methods, and a clause per constant on where its value came from.

### Then the writing

14. **Two “first” claims rest on no reported search, and the Zernike one is contradicted by learned phase-mask work.** Raised by Referee 1 (minor concern 2), Referee 2 (minor concerns 1 and 2) and Referee 3 (minor concern 3). Learned phase masks are used in end-to-end computational optics (Sitzmann et al. 2018, https://doi.org/10.1145/3197517.3201333; Nehme et al. 2020, https://doi.org/10.1038/s41592-020-0853-5, both resolved); the second claim also says “the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline”. Delete the Parhyale claim, and narrow the Zernike one to its use as an input module for 3D segmentation, citing that work.

15. **The Discussion's explanations of why the baselines fall behind are untested, and the StarDist-3D one misdescribes its source.** Raised by Referee 2 (minor concern 3). The integrity check found that the StarDist-3D paper predicts “at a grid half the spatial resolution of the input image” to save computation, not a fourfold downsampling forced by GPU memory. Reword both explanations as hypotheses and correct the StarDist-3D description, or rerun StarDist-3D at a finer grid on one dataset.

16. **The case for Filter Response Normalization uses “significantly” and “more effectively” without data.** Raised by Referee 1 (minor concern 1). The closer reading found a design rationale citing prior work, but no comparison of normalisations on these datasets. Drop “significantly” and “optimal” and present FRN as a design choice, or add the comparison.

17. **The metric is named mean average precision but is the matching accuracy, and the high-to-low ratio is read as a ranking.** Raised by Referee 1 (minor concern 3) and Referee 3 (minor concern 1). The formula is given, but the name invites comparison with detection-style average precision, the abbreviation alternates between MaP and mAP, and the legend says of the high-to-low ratio “higher -> better” although poor low-overlap detection raises it. Name the metric as defined, use one abbreviation, and describe the ratio as descriptive only.

18. **The Discussion claims a low-overlap detection strength that the Parhyale results contradict.** Raised by Referee 3 (minor concern 2). On Parhyale “StarDist-3D leads at lower IoU thresholds”. Qualify it per dataset and lead with the high-overlap advantage.

### Once you have chosen the journal

- The Abstract has about 261 words; eLife's author guide says “The abstract would normally be 150–200 words.” (a recommendation; integrity check, same run).

### Also found, belongs to other checks

- **The released zebrafish dataset has no location, and its volume count disagrees between sections.** Raised by Referee 1 (major concern 11), Referee 2 (major concern 12) and Referee 3 (major concern 1). Belongs to the integrity check, which found the same (seven volumes in the Abstract and Methods, six in Data availability, no accession). Deposit the dataset with a licence, give one count, and add the annotation protocol and fold assignment.

### Before submission, once the code is final

- **The code has no release, archive, versions, seeds or fold files.** Raised by Referee 1 (minor concern 4). Belongs to the reporting check; the integrity check found the repository has no release or tag. This waits until the code is final. Tag and archive the release used, and list versions, seeds, folds and the comparators' versions.

## What this review did not have

- The table bodies (Tables 1 to 3) and the figure images (Figures 1 to 5): the reading copy held only their captions, so every number was judged from the text, and Table 3's spread across folds could not be seen.
- Supplementary file 1, which holds the baselines' settings and the GPU-pipeline ablation.
- eLife's guidelines for reviewers and its assessment terms, which the plugin's catalogue does not record and which were not read for this review; the referees used accept, minor revision, major revision and reject.
- The authors' code: it was not cloned or run.
- Other model families: the three referees and the defender all ran on Claude Opus 5.5, each in its own fresh session. Referees on another model family can be added in a later run, with your consent to send the manuscript to that provider.
- The robustness check (a meaning-equivalent rewrite of the sections behind the confirmed concerns, to separate substance from wording) was not run.
