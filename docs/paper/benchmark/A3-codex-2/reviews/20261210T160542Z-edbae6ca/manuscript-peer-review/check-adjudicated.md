# Finding check: paper.md

This check read 14 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 14 of them quote the manuscript word for word and give every required field, so they go on to the report. The 14 findings that passed fall into 12 groups that share text, a group label or a near-identical concern. Of 6 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for elife: major revision. The comparison needs matched validation and transparent fold assignments, and the ablations do not identify which architecture changes contribute to the gains. It rests on SW-1, SW-2 and SW-3. Of those, adjudication narrowed SW-1, SW-2 and SW-3: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for elife: major revision. The comparison changes Cellpose-SAM mode across datasets and does not establish how robust the reported gains are. The biological and optical claims also outrun the measured outputs. It rests on SK-1, SK-2, SK-3, SK-4 and SK-5. Of those, adjudication narrowed SK-1 and SK-2: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for elife: major revision. The new zebrafish benchmark needs an identifiable, documented reference and the applicability claim needs a native 3D comparison or narrower wording. It rests on FP-1, FP-2, FP-3 and FP-5. Of those, adjudication narrowed FP-3: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-1 and SK-1, written by two simulated referees (skeptic and software-methods; group G1).
In Abstract; Results, Platy-CBG, the manuscript reads "[...] selected to probe the limits of existing methods, **Penumbria outperforms Cellpose-SAM on all four** and StarDist-3D on three, with comparable accuracy on [...]" (line 5).
In Results, Consistent performance gains, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding SW-1 states the concern as follows. The paper says it uses recommended settings and common folds. The available material does not show comparable tuning and compute constraints, including resampling and model-specific inference settings.
The defence pass verdict is confirmed for SW-1 and SK-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-4, written by one simulated referee (skeptic; group G2).
In Abstract, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
Finding SK-4 states the concern as follows. A thresholded IoU match can preserve object detection while shifting small structures or specific membrane segments. No result validates boundary displacement or localization in physical units or on membrane-labeled targets.
The defence pass verdict is confirmed for SK-4.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-5, written by one simulated referee (skeptic; group G3).
In Figure 2 caption; Results, Evaluation, the manuscript reads "Shaded regions indicate one standard deviation across images." (line 37).
Finding SK-5 states the concern as follows. Dispersion across images does not show the uncertainty in a difference between two methods on the same images, and thresholds reuse the same masks. The 9.5% and small ablation gains could be driven by a few volumes or splits.
The defence pass verdict is confirmed for SK-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G4).
In Results, Consistent performance gains, the manuscript reads "To evaluate Penumbria, **we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].**" (line 49).
Finding FP-2 states the concern as follows. Both selected baselines differ materially from unconstrained native 3D segmentation. EmbedSeg, already cited as the source for two datasets, uses a native 3D embedding approach without a star-convex representation. A matched comparison would show whether this benefit is specific to the proposed pipeline or shared by an existing 3D alternative.
The defence pass verdict is confirmed for FP-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G5).
In Discussion, Global Zernike Layer, the manuscript reads "[...] of a Global Zernike Layer at the input stage **provides a learnable correction for optical aberrations**, as an ablation analysis demonstrated small but [...]" (line 61).
Finding SK-3 states the concern as follows. An improvement on the segmentation objective need not recover the microscope aberration. The text does not compare inferred phase with known shifts or PSFs, and phase-only operations cannot by themselves reverse arbitrary contrast loss.
The defence pass verdict is confirmed for SK-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-1, written by one simulated referee (practitioner; group G6).
In Materials and Methods, Data preprocessing, the manuscript reads "[...] we incorporate **our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy**, which pose particular [...]" (line 95).
Finding FP-1 reports something missing from Materials and Methods, Data preprocessing; the referee looked in Abstract, Data preprocessing, Evaluation on challenging 3D microscopy datasets and Data availability.
Finding FP-1 states the concern as follows. I cannot tell how volumes were sampled, what constitutes the edge of a neuron in the nuclear signal, or how dim, touching and truncated cells were annotated and adjudicated. These choices matter most at the stricter overlaps and determine what I can learn from the new reference data.
The defence pass verdict is confirmed for FP-1.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-2, written by one simulated referee (software-methods; group G7).
In Methods, Scaled Grid GeoCaps Layer, the manuscript reads "[...] we found that **the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset**, while results for [...]" (line 123).
Finding SW-2 states the concern as follows. The quantified Mouse Skull gain is explicitly joint. The claim that routing itself reduces splitting in large objects remains unsupported by an SGG versus hints comparison with split errors by object size.
The defence pass verdict is confirmed for SW-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 8. An optional concern raised by 2 of 3 simulated referees

It comes from findings SW-4 and FP-4, written by two simulated referees (practitioner and software-methods; group G8).
In Abstract and Methods, the manuscript reads "[...] as a regression problem on distances to cell boundaries, supporting instance reconstruction without shape priors and **permitting end-to-end GPU inference**." (line 5).
Finding SW-4 states the concern as follows. Methods identifies the GPU variant as auxiliary. The remaining usability issue is identifying the route used for reported scores and the resource cost of that route.
The defence pass verdict is downgraded for SW-4 and FP-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 9. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-3, written by one simulated referee (practitioner; group G9).
In Results, Evaluation; Discussion, the manuscript reads "**The datasets cover multiple imaging modalities, cell types, and densities**, and include cells with eccentric shapes, anisotropic resolution, and intracellular [...]" (line 41).
Finding FP-3 states the concern as follows. Discussion already states the training-data requirement. Identify what was labeled in each dataset and keep the headline scope within dataset-specific fits.
The defence pass verdict is downgraded for FP-3.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-2, written by one simulated referee (skeptic; group G10).
In Results, Evaluation, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SK-2 states the concern as follows. The denominator is stated. The one-to-one assignment rule, handling of empty volumes and order of averaging across thresholds, images and folds remain unspecified.
The defence pass verdict is confirmed for SK-2.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-3, written by one simulated referee (software-methods; group G11).
In Materials and Methods, Training and Inference, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
Finding SW-3 reports something missing from Materials and Methods, Training and Inference; the referee looked in Evaluation on challenging 3D microscopy datasets, Data preprocessing, Training and Inference and Code availability.
Finding SW-3 states the concern as follows. Postprocessing optimization is stated to use validation images. The fold membership by specimen and stack and the timing of architectural choices relative to held-out scoring remain unspecified.
The defence pass verdict is confirmed for SW-3.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-5, written by one simulated referee (practitioner; group G12).
In Data availability, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish." (line 141).
Finding FP-5 states the concern as follows. The release statement gives no data locator and describes six images against seven volumes in the main text. This prevents a prospective user from identifying the exact training or benchmark package.
The defence pass verdict is confirmed for FP-5.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (practitioner): major concerns: FP-2 (concern 4), FP-1 (concern 6) and FP-5 (concern 12); minor concerns: FP-4 (concern 8) and FP-3 (concern 9); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-1 (concern 1), SK-4 (concern 2), SK-5 (concern 3), SK-3 (concern 5) and SK-2 (concern 10); minor concerns: none; questions for the authors: none.
- A simulated referee (software-methods): major concerns: SW-1 (concern 1), SW-2 (concern 7) and SW-3 (concern 11); minor concerns: SW-4 (concern 8); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (skeptic) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (software-methods) wrote down 4 criteria; 4 led to a finding.

## Prior work named in findings

- **FP-2** names Lalit, Tomancak and Jug, EmbedSeg: Embedding-based instance segmentation for biomedical microscopy data, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
