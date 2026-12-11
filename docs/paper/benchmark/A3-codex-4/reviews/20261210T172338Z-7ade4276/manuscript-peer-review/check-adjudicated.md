# Finding check: paper.md

This check read 51 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 51 of them quote the manuscript word for word and give every required field, so they go on to the report. The 51 findings that passed fall into 24 groups that share text, a group label or a near-identical concern. Of 15 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for eLife: major revision. The four-dataset comparison and new zebrafish annotations could make this a useful resource, but the split, comparator settings and scoring protocol need to be recoverable before the reported gains can carry the assessment. The component and downstream claims need evidence that isolates the stated effects or wording that reflects the evaluated contrasts. It rests on SW-1, SW-2, SW-4, SW-5, SW-6, SW-9, SW-10, SW-11, SW-12, SW-13, SW-14, SW-15, SW-18 and SW-21. Of those, adjudication narrowed SW-6, SW-9, SW-13 and SW-14: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for eLife: major revision. The Tools and Resources contribution fits the venue, but assessing its significance and strength requires an interpretable benchmark with auditable fold provenance and comparator settings. Narrow the headline and mechanistic claims to the evidence or provide controls that isolate the claimed effects. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8 and SK-10. Of those, adjudication narrowed SK-1, SK-2, SK-4 and SK-8: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for eLife: major revision. The tool and annotated zebrafish data fit Tools and Resources, and the benchmark is the main evidence for their significance. For a Reviewed Preprint assessment, the authors need to establish the fairness and scope of the comparison and align the optical and biological claims with the evidence. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7 and FP-8. Of those, adjudication narrowed FP-1, FP-3 and FP-7: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-21, SK-1 and FP-2, written by three simulated referees (practitioner, skeptic and software-methods; group G1).
In Abstract, sentence 3, the manuscript reads "We introduce Penumbria, a general-purpose 3D cell segmentation framework that [...] distinct cell populations and imaging conditions in volumetric microscopy." (line 5).
Finding FP-2 reports something missing from Abstract and Results, Consistent performance gains across datasets and IoU thresholds; the referee looked in Introduction, proposal-free methods, Results, benchmark comparator and results paragraphs, Discussion, comparator interpretation, Materials and Methods, data preprocessing and closest methods, Figure 2 legend and Table 2 caption.
Finding SW-21 states the concern as follows. These results establish a ranking among the evaluated configurations. The benchmark gives no selection rationale for treating those two comparator families as a proxy for the state of the art, and the manuscript identifies EmbedSeg as a relevant instance-segmentation approach and source of two test datasets.
The defence pass verdict is confirmed for SW-21 and FP-2 and downgraded for SK-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-11, SK-10 and FP-5, written by three simulated referees (practitioner, skeptic and software-methods; group G2).
In Abstract, sentence on downstream analyses, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
In Discussion, benchmark interpretation paragraph, the manuscript reads "This makes the tool versatile for both simple counting tasks and more demanding [...] localization, where the exact shape of the cell boundary is the primary focus." (line 69).
Finding SW-11 states the concern as follows. High IoU measures whole-instance overlap and does not resolve errors at specific membrane locations. The benchmark includes nuclear and neuronal labels and supplies no direct boundary-distance or downstream quantification result for the proposed membrane and localization uses.
The defence pass verdict is confirmed for SW-11, SK-10 and FP-5.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 3. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-23 and SK-8, written by two simulated referees (skeptic and software-methods; group G3).
In Figure 1 (SGG-to-bottleneck path; panels unavailable) and Materials and Methods, Scaled Grid GeoCaps Layer, the manuscript reads "Here, the SGG layer also introduces recursively aligned multi-scale features [...] cells, making the representations entering the xLSTM more spatially coherent." (line 35).
In Materials and Methods, Scaled Grid GeoCaps Layer, final paragraph, the manuscript reads "By providing sparse shape hints via a shallow MLP to random cells during 20% of [...] spatially anchored nature of the SGG layer to enforce bottleneck consistency." (line 123).
Finding SW-23 reports something missing from Figure 1 (SGG-to-bottleneck path; panels unavailable) and Materials and Methods, Scaled Grid GeoCaps Layer; the referee looked in Results, Design choices for Penumbria and Figure 1 caption, Materials and Methods, Scaled Grid GeoCaps Layer and Figure 5 caption and Materials and Methods, Core Architecture and Training and Inference.
Finding SK-8 reports something missing from Materials and Methods, Scaled Grid GeoCaps Layer, final paragraph; the referee looked in Results, Design choices for Penumbria, Figure 1 legend, Materials and Methods, Scaled Grid GeoCaps Layer and Materials and Methods, Training and Inference.
Finding SW-23 states the concern as follows. Exact strides, dilation, alignment, routing updates and iterations, the heatmap-to-hint injection procedure, and the denominator for 20% of training remain unspecified.
The defence pass verdict is confirmed for SW-23 and downgraded for SK-8.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 4. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-9 and SK-4, written by two simulated referees (skeptic and software-methods; group G4).
In Figure 2 (all dataset curves; panels unavailable) and Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "[...] **Mean average precision as a function of IoU threshold for Penumbria, StarDist-3D, Cellpose-SAM, and zero-shot Cellpose-SAM across all four benchmark datasets.**" (line 37).
In Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph, and Table 2 legend, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SK-4 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph, and Table 2 legend; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Results, Consistent performance gains across datasets and IoU thresholds, Table 2 legend and Figure 2 legend.
Finding SW-9 states the concern as follows. Independent scoring still requires the matching rule, empty-volume handling, and how images and folds are pooled for each threshold and the final averages.
The defence pass verdict is confirmed for SW-9 and SK-4.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-10, written by one simulated referee (software-methods; group G5).
In Figure 2 (all dataset curves; panels unavailable) and Materials and Methods, Training and Inference, the manuscript reads "Shaded regions indicate one standard deviation across images." (line 37).
Finding SW-10 states the concern as follows. Image-level spread does not show variation in the paired performance difference across the three fold runs. The account also does not identify any separate repeats over seeds, so the evidence for a consistent lead across training runs is unclear.
The defence pass verdict is confirmed for SW-10.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-7, written by one simulated referee (practitioner; group G6).
In Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph, the manuscript reads "Performance was measured using mean average precision (MaP) at [...] and the standard deviation was calculated for each threshold across all images." (line 45).
Finding FP-7 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, scoring paragraph; the referee looked in Results, evaluation protocol, Table 2 caption, Materials and Methods, Data preprocessing and Materials and Methods, Training and Inference.
Finding FP-7 states the concern as follows. The manuscript does not identify a common scoring grid, final mask resampling rules for all methods, or whether evaluation used the same reference labels.
The defence pass verdict is confirmed for FP-7.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 7. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-5 and SK-2, written by two simulated referees (skeptic and software-methods; group G7).
In Results, Consistent performance gains across datasets and IoU thresholds, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding SW-5 reports something missing from Results, Consistent performance gains across datasets and IoU thresholds; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Results, Consistent performance gains across datasets and IoU thresholds, Materials and Methods, Training and Inference and Additional files listing (the cited Supplementary file 1 is unavailable for inspection).
Finding SW-5 states the concern as follows. The accessible protocol does not show whether the baselines had validation-set tuning opportunities comparable to Penumbria's 300 Optuna trials and eight-fold test-time augmentation. Recommended settings alone leave the comparison's tuning and inference budgets unclear.
The defence pass verdict is confirmed for SW-5 and SK-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 8. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-6 and FP-1, written by two simulated referees (practitioner and software-methods; group G8).
In Results, Consistent performance gains across datasets and IoU thresholds, Platy-CBG paragraph, the manuscript reads "We replicated this failure on multiple machines." (line 55).
Finding SW-6 states the concern as follows. The fine-tuning reruns lack configurations, folds, seeds, and paired scores, leaving the frequency of the failure and its dependence on the release or training regime unresolved.
The defence pass verdict is confirmed for SW-6 and FP-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-12, SK-6 and FP-4, written by three simulated referees (practitioner, skeptic and software-methods; group G9).
In Discussion, Global Zernike Layer paragraph, the manuscript reads "First, we showed that the inclusion of a Global Zernike Layer at the input [...] performance gains across different imaging conditions (Online Methods)." (line 61).
In Materials and Methods, Adaptive Optical Preprocessing, phase-mask equation and ablation, the manuscript reads "Xaberrated=F(x)⋅eiΦ" (line 101).
In Figure 4 (synthetic cell illustration; panels unavailable) and Materials and Methods, Adaptive Optical Preprocessing, the manuscript reads "Figure 4: ## **An illustration of the 3D Zernike phase layer that corrects optical aberrations caused by the microscope lens.**" (line 107).
Finding SW-12 states the concern as follows. The synthetic illustration is described as showing the effect of applying coefficients. A segmentation gain after adding a learned frequency-domain transform does not establish that the transform recovers lens aberrations in the benchmark volumes. In particular its unit-magnitude Fourier multiplier does not restore lost frequencies.
The defence pass verdict is confirmed for SW-12, SK-6 and FP-4.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 10. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-15 and SK-9, written by two simulated referees (skeptic and software-methods; group G10).
In Discussion, FRN paragraph, the manuscript reads "Finally, we also found that replacing BatchNorm with Filter Response Normalization (FRN) was a practical necessity for 3D work." (line 67).
In Materials and Methods, Core Architecture, the manuscript reads "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence." (line 127).
Finding SW-15 reports something missing from Materials and Methods, Core Architecture; the referee looked in Results, Design choices for Penumbria, Discussion, normalization paragraph, Materials and Methods, Core Architecture and Materials and Methods, Training and Inference.
Finding SK-9 reports something missing from Discussion, FRN paragraph; the referee looked in Results, Design choices for Penumbria, Discussion, FRN paragraph, Materials and Methods, Core Architecture and Materials and Methods, Training and Inference.
Finding SW-15 states the concern as follows. No matched normalization result quantifies false positives or variation across runs. Claims of a significant reduction and practical necessity cannot be assessed from the batch-size rationale and citations.
The defence pass verdict is confirmed for SW-15 and SK-9.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-7, SK-5 and FP-3, written by three simulated referees (practitioner, skeptic and software-methods; group G11).
In Discussion, StarDist-3D paragraph, the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor [...] scores tend to drop off at higher IoU thresholds, where precision is key." (line 73).
Finding SW-7 states the concern as follows. The StarDist-3D comparison couples architecture with a fourfold resolution reduction for memory. The data described cannot distinguish the effect of this operating point from differences due to the representation or network.
The defence pass verdict is confirmed for SW-7 and SK-5 and downgraded for FP-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-8, written by one simulated referee (software-methods; group G12).
In Materials and Methods, opening comparison to related methods, the manuscript reads "we found that combining Euclidean-distance-based heatmap regression with [...] for seed extraction and subsequent watershed flooding to be very powerful." (line 83).
Finding SW-8 reports something missing from Materials and Methods, opening comparison to related methods; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds and Table 2 caption, Materials and Methods, opening comparison to related methods, Materials and Methods, Adaptive Optical Preprocessing and Table 3 caption and Materials and Methods, Core Architecture.
Finding SW-8 states the concern as follows. The headline comparison changes the backbone, sampling, training and postprocessing together. The Zernike ablation names a vanilla U-vixLSTM control, but the supplied text does not show how a simpler matched EDT-and-watershed pipeline fares against the complete method across the headline benchmark.
The defence pass verdict is confirmed for SW-8.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 13. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-1, SW-17, SW-25, SK-3, FP-6 and SW-24, written by three simulated referees (practitioner, skeptic and software-methods; group G13).
In Materials and Methods, opening training target paragraph, the manuscript reads "[...] we predict heatmaps generated by the Euclidean distance transform, **with foreground values rescaled between -2.0 and +20.0 per cell and background set at -5.0.**" (line 85).
In Materials and Methods, Training and Inference, first paragraph, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
In Materials and Methods, Training and Inference, the manuscript reads "To save time, TTA is forgone on clear background patches (i.e., when all voxels belong to the darkest percentile of the neural output range)." (line 133).
Finding SW-1 reports something missing from Materials and Methods, Training and Inference; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Materials and Methods, Data preprocessing, Materials and Methods, Training and Inference and Data availability.
Finding SW-17 reports something missing from Materials and Methods, Training and Inference; the referee looked in Results, Design choices for Penumbria, Materials and Methods, watershed paragraphs before Data preprocessing and Materials and Methods, Training and Inference.
Finding SW-25 reports something missing from Materials and Methods, opening training target paragraph; the referee looked in Results, Design choices for Penumbria, Materials and Methods, opening comparison and training paragraphs and Materials and Methods, Data preprocessing and Training and Inference.
Finding SK-3 reports something missing from Materials and Methods, Training and Inference, first paragraph; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Materials and Methods, Data preprocessing, Materials and Methods, Training and Inference and Data availability.
Finding FP-6 reports something missing from Materials and Methods, Training and Inference, validation and test folds; the referee looked in Results, benchmark datasets and evaluation, Materials and Methods, Data preprocessing, Materials and Methods, Training and Inference and Data availability.
Finding SW-24 reports something missing from Materials and Methods, Training and Inference; the referee looked in Materials and Methods, Training and Inference, Materials and Methods, Data preprocessing and Results, Consistent performance gains across datasets and IoU thresholds.
Finding SW-1 states the concern as follows. The unit of assignment is unspecified. Crops or volumes from the same specimen or acquisition could straddle training, validation and test, and the reported runs could reuse test specimens across folds.
The defence pass verdict is confirmed for SW-1, SW-17, SW-25, SK-3, FP-6 and SW-24.
As proposed, it needs new work from the authors or can be fixed in the text, at the cost of a reanalysis of existing data or a change of wording.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-22, written by one simulated referee (software-methods; group G14).
In Materials and Methods, Data preprocessing and Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "we incorporate our own dataset of seven labeled image cubes from zebrafish [...] which pose particular challenges due to their low SNR and dense cell packing." (line 95).
Finding SW-22 reports something missing from Materials and Methods, Data preprocessing and Results, Evaluation on challenging 3D microscopy datasets; the referee looked in Abstract, Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption, Materials and Methods, Data preprocessing, Figure 3 caption and Data availability.
Finding SW-22 states the concern as follows. The zebrafish masks serve as test truth without an annotation protocol defining how faint, crowded and partially imaged cells were labeled or excluded. Interpretation of false detections and strict overlap depends on these conventions.
The defence pass verdict is confirmed for SW-22.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 15. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-16, written by one simulated referee (software-methods; group G15).
In Materials and Methods, Adaptive Optical Preprocessing, the manuscript reads "The mask Φ is a weighted sum of Zernike polynomials Zj." (line 103).
Finding SW-16 reports something missing from Materials and Methods, Adaptive Optical Preprocessing; the referee looked in Results, Design choices for Penumbria, Discussion, Zernike paragraphs and Materials and Methods, Adaptive Optical Preprocessing and Figure 4 caption.
Finding SW-16 states the concern as follows. The exact basis and grid conventions, inverse transform and treatment of real-valuedness, spectral dropout probability, and mode selection procedure and split remain unspecified.
The defence pass verdict is confirmed for SW-16.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 16. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-13, written by one simulated referee (software-methods; group G16).
In Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3 caption, the manuscript reads "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to +1.45% in Parhyale." (line 113).
Finding SW-13 reports something missing from Materials and Methods, Adaptive Optical Preprocessing, ablation paragraph and Table 3 caption; the referee looked in Discussion, first ablation paragraph, Materials and Methods, Adaptive Optical Preprocessing and Table 3 caption and Materials and Methods, Core Architecture and Training and Inference.
Finding SW-13 states the concern as follows. The exact FRN and dropout settings, matched fold and seed counts, and paired scores needed to assess the size and recurrence of the gain are missing.
The defence pass verdict is confirmed for SW-13.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 17. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-14, SK-7 and FP-8, written by three simulated referees (practitioner, skeptic and software-methods; group G17).
In Materials and Methods, Scaled Grid GeoCaps Layer, discussion of object size, the manuscript reads "This design specifically addresses cases where cells are larger than the image [...] the model requires a broad spatial context to maintain structural integrity." (line 121).
In Materials and Methods, Scaled Grid GeoCaps Layer, final paragraph, the manuscript reads "While we do not provide a formal improvement table for this tuning, we found [...] while results for all other datasets remained within a noise margin of 0.5%." (line 123).
Finding SW-14 states the concern as follows. The joint SGG-plus-hints result lacks a stated metric, run counts, paired variation, an SGG-only control, and split errors stratified by object size.
The defence pass verdict is confirmed for SW-14, SK-7 and FP-8.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 18. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-11 and SW-20, written by two simulated referees (skeptic and software-methods; group G18).
In Abstract, description of GPU inference, the manuscript reads "Penumbria formulates segmentation as a regression problem on distances to cell [...] reconstruction without shape priors and permitting end-to-end GPU inference." (line 5).
In Materials and Methods, watershed paragraphs before Data preprocessing, the manuscript reads "[...] fluctuations between different datasets, **we treat this GPU-optimized pipeline as an auxiliary result**; a comprehensive ablation study comparing [...]" (line 91).
Finding SW-20 reports something missing from Materials and Methods, watershed paragraphs before Data preprocessing; the referee looked in Abstract, Results, Consistent performance gains across datasets and IoU thresholds and Table 2 caption, Materials and Methods, watershed paragraphs before Data preprocessing and Additional files listing (the cited Supplementary file 1 is unavailable for inspection).
Finding SK-11 states the concern as follows. The abstract leaves the alternative seed method unstated, and the supplied text does not quantify the accuracy of the fully GPU-based route against the main benchmark.
The defence pass verdict is confirmed for SK-11 and SW-20.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 19. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-19 and FP-9, written by two simulated referees (practitioner and software-methods; group G19).
In Abstract and Materials and Methods, Training and Inference, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
Finding SW-19 reports something missing from Abstract and Materials and Methods, Training and Inference; the referee looked in Abstract, Materials and Methods, Data preprocessing and Training and Inference, Additional information, Code availability and Additional files listing (the cited Supplementary file 1 is unavailable for inspection).
Finding FP-9 reports something missing from Abstract, claim of quick training on the released zebrafish data; the referee looked in Abstract, Materials and Methods, Training and Inference, Results, Zebrafish benchmark and Data availability.
Finding SW-19 states the concern as follows. The text gives the GPU models and a maximum iteration count but no measured time to fit the zebrafish model or resource budget for that run. It gives no accessible worked example establishing the asserted ease.
The defence pass verdict is confirmed for SW-19 and FP-9.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from findings SK-14 and SK-17, written by one simulated referee (skeptic; group G20).
In Introduction, final paragraph, the manuscript reads "Across four diverse 3D datasets, each difficult enough to avoid saturation yet [...] to a 38% gain in mean average precision while training entirely from scratch." (line 17).
Finding SK-14 states the concern as follows. The Introduction previews the 38% gain without naming the Mouse Skull dataset, the Cellpose-SAM baseline or the threshold-averaging step behind it.
The defence pass verdict is confirmed for SK-14 and refuted for SK-17.
As proposed, it can be fixed in the text, at the cost of a change of wording.
The paper answers it, but far from the claim, so a referee may misread it the same way: bring the answer next to the claim it qualifies.

