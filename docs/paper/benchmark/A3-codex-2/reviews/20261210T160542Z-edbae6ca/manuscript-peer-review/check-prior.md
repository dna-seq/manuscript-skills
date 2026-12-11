# Finding check: paper.md

This check read 14 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 14 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 14 findings that passed fall into 14 groups that share text, a group label or a near-identical concern. Of 6 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for elife: major revision. The comparison needs matched validation and transparent fold assignments, and the ablations do not identify which architecture changes contribute to the gains. It rests on SW-1, SW-2 and SW-3.
- A simulated referee (skeptic), for elife: major revision. The comparison changes Cellpose-SAM mode across datasets and does not establish how robust the reported gains are. The biological and optical claims also outrun the measured outputs. It rests on SK-1, SK-2, SK-3, SK-4 and SK-5.
- A simulated referee (practitioner), for elife: major revision. The new zebrafish benchmark needs an identifiable, documented reference and the applicability claim needs a native 3D comparison or narrower wording. It rests on FP-1, FP-2, FP-3 and FP-5.

## Groups

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-4, written by one simulated referee (software-methods; group G1).
In Abstract and Methods, the manuscript reads "[...] as a regression problem on distances to cell boundaries, supporting instance reconstruction without shape priors and **permitting end-to-end GPU inference**." (line 5).
Finding SW-4 states the concern as follows. The primary morphological reconstruction route and auxiliary fully GPU threshold route are distinct. I cannot infer the runtime or memory cost of obtaining the reported headline performance from the description of the GPU alternative.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-1, written by one simulated referee (skeptic; group G2).
In Abstract; Results, Platy-CBG, the manuscript reads "[...] selected to probe the limits of existing methods, **Penumbria outperforms Cellpose-SAM on all four** and StarDist-3D on three, with comparable accuracy on [...]" (line 5).
Finding SK-1 states the concern as follows. One of the four comparisons uses zero-shot Cellpose-SAM after fine-tuning produced many false positives. Selecting the displayed operating mode after observing failures makes the pooled claim hard to interpret and the abstract hides the change in conditions.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-4, written by one simulated referee (skeptic; group G3).
In Abstract, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
Finding SK-4 states the concern as follows. A thresholded IoU match can preserve object detection while shifting small structures or specific membrane segments. No result validates boundary displacement or localization in physical units or on membrane-labeled targets.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-4, written by one simulated referee (practitioner; group G4).
In Abstract; Methods, Training and Inference, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
Finding FP-4 states the concern as follows. The Methods name the two GPUs but give no elapsed time or peak memory for training, validation search, or inference on a specified volume. A lab cannot tell whether the training and deployment burden is feasible on its own workstation.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-5, written by one simulated referee (skeptic; group G5).
In Figure 2 caption; Results, Evaluation, the manuscript reads "Shaded regions indicate one standard deviation across images." (line 37).
Finding SK-5 states the concern as follows. Dispersion across images does not show the uncertainty in a difference between two methods on the same images, and thresholds reuse the same masks. The 9.5% and small ablation gains could be driven by a few volumes or splits.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-3, written by one simulated referee (practitioner; group G6).
In Results, Evaluation; Discussion, the manuscript reads "**The datasets cover multiple imaging modalities, cell types, and densities**, and include cells with eccentric shapes, anisotropic resolution, and intracellular [...]" (line 41).
Finding FP-3 states the concern as follows. The transfer from annotation to routine use depends on distinguishing nuclei from whole-cell boundaries and on what happens without labels for the next microscopy setup. Dataset-specific training and tuning show fit to these data, while leaving portability to new labeled volumes or other stains uncertain.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-2, written by one simulated referee (skeptic; group G7).
In Results, Evaluation, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SK-2 states the concern as follows. This is a fixed-threshold detection score and the name alone does not identify a confidence-ranked precision–recall integration. Different one-to-one matching and image/fold weighting rules can change the ranking and relative lead.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G8).
In Results, Consistent performance gains, the manuscript reads "To evaluate Penumbria, **we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].**" (line 49).
Finding FP-2 states the concern as follows. Both selected baselines differ materially from unconstrained native 3D segmentation. EmbedSeg, already cited as the source for two datasets, uses a native 3D embedding approach without a star-convex representation. A matched comparison would show whether this benefit is specific to the proposed pipeline or shared by an existing 3D alternative.

### 9. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-1, written by one simulated referee (software-methods; group G9).
In Results, Consistent performance gains, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding SW-1 states the concern as follows. Recommended baseline settings are compared with dataset-specific search over five watershed settings for 300 iterations. The available text does not show comparable validation-based tuning for the baselines, including StarDist scale, anisotropy and memory settings and Cellpose-SAM adaptation and 3D assembly.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G10).
In Discussion, Global Zernike Layer, the manuscript reads "[...] of a Global Zernike Layer at the input stage **provides a learnable correction for optical aberrations**, as an ablation analysis demonstrated small but [...]" (line 61).
Finding SK-3 states the concern as follows. An improvement on the segmentation objective need not recover the microscope aberration. The text does not compare inferred phase with known shifts or PSFs, and phase-only operations cannot by themselves reverse arbitrary contrast loss.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-1, written by one simulated referee (practitioner; group G11).
In Materials and Methods, Data preprocessing, the manuscript reads "[...] we incorporate **our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy**, which pose particular [...]" (line 95).
Finding FP-1 reports something missing from Materials and Methods, Data preprocessing; the referee looked in Abstract, Data preprocessing, Evaluation on challenging 3D microscopy datasets and Data availability.
Finding FP-1 states the concern as follows. I cannot tell how volumes were sampled, what constitutes the edge of a neuron in the nuclear signal, or how dim, touching and truncated cells were annotated and adjudicated. These choices matter most at the stricter overlaps and determine what I can learn from the new reference data.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-2, written by one simulated referee (software-methods; group G12).
In Methods, Scaled Grid GeoCaps Layer, the manuscript reads "[...] we found that **the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset**, while results for [...]" (line 123).
Finding SW-2 states the concern as follows. The auxiliary shape hints and SGG routing move together, so this improvement cannot be attributed to spatial routing. A matched backbone and postprocessing baseline, and tests that isolate routing and hints on the same folds, would show which added complexity is warranted.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-3, written by one simulated referee (software-methods; group G13).
In Materials and Methods, Training and Inference, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
Finding SW-3 reports something missing from Materials and Methods, Training and Inference; the referee looked in Evaluation on challenging 3D microscopy datasets, Data preprocessing, Training and Inference and Code availability.
Finding SW-3 states the concern as follows. I cannot reconstruct which acquisition, animal, volume or patches belonged to each fold, or tell whether all choices of features and postprocessing were made without using test volumes. The headline ranking requires identifiable test units.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-5, written by one simulated referee (practitioner; group G14).
In Data availability, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish." (line 141).
Finding FP-5 states the concern as follows. The release statement gives no data locator and describes six images against seven volumes in the main text. This prevents a prospective user from identifying the exact training or benchmark package.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (skeptic) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (software-methods) wrote down 4 criteria; 4 led to a finding.

## Prior work named in findings

- **FP-2** names Lalit, Tomancak and Jug, EmbedSeg: Embedding-based instance segmentation for biomedical microscopy data, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
