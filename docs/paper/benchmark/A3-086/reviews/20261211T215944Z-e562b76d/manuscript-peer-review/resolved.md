# Finding check: paper.md

This check read 45 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 45 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 45 findings that passed fall into 28 groups that share text, a group label or a near-identical concern. Of 15 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for elife: major revision. My simulated advice for eLife Tools and Resources is major revision because users need a reconstructable benchmark with clearly identified data, comparable tuning and paired results to judge the reported accuracy advantage. The authors can address much of this with existing run records and narrower claims about what the tool demonstrates. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-7, EV-16 and EV-20.
- A simulated referee (skeptic), for elife: major revision. My simulated advice is major revision because the headline comparison needs auditable splits, baseline settings and paired results, and the released volume count needs reconciliation. The authors can preserve the tool contribution by specifying the phase operation and narrowing the mechanistic and application claims. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8 and SK-9.
- A simulated referee (practitioner), for eLife: major revision. My simulated advice for Tools and Resources is major revision because users need a consistent account of the released volumes and independent sampling units, and the biological and optical claims exceed the demonstrated endpoints. Much of this can be resolved by documenting the benchmark and narrowing the conclusions. It rests on FP-1, FP-2, FP-3, FP-6, FP-7, FP-8 and FP-9.

## Groups

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-20, SK-4 and FP-8, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G1).
In Abstract, third sentence and Introduction, final paragraph, the manuscript reads "We introduce Penumbria, a general-purpose 3D cell segmentation framework that [...] distinct cell populations and imaging conditions in volumetric microscopy." (line 5).
Finding EV-20 states the concern as follows. The two external comparators do not cover the closely related heatmap and watershed approach of Scherr et al. [20] or EmbedSeg [12], which the manuscript itself connects to two benchmark datasets. The study also trains separately within datasets, leaving performance on unseen imaging conditions open.

### 2. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-7 and SK-9, written by two simulated referees (evidence-statistics and skeptic; group G2).
In Abstract and Discussion, benchmark interpretation, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
Finding EV-7 states the concern as follows. Three named benchmarks concern nuclei, and the zebrafish label description does not establish a membrane reference. Strict instance IoU combines detection and overlap, and the same surface displacement costs a large object less IoU than a small one.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G3).
In Results, Design choices and Methods, Adaptive Optical Preprocessing, Figure 4 (whole illustration), the manuscript reads "This layer corrects optical aberrations such as tilt or defocus by applying a [...] that standardizes volumes before they enter the main segmentation backbone." (line 29).
Finding FP-2 states the concern as follows. Multiplication by exp(iΦ) preserves Fourier magnitudes before any real-output conversion, whereas defocus in a fluorescence intensity stack can attenuate spatial frequencies. The reported +0.11% to +1.45% segmentation gains cannot distinguish physical correction from useful filtering, unlike the controlled aberrations and restoration tests described by Guo et al. (10.1038/s41467-024-55267-x).

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-6, written by one simulated referee (evidence-statistics; group G4).
In Figure 2, all datasets, and Training and Inference, the manuscript reads "Shaded regions indicate one standard deviation across images." (line 37).
Finding EV-6 states the concern as follows. Three runs on different folds vary the data split, and image dispersion does not quantify the uncertainty of paired method differences. Repeated thresholds on the same masks add no independent images, and equal rounded means of 0.443 establish only an observed tie.

