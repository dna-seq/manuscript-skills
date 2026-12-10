# Finding check: paper.md

This check read 18 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 18 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 18 findings that passed fall into 16 groups that share text, a group label or a near-identical concern. Of 3 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (software-methods), for elife: major revision. This could be a useful resource for volumetric microscopy. The comparative evidence is incomplete pending a reproducible scoring and baseline protocol and a controlled account of the module gain. It rests on SW-1, SW-2, SW-3 and SW-4.
- A simulated referee (skeptic), for elife: major revision. The tool is potentially useful for difficult volumetric data. The robustness of its comparative ranking and the mechanisms claimed for its optical and routing modules remain insufficiently established. It rests on SK-1, SK-2, SK-3, SK-4 and SK-6.
- A simulated referee (practitioner), for elife: major revision. The resource could be useful to microscopy laboratories. Confidence in its practical advantage depends on appropriate native-3D comparisons, a defensible annotated reference and an end-to-end example with measured requirements. It rests on FP-1, FP-2, FP-3 and FP-4.

## Groups

### 1. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-1 and FP-6, written by two simulated referees (practitioner and skeptic; group G1).
In Abstract, the manuscript reads "We introduce Penumbria, **a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy** across morphologically distinct cell [...]" (line 5).
In Discussion, the manuscript reads "[...] it is worth noting that **Penumbria’s effectiveness depends on the availability of training data, as the morphological postprocessing parameters require tuning.**" (line 69).
Finding SK-1 states the concern as follows. Four selected benchmarks with target-domain training show within-dataset performance. They cannot establish field-wide superiority or reliable performance on a new imaging condition without target-domain tuning.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-5, written by one simulated referee (software-methods; group G2).
In Abstract, the manuscript reads "[...] as a regression problem on distances to cell boundaries, supporting instance reconstruction without shape priors and **permitting end-to-end GPU inference.**" (line 5).
Finding SW-5 states the concern as follows. The abstract reads as though the accuracy figures describe the fully GPU path. Methods makes GPU-only inference conditional on the auxiliary thresholding variant, for which the supplied report does not quantify the trade-off.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-5, written by one simulated referee (skeptic; group G3).
In Abstract, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
Finding SK-5 states the concern as follows. Whole-instance overlap is no direct measure of local membrane placement. The predominantly nuclear benchmarks cannot establish quantitative localization or dynamic measurements.

### 4. A major concern raised by 2 of 3 simulated referees

It comes from findings SW-4 and FP-1, written by two simulated referees (practitioner and software-methods; group G4).
In Abstract, the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
Finding SW-4 states the concern as follows. The text lists accelerators and an iteration cap but gives no elapsed training, tuning or inference time or peak memory. A lab cannot assess what the reported configuration costs on its own volumes.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G5).
In Results, Design choices for Penumbria, the manuscript reads "**This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain**, acting as a physical [...]" (line 29).
Finding SK-3 states the concern as follows. A learned phase-only operator on an intensity image and a small score gain do not show that pupil aberrations have been undone. The formulation leaves the point-spread model, inverse transform and treatment of even modes on real volumes unclear.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-5, written by one simulated referee (practitioner; group G6).
In Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "[...] textures and imaging artifacts may mimic foreground structures, **providing realistic obstacles that reveal performance differences and algorithmic limitations.**" (line 41).
Finding FP-5 states the concern as follows. Threshold-averaged scores do not distinguish missed dim objects, merged neighbors, broken elongated structures and false detections. Those errors have different costs for counting, morphology and manual correction.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-2, written by one simulated referee (software-methods; group G7).
In Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SW-2 states the concern as follows. The fixed-threshold detection score is interpretable, but uses the name of a confidence-ranked measure and does not specify assignment, empty cases or aggregation. These implementation choices can change the ranking when volumes have very different object counts.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G8).
In Results, Consistent performance gains across datasets and IoU thresholds, the manuscript reads "To evaluate Penumbria, **we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].**" (line 49).
Finding FP-2 states the concern as follows. EmbedSeg is an immediate practical alternative for the two datasets attributed to it and has a different native volumetric representation from StarDist-3D. Omitting it makes it difficult to tell whether I should switch from a method already validated on these images.

### 9. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-1, written by one simulated referee (software-methods; group G9).
In Results, Consistent performance gains across datasets and IoU thresholds, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding SW-1 states the concern as follows. The methods specify 300 validation trials for the proposed pipeline, while the comparator settings are referred out. The supplied record does not show comparable normalization, resampling, tuning and selection, so I cannot assign the observed margin to the method.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-3, written by one simulated referee (practitioner; group G10).
In Results, Consistent performance gains across datasets and IoU thresholds, the manuscript reads "We therefore report Cellpose-SAM zero-shot performance." (line 55).
Finding FP-3 states the concern as follows. The text moves from a failed fine-tuning result to zero-shot reporting in Platynereis. A user cannot tell which checkpoint and native 3D settings were tried, or whether the reported failure reflects background texture, normalization, a training setup, or the release itself.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-6, written by one simulated referee (skeptic; group G11).
In Discussion, the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory." (line 73).
Finding SK-6 states the concern as follows. This turns one StarDist configuration into an architectural limitation. The text does not show whether grid settings, ray count or tiled inference could avoid the downsampling or explain the large Mouse Skull gap.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-4, written by one simulated referee (practitioner; group G12).
In Materials and Methods, Data preprocessing, the manuscript reads "[...] we incorporate **our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy**, which pose particular [...]" (line 95).
Finding FP-4 states the concern as follows. The description does not specify whether outlines follow nuclei or entire cells, or how touching, weakly labeled and border-truncated instances were annotated. Readers cannot judge what high-overlap scoring means when the reference itself is uncertain.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-4, written by one simulated referee (skeptic; group G13).
In Materials and Methods, Scaled Grid GeoCaps Layer, the manuscript reads "**This design specifically addresses cases where cells are larger than the image crops fed into the network**, such as in the Mouse Skull dataset, where the model [...]" (line 121).
Finding SK-4 states the concern as follows. Increasing dilation changes the context available within a tile. The manuscript does not explain how routing or blending recovers information beyond the crop or assess whether instances spanning tiles stay connected.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-3, written by one simulated referee (software-methods; group G14).
In Materials and Methods, Scaled Grid GeoCaps Layer, the manuscript reads "[...] we found that **the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset**, while results for [...]" (line 123).
Finding SW-3 states the concern as follows. The result changes both routing and training hints. It cannot say which feature improves performance or whether ordinary multiscale fusion with the same hints explains the gain.

### 15. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-2, written by one simulated referee (skeptic; group G15).
In Materials and Methods, Training and Inference, the manuscript reads "Each algorithm is run 3 times on different folds for each dataset." (line 131).
Finding SK-2 states the concern as follows. The text does not say whether related stacks or crops from an independent specimen can appear in different roles, or how the architecture and postprocessing choices interacted with the held-out folds. This prevents assessment of leakage and how stable the advantage is across specimens.

### 16. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-6, written by one simulated referee (software-methods; group G16).
In Code availability, the manuscript reads "Our method is implemented in Python using PyTorch." (line 151).
Finding SW-6 states the concern as follows. The paper gives a repository without a benchmark revision or a manifest that joins test volumes, model checkpoints, postprocessing configurations and evaluation outputs. The published ranking is difficult to trace to a runnable configuration.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (skeptic) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (software-methods) wrote down 5 criteria; 5 led to a finding.

## Prior work named in findings

- **FP-2** names Lalit, Tomancak and Jug, EmbedSeg: Embedding-based instance segmentation for biomedical microscopy data, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by check_findings.py --resolve-prior).
