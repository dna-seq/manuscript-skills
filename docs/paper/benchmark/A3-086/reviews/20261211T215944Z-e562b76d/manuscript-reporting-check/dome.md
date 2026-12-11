# Item audit: DOME 2021

Manuscript: paper.md (sha256 b15ea836dfb85acb), table generated 2026-12-11. The items are paraphrased in our own words; the official checklist is at https://doi.org/10.1038/s41592-021-01205-4 and https://dome-ml.org/guidelines (its licence is recorded as “no open licence found for the defining paper (summaries only)”). When the journal asks for its form, give the authors the answers keyed by the official item numbers (where in the manuscript, a short quote) to transfer; never reproduce the form's text.

Fill one row per item. Reported: present, partial, missing, not applicable, or unclear (material not supplied). Where: the section and a short quote of the sentence that reports it, with the line only in parentheses; for a missing item, where you looked. When to fix: a missing item belongs under "Once you have chosen the journal" in the report, unless its absence shows missing science (an analysis, comparison, correction or method the conclusions need), which belongs under "Fix now".

| What to report | Guideline (item) | Topic | Reported | Where, with a short quote | When to fix | Note |
|---|---|---|---|---|---|---|
| Data source, per-class counts or number of regression values, and prior use of the dataset. | DOME 2021 (item 1.1) | Data: Provenance (requirement) |  |  |  |  |
| Training, validation and test set sizes, and whether and how their distributions differ (plotted). | DOME 2021 (item 1.2) | Data: Data splits (requirement) |  |  |  |  |
| How sets were split and independence enforced (e.g. identity cut-off), versus earlier published datasets. | DOME 2021 (item 1.3) | Data: Redundancy between data splits (requirement) |  |  |  |  |
| Whether data and exact splits are public, where, and under which licence. | DOME 2021 (item 1.4) | Data: Availability of data (requirement) |  |  |  |  |
| Algorithm class, whether it is new, and why chosen over established options. | DOME 2021 (item 2.1) | Optimization: Algorithm (requirement) |  |  |  |  |
| Whether other models' outputs are inputs, which ones, and that their training data stay independent of the test set. | DOME 2021 (item 2.2) | Optimization: Meta-predictions (requirement) |  |  |  |  |
| How inputs were encoded and preprocessed. | DOME 2021 (item 2.3) | Optimization: Data encoding (recommendation) |  |  |  |  |
| Number of model parameters and how it was chosen. | DOME 2021 (item 2.4) | Optimization: Parameters (recommendation) |  |  |  |  |
| Number of input features, any feature selection, and whether selection used training data only. | DOME 2021 (item 2.5) | Optimization: Features (recommendation) |  |  |  |  |
| How over- or underfitting was ruled out given parameter and feature counts versus training size. | DOME 2021 (item 2.6) | Optimization: Fitting (recommendation) |  |  |  |  |
| Overfitting safeguards used, such as early stopping on a validation set. | DOME 2021 (item 2.7) | Optimization: Regularization (requirement) |  |  |  |  |
| Whether hyperparameters, schedules, model files and settings are released, where, and under which licence. | DOME 2021 (item 2.8) | Optimization: Availability of configuration (recommendation) |  |  |  |  |
| Whether the model is a black box or interpretable, with examples if interpretable. | DOME 2021 (item 3.1) | Model: Interpretability (recommendation) |  |  |  |  |
| Whether the model performs classification or regression. | DOME 2021 (item 3.2) | Model: Output (requirement) |  |  |  |  |
| Time for one typical prediction on stated hardware. | DOME 2021 (item 3.3) | Model: Execution time (recommendation) |  |  |  |  |
| Whether source code and a runnable form (executable, web server, container) are released, where, and licence. | DOME 2021 (item 3.4) | Model: Availability of software (requirement) |  |  |  |  |
| How performance was assessed (cross-validation, independent dataset, new experiments). | DOME 2021 (item 4.1) | Evaluation: Evaluation method (requirement) |  |  |  |  |
| Metrics reported and whether the set is representative of the field. | DOME 2021 (item 4.2) | Evaluation: Performance measures (requirement) |  |  |  |  |
| Comparison with public methods on benchmark data and with simpler baselines. | DOME 2021 (item 4.3) | Evaluation: Comparison (requirement) |  |  |  |  |
| Confidence intervals on metrics and statistical support for any superiority claim. | DOME 2021 (item 4.4) | Evaluation: Confidence (recommendation) |  |  |  |  |
| Whether raw evaluation outputs (predictions, statistics code, confusion matrices) are released, where, and licence. | DOME 2021 (item 4.5) | Evaluation: Availability of evaluation (recommendation) |  |  |  |  |