### 5. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-5 and FP-10, written by two simulated referees (evidence-statistics and practitioner; group G5).
In Results, Evaluation on challenging 3D microscopy datasets and Table 2, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding EV-5 reports something missing from Results, Evaluation on challenging 3D microscopy datasets and Table 2; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 2 caption (no rows supplied), Figure 2 legend and Training and Inference.
Finding FP-10 reports something missing from Results, Evaluation on challenging 3D microscopy datasets and Table 2 caption; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 2 caption, Training and Inference and Supplementary file 1 (not supplied).
Finding EV-5 states the concern as follows. At IoU 0.1 a prediction can overlap several labels above threshold, so the formula leaves TP ambiguous without a one-to-one matching rule. Pooling counts versus averaging image ratios can also change the ranking when densities differ, and the caption leaves the order of percentage and threshold averaging ambiguous.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, SK-1 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Results, Consistent performance gains, opening paragraph, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding EV-1 reports something missing from Results, Consistent performance gains, opening paragraph; the referee looked in Results, Consistent performance gains, Discussion, StarDist-3D, Data preprocessing, Training and Inference and Supplementary file 1 (not supplied).
Finding SK-1 reports something missing from Results, Consistent performance gains, Mouse Skull and Platy-CBG; the referee looked in Results, Consistent performance gains, Training and Inference, Figure 2 legend and Supplementary file 1 (not supplied).
Finding FP-5 reports something missing from Results, Consistent performance gains and Methods, Training and Inference; the referee looked in Results, Consistent performance gains, Data preprocessing, Training and Inference and Supplementary file 1 (linked PDF unavailable in workspace).
Finding EV-1 states the concern as follows. Penumbria gets 300 validation trials for postprocessing, anisotropy correction and eight-way test-time augmentation. I cannot tell which versions, input resolutions, 3D modes, augmentation and validation tuning the competitors received, especially whether StarDist's cited fourfold downsampling was necessary for the comparison.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G7).
In Results, Table 2 and Figure 2, all datasets, the manuscript reads "The percentage lead denotes the average percentage difference between the best and second-best methods, computed by averaging MaPs across all IoU thresholds." (line 51).
Finding SK-3 reports something missing from Results, Table 2 and Figure 2, all datasets; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 2 caption (no cells supplied), Figure 2 legend (no image supplied), Training and Inference and Supplementary file 1 (not supplied).
Finding SK-3 states the concern as follows. The formula defines a score at one threshold, but pooling counts and averaging image scores can give different rankings when cell counts differ. The supplied captions leave the matching rule below 0.5 IoU, fold weights and paired differences unresolved, and image-wise spread cannot establish a reproducible lead.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-2, written by one simulated referee (evidence-statistics; group G8).
In Results, Platy-CBG paragraph, the manuscript reads "We therefore report Cellpose-SAM zero-shot performance." (line 55).
Finding EV-2 reports something missing from Results, Platy-CBG paragraph; the referee looked in Results, Platy-CBG, Figure 2 legend (image unavailable), Table 2 caption (entries unavailable), Training and Inference and Supplementary file 1 (not supplied).
Finding EV-2 states the concern as follows. The Platy-CBG entry switches to zero-shot after fine-tuning failed. Figure 2 names both modes but the supplied text gives neither paired scores nor the rule deciding which mode contributes to the headline, so the comparison may mix different learning tasks.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-10 and SK-6, written by two simulated referees (evidence-statistics and skeptic; group G9).
In Discussion, first architectural contribution and Adaptive Optical Preprocessing, the manuscript reads "First, we showed that the inclusion of a Global Zernike Layer at the input [...] performance gains across different imaging conditions (Online Methods)." (line 61).
Finding EV-10 states the concern as follows. A segmentation gain from a learned frequency filter does not identify optical correction. The described ablation does not specify whether spectral dropout was held fixed, and Figure 4 describes an illustration on a synthetic cell without a measured recovery endpoint.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-1, written by one simulated referee (practitioner; group G10).
In Discussion, benchmark interpretation, the manuscript reads "This makes the tool versatile for both simple counting tasks and more demanding [...] localization, where the exact shape of the cell boundary is the primary focus." (line 69).
Finding FP-1 states the concern as follows. Three benchmarks explicitly label nuclei, and the h2bgcamp description never establishes a plasma membrane reference for zebrafish. Even a perfect nuclear mask cannot locate the cell surface, and a high volume IoU can hide local boundary offsets large enough to misassign a protein signal.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings FP-3, EV-13 and SK-10, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G11).
In Discussion, StarDist-3D paragraph, the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor [...] scores tend to drop off at higher IoU thresholds, where precision is key." (line 73).
Finding FP-3 states the concern as follows. A coarser grid of candidate centers and decimation of the input image have different effects on edge information. The output count alone establishes neither a required input reduction nor the source of the accuracy loss, and eccentric ellipsoids can still be star-convex.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-16, written by one simulated referee (evidence-statistics; group G12).
In Materials and Methods, postprocessing and Training and Inference, the manuscript reads "Finally, we threshold each cell obtained via this pipeline against a confidence threshold c." (line 89).
Finding EV-16 reports something missing from Materials and Methods, postprocessing and Training and Inference; the referee looked in Materials and Methods, watershed and GPU paragraphs, Training and Inference, Table 2 caption and Supplementary file 1 (not supplied).
Finding EV-16 states the concern as follows. The per-cell confidence statistic is undefined, and the five-parameter search lacks an objective, ranges and selected values by fold. It is unclear whether simple thresholding was a search option in the headline results or confined to the auxiliary GPU pipeline.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-7, written by one simulated referee (skeptic; group G13).
In Adaptive Optical Preprocessing, phase mask equation, the manuscript reads "Xaberrated=F(x)⋅eiΦ" (line 101).
Finding SK-7 reports something missing from Adaptive Optical Preprocessing, phase mask equation; the referee looked in Adaptive Optical Preprocessing, Figure 1 and Figure 4 legends, Core Architecture and Supplementary file 1 (not supplied).
Finding SK-7 states the concern as follows. For real volumes, an even phase term generally breaks conjugate symmetry, so inverse transformation can yield complex values. Taking the real part, taking magnitude and keeping two channels implement different filters, and the equation stops before this choice.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-17, written by one simulated referee (evidence-statistics; group G14).
In Adaptive Optical Preprocessing and Code availability, the manuscript reads "During training, we randomly mask individual frequency components with probability p." (line 111).
Finding EV-17 reports something missing from Adaptive Optical Preprocessing and Code availability; the referee looked in Adaptive Optical Preprocessing, Figure 4 legend, Training and Inference and Code availability.
Finding EV-17 states the concern as follows. The text gives mode indices without a mapping to the 3D basis, leaves p unspecified and stops at a complex spectrum. For a real input, an even phase term need not preserve conjugate symmetry, so how the inverse transform becomes a real tensor materially affects the filter.

