# Finding check: paper.md

This check read 45 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 45 of them quote the manuscript word for word and give every required field, so they go on to the report. The 45 findings that passed fall into 20 groups that share text, a group label or a near-identical concern. Of 15 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for elife: major revision. My simulated advice for eLife Tools and Resources is major revision because users need a reconstructable benchmark with clearly identified data, comparable tuning and paired results to judge the reported accuracy advantage. The authors can address much of this with existing run records and narrower claims about what the tool demonstrates. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-7, EV-16 and EV-20. Of those, adjudication narrowed EV-1, EV-2, EV-4, EV-5, EV-6, EV-16 and EV-20: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for elife: major revision. My simulated advice is major revision because the headline comparison needs auditable splits, baseline settings and paired results, and the released volume count needs reconciliation. The authors can preserve the tool contribution by specifying the phase operation and narrowing the mechanistic and application claims. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8 and SK-9. Of those, adjudication narrowed SK-1, SK-2, SK-3, SK-4 and SK-8: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for eLife: major revision. My simulated advice for Tools and Resources is major revision because users need a consistent account of the released volumes and independent sampling units, and the biological and optical claims exceed the demonstrated endpoints. Much of this can be resolved by documenting the benchmark and narrowing the conclusions. It rests on FP-1, FP-2, FP-3, FP-6, FP-7, FP-8 and FP-9. Of those, adjudication narrowed or downgraded FP-3 and adjudication narrowed FP-8 and FP-9: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-20, SK-4 and FP-8, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G1).
In Abstract, third sentence and Introduction, final paragraph, the manuscript reads "We introduce Penumbria, a general-purpose 3D cell segmentation framework that [...] distinct cell populations and imaging conditions in volumetric microscopy." (line 5).
Finding EV-20 states the concern as follows. The selected comparisons do not establish superiority over closely related alternatives or transfer to unseen imaging conditions.
The defence pass verdict is confirmed for EV-20 and FP-8 and downgraded for SK-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-7, SK-9 and FP-1, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G2).
In Abstract and Discussion, benchmark interpretation, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
In Discussion, benchmark interpretation, the manuscript reads "This makes the tool versatile for both simple counting tasks and more demanding [...] localization, where the exact shape of the cell boundary is the primary focus." (line 69).
Finding EV-7 states the concern as follows. Three named benchmarks concern nuclei, and the zebrafish label description does not establish a membrane reference. Strict instance IoU combines detection and overlap, and the same surface displacement costs a large object less IoU than a small one.
The defence pass verdict is confirmed for EV-7, SK-9 and FP-1.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-10, SK-6 and FP-2, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Results, Design choices and Methods, Adaptive Optical Preprocessing, Figure 4 (whole illustration), the manuscript reads "This layer corrects optical aberrations such as tilt or defocus by applying a [...] that standardizes volumes before they enter the main segmentation backbone." (line 29).
In Discussion, first architectural contribution and Adaptive Optical Preprocessing, the manuscript reads "First, we showed that the inclusion of a Global Zernike Layer at the input [...] performance gains across different imaging conditions (Online Methods)." (line 61).
Finding EV-10 states the concern as follows. A segmentation gain from a learned frequency filter does not identify optical correction. The described ablation does not specify whether spectral dropout was held fixed, and Figure 4 describes an illustration on a synthetic cell without a measured recovery endpoint.
The defence pass verdict is confirmed for EV-10, SK-6 and FP-2.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from findings EV-6 and EV-11, written by one simulated referee (evidence-statistics; group G4).
In Figure 2, all datasets, and Training and Inference, the manuscript reads "Shaded regions indicate one standard deviation across images." (line 37).
In Adaptive Optical Preprocessing, Table 3, the manuscript reads "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to +1.45% in Parhyale." (line 113).
Finding EV-11 reports something missing from Adaptive Optical Preprocessing, Table 3; the referee looked in Adaptive Optical Preprocessing, Table 3 caption (entries unavailable), Training and Inference and Supplementary file 1 (not supplied).
Finding EV-6 states the concern as follows. Independent unit counts and paired results by volume and fold are missing, leaving uncertainty in the differences and any effect of test reuse unresolved.
The defence pass verdict is confirmed for EV-6 and EV-11.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 5. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-5, SK-3 and FP-10, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G5).
In Results, Evaluation on challenging 3D microscopy datasets and Table 2, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
In Results, Table 2 and Figure 2, all datasets, the manuscript reads "The percentage lead denotes the average percentage difference between the best and second-best methods, computed by averaging MaPs across all IoU thresholds." (line 51).
Finding EV-5 reports something missing from Results, Evaluation on challenging 3D microscopy datasets and Table 2; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 2 caption (no rows supplied), Figure 2 legend and Training and Inference.
Finding SK-3 reports something missing from Results, Table 2 and Figure 2, all datasets; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 2 caption (no cells supplied), Figure 2 legend (no image supplied), Training and Inference and Supplementary file 1 (not supplied).
Finding FP-10 reports something missing from Results, Evaluation on challenging 3D microscopy datasets and Table 2 caption; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 2 caption, Training and Inference and Supplementary file 1 (not supplied).
Finding EV-5 states the concern as follows. The exact arithmetic, threshold steps, instance assignment, empty cases, image and fold weights and underlying counts are missing, preventing independent reconstruction of the lead and tie.
The defence pass verdict is confirmed for EV-5, SK-3 and FP-10.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, EV-2, SK-1 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Results, Consistent performance gains, opening paragraph, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
In Results, Platy-CBG paragraph, the manuscript reads "We therefore report Cellpose-SAM zero-shot performance." (line 55).
Finding EV-1 reports something missing from Results, Consistent performance gains, opening paragraph; the referee looked in Results, Consistent performance gains, Discussion, StarDist-3D, Data preprocessing, Training and Inference and Supplementary file 1 (not supplied).
Finding EV-2 reports something missing from Results, Platy-CBG paragraph; the referee looked in Results, Platy-CBG, Figure 2 legend (image unavailable), Table 2 caption (entries unavailable), Training and Inference and Supplementary file 1 (not supplied).
Finding SK-1 reports something missing from Results, Consistent performance gains, Mouse Skull and Platy-CBG; the referee looked in Results, Consistent performance gains, Training and Inference, Figure 2 legend and Supplementary file 1 (not supplied).
Finding FP-5 reports something missing from Results, Consistent performance gains and Methods, Training and Inference; the referee looked in Results, Consistent performance gains, Data preprocessing, Training and Inference and Supplementary file 1 (linked PDF unavailable in workspace).
Finding EV-1 states the concern as follows. Per-dataset versions, initialization, volume assembly, input and prediction grids, rays, thresholds, augmentation and validation budgets remain unclear, as does the need for fourfold downsampling.
The defence pass verdict is confirmed for EV-1, EV-2, SK-1 and FP-5.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-16, written by one simulated referee (evidence-statistics; group G7).
In Materials and Methods, postprocessing and Training and Inference, the manuscript reads "Finally, we threshold each cell obtained via this pipeline against a confidence threshold c." (line 89).
Finding EV-16 reports something missing from Materials and Methods, postprocessing and Training and Inference; the referee looked in Materials and Methods, watershed and GPU paragraphs, Training and Inference, Table 2 caption and Supplementary file 1 (not supplied).
Finding EV-16 states the concern as follows. Which seed choices were eligible and selected for each reported run? The cell confidence calculation, optimization objective, ranges and fold settings are also unspecified.
The defence pass verdict is confirmed for EV-16.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 8. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-17 and SK-7, written by two simulated referees (evidence-statistics and skeptic; group G8).
In Adaptive Optical Preprocessing, phase mask equation, the manuscript reads "Xaberrated=F(x)⋅eiΦ" (line 101).
In Adaptive Optical Preprocessing and Code availability, the manuscript reads "During training, we randomly mask individual frequency components with probability p." (line 111).
Finding EV-17 reports something missing from Adaptive Optical Preprocessing and Code availability; the referee looked in Adaptive Optical Preprocessing, Figure 4 legend, Training and Inference and Code availability.
Finding SK-7 reports something missing from Adaptive Optical Preprocessing, phase mask equation; the referee looked in Adaptive Optical Preprocessing, Figure 1 and Figure 4 legends, Core Architecture and Supplementary file 1 (not supplied).
Finding EV-17 states the concern as follows. The explicit 3D basis and coordinate convention, dropout rate, conjugate symmetry handling and real-output transformation remain unspecified.
The defence pass verdict is confirmed for EV-17 and SK-7.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 9. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-12, SK-8 and FP-9, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G9).
In Methods, Scaled Grid GeoCaps Layer, the manuscript reads "This forced agreement promotes global coherence in the final heatmap output, effectively reducing split errors in large or elongated structures." (line 119).
In Scaled Grid GeoCaps Layer, final paragraph, the manuscript reads "we found that the SGG layer, in combination with this regularization, led to a [...] while results for all other datasets remained within a noise margin of 0.5%." (line 123).
Finding EV-12 states the concern as follows. The 15% Mouse Skull gain lacks a defined metric, paired fold values and a basis for the 0.5% noise margin. No fixed-hint control or size-stratified split analysis isolates routing.
The defence pass verdict is confirmed for EV-12, SK-8 and FP-9.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-4, SK-2 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G10).
In Training and Inference, first paragraph, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
Finding EV-4 reports something missing from Training and Inference, first paragraph; the referee looked in Evaluation on challenging 3D microscopy datasets, Table 1 caption, Data preprocessing, Training and Inference and Data availability.
Finding SK-2 reports something missing from Training and Inference, first paragraph; the referee looked in Data preprocessing, Scaled Grid GeoCaps Layer, Training and Inference, Evaluation on challenging 3D microscopy datasets and Supplementary file 1 (not supplied).
Finding FP-6 reports something missing from Methods, Training and Inference and Data preprocessing; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Data preprocessing, Training and Inference, Data availability and Supplementary file 1 (unavailable).
Finding EV-4 states the concern as follows. The membership and independence of source specimens, acquisitions and crops remain unclear, as does which partitions guided module and Cellpose mode selection.
The defence pass verdict is confirmed for EV-4, SK-2 and FP-6.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 11. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-9, written by one simulated referee (evidence-statistics; group G11).
In Materials and Methods, Core Architecture, the manuscript reads "our own experiments confirm that it consistently yields a measurable [...] compared to, for instance, vanilla Unet-based approaches or even Segformer3d" (line 127).
Finding EV-9 reports something missing from Materials and Methods, Core Architecture; the referee looked in Core Architecture, Results, Consistent performance gains, Table 3 caption and Supplementary file 1 (not supplied).
Finding EV-9 states the concern as follows. The stated U-Net comparison has no matched results here. Table 3 starts from U-vixLSTM, leaving open how far a plain 3D U-Net with the same distance targets, sampling and tuned watershed would go.
The defence pass verdict is downgraded for EV-9.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 12. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-15 and SK-11, written by two simulated referees (evidence-statistics and skeptic; group G12).
In Core Architecture and Discussion, normalization, the manuscript reads "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence." (line 127).
Finding EV-15 reports something missing from Core Architecture and Discussion, normalization; the referee looked in Design choices for Penumbria, Core Architecture, Discussion, Table 3 caption and Supplementary file 1 (not supplied).
Finding EV-15 states the concern as follows. The claim of a brightness-dependent reduction in false positives lacks counts under matched normalization alternatives and brightness conditions.
The defence pass verdict is confirmed for EV-15 and SK-11.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Then the writing

