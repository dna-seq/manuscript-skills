# DOME item audit
The plugin catalogue was consulted 11 December 2026 (recorded 15 October 2026, https://doi.org/10.1038/s41592-021-01205-4). These are reporting recommendations. The supplement was unavailable. “Later” means during journal preparation.

Item | Assessment | Evidence and remaining question | Timing
---|---|---|---
1.1 | partial | Evaluation names “Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG” and two further sources. Need counts per source. | now
1.2 | partial | Training gives “different folds” without sizes or distributions. | now
1.3 | partial | Training mentions “validation and testing” without specimen separation. | now
1.4 | partial | Data availability describes “6 annotated images” without an access route, split files or terms. | now
2.1 | present | Design motivates “shape flexibility and adaptation to different imaging conditions”. | —
2.2 | not applicable | The described input is microscopy rather than another predictor’s output. | —
2.3 | present | Data preprocessing gives “1st and 99.9th percentiles” and crop sizes. | —
2.4 | unclear | Parameter count absent from Core Architecture, supplement unavailable. | later
2.5 | partial | Figure 1 gives “1 color channel in this example”. Channels per benchmark are unclear. | later
2.6 | partial | Training describes “early stopping” without training and validation trajectories. | now
2.7 | present | Adaptive Optical Preprocessing specifies “Uniform Spectral Dropout” and Training describes early stopping. | —
2.8 | partial | Code availability gives a “non-commercial license” without identifying weights or configurations. | later
3.1 | partial | Design explains “heatmap regression” but gives no example interpreting an individual prediction. | later
3.2 | present | Methods specifies “mean-squared error loss between predictions and targets”. | —
3.3 | unclear | No timing in Training and Inference, supplement unavailable. | later
3.4 | partial | Code availability names “Python using PyTorch” and links the project, runnable distribution unclear. | later
4.1 | partial | Training gives “3 times on different folds” without the assignment. | now
4.2 | partial | Evaluation gives “true positives, false positives, and false negatives” without a matching rule. | now
4.3 | present | Results compares “CellPose-SAM [[24]] and StarDist-3D [[22]]” and Methods describes the simpler baseline. | —
4.4 | partial | Figure 2 reports “one standard deviation across images”, leaving uncertainty of differences unclear. | now
4.5 | missing | Neither availability section locates predicted masks or raw scores. | later
