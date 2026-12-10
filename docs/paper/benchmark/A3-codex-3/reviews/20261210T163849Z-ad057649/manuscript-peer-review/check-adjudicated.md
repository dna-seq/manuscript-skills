# Finding check: paper.md

This check read 18 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 18 of them quote the manuscript word for word and give every required field, so they go on to the report. The 18 findings that passed fall into 13 groups that share text, a group label or a near-identical concern. Of 3 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for elife: major revision. This could be a useful resource for volumetric microscopy. The comparative evidence is incomplete pending a reproducible scoring and baseline protocol and a controlled account of the module gain. It rests on SW-1, SW-2, SW-3 and SW-4. Of those, adjudication narrowed SW-1, SW-2, SW-3 and SW-4: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for elife: major revision. The tool is potentially useful for difficult volumetric data. The robustness of its comparative ranking and the mechanisms claimed for its optical and routing modules remain insufficiently established. It rests on SK-1, SK-2, SK-3, SK-4 and SK-6. Of those, adjudication narrowed SK-1, SK-2 and SK-4: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for elife: major revision. The resource could be useful to microscopy laboratories. Confidence in its practical advantage depends on appropriate native-3D comparisons, a defensible annotated reference and an end-to-end example with measured requirements. It rests on FP-1, FP-2, FP-3 and FP-4. Of those, adjudication narrowed FP-1 and FP-3: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-1 and FP-6, written by two simulated referees (practitioner and skeptic; group G1).
In Abstract, the manuscript reads "We introduce Penumbria, **a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy** across morphologically distinct cell [...]" (line 5).
In Discussion, the manuscript reads "[...] it is worth noting that **Penumbria’s effectiveness depends on the availability of training data, as the morphological postprocessing parameters require tuning.**" (line 69).
Finding SK-1 states the concern as follows. The abstract still makes a field-wide accuracy and scope claim on four selected, fitted datasets.
The defence pass verdict is confirmed for SK-1 and downgraded for FP-6.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 2. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-4 and FP-1, written by two simulated referees (practitioner and software-methods; group G2).
In Abstract, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
Finding SW-4 states the concern as follows. No reported time or peak memory establishes fast training or inference on either system.
The defence pass verdict is confirmed for SW-4 and FP-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G3).
In Results, Design choices for Penumbria, the manuscript reads "**This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain**, acting as a physical [...]" (line 29).
Finding SK-3 states the concern as follows. A learned phase-only operator on an intensity image and a small score gain do not show that pupil aberrations have been undone. The formulation leaves the point-spread model, inverse transform and treatment of even modes on real volumes unclear.
The defence pass verdict is confirmed for SK-3.
As proposed, it needs new work from the authors, at the cost of new data or experiments.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-2, written by one simulated referee (software-methods; group G4).
In Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SW-2 states the concern as follows. Matching, pooling and empty cases remain unspecified, and the name obscures that this is a fixed-threshold detection score.
The defence pass verdict is confirmed for SW-2.
As proposed, it needs new work from the authors, at the cost of a change of wording.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G5).
In Results, Consistent performance gains across datasets and IoU thresholds, the manuscript reads "To evaluate Penumbria, **we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].**" (line 49).
Finding FP-2 states the concern as follows. EmbedSeg is an immediate practical alternative for the two datasets attributed to it and has a different native volumetric representation from StarDist-3D. Omitting it makes it difficult to tell whether I should switch from a method already validated on these images.
The defence pass verdict is confirmed for FP-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings SW-1, SK-6 and FP-3, written by three simulated referees (practitioner, skeptic and software-methods; group G6).
In Results, Consistent performance gains across datasets and IoU thresholds, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
In Results, Consistent performance gains across datasets and IoU thresholds, the manuscript reads "We therefore report Cellpose-SAM zero-shot performance." (line 55).
In Discussion, the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory." (line 73).
Finding SW-1 states the concern as follows. Matched preprocessing, tuning and selection are not assessable from the supplied text. The supplementary settings might answer some of this concern.
The defence pass verdict is confirmed for SW-1, SK-6 and FP-3.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-4, written by one simulated referee (practitioner; group G7).
In Materials and Methods, Data preprocessing, the manuscript reads "[...] we incorporate **our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy**, which pose particular [...]" (line 95).
Finding FP-4 states the concern as follows. The description does not specify whether outlines follow nuclei or entire cells, or how touching, weakly labeled and border-truncated instances were annotated. Readers cannot judge what high-overlap scoring means when the reference itself is uncertain.
The defence pass verdict is confirmed for FP-4.
As proposed, it needs new work from the authors, at the cost of a change of wording.