### 21. An optional concern raised by 1 of 3 simulated referees

It comes from findings SK-12 and SK-13, written by one simulated referee (skeptic; group G21).
In Results, Consistent performance gains across datasets and IoU thresholds, Parhyale paragraph, the manuscript reads "To our knowledge, this is the first method to match StarDist-3D on Parhyale, a [...] regular nuclear shapes align well with StarDist-3D’s star-convex shape prior." (line 53).
In Materials and Methods, Adaptive Optical Preprocessing, paragraph citing Figure 4, the manuscript reads "**To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline** ([Figure 4](#fig4))." (line 103).
Finding SK-12 states the concern as follows. The result presented is the same rounded average for Penumbria and StarDist-3D, with different threshold profiles. The benchmark supplies no basis to infer chronological priority from that pairwise result.
The defence pass verdict is confirmed for SK-12 and SK-13.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 22. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-2, SW-3, SW-4 and SK-16, written by two simulated referees (skeptic and software-methods; group G22).
In Abstract and Materials and Methods, Data preprocessing, the manuscript reads "**We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes**, on which Penumbria can be easily and quickly trained." (line 5).
In Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "two were provided by [[12]]: Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG. Furthermore, we benchmarked our model on the Parhyale-Nuclei-IGFL dataset [[44]]" (line 41).
In Data availability, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish." (line 141).
Finding SW-3 reports something missing from Results, Evaluation on challenging 3D microscopy datasets; the referee looked in Results, Evaluation on challenging 3D microscopy datasets and Table 1 caption, Materials and Methods, Data preprocessing, Data availability and References 12 and 44.
Finding SW-4 reports something missing from Abstract; the referee looked in Abstract, Materials and Methods, Data preprocessing, Data availability and Additional files listing.
Finding SW-2 states the concern as follows. The benchmark and release population cannot be reconciled from the text. Data preprocessing calls the data seven labeled cubes, while Data availability describes six annotated images, without mapping those images to the cubes or accounting for the difference.
The defence pass verdict is confirmed for SW-2, SW-3, SW-4 and SK-16.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

