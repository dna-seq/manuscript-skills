# Statistics and design reporting

| Analysis | What is stated | What remains to document |
| --- | --- | --- |
| Four-dataset comparison | Same folds across methods, three runs on different folds, IoU sweep 0.1–0.9 | Independent unit and per-fold membership, grouping by specimen or recording, seed and version, one-to-one matching, image and fold weighting, empty cases, paired variability |
| Figure 2 curves | Standard deviation across images | Distinguish imaging heterogeneity from rerun variance and uncertainty of paired method differences. Repeated cutoffs describe the same masks and are dependent. |
| Relative lead and high-to-low ratio | Threshold-averaged lead and a high-band to low-band score ratio | Order and denominator of relative differences, treatment of zero baselines, repeated-run weighting and unrounded values |
| Optical layer ablation | 0.11% to 1.45% reported gain and an exception for Mouse Skull | Percentage points or relative change, same folds/seeds and hyperparameter search, separate effects of phase and spectral dropout, paired values |
| Grid routing ablation | Combined gain of 15% for Mouse Skull and a stated 0.5% noise margin elsewhere | Underlying scores and comparisons, operational definition of noise, and the isolated contribution of hints, routing and tile-spanning cases |
| Label-set size | Seven volumes and 1,543 zebrafish cells cited twice, six images in availability | Map release and benchmark, indicate the held-out unit and label target |

The draft reports a descriptive benchmark with no formal significance tests. A paired uncertainty measure and transparent per-volume results are more relevant to the claims than treating overlapping crops, cells, thresholds or repeated folds as independent. If the authors choose to make inferential comparisons across all datasets, define the comparisons and their treatment of multiplicity.

The current candidate design constants include EDT target scales and background offset (85), image clipping bounds despite a stated crop/anisotropy rationale (95), the selected Zernike moments and spectral-dropout probability (103, 111), the 20% training-hint schedule and 0.5% noise definition (123), SGD settings and the validation budget (131), and the half-tile stride and darkest-percentile criterion (133). The text gives the hardware motivation for batch size one. Exact values, their origins and the relative sensitivity need to be described for the decisions that could affect the benchmark.

The stated training-data requirement can limit use on novel imaging without annotated validation data. The divisibility and isotropy constraint implies resampling or padding and may affect axial edge accuracy. Threshold-only GPU seeding can alter instance recovery relative to the main workflow. The text itself describes fluctuations for the auxiliary GPU path and ringing for some high-order Zernike terms. Effects of the resampling and annotation burden remain unquantified.
