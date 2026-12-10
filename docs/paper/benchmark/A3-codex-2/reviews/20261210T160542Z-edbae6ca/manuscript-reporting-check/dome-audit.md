# DOME audit for the supplied manuscript

Item numbers follow the plugin's DOME template. Scope is the supplied version. “Unclear” indicates the linked material was unavailable. The timing follows the evidence needs of the benchmark.

| Item | Status | Evidence, gap and timing |
|---|---|---|
| 1.1 Data provenance | Partial | Evaluation names four datasets and Data preprocessing gives “seven labeled image cubes from zebrafish neurons (N = 1,543)”. Report source release IDs, annotation provenance and the other image and object counts now. |
| 1.2 Data splits | Partial | Training and Inference gives “3 times on different folds for each dataset”. Give training, validation and test counts and distributions now. |
| 1.3 Split independence | Partial | The same held-out folds are stated for all methods. Give specimen grouping and stable assignments now. |
| 1.4 Data availability | Missing | Data availability describes six images without a location or license. Give exact release and split identifiers now. |
| 2.1 Algorithm | Present | Design choices and Core Architecture describe regression with a U-vixLSTM backbone, phase filtering, spatial routing and watershed. |
| 2.2 Meta-predictions | Inapplicable to the core model | Methods describes learned distances from image crops. It mentions training-label hints, not outputs of a fitted model as inputs. Separately report pretraining or test-data overlap for comparator weights now. |
| 2.3 Data encoding | Partial | Data preprocessing describes clipping, normalization and upsampling. Materials and Methods gives the distance target. Record intensity preprocessing per arm and original voxel sizes now. |
| 2.4 Parameter count | Missing | Core Architecture and Figure 1 caption give topology and an example input but no count. Add parameter counts by variant alongside ablations. |
| 2.5 Inputs and feature selection | Partial | The paper describes a single channel in the Figure 1 example and data-dependent sampling in Methods. Record channels by dataset and when phase modes and settings were chosen now. |
| 2.6 Fitting | Partial | Held-out folds and early stopping are mentioned. Give per-fold training/validation behavior or a concise fitting diagnostic alongside the results. |
| 2.7 Regularization | Partial | Methods reports early stopping, spectral dropout and shape hints. Give stopping rule and dropout rate now. |
| 2.8 Configuration availability | Unclear | The repository and supplement are named. Archive exact files and versions before submission. |
| 3.1 Interpretability | Partial | Methods and captions describe modules and a synthetic illustration. Distinguish model outputs and demonstrable physical interpretation now. |
| 3.2 Output | Present | Materials and Methods specifies Euclidean-distance heatmap regression and watershed instance labels. |
| 3.3 Execution time | Missing | Training and Inference identifies A100s and an RTX 4090, without wall time. Time the default route now if retaining the speed claim. |
| 3.4 Software | Partial | Code availability identifies Python, PyTorch, a repository and a general license condition. Add the immutable release and runnable environment before submission. |
| 4.1 Evaluation | Partial | Held-out folds plus the IoU sweep are described. Give fold assignments and separation of test and tuning now. |
| 4.2 Measures | Partial | Results states TP/(TP+FP+FN) and H/L. Specify matching, weights and all averaging steps now. |
| 4.3 Comparison | Partial | StarDist-3D and Cellpose-SAM are named. Give all configurations and the unselected Cellpose mode on Platy-CBG now. |
| 4.4 Confidence | Partial | Figure 2 identifies per-image SD. Show paired differences and dispersion at the independent-volume or specimen level now. |
| 4.5 Evaluation output | Unclear | Code availability lacks an explicit pointer to prediction files, metric scripts and fold-level outputs. Archive them before submission. |