### 15. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-9, written by one simulated referee (practitioner; group G15).
In Methods, Scaled Grid GeoCaps Layer, the manuscript reads "This forced agreement promotes global coherence in the final heatmap output, effectively reducing split errors in large or elongated structures." (line 119).
Finding FP-9 states the concern as follows. The reported 15% Mouse Skull gain combines routing and label hints and gives no size-specific split counts. A tile cannot directly sample context outside its input, and improvements after feathering and watershed could reflect fewer false positives or better overlap without fewer splits.

### 16. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-12 and SK-8, written by two simulated referees (evidence-statistics and skeptic; group G16).
In Scaled Grid GeoCaps Layer, final paragraph, the manuscript reads "we found that the SGG layer, in combination with this regularization, led to a [...] while results for all other datasets remained within a noise margin of 0.5%." (line 123).
Finding EV-12 states the concern as follows. The reported contrast bundles routing with label hints and summarizes a dataset mean. Neither a size-specific split rate nor a comparison isolating routing is given, and the basis for treating 0.5% as noise is unclear.

### 17. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-9, written by one simulated referee (evidence-statistics; group G17).
In Materials and Methods, Core Architecture, the manuscript reads "our own experiments confirm that it consistently yields a measurable [...] compared to, for instance, vanilla Unet-based approaches or even Segformer3d" (line 127).
Finding EV-9 reports something missing from Materials and Methods, Core Architecture; the referee looked in Core Architecture, Results, Consistent performance gains, Table 3 caption and Supplementary file 1 (not supplied).
Finding EV-9 states the concern as follows. The stated U-Net comparison has no matched results here. Table 3 starts from U-vixLSTM, leaving open how far a plain 3D U-Net with the same distance targets, sampling and tuned watershed would go.

### 18. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-4, SK-2 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G18).
In Training and Inference, first paragraph, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
Finding EV-4 reports something missing from Training and Inference, first paragraph; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 1 caption, Data preprocessing, Training and Inference and Data availability.
Finding SK-2 reports something missing from Training and Inference, first paragraph; the referee looked in Data preprocessing, Scaled Grid GeoCaps Layer, Training and Inference, Evaluation on challenging 3D microscopy datasets and Supplementary file 1 (not supplied).
Finding FP-6 reports something missing from Methods, Training and Inference and Data preprocessing; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Data preprocessing, Training and Inference, Data availability and Supplementary file 1 (unavailable).
Finding EV-4 states the concern as follows. Shared splits improve comparability, but the split unit and membership are unspecified. Related cubes, time points or crops from the same acquisition could cross partitions, and I cannot tell whether validation tuning and architecture selection were isolated from each test fold.

### 19. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-3, SK-5 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G19).
In Data availability and Data preprocessing, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish." (line 141).
Finding EV-3 states the concern as follows. Data preprocessing counts seven labeled cubes and the abstract promises seven volumes. The six-image description gives no mapping between images and cubes or way to identify the precise labeled benchmark release.

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-14, written by one simulated referee (skeptic; group G20).
In Abstract and Materials and Methods, auxiliary inference pipeline, the manuscript reads "Penumbria formulates segmentation as a regression problem on distances to cell [...] reconstruction without shape priors and permitting end-to-end GPU inference." (line 5).
Finding SK-14 states the concern as follows. Methods makes full GPU inference conditional on replacing morphological reconstruction with simple thresholding and acknowledges performance changes. Readers could transfer the reported gains to that auxiliary configuration.