### 8. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-3 and SK-4, written by two simulated referees (skeptic and software-methods; group G8).
In Materials and Methods, Scaled Grid GeoCaps Layer, the manuscript reads "**This design specifically addresses cases where cells are larger than the image crops fed into the network**, such as in the Mouse Skull dataset, where the model [...]" (line 121).
In Materials and Methods, Scaled Grid GeoCaps Layer, the manuscript reads "[...] we found that **the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset**, while results for [...]" (line 123).
Finding SW-3 states the concern as follows. The separate evidence required for routing's attributed changes in large-object morphology and split rates is missing.
The defence pass verdict is confirmed for SW-3 and SK-4.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 9. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-2, written by one simulated referee (skeptic; group G9).
In Materials and Methods, Training and Inference, the manuscript reads "Each algorithm is run 3 times on different folds for each dataset." (line 131).
Finding SK-2 states the concern as follows. The grouping of volumes, specimen-level independence and paired variability remain undocumented.
The defence pass verdict is confirmed for SK-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-5, written by one simulated referee (practitioner; group G10).
In Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "[...] textures and imaging artifacts may mimic foreground structures, **providing realistic obstacles that reveal performance differences and algorithmic limitations.**" (line 41).
Finding FP-5 states the concern as follows. Penumbria's own split, merge and miss rates by condition and size remain unquantified.
The defence pass verdict is downgraded for FP-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-5, written by one simulated referee (software-methods; group G11).
In Abstract, the manuscript reads "[...] as a regression problem on distances to cell boundaries, supporting instance reconstruction without shape priors and **permitting end-to-end GPU inference.**" (line 5).
Finding SW-5 states the concern as follows. The abstract lacks the variant qualifier and the benchmark does not identify the runtime and accuracy trade-off in the supplied text.
The defence pass verdict is confirmed for SW-5.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-5, written by one simulated referee (skeptic; group G12).
In Abstract, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
Finding SK-5 states the concern as follows. Whole-instance overlap is no direct measure of local membrane placement. The predominantly nuclear benchmarks cannot establish quantitative localization or dynamic measurements.
The defence pass verdict is confirmed for SK-5.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Before submission, once the code is final

### 13. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-6, written by one simulated referee (software-methods; group G13).
In Code availability, the manuscript reads "Our method is implemented in Python using PyTorch." (line 151).
Finding SW-6 states the concern as follows. The paper gives a repository without a benchmark revision or a manifest that joins test volumes, model checkpoints, postprocessing configurations and evaluation outputs. The published ranking is difficult to trace to a runnable configuration.
The defence pass verdict is confirmed for SW-6.
As proposed, it needs new work from the authors, at the cost of a change of wording.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (practitioner): major concerns: FP-6 (concern 1), FP-1 (concern 2), FP-2 (concern 5), FP-3 (concern 6) and FP-4 (concern 7); minor concerns: FP-5 (concern 10); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-1 (concern 1), SK-3 (concern 3), SK-6 (concern 6), SK-4 (concern 8), SK-2 (concern 9) and SK-5 (concern 12); minor concerns: none; questions for the authors: none.
- A simulated referee (software-methods): major concerns: SW-4 (concern 2), SW-2 (concern 4), SW-1 (concern 6), SW-3 (concern 8) and SW-5 (concern 11); minor concerns: SW-6 (concern 13); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (skeptic) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (software-methods) wrote down 5 criteria; 5 led to a finding.

## Prior work named in findings

- **FP-2** names Lalit, Tomancak and Jug, EmbedSeg: Embedding-based instance segmentation for biomedical microscopy data, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
