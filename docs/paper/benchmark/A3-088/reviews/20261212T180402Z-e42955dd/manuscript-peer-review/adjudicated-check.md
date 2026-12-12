# Finding check: paper.md

This check read 62 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 62 of them quote the manuscript word for word and give every required field, so they go on to the report. The 62 findings that passed fall into 20 groups that share text, a group label or a near-identical concern. Of 20 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for eLife: major revision. The benchmark needs identifiable splits, an explicit matching and averaging procedure, and comparable tuning records before another group can verify the headline gain. The revision should also document how to regenerate the masks, reconcile the zebrafish collection and report paired component results or narrow the claims about what the new layers accomplish. It rests on SW-1, SW-2, SW-3, SW-5, SW-9, SW-11, SW-12, SW-13, SW-14, SW-15, SW-16, SW-17, SW-18 and SW-26. Of those, adjudication narrowed SW-1, SW-3, SW-11, SW-12, SW-13, SW-14, SW-15, SW-17 and SW-18 and adjudication narrowed or downgraded SW-26: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for eLife: major revision (on the journal's form: "Major revision"). The tuning comparison, instance matching rule, Fourier implementation and six-image versus seven-volume description materially affect interpretation and reuse. Putting the observed results in the context of the tested pipelines and separating them from the proposed mechanisms and downstream applications would preserve the tool's value without requiring every stronger claim to be proven. It rests on SK-1, SK-4, SK-6, SK-9, SK-10, SK-13, SK-14, SK-19 and SK-20. Of those, adjudication narrowed SK-6, SK-13, SK-14 and SK-19: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for eLife: major revision. The authors need to reconcile the six images listed under Data availability with the seven benchmark volumes so others can reconstruct the zebrafish comparison. The resource would be useful with claims limited to the tested workflows, labelled compartments and observed segmentation gains, while the broader claims of field leadership, membrane accuracy and physical aberration correction require additional evidence. It rests on FP-1, FP-2, FP-7 and FP-10. Of those, adjudication narrowed FP-1 and FP-2: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-8, SK-6 and FP-2, written by three simulated referees (practitioner, skeptic and software-methods; group G1).
In Abstract, general-purpose accuracy claim, and Materials and Methods, first paragraph, the manuscript reads "We introduce Penumbria, a general-purpose 3D cell segmentation framework that [...] distinct cell populations and imaging conditions in volumetric microscopy." (line 5).
Finding SW-8 states the concern as follows. The state-of-the-art claim lacks a rationale for the choice of comparators and an evaluation of a competitive 3D distance-regression and watershed method on the same splits.
The defence pass verdict is confirmed for SW-8, SK-6 and FP-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-23, SK-19 and FP-1, written by three simulated referees (practitioner, skeptic and software-methods; group G2).
In Abstract, boundary accuracy, and Discussion, proposed applications, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
In Discussion, paragraph on counting and boundary accuracy. See also Abstract, Results on the four datasets, Data preprocessing and Data availability., the manuscript reads "This makes the tool versatile for both simple counting tasks and more demanding [...] localization, where the exact shape of the cell boundary is the primary focus." (line 69).
Finding SW-23 states the concern as follows. The benchmark reports no local errors in physical units against relevant membrane contours and no comparison with reference measurements of membrane dynamics or protein localization. The proposed applications remain unvalidated.
The defence pass verdict is confirmed for SW-23, SK-19 and FP-1.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-10, FP-11, SW-25 and SK-22, written by three simulated referees (practitioner, skeptic and software-methods; group G3).
In Abstract, hand labeling, and Materials and Methods, Data preprocessing, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, on which Penumbria can be easily and quickly trained." (line 5).
In Materials and Methods, Data preprocessing, zebrafish ground truth., the manuscript reads "In addition, we incorporate our own dataset of seven labeled image cubes from [...] which pose particular challenges due to their low SNR and dense cell packing." (line 95).
Finding SW-10 reports something missing from Abstract, hand labeling, and Materials and Methods, Data preprocessing; the referee looked in Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption, Materials and Methods, Data preprocessing, Figure 3 legend, ground truth comparison and Data availability and Additional files (no supplied annotation protocol).
Finding FP-11 reports something missing from Materials and Methods, Data preprocessing, zebrafish ground truth.; the referee looked in Abstract, hand-labelled dataset description, Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption (entries unavailable), Materials and Methods, dynamic crop sampling and Data preprocessing, Data availability and Supplementary file 1 (not supplied).
Finding SW-25 reports something missing from Abstract, zebrafish training, and Materials and Methods, Training and Inference; the referee looked in Abstract, Materials and Methods, Core Architecture and Training and Inference and Code availability and Additional files (no run log or walkthrough supplied).
Finding SK-22 reports something missing from Abstract, final sentence on zebrafish training; the referee looked in Materials and Methods, Data preprocessing, Training and Inference, Data availability and Code availability and Supplementary file 1 (not supplied).
Finding SW-10 states the concern as follows. It is unclear which structure the neuronal masks delineate, how cells were selected in the dense low-signal volumes, or how touching, ambiguous and truncated objects were handled. A prediction on an unlabeled object could count as a false positive, and the contour convention directly affects strict IoU.
The defence pass verdict is confirmed for SW-10, FP-11, SW-25 and SK-22.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 4. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-3, SW-4, SK-5, SW-6, SW-7, SK-7 and FP-4, written by three simulated referees (practitioner, skeptic and software-methods; group G4).
In Figure 2, all four dataset plots, and Results, Parhyale comparison, the manuscript reads "Mean average precision as a function of IoU threshold for Penumbria, [...] datasets. Shaded regions indicate one standard deviation across images." (line 37).
In Table 2 caption and Results, Mouse Skull comparison, the manuscript reads "The percentage lead denotes the average percentage difference between the best and second-best methods, computed by averaging MaPs across all IoU thresholds." (line 51).
In Results, Consistent performance gains, Platy-CBG paragraph, the manuscript reads "Cellpose-SAM produced much lower results here when finetuned, with the model [...] failure. We therefore report Cellpose-SAM zero-shot performance." (line 55).
Finding SW-3 reports something missing from Table 2 caption and Results, Mouse Skull comparison; the referee looked in Table 2 caption (no numerical rows in the supplied text), Results, Evaluation on challenging 3D microscopy datasets and Consistent performance gains across datasets and IoU thresholds and Materials and Methods, Training and Inference.
Finding SW-4 reports something missing from Figure 2, all four dataset comparisons and shaded regions, and Table 2; the referee looked in Figure 2 legend in the manuscript and figures/index.md (no image), Table 2 caption and Results, Consistent performance gains across datasets and IoU thresholds, Materials and Methods, Training and Inference and Additional files, Supplementary file 1 (not supplied).
Finding SK-5 reports something missing from Figure 2, all four dataset plots, and Results, Parhyale comparison; the referee looked in Figure 2 legend and figures/index.md (no images or panel letters supplied), Results, evaluation and dataset-specific comparisons, Table 2 (caption only), Training and Inference and Supplementary file 1 (not supplied).
Finding SW-6 reports something missing from Results, Platy-CBG comparison, and Figure 2, Platy-CBG series; the referee looked in Results, Platy-CBG paragraph, Figure 2 legend for Platy-CBG and Table 2 caption, Training and Inference and Supplementary file 1 (not supplied).
Finding SW-7 reports something missing from Results, Platy-CBG fine-tuning failure; the referee looked in Results, Platy-CBG paragraph, Materials and Methods, Training and Inference, Acknowledgements and Supplementary file 1 (not supplied).
Finding SW-3 states the concern as follows. Reproducing the Mouse Skull lead requires the IoU grid, the choice between pooling counts and averaging image scores, fold weights and zero-denominator rules. The text does not specify when the authors selected the runner-up or whether they averaged percentage differences or compared the two means.
The defence pass verdict is confirmed for SW-3 and SW-4 and downgraded for SK-5, SW-6, SW-7, SK-7 and FP-4.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of a reanalysis of existing data or a change of wording.

### 5. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-2, SK-4 and FP-12, written by three simulated referees (practitioner, skeptic and software-methods; group G5).
In Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SW-2 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Table 2 caption, Materials and Methods, watershed postprocessing and Training and Inference and Supplementary file 1 (not supplied).
Finding SK-4 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, definition of MaP; the referee looked in Results, evaluation metric paragraph and Table 2 caption, Figure 2 legend, all four datasets, Materials and Methods, Training and Inference and Supplementary file 1 (not supplied).
Finding FP-12 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph.; the referee looked in Results, metric definition and Table 2 caption, Discussion, counting interpretation, Materials and Methods, Training and Inference and Supplementary file 1 (not supplied).
Finding SW-2 states the concern as follows. The formula defines a score given counts, but the rule for matching predicted and reference instances to obtain those counts is missing. At IoU 0.4 a single merged mask can qualify for two adjacent cells, so assignment and treatment of unmatched objects affect the low-threshold scores and H/L.
The defence pass verdict is confirmed for SW-2, SK-4 and FP-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-5, SK-1 and FP-3, written by three simulated referees (practitioner, skeptic and software-methods; group G6).
In Results, Consistent performance gains across datasets and IoU thresholds, opening comparison, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding SW-5 reports something missing from Results, Consistent performance gains across datasets and IoU thresholds, opening comparison; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds, Materials and Methods, Data preprocessing and Training and Inference, Discussion, Cellpose and StarDist-3D paragraphs and Additional files, Supplementary file 1 (linked settings unavailable in this copy).
Finding SK-1 reports something missing from Results, Consistent performance gains, Mouse Skull comparison and Table 2; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds, Table 2 (caption only), Materials and Methods, watershed optimization and Training and Inference and Supplementary file 1, cited for baseline settings (not supplied).
Finding FP-3 reports something missing from Results, Consistent performance gains across datasets and IoU thresholds, first paragraph. Methods, Training and Inference.; the referee looked in Results, Evaluation on challenging 3D microscopy datasets and Consistent performance gains across datasets and IoU thresholds, Table 2 caption (entries unavailable), Materials and Methods, watershed optimization, Data preprocessing, Training and Inference and Supplementary file 1 (linked under Additional files, unavailable in the workspace).
Finding SW-5 states the concern as follows. Penumbria receives 300 validation trials for postprocessing and uses eight-way test-time augmentation outside clear background patches. With the cited settings unavailable in this copy, I cannot tell which input resolutions, checkpoints, inference options and opportunities to optimize detection thresholds were available to Cellpose-SAM and StarDist-3D, any of which could affect the ranking.
The defence pass verdict is confirmed for SW-5, SK-1 and FP-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-16, SK-9 and FP-7, written by three simulated referees (practitioner, skeptic and software-methods; group G7).
In Discussion, first architectural claim, and Figure 4, synthetic-cell illustration (no panel letter supplied), the manuscript reads "First, we showed that the inclusion of a Global Zernike Layer at the input [...] performance gains across different imaging conditions (Online Methods)." (line 61).
In Discussion, first architectural contribution, and Figure 4, synthetic cell illustration, the manuscript reads "An illustration of the 3D Zernike phase layer that corrects optical aberrations [...] the effect of individual and summed Zernike coefficients on a synthetic cell." (line 107).
Finding SW-16 states the concern as follows. A segmentation score change cannot establish that the layer removes lens aberrations. The legend describes the effect of applying coefficients to a synthetic cell, which by itself cannot tell whether a learned mask reverses a known distortion or simply changes features useful for segmentation.
The defence pass verdict is confirmed for SW-16, SK-9 and FP-7.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from findings SW-11 and SW-12, written by one simulated referee (software-methods; group G8).
In Materials and Methods, watershed tuning and Training and Inference, the manuscript reads "After training is complete, we perform tiled inference on validation images and [...] background threshold, preliminary Gaussian smoothing, and simple thresholding." (line 89).
Finding SW-12 reports something missing from Materials and Methods, watershed tuning and Training and Inference; the referee looked in Materials and Methods, paragraphs beginning ‘After training’ and ‘While morphological reconstruction’, Materials and Methods, Training and Inference, Discussion, dependency on tuning and Supplementary file 1 (not supplied).
Finding SW-11 states the concern as follows. For the primary watershed seeds, it remains unclear whether the implementation thresholds the reconstruction, the original heatmap minus the reconstruction or a maxima mask. The 3D connectivity, comparison operator, handling of plateaus and connected seed labeling are unspecified.
The defence pass verdict is confirmed for SW-11 and SW-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-14, SK-10 and FP-8, written by three simulated referees (practitioner, skeptic and software-methods; group G9).
In Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and Uniform Spectral Dropout., the manuscript reads "Operating in the frequency domain, the layer applies a learned phase mask Φ to the Fourier-transformed input volume:" (line 99).
In Materials and Methods, Adaptive Optical Preprocessing, Fourier equation and spectral dropout, the manuscript reads "The mask Φ is a weighted sum of Zernike polynomials Zj. We found that [...] aberration, produced the most consistent improvements in segmentation accuracy." (line 103).
Finding SW-14 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, Fourier equation and spectral dropout; the referee looked in Results, Design choices for Penumbria, Discussion, Zernike modes, Materials and Methods, Adaptive Optical Preprocessing and Figure 4 legend and references 39–41, 46–47.
Finding SK-10 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and mask definition; the referee looked in Results, Design choices for Penumbria, Global Zernike Layer, Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and spectral dropout, Figure 4 legend (image unavailable), Core Architecture and Supplementary file 1 (not supplied).
Finding FP-8 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, Fourier expression and Uniform Spectral Dropout.; the referee looked in Results, Design choices for Penumbria, Materials and Methods, Adaptive Optical Preprocessing, including the equation and Figure 4 legend, Materials and Methods, Core Architecture and Training and Inference and Supplementary file 1 (not supplied).
Finding SW-14 states the concern as follows. Reproducing the Zernike layer still requires the normalized basis on the frequency grid, its support, conjugate-pair rules for masking and dropout, the value and selection of p, and the inverse transform and real-output rule.
The defence pass verdict is confirmed for SW-14, SK-10 and FP-8.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 10. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-1, SK-2, SK-3, SW-15 and SK-11, written by two simulated referees (skeptic and software-methods; group G10).
In Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3, the manuscript reads "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to [...] stabilizes performance across data folds, except for the Mouse Skull dataset." (line 113).
In Materials and Methods, Training and Inference, first paragraph, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria [...] against. Each algorithm is run 3 times on different folds for each dataset." (line 131).
Finding SW-1 reports something missing from Materials and Methods, Training and Inference, first paragraph; the referee looked in Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption, Materials and Methods, Data preprocessing and Training and Inference, Data availability and references 12 and 44 and Additional files, Supplementary file 1 (not supplied).
Finding SK-2 reports something missing from Materials and Methods, Training and Inference, first paragraph; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Materials and Methods, dynamic crop sampling, Data preprocessing, Training and Inference, Data availability and Table 1 (caption only) and Supplementary file 1 (not supplied).
Finding SK-3 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, last paragraph and Scaled Grid GeoCaps Layer, last paragraph; the referee looked in Materials and Methods, Adaptive Optical Preprocessing, mode selection and sequential ablations, Scaled Grid GeoCaps Layer, Mouse Skull and Parhyale tuning, Training and Inference, fold assignment and Optuna and Supplementary file 1 (not supplied).
Finding SW-15 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3; the referee looked in Adaptive Optical Preprocessing, ablation paragraph and Table 3 caption (no numerical rows supplied), Core Architecture and Training and Inference, Discussion, Zernike modes and Supplementary file 1 (not supplied).
Finding SK-11 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3; the referee looked in Figure 1 legend, Zernike layer including spectral dropout, Adaptive Optical Preprocessing, Uniform Spectral Dropout and sequential ablations, Table 3 (caption only), Core Architecture and Supplementary file 1 (not supplied).
Finding SW-1 states the concern as follows. No split manifest identifies the dataset and annotation versions, included and excluded volumes, parent acquisitions or partition assignments and counts per run. It remains unclear how related crops were separated and which data informed early stopping and architecture selection.
The defence pass verdict is confirmed for SW-1, SK-2, SK-3 and SK-11 and downgraded for SW-15.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 11. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-17 and SK-14, written by two simulated referees (skeptic and software-methods; group G11).
In Materials and Methods, Scaled Grid GeoCaps Layer, routing and label hints, the manuscript reads "A detection is only confident if evidence remains consistent across multiple scales simultaneously." (line 119).
Finding SW-17 reports something missing from Materials and Methods, Scaled Grid GeoCaps Layer, routing and label hints; the referee looked in Results, Design choices for Penumbria, last two paragraphs, Figures 1 and 5 legends, bottleneck and routing and Materials and Methods, Scaled Grid GeoCaps Layer, Core Architecture and Training and Inference.
Finding SK-14 reports something missing from Abstract and Materials and Methods, Scaled Grid GeoCaps Layer, first paragraph; the referee looked in Results, Design choices, SGG input alongside the encoder, Figures 1 and 5, bottleneck and routing legends, Materials and Methods, watershed confidence threshold, Scaled Grid GeoCaps Layer and Core Architecture and Supplementary file 1 (not supplied).
Finding SW-17 states the concern as follows. The SGG description omits exact grids and alignment, stride and dilation values, routing weights and iterations, how and when hints enter the features, why 20% was chosen and how inference handles hints. No stated operation prevents a confident detection when scales disagree.
The defence pass verdict is confirmed for SW-17 and SK-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 12. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-18, SW-19, SK-13, SK-15 and FP-9, written by three simulated referees (practitioner, skeptic and software-methods; group G12).
In Materials and Methods, Scaled Grid GeoCaps Layer, first two paragraphs, and Discussion, the manuscript reads "This forced agreement promotes global coherence in the final heatmap output, effectively reducing split errors in large or elongated structures." (line 119).
In Materials and Methods, Scaled Grid GeoCaps Layer, final paragraph, the manuscript reads "While we do not provide a formal improvement table for this tuning, we found [...] while results for all other datasets remained within a noise margin of 0.5%." (line 123).
Finding SW-18 reports something missing from Materials and Methods, Scaled Grid GeoCaps Layer, final paragraph; the referee looked in Results, Design choices for Penumbria and performance comparisons, Materials and Methods, Adaptive Optical Preprocessing, Scaled Grid GeoCaps Layer and Training and Inference, Discussion, large-object ablation and Supplementary file 1 (not supplied).
Finding SK-15 reports something missing from Materials and Methods, Scaled Grid GeoCaps Layer, first two paragraphs, and Discussion; the referee looked in Results, Mouse Skull comparison, Figure 3 legend, Mouse Skull views (no image supplied), Adaptive Optical Preprocessing, sequential ablations, Scaled Grid GeoCaps Layer and Training and Inference and Supplementary file 1 (not supplied).
Finding SW-18 states the concern as follows. The reported 15% Mouse Skull gain for SGG with hints lacks a fully specified control, metric, percentage convention and paired scores by dataset, fold and fit. The authors give no basis for treating changes within 0.5% on other datasets as noise.
The defence pass verdict is confirmed for SW-18, SW-19, SK-13, SK-15 and FP-9.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 13. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-22, written by one simulated referee (software-methods; group G13).
In Table 2 caption and Results, H/L definition and interpretation, the manuscript reads "H/L indicates consistency over all IoU-thresholds (higher -> better)." (line 51).
Finding SW-22 states the concern as follows. H/L omits the middle of the IoU range and increases if the low-IoU scores fall while the high-IoU scores remain fixed. A method can therefore rank higher on this ratio while losing detections, and the rationale for the two bands is unclear.
The defence pass verdict is confirmed for SW-22.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 14. An optional concern raised by 3 of 3 simulated referees

It comes from findings SW-27, SK-18, FP-5 and FP-6, written by three simulated referees (practitioner, skeptic and software-methods; group G14).
In Discussion, explanations for Cellpose and StarDist-3D performance, the manuscript reads "We observe that these performance differences are tied to the underlying architectures of each method." (line 71).
In Discussion, StarDist-3D resolution explanation, the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor [...] scores tend to drop off at higher IoU thresholds, where precision is key." (line 73).
Finding SW-27 states the concern as follows. A comparison between complete pipelines does not isolate a fourfold resolution change as the cause of the strict-IoU decline. It is also unclear whether this factor describes input resampling or the spacing of the prediction grid in these runs, which have different implications for retained detail.
The defence pass verdict is confirmed for SW-27, SK-18, FP-5 and FP-6.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 15. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-26 and FP-13, written by two simulated referees (practitioner and software-methods; group G15).
In Materials and Methods, heatmap construction and Data preprocessing, Parhyale and Platy-CBG, the manuscript reads "During training, we predict heatmaps generated by the Euclidean distance [...] values rescaled between -2.0 and +20.0 per cell and background set at -5.0." (line 85).
In Materials and Methods, Data preprocessing and Training and Inference, axial resampling., the manuscript reads "Upsampling factors in z were matched to the nearest integer of the anisotropy factor for each dataset, for example, 7 for Parhyale and 5 for Platy-CBG." (line 95).
Finding SW-26 reports something missing from Materials and Methods, heatmap construction and Data preprocessing, Parhyale and Platy-CBG; the referee looked in Materials and Methods, heatmap regression and padding, Data preprocessing, upsampling factors and crop sizes and Training and Inference, resampling to original resolution.
Finding FP-13 reports something missing from Materials and Methods, Data preprocessing and Training and Inference, axial resampling.; the referee looked in Materials and Methods, heatmap target definition, Data preprocessing, upsampling factors and crop sizes, Training and Inference, return to original resolution and Supplementary file 1 (not supplied).
Finding SW-26 states the concern as follows. The stated fivefold and sevenfold axial resampling leaves open whether distances are computed on the original labels with voxel spacing, on resampled instance masks, or before interpolating a target heatmap. These operations need not preserve the same thin boundaries or seed peaks, even after per-cell rescaling.
The defence pass verdict is downgraded for SW-26 and confirmed for FP-13.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 16. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-20, SW-21, SK-16 and SK-17, written by two simulated referees (skeptic and software-methods; group G16).
In Materials and Methods, Core Architecture, comparison with a plain U-Net and Segformer3d, the manuscript reads "both the results reported in their paper and our own experiments confirm that [...] to, for instance, vanilla Unet-based approaches or even Segformer3d [[33]]." (line 127).
Finding SW-20 reports something missing from Materials and Methods, Core Architecture, normalization, and Discussion; the referee looked in Results, Design choices for Penumbria and performance comparisons, Materials and Methods, Core Architecture, Table 3 caption and Training and Inference, Discussion, normalization paragraph and Supplementary file 1 (not supplied).
Finding SW-21 reports something missing from Materials and Methods, Core Architecture, comparison with a plain U-Net and Segformer3d; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds and Table 2 caption, Materials and Methods, Core Architecture and Table 3 caption, Discussion, bottleneck rationale and Supplementary file 1 (not supplied).
Finding SK-16 reports something missing from Materials and Methods, Core Architecture, and Discussion, FRN paragraph; the referee looked in Results, Design choices, normalization paragraph, Discussion, FRN paragraph, Materials and Methods, dynamic crop sampling, Table 3 caption, Core Architecture and Training and Inference and Supplementary file 1 (not supplied).
Finding SK-17 reports something missing from Materials and Methods, Core Architecture, VisionLSTM comparison; the referee looked in Results, Consistent performance gains and Table 2 caption, Materials and Methods, Table 3 caption, Core Architecture and Training and Inference and Supplementary file 1 (not supplied).
Finding SW-20 states the concern as follows. The small batch size motivates FRN, but the stated significant false-positive reduction and optimality have no reported within-pipeline comparison or false-positive counts. Comparisons among complete segmentation tools cannot identify an effect of normalization.
The defence pass verdict is confirmed for SW-20, SW-21 and SK-16 and downgraded for SK-17.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Then the writing

### 17. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-24 and SK-21, written by two simulated referees (skeptic and software-methods; group G17).
In Abstract, end-to-end GPU inference, and Materials and Methods, alternative seeding, the manuscript reads "Penumbria formulates segmentation as a regression problem on distances to cell [...] reconstruction without shape priors and permitting end-to-end GPU inference." (line 5).
Finding SW-24 reports something missing from Abstract, end-to-end GPU inference, and Materials and Methods, alternative seeding; the referee looked in Abstract, Materials and Methods, paragraph beginning ‘While morphological reconstruction’, Results, Table 2 caption and Supplementary file 1 (referenced ablation not supplied).
Finding SW-24 states the concern as follows. The Abstract does not specify the seed substitution that permits GPU inference. The supplied results do not link scores to variants or give the paired accuracy changes, tuning procedures and run counts for the two seeding methods.
The defence pass verdict is downgraded for SW-24 and SK-21.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 18. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-9, SK-20 and FP-10, written by three simulated referees (practitioner, skeptic and software-methods; group G18).
In Abstract and Data preprocessing, zebrafish dataset, compared with Data availability, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish. Good for benchmarking and training models." (line 141).
Finding SW-9 states the concern as follows. The abstract and Methods count seven volumes or cubes with 1,543 neurons, whereas the data description counts six annotated images. These could be different units, but without a mapping it is unclear which annotations another group would obtain and whether they cover the benchmark.
The defence pass verdict is confirmed for SW-9, SK-20 and FP-10.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from findings SK-8 and SK-12, written by one simulated referee (skeptic; group G19).
In Results, Consistent performance gains, Parhyale paragraph, the manuscript reads "To our knowledge, this is the first method to match StarDist-3D on Parhyale, a [...] regular nuclear shapes align well with StarDist-3D’s star-convex shape prior." (line 53).
In Materials and Methods, Adaptive Optical Preprocessing, priority sentence, the manuscript reads "To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline ([Figure 4](#fig4))." (line 103).
Finding SK-8 reports something missing from Results, Consistent performance gains, Parhyale paragraph; the referee looked in Introduction, comparison with StarDist-3D, Results, Parhyale comparison and Table 2 caption, References 12, 22 and 44 and Supplementary file 1 (not supplied).
Finding SK-12 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, priority sentence; the referee looked in Results, Design choices for Penumbria, claim of two novel contributions, Adaptive Optical Preprocessing, Figure 4 legend and References 39–41, 46 and 47.
Finding SK-8 states the concern as follows. Equality at the displayed precision establishes a result in this benchmark. The historical claim also requires knowing which earlier Parhyale evaluations used compatible annotations, splits and metrics, and the paper gives no such comparison.
The defence pass verdict is confirmed for SK-8 and SK-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reference-check; mention it there rather than as a referee concern.

## Before submission, once the code is final

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-13, written by one simulated referee (software-methods; group G20).
In Code availability and Materials and Methods, Training and Inference, the manuscript reads "Our method is implemented in Python using PyTorch. Code is available at [...] under a non-commercial license." (line 151).
Finding SW-13 reports something missing from Code availability and Materials and Methods, Training and Inference; the referee looked in Code availability, Materials and Methods, crop sampling, Data preprocessing and Training and Inference and Additional files and workspace inventory (no local code, run configurations or supplement).
Finding SW-13 states the concern as follows. No archived revision, dependency versions or runnable dataset configurations tie the Penumbria code to the benchmark. Crop frequencies, initialization and sampling seeds, the validation interval, stopping and checkpoint rules and a worked reproduction remain unspecified.
The defence pass verdict is downgraded for SW-13.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (practitioner): major concerns: FP-2 (concern 1), FP-1 (concern 2), FP-11 (concern 3), FP-12 (concern 5), FP-3 (concern 6), FP-7 (concern 7), FP-8 (concern 9), FP-9 (concern 12) and FP-10 (concern 18); minor concerns: FP-4 (concern 4), FP-5 (concern 14), FP-6 (concern 14) and FP-13 (concern 15); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-6 (concern 1), SK-19 (concern 2), SK-5 (concern 4), SK-4 (concern 5), SK-1 (concern 6), SK-9 (concern 7), SK-10 (concern 9), SK-2 (concern 10), SK-3 (concern 10), SK-14 (concern 11), SK-13 (concern 12), SK-15 (concern 12) and SK-20 (concern 18); minor concerns: SK-22 (concern 3), SK-7 (concern 4), SK-11 (concern 10), SK-18 (concern 14), SK-16 (concern 16), SK-17 (concern 16), SK-21 (concern 17), SK-8 (concern 19) and SK-12 (concern 19); questions for the authors: none.
- A simulated referee (software-methods): major concerns: SW-8 (concern 1), SW-23 (concern 2), SW-10 (concern 3), SW-3 (concern 4), SW-4 (concern 4), SW-2 (concern 5), SW-5 (concern 6), SW-16 (concern 7), SW-11 (concern 8), SW-12 (concern 8), SW-14 (concern 9), SW-1 (concern 10), SW-17 (concern 11), SW-18 (concern 12), SW-19 (concern 12) and SW-9 (concern 18); minor concerns: SW-25 (concern 3), SW-6 (concern 4), SW-7 (concern 4), SW-15 (concern 10), SW-22 (concern 13), SW-27 (concern 14), SW-26 (concern 15), SW-20 (concern 16), SW-21 (concern 16), SW-24 (concern 17) and SW-13 (concern 20); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 6 led to a finding.
- A simulated referee (software-methods) wrote down 7 criteria; 7 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **SW-8**, raised by a simulated referee (software-methods), reads "The state-of-the-art claim lacks a rationale for the choice of comparators and an evaluation of a competitive 3D distance-regression and watershed method on [...]" The concern rests on the paper not being state of the art, which matters only if the paper claims to be better than other methods. (fairness check: state-of-the-art).

## Prior work named in findings

- **SW-8** names Scherr, Löffler, Neumann (2021). On improving an already competitive segmentation algorithm for the cell tracking challenge-lessons learned. Manuscript reference 20., https://doi.org/10.1101/2021.06.26.450019. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-6** names Lalit, Tomancak, Jug (2022). Embedseg: Embedding-based instance segmentation for biomedical microscopy data., https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-8** names Weigert, Schmidt, Haase (2020). Star-convex polyhedra for 3D object detection and segmentation in microscopy., https://doi.org/10.1109/WACV45572.2020.9093435. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-8** names Alwes, Enjolras, Averof (2016). Live imaging reveals the progenitors and cell dynamics of limb regeneration., https://doi.org/10.7554/eLife.19766. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-12** names von (1934). Beugungstheorie des schneidenverfahrens und seiner verbesserten form der phasenkontrastmethode., https://doi.org/10.1016/s0031-8914(34)80259-5. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-12** names Schwiegerling (2016). Description of zernike polynomials., with no identifier. Its identity is not confirmed: no identifier.
- **SK-12** names Canterakis (1999). 3D Zernike moments and Zernike affine invariants for 3D image analysis and recognition., with no identifier. Its identity is not confirmed: no identifier.
- **SK-12** names Khan, Hayat, Porikli (2019). Regularization of deep neural networks with spectral dropout., https://doi.org/10.1016/j.neunet.2018.09.009. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-14** names Sabour, Frosst, Hinton (2017). Dynamic routing between capsules., with no identifier. Its identity is not confirmed: no identifier.
- **SK-16** names Singh, Krishnan (2020). Filter response normalization layer: Eliminating batch dependence in the training of deep neural networks., https://doi.org/10.1109/cvpr42600.2020.01125. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-17** names Dutta, Bose, Roy (2024). Are vision xLSTM embedded UNet more reliable in medical 3D image segmentation?., https://doi.org/10.48550/arxiv.2406.16993. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-17** names Perera, Navard, Yilmaz (2024). Segformer3d: an efficient transformer for 3d medical image segmentation., https://doi.org/10.1109/cvprw63382.2024.00503. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-2** names Lalit, Tomancak, Jug (2022). Embedseg: Embedding-based instance segmentation for biomedical microscopy data., https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-2** names Hu B et al., IEEE journal of biomedical and health informatics 2025. MLDA-Net: Multi-Level Deep Aggregation Network for 3D Nuclei Instance Segmentation, https://doi.org/10.1109/jbhi.2025.3529464. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
- **FP-2** names Achard C et al., eLife 2025. CellSeg3D, Self-supervised 3D cell segmentation for fluorescence microscopy, https://doi.org/10.7554/elife.99848. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
- **FP-3** names Weigert, Schmidt, Haase (2020). Star-convex polyhedra for 3D object detection and segmentation in microscopy., https://doi.org/10.1109/WACV45572.2020.9093435. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-3** names Pachitariu, Rariden, Stringer (2025). Cellpose-SAM: superhuman generalization for cellular segmentation., https://doi.org/10.1101/2025.04.28.651001. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-4** names Lalit, Tomancak, Jug (2022). Embedseg: Embedding-based instance segmentation for biomedical microscopy data., https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-5** names Weigert, Schmidt, Haase (2020). Star-convex polyhedra for 3D object detection and segmentation in microscopy., https://doi.org/10.1109/WACV45572.2020.9093435. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-7** names Debarnot V et al., Biological imaging 2024. Deep-blur: Blind identification and deblurring with convolutional neural networks, https://doi.org/10.1017/s2633903x24000096. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
- **FP-7** names Guo M et al., Nature communications 2025. Deep learning-based aberration compensation improves contrast and resolution in fluorescence microscopy, https://doi.org/10.1038/s41467-024-55267-x. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