### 21. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-19 and SK-15, written by two simulated referees (evidence-statistics and skeptic; group G21).
In Abstract, zebrafish training, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
Finding EV-19 states the concern as follows. The iteration ceiling and GPU names do not establish wall time or user effort, particularly with 300 postprocessing trials.

### 22. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-8, written by one simulated referee (evidence-statistics; group G22).
In Results, Table 2 and H/L definition, the manuscript reads "H/L indicates consistency over all IoU-thresholds (higher -> better)." (line 51).
Finding EV-8 states the concern as follows. A method scoring 0.2 in both ranges has H/L of 1, beating a method scoring 0.9 low and 0.8 high despite worse performance throughout. The chosen bands omit 0.5 and no sensitivity to their endpoints is shown in the supplied text.

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-13, written by one simulated referee (skeptic; group G23).
In Results, Parhyale, the manuscript reads "To our knowledge, this is the first method to match StarDist-3D on Parhyale, a [...] regular nuclear shapes align well with StarDist-3D’s star-convex shape prior." (line 53).
Finding SK-13 states the concern as follows. Two equal reported means establish a within-study result with different threshold profiles. The history of comparable evaluations on the same labels, folds and metric is unverified.

### 24. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-14 and FP-4, written by two simulated referees (evidence-statistics and practitioner; group G24).
In Results, Platy-CBG paragraph, the manuscript reads "The behavior appears connected to the SAM-based release rather than the Cellpose approach generally." (line 55).
Finding EV-14 states the concern as follows. Rerunning on multiple machines addresses hardware dependence only to the extent the runs are specified. The historical comparison with [12] does not hold splits, preprocessing or tuning fixed across releases.

### 25. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-12, written by one simulated referee (skeptic; group G25).
In Adaptive Optical Preprocessing, paragraph after equation, the manuscript reads "**To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline** ([Figure 4](#fig4))." (line 103).
Finding SK-12 states the concern as follows. The paper distinguishes established 3D Zernike mathematics from a proposed trainable block, but its account does not establish priority across all deep imaging applications. I could not verify that broader history from the supplied material.

### 26. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-15 and SK-11, written by two simulated referees (evidence-statistics and skeptic; group G26).
In Core Architecture and Discussion, normalization, the manuscript reads "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence." (line 127).
Finding EV-15 reports something missing from Core Architecture and Discussion, normalization; the referee looked in Design choices for Penumbria, Core Architecture, Discussion, Table 3 caption and Supplementary file 1 (not supplied).
Finding EV-15 states the concern as follows. No matched false-positive counts by normalization method or brightness condition are given. Whole-pipeline overlap scores cannot identify the contribution of normalization to false detections.

### 27. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding EV-11, written by one simulated referee (evidence-statistics; group G27).
In Adaptive Optical Preprocessing, Table 3, the manuscript reads "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to +1.45% in Parhyale." (line 113).
Finding EV-11 reports something missing from Adaptive Optical Preprocessing, Table 3; the referee looked in Adaptive Optical Preprocessing, Table 3 caption (entries unavailable), Training and Inference and Supplementary file 1 (not supplied).
Finding EV-11 states the concern as follows. The reported range across datasets cannot establish whether a gain as small as 0.11% survives fold variability. The supplied caption gives no paired values, repetition counts for this ablation or definition of the reported percent change.

### 28. An uncertain concern raised by 1 of 3 simulated referees

It comes from finding EV-18, written by one simulated referee (evidence-statistics; group G28).
In Code availability, the manuscript reads "Our method is implemented in Python using PyTorch." (line 151).
Finding EV-18 reports something missing from Code availability; the referee looked in Code availability, Scaled Grid GeoCaps Layer, Training and Inference and Additional files (linked PDF not supplied).
Finding EV-18 states the concern as follows. The manuscript links a repository without identifying the revision, environment or run configurations used. I could not inspect the external repository, so whether its current defaults reproduce the reported runs remains open.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (practitioner) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (skeptic) wrote down 6 criteria; 5 led to a finding.

## Prior work named in findings

- **FP-2** names Guo et al. Deep learning-based aberration compensation improves contrast and resolution in fluorescence microscopy, https://doi.org/10.1038/s41467-024-55267-x. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
- **FP-5** names Liu et al. Cellstitch: 3D cellular anisotropic image segmentation via optimal transport, https://doi.org/10.1186/s12859-023-05608-2. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
- **FP-8** names Lalit et al. EmbedSeg, manuscript reference 12, absent from literature.md, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-8** names Zhou et al. Universal consensus 3D segmentation of cells from 2D segmented stacks, https://doi.org/10.1038/s41592-025-02887-w. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
