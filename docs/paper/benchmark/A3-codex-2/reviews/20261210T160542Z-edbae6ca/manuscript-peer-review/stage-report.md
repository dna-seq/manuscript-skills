# Simulated peer review of Penumbria

**eLife, Tools and Resources, Reviewed Preprint.** The software and methods reviewer, the skeptical reviewer and the microscopy practitioner each recommend **major revision** on the simulation’s four-way scale. The local venue catalogue contained no reviewer form. The tool’s results warrant attention, but the reported margins cannot yet be attributed to the pipeline or applied confidently to a new microscopy workflow.

These are sequential passes by one agent. The fresh Codex referee sessions and defender each failed to access their copied workspaces, including after a retry. The defence found partial answers to seven of fourteen concerns. The available text did not fully settle any of them. The software reviewer used the software and methods questions because the manuscript presents a tool and its benchmark. A larger panel could add dedicated reads of benchmark evidence and the figures when available.

## Part 1 — The referees’ reports

### Editorial desk screen

The local catalogue records that the abstract “would normally be 150–200 words.” The supplied abstract has 261 words by the plugin’s count. This is general guidance. The current Tools and Resources rules and review form could not be verified under the blind protocol. The usual Introduction, Results, Discussion and Materials and Methods sections are present. The catalogue’s eLife author policy was last read on 2026-10-15. [Recorded author guide](https://reviewer.elifesciences.org/author-guide/journal-policies)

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
5. Figure 2 says “Shaded regions indicate one standard deviation across images.” That is image dispersion. It does not show how consistently the paired differences favor one method across independent stacks, and thresholds are computed on the same masks (SK-5).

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

## Part 2 — What to fix, in order

### Fix now: the science and the evidence

1. **Baseline tuning and inference choices confound the ranking** (Major) The manuscript reads “The baseline methods were trained with their recommended settings (supplementary Material).”. The software and skeptical reviewers found that the available text leaves comparability of tuning, scaling and 3D assembly unclear. The Platy-CBG entry uses zero-shot Cellpose-SAM after fine-tuning failed. (SW-1, SK-1) (SW-1, SK-1) Report exact conditions, both Platy-CBG scores and the rule used to select each setting. This choice is yours.
   1. Compare all relevant modes with matched folds, validation selection and documented compute constraints.
   2. Scope the conclusion to the observed configurations and make the Platy-CBG mode explicit in the abstract.
2. **The benchmark omits a flexible native 3D comparator** (Major) The manuscript reads “we compared it against two established approaches”. The microscopy reviewer identified EmbedSeg as a relevant comparison because it is a native 3D method and a source of two chosen datasets. The study can establish its observed ranking against two named baselines, while broader superiority needs more evidence. (FP-2) (FP-2) Test one relevant flexible native 3D alternative using the same scoring protocol or scope the ranking to the reported baselines. This choice is yours.
   1. Compare EmbedSeg or an equivalent native 3D alternative on matching folds and resource conditions.
   2. Limit the headline to the two tested baselines and their configurations.
3. **Per-image dispersion does not quantify the uncertainty of paired improvements** (Major) The manuscript reads “Shaded regions indicate one standard deviation across images.”. The skeptical reviewer found no paired effect by stack or independently acquired specimen. The same masks contributing at each IoU threshold cannot provide independent repetitions of the comparison. (SK-5) (SK-5) Show the paired differences and independent-unit counts or present the ranking as descriptive. This choice is yours.
   1. Report paired differences by volume and fold with uncertainty based on the independent acquisition unit.
   2. Present the gains as descriptive summaries and qualify claims of consistency.
4. **The Mouse Skull comparison does not isolate routing or the label hints** (Major) The manuscript reads “the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset”. The software reviewer found that the stated gain applies to the combined change. A separate routing effect on large-object splits is still undocumented. (SW-2) (SW-2) Hold the backbone and watershed settings constant and show why the added routing is warranted. This choice is yours.
   1. Isolate routing from label hints and report split errors across object sizes.
   2. Attribute the finding to the combined variant and qualify the mechanism as a hypothesis.
5. **The segmentation ablation does not establish physical aberration correction** (Major) The manuscript reads “provides a learnable correction for optical aberrations”. The skeptical reviewer found that the synthetic illustration and segmentation gains do not verify recovery of known shifts, defocus or PSFs. (SK-3) (SK-3) Test identified aberrations or present the measured outcome as segmentation performance after learned phase filtering. This choice is yours.
   1. Validate optical correction with known aberrations and report its relationship to segmentation scores.
   2. Describe adaptive phase filtering and limit the claim to the benchmarked segmentation gains.
6. **Whole-object overlap does not validate biomedical boundary measurements** (Major) The manuscript reads “Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization.”. The skeptical reviewer found no measurement of local boundary error or downstream performance on the referenced tasks. (SK-4) (SK-4) Link the biological examples to appropriate ground truth or present them as possible uses. This choice is yours.
   1. Measure local boundary displacement and the performance of representative downstream analyses.
   2. Describe membrane dynamics and protein localization as applications that require separate validation.
7. **The reader cannot assess the new ground truth** (Major) The manuscript reads “our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy”. The practitioner found no volume sampling, annotation target, ambiguous-object rules or quality control in the supplied text. The reporting audit identifies the same gaps. (FP-1) (FP-1) Document the sample and label construction, with relevant anatomical, imaging and annotation details.
8. **Users cannot estimate the resource cost of the reported workflow** (Minor) The manuscript reads “on which Penumbria can be easily and quickly trained.”. The software and microscopy reviewers found no wall time or memory peak. Methods distinguishes default and fully GPU inference, and the draft should tie performance to each path. (SW-4, FP-4) (SW-4, FP-4) Identify the default route and specify resources for a representative volume or qualify the practicality claim. This choice is yours.
   1. Time and profile training, validation search and inference for a representative volume on specified hardware.
   2. Limit the discussion to the described hardware and distinguish the default from the GPU-only variant.

### Then the writing

9. **Name the evaluated compartments beside the general-purpose claim** (Minor) The manuscript reads “The datasets cover multiple imaging modalities, cell types, and densities”. The microscopy reviewer found that the Discussion acknowledges the label and tuning requirements. The abstract still leaves the boundary between nuclear segmentation, whole-cell segmentation and use on a new domain unclear. (FP-3) (FP-3) Specify the labeled compartment by dataset and link the headline to separate trained fits on the tested volumes.

### Also found, belongs to other checks

- **Shared folds are stated but specimen and stack membership is unavailable** (Major) The manuscript reads “We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against.”. The software reviewer found that validation-only postprocessing is described. The reporting audit identifies absent split manifests and an unclear independent unit. (SW-3) (SW-3) Supply fold manifests and document which data informed design and model selection. (manuscript-reporting-check takes it.)
- **The scoring formula omits object assignment and averaging rules** (Major) The manuscript reads “MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives.”. The skeptical reviewer and reporting audit identified the published denominator. A reader still needs the matching algorithm, empty-volume handling and averaging order to reproduce the gain. (SK-2) (SK-2) Give the exact procedure and a worked example or scoring script. (manuscript-reporting-check takes it.)
- **The zebrafish release cannot be identified and has conflicting counts** (Major) The manuscript reads “6 annotated images of confocal h2bgcamp neurons in zebrafish.”. The practitioner confirmed the integrity and reporting audits’ observations. Six images are named in the release statement, seven volumes in the benchmark description, and the text gives no data locator. (FP-5) (FP-5) Reconcile the inventories and give a stable, versioned data locator with exact IDs and reuse terms. (manuscript-reporting-check takes it.)

### Not checked

- Figures, tables, supplement and code: The supplied version is caption-only and has no local supplementary material or implementation. It leaves open: Exact figure support, performance estimates and whether missing settings appear in the supplement.
- Independent reading: Codex sessions could not read their workspaces due to the socket-directory permissions error. It leaves open: Independent perspectives on the manuscript and defence.
- Current reviewer form and venue-specific checklist: The blind protocol excluded eLife sites. It leaves open: The exact wording of the publisher’s reviewer form and article-type requirements.

## What this review did not have

The available manuscript includes captions, with no figures or table bodies, supplementary methods or registered benchmark package. The reviewers could not inspect panels, check exact table entries, reproduce models, or confirm settings and citations that depend on the missing source material. The practitioner had a registry-generated topic packet with 36 leads after excluding one publisher record. Crossref resolved EmbedSeg to the named publication. The abstract describes its 3D instance segmentation task. Its performance and exact configurations on the paper’s folds were not established in this review.

The eLife desk check used dated catalogue records because the live venue pages were outside the blind benchmark. All three referee passes and the defence were read by one agent in turn and were not independent. The installed Codex CLI returned successful exit codes while the copied workspaces failed before file access because bubblewrap rejected the app-server socket directory’s ownership or permissions. The same issue persisted with a private runtime directory. The author-facing interpretation relies on the manuscript and the recorded defence rather than on agreement among the passes.
