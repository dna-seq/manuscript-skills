# Finding check: paper.md

This check read 19 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 19 of them quote the manuscript word for word and give every required field, so they go on to the report. The 19 findings that passed fall into 13 groups that share text, a group label or a near-identical concern. Of 5 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for elife: major revision. The main quantitative result depends on comparable baseline configurations and an auditable set of held-out volumes. A matched simple architecture would also make the architectural contribution interpretable. It rests on SW-1, SW-2 and SW-4. Of those, adjudication narrowed SW-1, SW-2 and SW-4: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for elife: major revision. The empirical result is worth retaining, but the physical interpretation, component attribution and comparator-resolution explanation require either targeted controls or substantially narrower conclusions. It rests on SK-2, SK-3 and SK-5. Of those, adjudication narrowed SK-3: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for elife: major revision. The current manuscript does not give enough evidence to choose the tool for a new imaging or annotation regime, especially where cell boundaries or large objects matter. It rests on FP-1, FP-2, FP-4 and FP-6. Of those, adjudication narrowed FP-1 and FP-6: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-1 and FP-2, written by two simulated referees (practitioner and skeptic; group G1).
In Abstract (5), the manuscript reads "We introduce Penumbria, **a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy** across morphologically distinct cell [...]" (line 5).
In Results, Consistent performance gains (49), the manuscript reads "To evaluate Penumbria, **we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].**" (line 49).
Finding SK-1 states the concern as follows. The Discussion qualifies training dependence. The Abstract should still scope its general-purpose accuracy claim to the tested tasks and configurations.
The defence pass verdict is confirmed for SK-1 and FP-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-6 and FP-5, written by two simulated referees (practitioner and software-methods; group G2).
In Abstract (5), the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
In Methods, Training and Inference (133), the manuscript reads "We trained Penumbria with mixed precision on both the MPCDF Raven cluster [...] a local RTX 4090 (GPU memory requirements depend on configuration and dataset)" (line 133).
Finding SW-6 states the concern as follows. Training was run on two GPU types. Without time and peak memory for stated inputs and pipeline variants, the speed and resource implications remain unknown.
The defence pass verdict is confirmed for SW-6 and FP-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-1, written by one simulated referee (practitioner; group G3).
In Results, Evaluation (41), the manuscript reads "**The datasets cover multiple imaging modalities, cell types, and densities**, and include cells with eccentric shapes, anisotropic resolution, and intracellular [...]" (line 41).
Finding FP-1 states the concern as follows. The nuclear datasets and a zebrafish confocal dataset are named, but readers need the labeled structure, specimen unit, voxel spacing and annotation rules to know which data the result applies to.
The defence pass verdict is confirmed for FP-1.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-3, written by one simulated referee (software-methods; group G4).
In Results, Evaluation (45), the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SW-3 states the concern as follows. The plotted standard deviation is across images. The one-to-one matching rule, aggregation order and variability of the paired comparison across test folds remain unclear.
The defence pass verdict is confirmed for SW-3.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 5. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-2, SK-5 and FP-3, written by three simulated referees (practitioner, skeptic and software-methods; group G5).
In Results, Consistent performance gains (49), the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
In Results, Consistent performance gains (55), the manuscript reads "Cellpose-SAM produced much lower results here when finetuned, with the model [...] texture and generating many false positives across multiple configurations." (line 55).
In Discussion (73), the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory." (line 73).
Finding SW-2 states the concern as follows. The study names shared folds and recommended baseline settings. The supplied text cannot establish whether baseline preprocessing and validation tuning support a fair comparison with the heavily tuned proposed pipeline.
The defence pass verdict is confirmed for SW-2, SK-5 and FP-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-2, written by one simulated referee (skeptic; group G6).
In Discussion (61), the manuscript reads "[...] of a Global Zernike Layer at the input stage **provides a learnable correction for optical aberrations**, as an ablation analysis demonstrated small but [...]" (line 61).
Finding SK-2 states the concern as follows. Training against a segmentation objective can select a useful phase perturbation even if it recovers no actual aberration. The physical interpretation requires knowing how a unit-modulus frequency mask can reverse the relevant measured degradation for these images.
The defence pass verdict is confirmed for SK-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-4, written by one simulated referee (skeptic; group G7).
In Discussion (67), the manuscript reads "Finally, we also found that **replacing BatchNorm with Filter Response Normalization (FRN) was a practical necessity for 3D work.**" (line 67).
Finding SK-4 states the concern as follows. A single selected training regime cannot establish necessity. The supplied paper does not quantify the comparison with GroupNorm or show whether lower false-positive rates reflect brightness retention.
The defence pass verdict is confirmed for SK-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 8. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-6 and FP-4, written by two simulated referees (practitioner and skeptic; group G8).
In Discussion (69), the manuscript reads "Second, **it maintains a higher accuracy even as overlap requirements become more stringent (IoU ≥ 0.6).**" (line 69).
Finding SK-6 states the concern as follows. High mask overlap does not establish a membrane-local distance error or a reliable protein-localization measurement. The provided labels often represent nuclei.
The defence pass verdict is confirmed for SK-6 and FP-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-3 and FP-6, written by two simulated referees (practitioner and skeptic; group G9).
In Methods, Scaled Grid GeoCaps Layer (121), the manuscript reads "[...] addresses cases where **cells are larger than the image crops fed into the network, such as in the Mouse Skull dataset**, where the model requires a [...]" (line 121).
In Methods, Scaled Grid GeoCaps Layer (123), the manuscript reads "[...] we found that **the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset**, while results for [...]" (line 123).
Finding SK-3 states the concern as follows. The reported 15% applies to GeoCaps plus label hints. That leaves the independent contribution of routing and its effect on large-object splits unresolved.
The defence pass verdict is confirmed for SK-3 and FP-6.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-1, written by one simulated referee (software-methods; group G10).
In Training and Inference (131), the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
Finding SW-1 states the concern as follows. The Methods state that Optuna used validation images and the compared models shared folds. Split membership and independence at the specimen or acquisition level remain unclear.
The defence pass verdict is confirmed for SW-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-4, written by one simulated referee (software-methods; group G11).
In Methods, Training and Inference (133), the manuscript reads "We use eight-fold test-time augmentation (TTA) in 3D by rotating the image crop axially and radially and averaging predictions." (line 133).
Finding SW-4 states the concern as follows. The module comparisons address parts of the architecture, but do not establish the performance of a simpler backbone with the same targets, preprocessing and postprocessing.
The defence pass verdict is confirmed for SW-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 12. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-7, written by one simulated referee (skeptic; group G12).
In Materials and Methods (79), the manuscript reads "Our method is most similar to the work carried out by Scherr et al [[20]] and Lux and Matula [[14]]." (line 79).
Finding SK-7 states the concern as follows. The Methods distinguishes the closest prior methods. Bringing the concrete distinction into the Introduction would help readers identify the paper's contribution sooner.
The defence pass verdict is confirmed for SK-7.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 13. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-5, written by one simulated referee (software-methods; group G13).
In Methods, Scaled Grid GeoCaps Layer (123), the manuscript reads "**By providing sparse shape hints via a shallow MLP to random cells during 20% of training**, we leverage the spatially anchored nature of the SGG layer to enforce [...]" (line 123).
Finding SW-5 states the concern as follows. The label hints are supplied during training. The reader needs the exact validation and inference behavior of the hint branch to reproduce the pipeline.
The defence pass verdict is confirmed for SW-5.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (practitioner): major concerns: FP-2 (concern 1), FP-5 (concern 2), FP-1 (concern 3), FP-3 (concern 5), FP-4 (concern 8) and FP-6 (concern 9); minor concerns: none; questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-1 (concern 1), SK-5 (concern 5), SK-2 (concern 6), SK-4 (concern 7), SK-6 (concern 8) and SK-3 (concern 9); minor concerns: SK-7 (concern 12); questions for the authors: none.
- A simulated referee (software-methods): major concerns: SW-6 (concern 2), SW-3 (concern 4), SW-2 (concern 5), SW-1 (concern 10) and SW-4 (concern 11); minor concerns: SW-5 (concern 13); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (skeptic) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (software-methods) wrote down 5 criteria; 5 led to a finding.

## Prior work named in findings

- **SK-7** names Scherr et al., On Improving an Already Competitive Segmentation Algorithm, https://doi.org/10.1101/2021.06.26.450019. Its identifier resolved to this work (checked by Crossref).
- **SK-7** names Lux and Matula, Cell Segmentation by Combining Marker-Controlled Watershed and Deep Learning, https://doi.org/10.48550/arXiv.2004.01607. Its identifier resolved to this work (checked by DataCite).
- **FP-2** names Lalit et al., EmbedSeg, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by Crossref).
- **FP-2** names Achard et al., CellSeg3D, https://doi.org/10.7554/elife.99848. Its identity is not confirmed, because the identifier could not be resolved.
