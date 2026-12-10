# Simulated peer review of Penumbria

**eLife, Tools and Resources, Reviewed Preprint.** The software and methods reviewer, the skeptical reviewer and the microscopy practitioner each recommend **major revision** on the simulation’s four-way scale. The local venue catalogue contained no reviewer form. The tool’s results warrant attention, but the reported margins cannot yet be attributed to the pipeline or applied confidently to a new microscopy workflow.

These are sequential passes by one agent. The fresh Codex referee sessions and defender each failed to access their copied workspaces, including after a retry. The defence found partial answers to seven of fourteen concerns. The available text did not fully settle any of them. The software reviewer used the software and methods questions because the manuscript presents a tool and its benchmark. A larger panel could add dedicated reads of benchmark evidence and the figures when available.

## Part 1 — The referees’ reports

### Editorial desk screen

The manuscript has the usual Introduction, Results, Discussion and Materials and Methods sections, and its 261-word abstract exceeds the general guidance that an abstract “would normally be 150–200 words.” The plugin last read the author policy on 2026-10-15. Current Tools and Resources rules and the review form were outside the blind protocol. [Recorded author guide](https://reviewer.elifesciences.org/author-guide/journal-policies)

### Referee 1 — Software and methods

**Major revision.** The benchmark needs matched validation and transparent fold assignments, and the ablations do not identify which architecture changes contribute to the gains. The defence confirmed that the authors specify common folds, state validation-only postprocessing selection and identify the Mouse Skull gain as a combined change. The remaining issues concern the exact folds, tuning comparability and component attribution.

I see a practical 3D segmentation pipeline that regresses distances and applies seeded watershed. Its results on the tested datasets are promising. In Methods, “we perform tiled inference on validation images and optimize five watershed postprocessing hyperparameters using Optuna” is a sensible way to choose the watershed settings.

**Major concerns**

1. Results says “The baseline methods were trained with their recommended settings (supplementary Material).” I cannot tell from the supplied material whether tuning, resampling, memory constraints and inference settings were comparable across the arms (SW-1).
2. In Scaled Grid GeoCaps Layer, “the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset.” That combined result does not isolate routing or demonstrate that it specifically reduces splits of large objects (SW-2).
3. Training and Inference says “We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against.” I still need the held-out specimens and volumes and a record of when architectural choices were made relative to the test (SW-3).

**Minor concern.** The abstract promises “permitting end-to-end GPU inference.” Methods identifies the GPU variant as auxiliary. Please identify which route yielded the main results and give the resource costs if claiming practical speed (SW-4).

### Referee 2 — Evidence and interpretation

**Major revision.** The Cellpose-SAM mode changes across datasets, the reliability of the gains is unclear, and the biological and optical claims exceed the measured outputs. The defence confirmed that the body discloses the Platy-CBG mode and gives the scoring denominator. Mode selection, matching and pooling remain open.

The authors combine a shape-flexible reconstruction with a native 3D predictor. The Parhyale result is especially helpful because the text gives the tie and notes that “StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements” in Results.

**Major concerns**

1. The abstract says “Penumbria outperforms Cellpose-SAM on all four.” Results identifies zero-shot for Platy-CBG after fine-tuning failed. I want to know whether the operating mode was chosen on validation data and how both versions fared under the same test protocol (SK-1).
2. Evaluation says “MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives.” I can identify the fixed-threshold score from that formula. I cannot reproduce the ranking without the object matching, empty-stack conventions and order of averaging (SK-2).
3. Discussion says the Zernike layer “provides a learnable correction for optical aberrations.” The segmentation ablation and the described synthetic illustration leave open whether the layer recovers a known optical aberration (SK-3).
4. The abstract says “Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization.” Tighter overlap cannot quantify local boundary displacement or validate either downstream readout (SK-4).
5. Figure 2 says “Shaded regions indicate one standard deviation across images.” This describes variation among images. To judge the reliability of the gains, I need paired differences across independent stacks because the thresholds reuse the same masks.(SK-5).

### Referee 3 — Microscopy practitioner

**Major revision.** The zebrafish benchmark needs an identifiable, documented reference, and the broad applicability claim needs a native 3D comparison or narrower wording. The defence confirmed that the Discussion acknowledges the need for training data and tuning. The remaining issue is which compartments were actually evaluated and when the results transfer.

The pipeline addresses practical problems with 3D fluorescence images. In Data preprocessing, “Upsampling factors in z were matched to the nearest integer of the anisotropy factor for each dataset.” I appreciate that the manuscript describes a concrete approach to anisotropic acquisition.

**Major concerns**

1. Data preprocessing describes “our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy.” I could not find a description of volume selection, target compartments, ambiguous boundaries, or label quality control in preprocessing, evaluation or availability (FP-1).
2. The benchmark says “we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].” EmbedSeg is a relevant flexible native 3D alternative and is already cited for two datasets. A matched comparison would address the claim of broad superiority. [EmbedSeg](https://doi.org/10.1016/j.media.2022.102523) (FP-2).
3. Data availability states “6 annotated images of confocal h2bgcamp neurons in zebrafish.” I cannot locate the release or reconcile its six images with the seven benchmark volumes (FP-5).

**Minor concerns**

- Results says “The datasets cover multiple imaging modalities, cell types, and densities.” Label each evaluated compartment and put the per-dataset training scope near the headline claim (FP-3).
- The abstract describes data “on which Penumbria can be easily and quickly trained.” Training and Inference identifies hardware and iterations. A typical total time and memory requirement would tell me if this is realistic for my workstation (FP-4).