### 13. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-14, written by one simulated referee (skeptic; group G13).
In Abstract and Materials and Methods, auxiliary inference pipeline, the manuscript reads "Penumbria formulates segmentation as a regression problem on distances to cell [...] reconstruction without shape priors and permitting end-to-end GPU inference." (line 5).
Finding SK-14 states the concern as follows. Methods makes full GPU inference conditional on replacing morphological reconstruction with simple thresholding and acknowledges performance changes. Readers could transfer the reported gains to that auxiliary configuration.
The defence pass verdict is refuted for SK-14.
As proposed, it can be fixed in the text, at the cost of a change of wording.
The paper answers it, but far from the claim, so a referee may misread it the same way: bring the answer next to the claim it qualifies.

### 14. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-19 and SK-15, written by two simulated referees (evidence-statistics and skeptic; group G14).
In Abstract, zebrafish training, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
Finding EV-19 states the concern as follows. The iteration ceiling and GPU names do not establish wall time or user effort, particularly with 300 postprocessing trials.
The defence pass verdict is confirmed for EV-19 and SK-15.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 15. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-8, written by one simulated referee (evidence-statistics; group G15).
In Results, Table 2 and H/L definition, the manuscript reads "H/L indicates consistency over all IoU-thresholds (higher -> better)." (line 51).
Finding EV-8 states the concern as follows. The all-threshold interpretation lacks support without absolute band scores and a rationale or sensitivity analysis for the chosen cutoffs.
The defence pass verdict is confirmed for EV-8.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 16. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-14 and FP-4, written by two simulated referees (evidence-statistics and practitioner; group G16).
In Results, Platy-CBG paragraph, the manuscript reads "The behavior appears connected to the SAM-based release rather than the Cellpose approach generally." (line 55).
Finding EV-14 states the concern as follows. The Cellpose configurations and machines remain unidentified, and no matched release comparison isolates a version effect.
The defence pass verdict is downgraded for EV-14 and FP-4.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 17. An optional concern raised by 3 of 3 simulated referees

