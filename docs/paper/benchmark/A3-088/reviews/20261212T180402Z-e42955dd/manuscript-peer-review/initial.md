# Finding check: paper.md

This check read 62 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 62 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 62 findings that passed fall into 34 groups that share text, a group label or a near-identical concern. Of 20 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for eLife: major revision. The benchmark needs identifiable splits, an explicit matching and averaging procedure, and comparable tuning records before another group can verify the headline gain. The revision should also document how to regenerate the masks, reconcile the zebrafish collection and report paired component results or narrow the claims about what the new layers accomplish. It rests on SW-1, SW-2, SW-3, SW-5, SW-9, SW-11, SW-12, SW-13, SW-14, SW-15, SW-16, SW-17, SW-18 and SW-26.
- A simulated referee (skeptic), for eLife: major revision (on the journal's form: "Major revision"). The tuning comparison, instance matching rule, Fourier implementation and six-image versus seven-volume description materially affect interpretation and reuse. Putting the observed results in the context of the tested pipelines and separating them from the proposed mechanisms and downstream applications would preserve the tool's value without requiring every stronger claim to be proven. It rests on SK-1, SK-4, SK-6, SK-9, SK-10, SK-13, SK-14, SK-19 and SK-20.
- A simulated referee (practitioner), for eLife: major revision. The authors need to reconcile the six images listed under Data availability with the seven benchmark volumes so others can reconstruct the zebrafish comparison. The resource would be useful with claims limited to the tested workflows, labelled compartments and observed segmentation gains, while the broader claims of field leadership, membrane accuracy and physical aberration correction require additional evidence. It rests on FP-1, FP-2, FP-7 and FP-10.

## Groups

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-8, SK-6 and FP-2, written by three simulated referees (practitioner, skeptic and software-methods; group G1).
In Abstract, general-purpose accuracy claim, and Materials and Methods, first paragraph, the manuscript reads "We introduce Penumbria, a general-purpose 3D cell segmentation framework that [...] distinct cell populations and imaging conditions in volumetric microscopy." (line 5).
Finding SW-8 states the concern as follows. The two benchmarked tools represent flow and star-convex approaches. The manuscript identifies the 3D regression and watershed method of Scherr and colleagues [20] as a close alternative, yet gives no corresponding comparison to establish where Penumbria stands within its own method family.

### 2. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-23 and SK-19, written by two simulated referees (skeptic and software-methods; group G2).
In Abstract, boundary accuracy, and Discussion, proposed applications, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
Finding SW-23 states the concern as follows. At a strict IoU cutoff the reported score still combines missed objects, extra detections and overlap, and equal volumetric overlap can hide different local surface errors. Nuclear masks and the stated neuronal annotations do not by themselves establish accuracy at a membrane or in a localization measurement.

### 3. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-10, SW-25 and SK-22, written by two simulated referees (skeptic and software-methods; group G3).
In Abstract, hand labeling, and Materials and Methods, Data preprocessing, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, on which Penumbria can be easily and quickly trained." (line 5).
Finding SW-10 reports something missing from Abstract, hand labeling, and Materials and Methods, Data preprocessing; the referee looked in Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption, Materials and Methods, Data preprocessing, Figure 3 legend, ground truth comparison and Data availability and Additional files (no supplied annotation protocol).
Finding SW-25 reports something missing from Abstract, zebrafish training, and Materials and Methods, Training and Inference; the referee looked in Abstract, Materials and Methods, Core Architecture and Training and Inference and Code availability and Additional files (no run log or walkthrough supplied).
Finding SK-22 reports something missing from Abstract, final sentence on zebrafish training; the referee looked in Materials and Methods, Data preprocessing, Training and Inference, Data availability and Code availability and Supplementary file 1 (not supplied).
Finding SW-10 states the concern as follows. It is unclear which structure the neuronal masks delineate, how cells were selected in the dense low-signal volumes, or how touching, ambiguous and truncated objects were handled. A prediction on an unlabeled object could count as a false positive, and the contour convention directly affects strict IoU.

### 4. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-2, SW-3, SK-4 and FP-12, written by three simulated referees (practitioner, skeptic and software-methods; group G4).
In Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
In Table 2 caption and Results, Mouse Skull comparison, the manuscript reads "The percentage lead denotes the average percentage difference between the best and second-best methods, computed by averaging MaPs across all IoU thresholds." (line 51).
Finding SW-2 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Table 2 caption, Materials and Methods, watershed postprocessing and Training and Inference and Supplementary file 1 (not supplied).
Finding SW-3 reports something missing from Table 2 caption and Results, Mouse Skull comparison; the referee looked in Table 2 caption (no numerical rows in the supplied text), Results, Evaluation on challenging 3D microscopy datasets and Consistent performance gains across datasets and IoU thresholds and Materials and Methods, Training and Inference.
Finding SK-4 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, definition of MaP; the referee looked in Results, evaluation metric paragraph and Table 2 caption, Figure 2 legend, all four datasets, Materials and Methods, Training and Inference and Supplementary file 1 (not supplied).
Finding FP-12 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph.; the referee looked in Results, metric definition and Table 2 caption, Discussion, counting interpretation, Materials and Methods, Training and Inference and Supplementary file 1 (not supplied).
Finding SW-2 states the concern as follows. The formula defines a score given counts, but the rule for matching predicted and reference instances to obtain those counts is missing. At IoU 0.4 a single merged mask can qualify for two adjacent cells, so assignment and treatment of unmatched objects affect the low-threshold scores and H/L.

### 5. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-5 and FP-3, written by two simulated referees (practitioner and software-methods; group G5).
In Results, Consistent performance gains across datasets and IoU thresholds, opening comparison, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding SW-5 reports something missing from Results, Consistent performance gains across datasets and IoU thresholds, opening comparison; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds, Materials and Methods, Data preprocessing and Training and Inference, Discussion, Cellpose and StarDist-3D paragraphs and Additional files, Supplementary file 1 (linked settings unavailable in this copy).
Finding FP-3 reports something missing from Results, Consistent performance gains across datasets and IoU thresholds, first paragraph. Methods, Training and Inference.; the referee looked in Results, Evaluation on challenging 3D microscopy datasets and Consistent performance gains across datasets and IoU thresholds, Table 2 caption (entries unavailable), Materials and Methods, watershed optimization, Data preprocessing, Training and Inference and Supplementary file 1 (linked under Additional files, unavailable in the workspace).
Finding SW-5 states the concern as follows. Penumbria receives 300 validation trials for postprocessing and uses eight-way test-time augmentation outside clear background patches. With the cited settings unavailable in this copy, I cannot tell which input resolutions, checkpoints, inference options and opportunities to optimize detection thresholds were available to Cellpose-SAM and StarDist-3D, any of which could affect the ranking.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-1, written by one simulated referee (skeptic; group G6).
In Results, Consistent performance gains, Mouse Skull comparison and Table 2, the manuscript reads "For Mouse Skull, Penumbria achieves an average MaP of 0.732, a 38.1% improvement over Cellpose-SAM, with minimal decline across the 0.1-0.6 IoU range." (line 49).
Finding SK-1 reports something missing from Results, Consistent performance gains, Mouse Skull comparison and Table 2; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds, Table 2 (caption only), Materials and Methods, watershed optimization and Training and Inference and Supplementary file 1, cited for baseline settings (not supplied).
Finding SK-1 states the concern as follows. Penumbria gets 300 validation trials for postprocessing and up to eight predictions per tile, while the main text describes the comparators as using recommended settings. Even on identical folds, part of the 38.1% lead could come from threshold selection or prediction averaging, and the baseline settings in the cited supplement are unavailable here.

### 7. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-9 and FP-7, written by two simulated referees (practitioner and skeptic; group G7).
In Discussion, first architectural claim, and Figure 4, synthetic-cell illustration (no panel letter supplied), the manuscript reads "First, we showed that the inclusion of a Global Zernike Layer at the input [...] performance gains across different imaging conditions (Online Methods)." (line 61).
Finding SK-9 states the concern as follows. This is the sentence I would quote in a rejection letter because it turns a segmentation ablation into evidence of optical correction. A learned frequency filter could improve contrast for the segmenter without undoing any aberration, and the Figure 4 legend describes applying coefficients to a synthetic cell without a reported recovery test.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-1, written by one simulated referee (practitioner; group G8).
In Discussion, paragraph on counting and boundary accuracy. See also Abstract, Results on the four datasets, Data preprocessing and Data availability., the manuscript reads "This makes the tool versatile for both simple counting tasks and more demanding [...] localization, where the exact shape of the cell boundary is the primary focus." (line 69).
Finding FP-1 states the concern as follows. The three public sets explicitly label nuclei, and the H2B-GCaMP description of the zebrafish data also points to nuclear signal. Even perfect agreement with these masks would leave the position and movement of the plasma membrane unknown, as well as the error in assigning protein signal to a cell.

### 9. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-26, written by one simulated referee (software-methods; group G9).
In Materials and Methods, heatmap construction and Data preprocessing, Parhyale and Platy-CBG, the manuscript reads "During training, we predict heatmaps generated by the Euclidean distance [...] values rescaled between -2.0 and +20.0 per cell and background set at -5.0." (line 85).
Finding SW-26 reports something missing from Materials and Methods, heatmap construction and Data preprocessing, Parhyale and Platy-CBG; the referee looked in Materials and Methods, heatmap regression and padding, Data preprocessing, upsampling factors and crop sizes and Training and Inference, resampling to original resolution.
Finding SW-26 states the concern as follows. The stated fivefold and sevenfold axial resampling leaves open whether distances are computed on the original labels with voxel spacing, on resampled instance masks, or before interpolating a target heatmap. These operations need not preserve the same thin boundaries or seed peaks, even after per-cell rescaling.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-12, written by one simulated referee (software-methods; group G10).
In Materials and Methods, watershed tuning and Training and Inference, the manuscript reads "After training is complete, we perform tiled inference on validation images and [...] background threshold, preliminary Gaussian smoothing, and simple thresholding." (line 89).
Finding SW-12 reports something missing from Materials and Methods, watershed tuning and Training and Inference; the referee looked in Materials and Methods, paragraphs beginning ‘After training’ and ‘While morphological reconstruction’, Materials and Methods, Training and Inference, Discussion, dependency on tuning and Supplementary file 1 (not supplied).
Finding SW-12 states the concern as follows. The trial budget and validation source are specified, but the Optuna objective, search domains, branching between seeding modes and chosen settings are missing. Even with a fixed heatmap, the cell statistic compared to confidence cutoff c is undefined, so the optimized mask set cannot be recovered.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-11, written by one simulated referee (software-methods; group G11).
In Materials and Methods, watershed postprocessing, and Results, Design choices for Penumbria, the manuscript reads "This pixel-connectivity-based process eliminates background variations smaller [...] threshold the output of morphological reconstruction with the cell prominence." (line 89).
Finding SW-11 states the concern as follows. The Methods describe thresholding the reconstructed image, while the seed step is also called h-dome and h-maxima. For heatmap f and reconstruction R of f−h under f, thresholding R can join bright regions that are separate peaks in f−R, changing how many cells the watershed returns.

### 12. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-14 and SK-10, written by two simulated referees (skeptic and software-methods; group G12).
In Materials and Methods, Adaptive Optical Preprocessing, Fourier equation and spectral dropout, the manuscript reads "The mask Φ is a weighted sum of Zernike polynomials Zj. We found that [...] aberration, produced the most consistent improvements in segmentation accuracy." (line 103).
Finding SW-14 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, Fourier equation and spectral dropout; the referee looked in Results, Design choices for Penumbria, Discussion, Zernike modes, Materials and Methods, Adaptive Optical Preprocessing and Figure 4 legend and references 39–41, 46–47.
Finding SK-10 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and mask definition; the referee looked in Results, Design choices for Penumbria, Global Zernike Layer, Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and spectral dropout, Figure 4 legend (image unavailable), Core Architecture and Supplementary file 1 (not supplied).
Finding SW-14 states the concern as follows. The three mode names and indices do not fix the sampled 3D basis, and the equation ends at a complex spectrum. A phase even in frequency can break the conjugate symmetry needed for a real inverse transform, so taking the real part, taking magnitude or imposing symmetry can produce different network inputs.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-16, written by one simulated referee (software-methods; group G13).
In Discussion, first architectural contribution, and Figure 4, synthetic cell illustration, the manuscript reads "An illustration of the 3D Zernike phase layer that corrects optical aberrations [...] the effect of individual and summed Zernike coefficients on a synthetic cell." (line 107).
Finding SW-16 states the concern as follows. A segmentation score change cannot establish that the layer removes lens aberrations. The legend describes the effect of applying coefficients to a synthetic cell, which by itself cannot tell whether a learned mask reverses a known distortion or simply changes features useful for segmentation.

### 14. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-15, SK-3 and SK-11, written by two simulated referees (skeptic and software-methods; group G14).
In Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3, the manuscript reads "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to [...] stabilizes performance across data folds, except for the Mouse Skull dataset." (line 113).
Finding SW-15 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3; the referee looked in Adaptive Optical Preprocessing, ablation paragraph and Table 3 caption (no numerical rows supplied), Core Architecture and Training and Inference, Discussion, Zernike modes and Supplementary file 1 (not supplied).
Finding SK-3 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, last paragraph and Scaled Grid GeoCaps Layer, last paragraph; the referee looked in Materials and Methods, Adaptive Optical Preprocessing, mode selection and sequential ablations, Scaled Grid GeoCaps Layer, Mouse Skull and Parhyale tuning, Training and Inference, fold assignment and Optuna and Supplementary file 1 (not supplied).
Finding SK-11 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3; the referee looked in Figure 1 legend, Zernike layer including spectral dropout, Adaptive Optical Preprocessing, Uniform Spectral Dropout and sequential ablations, Table 3 (caption only), Core Architecture and Supplementary file 1 (not supplied).
Finding SW-15 states the concern as follows. The sequential comparison against vanilla U-vixLSTM leaves it unclear whether spectral dropout, normalization and tuning were held fixed when the phase term was switched on. The range of gains in Methods gives no paired fold values or repeat counts for judging an improvement as small as 0.11% or the asserted reduction in variability.

### 15. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-17 and SK-14, written by two simulated referees (skeptic and software-methods; group G15).
In Materials and Methods, Scaled Grid GeoCaps Layer, routing and label hints, the manuscript reads "A detection is only confident if evidence remains consistent across multiple scales simultaneously." (line 119).
Finding SW-17 reports something missing from Materials and Methods, Scaled Grid GeoCaps Layer, routing and label hints; the referee looked in Results, Design choices for Penumbria, last two paragraphs, Figures 1 and 5 legends, bottleneck and routing and Materials and Methods, Scaled Grid GeoCaps Layer, Core Architecture and Training and Inference.
Finding SK-14 reports something missing from Abstract and Materials and Methods, Scaled Grid GeoCaps Layer, first paragraph; the referee looked in Results, Design choices, SGG input alongside the encoder, Figures 1 and 5, bottleneck and routing legends, Materials and Methods, watershed confidence threshold, Scaled Grid GeoCaps Layer and Core Architecture and Supplementary file 1 (not supplied).
Finding SW-17 states the concern as follows. Increasing strides and dilation rates do not define how grids are registered, routed and fused, or how the training label imprint enters that computation. The account gives no rule connecting disagreement across scales to the confidence of an individual cell, despite the categorical claim.

### 16. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-18 and SK-13, written by two simulated referees (skeptic and software-methods; group G16).
In Materials and Methods, Scaled Grid GeoCaps Layer, final paragraph, the manuscript reads "While we do not provide a formal improvement table for this tuning, we found [...] while results for all other datasets remained within a noise margin of 0.5%." (line 123).
Finding SW-18 reports something missing from Materials and Methods, Scaled Grid GeoCaps Layer, final paragraph; the referee looked in Results, Design choices for Penumbria and performance comparisons, Materials and Methods, Adaptive Optical Preprocessing, Scaled Grid GeoCaps Layer and Training and Inference, Discussion, large-object ablation and Supplementary file 1 (not supplied).
Finding SW-18 states the concern as follows. The 15% Mouse Skull observation describes the combined routing and label hints, but the metric, percentage scale and basis for the 0.5% noise margin are unspecified. Without paired scores or the number of folds and fits used for this tuning, I cannot distinguish a reproducible gain from the result of one configuration search.

### 17. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-1 and SK-2, written by two simulated referees (skeptic and software-methods; group G17).
In Materials and Methods, Training and Inference, first paragraph, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria [...] against. Each algorithm is run 3 times on different folds for each dataset." (line 131).
Finding SW-1 reports something missing from Materials and Methods, Training and Inference, first paragraph; the referee looked in Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption, Materials and Methods, Data preprocessing and Training and Inference, Data availability and references 12 and 44 and Additional files, Supplementary file 1 (not supplied).
Finding SK-2 reports something missing from Materials and Methods, Training and Inference, first paragraph; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Materials and Methods, dynamic crop sampling, Data preprocessing, Training and Inference, Data availability and Table 1 (caption only) and Supplementary file 1 (not supplied).
Finding SW-1 states the concern as follows. The three runs use different folds shared across tools, but the dataset names and papers do not identify which volumes, annotations and parent acquisitions enter each split. With both early stopping and 300 postprocessing trials, it matters whether each test volume and any related crops were kept separate from all selection steps.

### 18. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-9, SK-20 and FP-10, written by three simulated referees (practitioner, skeptic and software-methods; group G18).
In Abstract and Data preprocessing, zebrafish dataset, compared with Data availability, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish. Good for benchmarking and training models." (line 141).
Finding SW-9 states the concern as follows. The abstract and Methods count seven volumes or cubes with 1,543 neurons, whereas the data description counts six annotated images. These could be different units, but without a mapping it is unclear which annotations another group would obtain and whether they cover the benchmark.

### 19. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-13, written by one simulated referee (software-methods; group G19).
In Code availability and Materials and Methods, Training and Inference, the manuscript reads "Our method is implemented in Python using PyTorch. Code is available at [...] under a non-commercial license." (line 151).
Finding SW-13 reports something missing from Code availability and Materials and Methods, Training and Inference; the referee looked in Code availability, Materials and Methods, crop sampling, Data preprocessing and Training and Inference and Additional files and workspace inventory (no local code, run configurations or supplement).
Finding SW-13 states the concern as follows. The link identifies the Python and PyTorch project without tying the results to a particular revision and training configuration. Given the stochastic crop selection and early stopping, the stated optimizer and hardware leave the sampling schedule, seeds and choice of checkpoint unresolved.

### 20. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-24 and SK-21, written by two simulated referees (skeptic and software-methods; group G20).
In Abstract, end-to-end GPU inference, and Materials and Methods, alternative seeding, the manuscript reads "Penumbria formulates segmentation as a regression problem on distances to cell [...] reconstruction without shape priors and permitting end-to-end GPU inference." (line 5).
Finding SW-24 reports something missing from Abstract, end-to-end GPU inference, and Materials and Methods, alternative seeding; the referee looked in Abstract, Materials and Methods, paragraph beginning ‘While morphological reconstruction’, Results, Table 2 caption and Supplementary file 1 (referenced ablation not supplied).
Finding SW-24 states the concern as follows. The Methods reserve fully GPU-based inference for an auxiliary simple-threshold variant, while the abstract presents GPU inference alongside the headline accuracy. The supplied results do not identify the seeding path for each score or quantify the described minor fluctuations on switching paths.

### 21. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-6, SK-5 and SW-4, written by two simulated referees (skeptic and software-methods; group G21).
In Results, Platy-CBG comparison, and Figure 2, Platy-CBG series, the manuscript reads "[...] **Mean average precision as a function of IoU threshold for Penumbria, StarDist-3D, Cellpose-SAM, and zero-shot Cellpose-SAM across all four benchmark datasets.**" (line 37).
Finding SW-6 reports something missing from Results, Platy-CBG comparison, and Figure 2, Platy-CBG series; the referee looked in Results, Platy-CBG paragraph, Figure 2 legend for Platy-CBG and Table 2 caption, Training and Inference and Supplementary file 1 (not supplied).
Finding SK-5 reports something missing from Figure 2, all four dataset plots, and Results, Parhyale comparison; the referee looked in Figure 2 legend and figures/index.md (no images or panel letters supplied), Results, evaluation and dataset-specific comparisons, Table 2 (caption only), Training and Inference and Supplementary file 1 (not supplied).
Finding SW-4 reports something missing from Figure 2, all four dataset comparisons and shaded regions, and Table 2; the referee looked in Figure 2 legend in the manuscript and figures/index.md (no image), Table 2 caption and Results, Consistent performance gains across datasets and IoU thresholds, Materials and Methods, Training and Inference and Additional files, Supplementary file 1 (not supplied).
Finding SW-6 states the concern as follows. The text says that zero-shot results are reported on Platy-CBG following a fine-tuning failure, and the legend lists both Cellpose-SAM modes. The selection rule and the data used to choose the reported mode are unspecified, so a reader cannot tell whether the four comparisons follow a common rule.

### 22. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-22, written by one simulated referee (software-methods; group G22).
In Table 2 caption and Results, H/L definition and interpretation, the manuscript reads "H/L indicates consistency over all IoU-thresholds (higher -> better)." (line 51).
Finding SW-22 states the concern as follows. H/L omits the middle of the IoU range and increases if the low-IoU scores fall while the high-IoU scores remain fixed. A method can therefore rank higher on this ratio while losing detections, and the rationale for the two bands is unclear.

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-8, written by one simulated referee (skeptic; group G23).
In Results, Consistent performance gains, Parhyale paragraph, the manuscript reads "To our knowledge, this is the first method to match StarDist-3D on Parhyale, a [...] regular nuclear shapes align well with StarDist-3D’s star-convex shape prior." (line 53).
Finding SK-8 reports something missing from Results, Consistent performance gains, Parhyale paragraph; the referee looked in Introduction, comparison with StarDist-3D, Results, Parhyale comparison and Table 2 caption, References 12, 22 and 44 and Supplementary file 1 (not supplied).
Finding SK-8 states the concern as follows. Equality at the displayed precision establishes a result in this benchmark. The historical claim also requires knowing which earlier Parhyale evaluations used compatible annotations, splits and metrics, and the paper gives no such comparison.

### 24. An optional concern raised by 3 of 3 simulated referees

It comes from findings SW-7, SK-7 and FP-4, written by three simulated referees (practitioner, skeptic and software-methods; group G24).
In Results, Consistent performance gains, Platy-CBG paragraph, the manuscript reads "Cellpose-SAM produced much lower results here when finetuned, with the model [...] failure. We therefore report Cellpose-SAM zero-shot performance." (line 55).
Finding SW-7 reports something missing from Results, Platy-CBG fine-tuning failure; the referee looked in Results, Platy-CBG paragraph, Materials and Methods, Training and Inference, Acknowledgements and Supplementary file 1 (not supplied).
Finding SW-7 states the concern as follows. The account of the Platy-CBG failure gives no machine count or mapping of machines to independent training runs, checkpoints, folds, seeds and configurations. Replaying a model on several devices would test a different failure from retraining it, and the historical comparison in reference 12 does not isolate a release effect.

### 25. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-18, written by one simulated referee (skeptic; group G25).
In Discussion, explanations for Cellpose and StarDist-3D performance, the manuscript reads "We observe that these performance differences are tied to the underlying architectures of each method." (line 71).
Finding SK-18 states the concern as follows. The comparison changes architecture, training targets and instance reconstruction together. Its rankings cannot distinguish the proposed axial-coherence and fourfold-downsampling explanations from, for example, different postprocessing errors on touching nuclei.

### 26. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-27 and FP-5, written by two simulated referees (practitioner and software-methods; group G26).
In Discussion, StarDist-3D resolution explanation, the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor [...] scores tend to drop off at higher IoU thresholds, where precision is key." (line 73).
Finding SW-27 states the concern as follows. A comparison between complete pipelines does not isolate a fourfold resolution change as the cause of the strict-IoU decline. It is also unclear whether this factor describes input resampling or the spacing of the prediction grid in these runs, which have different implications for retained detail.

### 27. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-6, written by one simulated referee (practitioner; group G27).
In Discussion, last sentence of the StarDist-3D paragraph. See also Introduction, paragraph on shape priors., the manuscript reads "This effect becomes even more pronounced when cells have eccentric or non-convex shapes, as the star-convex assumption no longer holds." (line 73).
Finding FP-6 states the concern as follows. An elongated ellipsoid remains star-convex, as can a lobed object with inward indentations. A finite set of rays may approximate such an object poorly even when every point is visible from a common interior centre.

### 28. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-12, written by one simulated referee (skeptic; group G28).
In Materials and Methods, Adaptive Optical Preprocessing, priority sentence, the manuscript reads "To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline ([Figure 4](#fig4))." (line 103).
Finding SK-12 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, priority sentence; the referee looked in Results, Design choices for Penumbria, claim of two novel contributions, Adaptive Optical Preprocessing, Figure 4 legend and References 39–41, 46 and 47.
Finding SK-12 states the concern as follows. The paper identifies the mathematical ingredients but extends priority to any deep imaging pipeline. The comparison with a segmentation backbone cannot establish that historical claim, and priority for the modular use remains unverified.

### 29. An optional concern raised by 3 of 3 simulated referees

It comes from findings SW-19, SK-15 and FP-9, written by three simulated referees (practitioner, skeptic and software-methods; group G29).
In Materials and Methods, Scaled Grid GeoCaps Layer, first two paragraphs, and Discussion, the manuscript reads "This forced agreement promotes global coherence in the final heatmap output, effectively reducing split errors in large or elongated structures." (line 119).
Finding SK-15 reports something missing from Materials and Methods, Scaled Grid GeoCaps Layer, first two paragraphs, and Discussion; the referee looked in Results, Mouse Skull comparison, Figure 3 legend, Mouse Skull views (no image supplied), Adaptive Optical Preprocessing, sequential ablations, Scaled Grid GeoCaps Layer and Training and Inference and Supplementary file 1 (not supplied).
Finding SW-19 states the concern as follows. A dataset-wide change on Mouse Skull does not identify split errors or the sizes of the objects that improved. A wider range of sampling within one crop also cannot reveal pixels outside it, which matters for the proposed explanation involving cells larger than a crop.

### 30. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-21 and SK-17, written by two simulated referees (skeptic and software-methods; group G30).
In Materials and Methods, Core Architecture, comparison with a plain U-Net and Segformer3d, the manuscript reads "both the results reported in their paper and our own experiments confirm that [...] to, for instance, vanilla Unet-based approaches or even Segformer3d [[33]]." (line 127).
Finding SW-21 reports something missing from Materials and Methods, Core Architecture, comparison with a plain U-Net and Segformer3d; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds and Table 2 caption, Materials and Methods, Core Architecture and Table 3 caption, Discussion, bottleneck rationale and Supplementary file 1 (not supplied).
Finding SK-17 reports something missing from Materials and Methods, Core Architecture, VisionLSTM comparison; the referee looked in Results, Consistent performance gains and Table 2 caption, Materials and Methods, Table 3 caption, Core Architecture and Training and Inference and Supplementary file 1 (not supplied).
Finding SW-21 states the concern as follows. The paper invokes its own consistent improvements over a plain U-Net and Segformer3d without specifying those configurations or results. The stated vanilla U-vixLSTM control already includes the recurrent bottleneck, so that comparison cannot establish what the added recurrent computation buys over a simpler distance-regression pipeline.

### 31. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-20 and SK-16, written by two simulated referees (skeptic and software-methods; group G31).
In Materials and Methods, Core Architecture, normalization, and Discussion, the manuscript reads "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence." (line 127).
Finding SW-20 reports something missing from Materials and Methods, Core Architecture, normalization, and Discussion; the referee looked in Results, Design choices for Penumbria and performance comparisons, Materials and Methods, Core Architecture, Table 3 caption and Training and Inference, Discussion, normalization paragraph and Supplementary file 1 (not supplied).
Finding SK-16 reports something missing from Materials and Methods, Core Architecture, and Discussion, FRN paragraph; the referee looked in Results, Design choices, normalization paragraph, Discussion, FRN paragraph, Materials and Methods, dynamic crop sampling, Table 3 caption, Core Architecture and Training and Inference and Supplementary file 1 (not supplied).
Finding SW-20 states the concern as follows. The small batch size motivates FRN, but the stated significant false-positive reduction and optimality have no reported within-pipeline comparison or false-positive counts. Comparisons among complete segmentation tools cannot identify an effect of normalization.

### 32. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-11, written by one simulated referee (practitioner; group G32).
In Materials and Methods, Data preprocessing, zebrafish ground truth., the manuscript reads "In addition, we incorporate our own dataset of seven labeled image cubes from [...] which pose particular challenges due to their low SNR and dense cell packing." (line 95).
Finding FP-11 reports something missing from Materials and Methods, Data preprocessing, zebrafish ground truth.; the referee looked in Abstract, hand-labelled dataset description, Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption (entries unavailable), Materials and Methods, dynamic crop sampling and Data preprocessing, Data availability and Supplementary file 1 (not supplied).
Finding FP-11 states the concern as follows. I could not establish which dim or touching structures were labelled, ignored or assigned to background in the low-signal zebrafish stacks. A missed faint nucleus can become both a negative training example and a false positive at evaluation, and different rules for separating adjacent nuclei change the reference for watershed splits.

### 33. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-13, written by one simulated referee (practitioner; group G33).
In Materials and Methods, Data preprocessing and Training and Inference, axial resampling., the manuscript reads "Upsampling factors in z were matched to the nearest integer of the anisotropy factor for each dataset, for example, 7 for Parhyale and 5 for Platy-CBG." (line 95).
Finding FP-13 reports something missing from Materials and Methods, Data preprocessing and Training and Inference, axial resampling.; the referee looked in Materials and Methods, heatmap target definition, Data preprocessing, upsampling factors and crop sizes, Training and Inference, return to original resolution and Supplementary file 1 (not supplied).
Finding FP-13 states the concern as follows. The 7× and 5× axial factors and the return of predictions to native spacing are given, but the path from discrete instance labels to the upsampled distance targets is ambiguous. Interpolating a distance field and recomputing distances from expanded masks can yield different peaks and saddles between touching nuclei, precisely the features used to seed the watershed.

### 34. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding FP-8, written by one simulated referee (practitioner; group G34).
In Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and Uniform Spectral Dropout., the manuscript reads "Operating in the frequency domain, the layer applies a learned phase mask Φ to the Fourier-transformed input volume:" (line 99).
Finding FP-8 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and Uniform Spectral Dropout.; the referee looked in Results, Design choices for Penumbria, Materials and Methods, Adaptive Optical Preprocessing, including the equation and Figure 4 legend, Materials and Methods, Core Architecture and Training and Inference and Supplementary file 1 (not supplied).
Finding FP-8 states the concern as follows. For a real input, a real inverse transform requires opposite frequencies to have conjugate multipliers. Even phase terms or independently dropped frequencies can break that symmetry, and discarding an imaginary component, taking a magnitude, or enforcing conjugate pairs can give different images to the network.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 6 led to a finding.
- A simulated referee (software-methods) wrote down 7 criteria; 7 led to a finding.

## Prior work named in findings

- **SW-8** names Scherr, Löffler, Neumann (2021). On improving an already competitive segmentation algorithm for the cell tracking challenge-lessons learned. Manuscript reference 20., https://doi.org/10.1101/2021.06.26.450019. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-6** names Lalit, Tomancak, Jug (2022). Embedseg: Embedding-based instance segmentation for biomedical microscopy data., https://doi.org/10.1016/j.media.2022.102523. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-8** names Weigert, Schmidt, Haase (2020). Star-convex polyhedra for 3D object detection and segmentation in microscopy., https://doi.org/10.1109/WACV45572.2020.9093435. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-8** names Alwes, Enjolras, Averof (2016). Live imaging reveals the progenitors and cell dynamics of limb regeneration., https://doi.org/10.7554/eLife.19766. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-12** names von (1934). Beugungstheorie des schneidenverfahrens und seiner verbesserten form der phasenkontrastmethode., https://doi.org/10.1016/s0031-8914(34)80259-5. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-12** names Schwiegerling (2016). Description of zernike polynomials., with no identifier. Its identity is not confirmed, because it has no identifier.
- **SK-12** names Canterakis (1999). 3D Zernike moments and Zernike affine invariants for 3D image analysis and recognition., with no identifier. Its identity is not confirmed, because it has no identifier.
- **SK-12** names Khan, Hayat, Porikli (2019). Regularization of deep neural networks with spectral dropout., https://doi.org/10.1016/j.neunet.2018.09.009. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-14** names Sabour, Frosst, Hinton (2017). Dynamic routing between capsules., with no identifier. Its identity is not confirmed, because it has no identifier.
- **SK-16** names Singh, Krishnan (2020). Filter response normalization layer: Eliminating batch dependence in the training of deep neural networks., https://doi.org/10.1109/cvpr42600.2020.01125. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-17** names Dutta, Bose, Roy (2024). Are vision xLSTM embedded UNet more reliable in medical 3D image segmentation?., https://doi.org/10.48550/arxiv.2406.16993. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-17** names Perera, Navard, Yilmaz (2024). Segformer3d: an efficient transformer for 3d medical image segmentation., https://doi.org/10.1109/cvprw63382.2024.00503. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-2** names Lalit, Tomancak, Jug (2022). Embedseg: Embedding-based instance segmentation for biomedical microscopy data., https://doi.org/10.1016/j.media.2022.102523. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-2** names Hu B et al., IEEE journal of biomedical and health informatics 2025. MLDA-Net: Multi-Level Deep Aggregation Network for 3D Nuclei Instance Segmentation, https://doi.org/10.1109/jbhi.2025.3529464. Its identifier resolved to this work (checked by literature.md (coordinator’s Europe PMC search, title and DOI in the supplied record)).
- **FP-2** names Achard C et al., eLife 2025. CellSeg3D, Self-supervised 3D cell segmentation for fluorescence microscopy, https://doi.org/10.7554/elife.99848. Its identifier resolved to this work (checked by literature.md (coordinator’s Europe PMC search, title and DOI in the supplied record)).
- **FP-3** names Weigert, Schmidt, Haase (2020). Star-convex polyhedra for 3D object detection and segmentation in microscopy., https://doi.org/10.1109/WACV45572.2020.9093435. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-3** names Pachitariu, Rariden, Stringer (2025). Cellpose-SAM: superhuman generalization for cellular segmentation., https://doi.org/10.1101/2025.04.28.651001. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-4** names Lalit, Tomancak, Jug (2022). Embedseg: Embedding-based instance segmentation for biomedical microscopy data., https://doi.org/10.1016/j.media.2022.102523. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-5** names Weigert, Schmidt, Haase (2020). Star-convex polyhedra for 3D object detection and segmentation in microscopy., https://doi.org/10.1109/WACV45572.2020.9093435. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-7** names Debarnot V et al., Biological imaging 2024. Deep-blur: Blind identification and deblurring with convolutional neural networks, https://doi.org/10.1017/s2633903x24000096. Its identifier resolved to this work (checked by literature.md (coordinator’s Europe PMC search, title and DOI in the supplied record)).
- **FP-7** names Guo M et al., Nature communications 2025. Deep learning-based aberration compensation improves contrast and resolution in fluorescence microscopy, https://doi.org/10.1038/s41467-024-55267-x. Its identifier resolved to this work (checked by literature.md (coordinator’s Europe PMC search, title and DOI in the supplied record)).