## Before submission, once the code is final

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-18, written by one simulated referee (software-methods; group G23).
In Additional information, Code availability and Materials and Methods, Training and Inference, the manuscript reads "Our method is implemented in Python using PyTorch." (line 151).
Finding SW-18 reports something missing from Additional information, Code availability and Materials and Methods, Training and Inference; the referee looked in Materials and Methods, Training and Inference, Additional information, Code availability and Additional files listing (the cited Supplementary file 1 is unavailable for inspection).
Finding SW-18 states the concern as follows. The workspace text gives a repository address and broad hardware and optimizer details, but no evaluated code revision, software environment or reconstruction entry point binding them to the reported experiments. A fresh run could use different implementations or stochastic settings without a way to identify the difference.
The defence pass verdict is confirmed for SW-18.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Dropped

### 24. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-15, written by one simulated referee (skeptic; group G24).
In Introduction, final paragraph, the manuscript reads "Here, we present Penumbria, a cell segmentation pipeline optimized for [...] shapes without compromising robustness under challenging imaging conditions." (line 17).
Finding SK-15 reports something missing from Introduction, final paragraph; the referee looked in Results, Consistent performance gains across datasets and IoU thresholds, Materials and Methods, Data preprocessing, Materials and Methods, Training and Inference and Code availability.
Finding SK-15 states the concern as follows. The introduction explains why microscopy users need 3D segmentation and why existing approaches can fail. The final paragraph gives the aim and ranking but leaves readers to infer what Penumbria adds to address the stated shape and imaging challenges.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (practitioner): major concerns: FP-2 (concern 1), FP-5 (concern 2), FP-7 (concern 6), FP-1 (concern 8), FP-4 (concern 9), FP-3 (concern 11), FP-6 (concern 13) and FP-8 (concern 17); minor concerns: FP-9 (concern 19); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-1 (concern 1), SK-10 (concern 2), SK-4 (concern 4), SK-2 (concern 7), SK-6 (concern 9), SK-9 (concern 10), SK-5 (concern 11), SK-3 (concern 13), SK-7 (concern 17) and SK-11 (concern 18); minor concerns: SK-8 (concern 3), SK-14 (concern 20), SK-12 (concern 21), SK-13 (concern 21) and SK-16 (concern 22); questions for the authors: none.
- A simulated referee (software-methods): major concerns: SW-21 (concern 1), SW-11 (concern 2), SW-23 (concern 3), SW-9 (concern 4), SW-10 (concern 5), SW-5 (concern 7), SW-6 (concern 8), SW-12 (concern 9), SW-15 (concern 10), SW-7 (concern 11), SW-8 (concern 12), SW-1 (concern 13), SW-17 (concern 13), SW-25 (concern 13), SW-22 (concern 14), SW-16 (concern 15), SW-13 (concern 16), SW-14 (concern 17), SW-2 (concern 22), SW-3 (concern 22) and SW-4 (concern 22); minor concerns: SW-24 (concern 13), SW-20 (concern 18), SW-19 (concern 19) and SW-18 (concern 23); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (software-methods) wrote down 7 criteria; 7 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **SW-21**, raised by a simulated referee (software-methods), reads "These results establish a ranking among the evaluated configurations. The benchmark gives no selection rationale for treating those two comparator families as [...]" The concern rests on the paper not being state of the art, which matters only if the paper claims to be better than other methods. (fairness check: state-of-the-art).
- The concern of **SK-15**, raised by a simulated referee (skeptic), reads "The introduction explains why microscopy users need 3D segmentation and why existing approaches can fail. The final paragraph gives the aim and ranking but [...]" The concern reads like a claim about prior work (read from "existing approaches"), but it is marked as not being one (external_claim is false); check that it names no existing work.

## Prior work named in findings

- **SW-21** names Lalit, Tomancak and Jug (2022), EmbedSeg: Embedding-based instance segmentation for biomedical microscopy data (manuscript reference 12), https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **SK-1** names Scherr, Löffler, Neumann (2021), On improving an already competitive segmentation algorithm for the cell tracking challenge-lessons learned, manuscript reference 20, https://doi.org/10.1101/2021.06.26.450019. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-1** names Lalit, Tomancak and Jug (2022), EmbedSeg, manuscript reference 12, absent from literature.md, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-2** names Lalit, Tomancak and Jug (2022), EmbedSeg, manuscript reference 12, absent from literature.md, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-2** names Martí-Pérez et al. (2026), Microscopy Cell Segmentation: Review and Benchmarking of Task-Specific and Foundation Models, https://doi.org/10.3390/jimaging12070297. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-3** names Weigert, Schmidt, Haase et al. (2020), Star-convex polyhedra for 3D object detection and segmentation in microscopy, manuscript reference 22, absent from literature.md, https://doi.org/10.1109/WACV45572.2020.9093435. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