It comes from findings EV-13, SK-10 and FP-3, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G17).
In Discussion, StarDist-3D paragraph, the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor [...] scores tend to drop off at higher IoU thresholds, where precision is key." (line 73).
Finding EV-13 states the concern as follows. No within-StarDist resolution contrast is supplied. The Zebrafish paragraph even reports StarDist ahead of Cellpose at high thresholds despite the stated resolution constraint, illustrating why a relative ranking alone cannot identify its effect.
The defence pass verdict is confirmed for EV-13 and SK-10 and downgraded for FP-3.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 18. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-3, SK-5 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G18).
In Data availability and Data preprocessing, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish." (line 141).
Finding EV-3 states the concern as follows. Data preprocessing counts seven labeled cubes and the abstract promises seven volumes. The six-image description gives no mapping between images and cubes or way to identify the precise labeled benchmark release.
The defence pass verdict is confirmed for EV-3, SK-5 and FP-7.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from findings SK-12 and SK-13, written by one simulated referee (skeptic; group G19).
In Results, Parhyale, the manuscript reads "To our knowledge, this is the first method to match StarDist-3D on Parhyale, a [...] regular nuclear shapes align well with StarDist-3D’s star-convex shape prior." (line 53).
In Adaptive Optical Preprocessing, paragraph after equation, the manuscript reads "**To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline** ([Figure 4](#fig4))." (line 103).
Finding SK-12 states the concern as follows. The paper distinguishes established 3D Zernike mathematics from a proposed trainable block, but its account does not establish priority across all deep imaging applications. I could not verify that broader history from the supplied material.
The defence pass verdict is confirmed for SK-12 and downgraded for SK-13.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reference-check; mention it there rather than as a referee concern.

