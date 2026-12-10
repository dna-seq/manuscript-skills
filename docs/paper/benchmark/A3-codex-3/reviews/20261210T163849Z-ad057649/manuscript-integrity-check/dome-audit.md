# DOME reporting audit

DOME applies as methodological guidance to supervised microscopy segmentation. The venue catalogue lists an eLife MDAR form but does not establish that it is currently required for Tools and Resources.

| Item | Status | Evidence and action |
|---|---|---|
| 1.1 Data provenance | Partial | Results names four datasets. Data preprocessing says “seven labeled image cubes from zebrafish neurons (N = 1,543).” Give exact image and mask versions, specimens and inclusion criteria. |
| 1.2 Splits | Partial | Training and Inference says “the same folds for validation and testing” across algorithms. Give sizes and per-split distributions at the volume and specimen levels. |
| 1.3 Split independence | Missing | Data preprocessing and Training and Inference give no grouping rule for related volumes, crops or specimens. State how leakage was prevented. |
| 1.4 Data availability | Partial | Data availability describes six images and provides no locator, split files or license. Resolve the count before documenting the archive. |
| 2.1 Algorithm | Present | Design choices for Penumbria describes “heatmap regression followed by seeded watershed flooding” and the U-vixLSTM modifications. |
| 2.2 Meta-predictions | Not applicable | Penumbria learns from intensity volumes and supervised shape hints. The manuscript describes no separate trained model supplying inputs to Penumbria. |
| 2.3 Encoding | Partial | Data preprocessing gives percentile clipping, normalization, axial factors and patch sizes. Give axis conventions and image, mask and output-space interpolation. |
| 2.4 Parameters | Missing | Core Architecture gives no parameter count or reported capacity comparison. Add the count if available. |
| 2.5 Features | Partial | The architecture caption gives “1 color channel in this example.” Specify channels and feature selection by dataset and method. |
| 2.6 Fitting | Partial | Training and Inference holds out folds and reports early stopping. Give the effective specimen count and variation across folds. |
| 2.7 Regularization | Partial | Training and Inference says “with early stopping,” and Adaptive Optical Preprocessing specifies spectral dropout. Give the stopping criterion and dropout rate. |
| 2.8 Configuration | Unclear | Code availability links a repository. The supplement and source tree are outside the supplied materials. Identify the archived configurations and checkpoints in the paper. |
| 3.1 Interpretability | Partial | Adaptive Optical Preprocessing gives physical interpretations for the learned mask. State which interpretations are supported by measurements. |
| 3.2 Output | Present | Materials and Methods specifies Euclidean distance transform regression followed by instance reconstruction. |
| 3.3 Execution time | Missing | Training and Inference lists GPU models, with no measured training, tuning or inference time. |
| 3.4 Software | Partial | Code availability says “under a non-commercial license.” Give the exact license and runnable version. |
| 4.1 Evaluation | Partial | Training and Inference specifies three runs per dataset on different folds. Clarify exact grouping, split roles and model selection. |
| 4.2 Measures | Partial | Results gives the true-positive over union formula and threshold range. Give matching, aggregation and a conventional metric name. |
| 4.3 Comparison | Partial | Results names two comparator families and refers to the missing supplementary settings. Give matched configurations and a plain backbone-plus-watershed reference. |
| 4.4 Confidence | Partial | Figure 2 reports one standard deviation across images. Independent units, paired uncertainty, seeds and variability of the ranking are unreported. |
| 4.5 Evaluation outputs | Missing | Data and Code availability give no retrieval route for raw test predictions and scoring artifacts. Archive the fold manifests, estimates and scripts. |
