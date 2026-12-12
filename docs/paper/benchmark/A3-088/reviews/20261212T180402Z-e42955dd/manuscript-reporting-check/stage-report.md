# Reporting and access

Readers need a way to trace each reported gain back to independent test images. Start with a split manifest, matched results and an explanation of how you drew the reference masks. These may already exist in your records.

No EQUATOR guideline in the catalogue covers a software benchmark as such. DOME 2021 applies to supervised model validation (https://doi.org/10.1038/s41592-021-01205-4, catalogue checked 15 October 2026). Diagnostic accuracy standards do not apply because the task is instance segmentation. The accompanying table covers all 21 DOME items.

## What to fix, in order

### Fix now: the science and the evidence

1. **The split description leaves test independence unclear.** (Major) The manuscript reads “We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against.”. Training and Inference could mean the methods share partitions. It does not show whether validation and test images are disjoint within each run, or whether related cubes share a specimen. Three different folds cannot be counted as three separate replications of each test image. List specimen and volume IDs by role and run, including crop origins. Identify which partition selected models, thresholds, modes and baselines and when test images were first scored (DOME 1.2–1.3, 4.1).
2. **Spread across images cannot establish the precision of the gains.** (Major) The manuscript reads “Shaded regions indicate one standard deviation across images.”. Figure 2 defines its bands, but the same image contributes to multiple thresholds and methods. Neither the independent sample size nor the variation in paired differences follows from the bands. Core Architecture also says “significantly reduces false positives” without a test or counts. Show per-volume and per-fold paired differences with specimen counts and relevant uncertainty, including for ablations. If testing was done, identify contrasts and multiplicity handling. Otherwise describe observed magnitudes without inferential language (DOME 4.4).
3. **Readers cannot locate or reconstruct the annotated benchmark.** (Major) The manuscript reads “6 annotated images of confocal h2bgcamp neurons in zebrafish.”. Data availability names six images while Data preprocessing describes seven cubes. No locator or mapping connects these to 1,543 labels. The other datasets are named, but readers need the specific versions and label sets used. Give an access route, reuse terms and a file manifest for all four datasets. Identify exclusions, annotations, split files, voxel sizes, predicted masks and evaluation scripts (DOME 1.1, 1.4, 4.5).
4. **The anatomical target of the hand labels needs a definition.** (Major) The manuscript reads “We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, on which Penumbria can be easily and quickly trained.”. The Abstract and Data preprocessing do not say whether labels trace nuclei, somata or full cells. That distinction changes the interpretation of strict overlap and any expected membrane accuracy. Describe the signal, annotation protocol, handling of touching and truncated objects, and checks on ambiguous boundaries. Identify the source animals and acquisitions behind the cubes (DOME 1.1).
5. **The validation search cannot be repeated from its trial count.** (Major) The manuscript reads “postprocessing parameters are optimized using Optuna [[45]] on the validation images for 300 iterations.”. Training and Inference gives a budget, but a reader cannot recover the objective, search ranges, final settings or stopping decisions. The software versions and seeds for training, augmentation, folds and tuning are also unspecified here. Give a configuration for each run, including baseline preprocessing, channels, resampling, optimization and checkpoint choice. Show how validation choices were frozen for testing (DOME 2.5, 2.7–2.8, 4.3).

### Before submission, once the code is final

6. **The software link does not identify the evaluated release.** (Optional) The manuscript reads “Our method is implemented in Python using PyTorch.”. Code availability gives https://github.com/postnubilaphoebus/Penumbria and describes a licence. The URL can point to different versions over time. Once results are final, cite the matching commit and archive it with dependencies, model files and a small example with expected results (DOME 3.4).

### Not checked

- Repository and supplementary detail: The blind review excluded external repositories and supplied no supplement, table bodies or figure images. Installability, actual file contents and details reported there remain open.
- Journal checklist: The catalogue names an eLife form at https://elife-cdn.s3.amazonaws.com/xpub/guides/eLife_MDAR_checklist.pdf but bundles no items. The current form and its applicability could not be verified.

## Questions for the authors

Which cubes come from the same specimen, and how do released files correspond to the cubes that entered evaluation? Which recorded configurations and checkpoints generated each result?