## Before submission, once the code is final

### 20. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-18, written by one simulated referee (evidence-statistics; group G20).
In Code availability, the manuscript reads "Our method is implemented in Python using PyTorch." (line 151).
Finding EV-18 reports something missing from Code availability; the referee looked in Code availability, Scaled Grid GeoCaps Layer, Training and Inference and Additional files (linked PDF not supplied).
Finding EV-18 states the concern as follows. The exact environment, seeds, stopping criterion, routing iterations, numerical strides and run configurations linking the code to each table remain unspecified.
The defence pass verdict is downgraded for EV-18.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (evidence-statistics): major concerns: EV-20 (concern 1), EV-7 (concern 2), EV-10 (concern 3), EV-6 (concern 4), EV-11 (concern 4), EV-5 (concern 5), EV-1 (concern 6), EV-2 (concern 6), EV-16 (concern 7), EV-17 (concern 8), EV-12 (concern 9), EV-4 (concern 10) and EV-3 (concern 18); minor concerns: EV-9 (concern 11), EV-15 (concern 12), EV-19 (concern 14), EV-8 (concern 15), EV-14 (concern 16), EV-13 (concern 17) and EV-18 (concern 20); questions for the authors: none.
- A simulated referee (practitioner): major concerns: FP-8 (concern 1), FP-1 (concern 2), FP-2 (concern 3), FP-10 (concern 5), FP-5 (concern 6), FP-9 (concern 9), FP-6 (concern 10) and FP-7 (concern 18); minor concerns: FP-4 (concern 16) and FP-3 (concern 17); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-4 (concern 1), SK-9 (concern 2), SK-6 (concern 3), SK-3 (concern 5), SK-1 (concern 6), SK-7 (concern 8), SK-8 (concern 9), SK-2 (concern 10) and SK-5 (concern 18); minor concerns: SK-11 (concern 12), SK-15 (concern 14), SK-10 (concern 17), SK-12 (concern 19) and SK-13 (concern 19); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 6 criteria; 6 led to a finding.
- A simulated referee (practitioner) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (skeptic) wrote down 6 criteria; 5 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **SK-4**, raised by a simulated referee (skeptic), reads "The state-of-the-art wording generalizes beyond two comparators on separately trained tasks." The concern rests on the paper not being state of the art, which matters only if the paper claims to be better than other methods. (fairness check: state-of-the-art).

## Prior work named in findings

- **FP-2** names Guo et al. Deep learning-based aberration compensation improves contrast and resolution in fluorescence microscopy, https://doi.org/10.1038/s41467-024-55267-x. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
- **FP-5** names Liu et al. Cellstitch: 3D cellular anisotropic image segmentation via optimal transport, https://doi.org/10.1186/s12859-023-05608-2. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
- **FP-8** names Lalit et al. EmbedSeg, manuscript reference 12, absent from literature.md, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
- **FP-8** names Zhou et al. Universal consensus 3D segmentation of cells from 2D segmented stacks, https://doi.org/10.1038/s41592-025-02887-w. Its identity is not confirmed: no answer from Crossref and DataCite; run it again.
