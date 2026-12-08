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
