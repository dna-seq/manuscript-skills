# Supervised segmentation reporting audit

The DOME 2021 items are identified by number from the plugin's 15 October 2026 catalogue (https://doi.org/10.1038/s41592-021-01205-4). This is methodological advice. The scope is the supplied Markdown, with no view of the linked supplement, underlying tables or external files.

| Item | Assessment | Evidence and consequence | When |
|---|---|---|---|
| 1.1 | Partial | Data preprocessing gives “seven labeled image cubes” and “N = 1,543”. Table 1 has only a caption here. Identify specimens and label counts per dataset. | Now |
| 1.2 | Unclear | Evaluation describes folds. The review copy lacks Table 1 rows and the supplement needed to check sizes and distributions. | Now |
| 1.3 | Partial | Training and Inference says “the same folds for validation and testing”. Grouping by biological source and disjointness within each run remain unclear. | Now |
| 1.4 | Partial | Data availability describes “6 annotated images” without a locator, split files or terms for reuse. | Now |
| 2.1 | Present | Design choices explains “shape flexibility and adaptation to different imaging conditions” and the regression and watershed design. | Covered |
| 2.2 | Not applicable | Methods describes images and training targets. It describes no separate model whose predictions are inputs. | Covered |
| 2.3 | Present | Data preprocessing gives “clipped between the 1st and 99.9th percentiles” and names the scaling and crops. | Covered |
| 2.4 | Unclear | Core Architecture and Figure 1 caption give no total parameter count. Supplement unavailable. | Journal |
| 2.5 | Partial | Figure 1 gives “1 color channel in this example”. Specify channels actually used in each arm. | Now |
| 2.6 | Unclear | No learning curves or model size analysis visible in Training and Inference. Supplement unavailable. | Journal |
| 2.7 | Present | Training and Inference reports “up to 120,000 iterations with early stopping”. Give the stopping rule for reuse. | Journal |
| 2.8 | Partial | Training and Inference gives “a learning rate of 1e-4 and a momentum of 0.9”. No unambiguous link to run configurations or checkpoints. | Journal |
| 3.1 | Partial | Adaptive Optical Preprocessing interprets modes as “longitudinal shift, defocus, and primary spherical aberration”. No calibration establishes this interpretation. | Now |
| 3.2 | Present | Methods specifies “mean-squared error loss between predictions and targets” for distance regression. | Covered |
| 3.3 | Unclear | Training and Inference names devices. Timing per volume could not be located without the supplement. | Journal |
| 3.4 | Partial | Code availability names Python and PyTorch and a “non-commercial license”. No version is identified and installation was outside scope. | Journal |
| 4.1 | Partial | Training and Inference specifies “3 times on different folds”. The held-out images and use of validation results need tracing. | Now |
| 4.2 | Partial | Evaluation gives “dividing the number of true positives by the sum of true positives, false positives, and false negatives”. Matching and averaging order are unspecified. | Now |
| 4.3 | Partial | Results names “CellPose-SAM” and “StarDist-3D”. The supplement and Table 3 values are needed for baseline settings and simpler variants. | Now |
| 4.4 | Partial | Figure 2 identifies “one standard deviation across images”. Readers cannot infer uncertainty in paired differences from those bands. | Now |
| 4.5 | Unclear | Data and Code availability give no specific route to evaluation outputs. Repository contents were outside scope. | Journal |
