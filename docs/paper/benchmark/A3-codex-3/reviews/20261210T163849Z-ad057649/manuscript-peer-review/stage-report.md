# Simulated eLife assessment of Penumbria

**Reviewed Preprint, Tools and Resources.** The software methods referee sees a useful imaging resource with incomplete comparative evidence. The skeptical referee sees potential for difficult volumetric data, with limited support for the breadth and mechanisms claimed. The microscopy practitioner sees a potentially useful tool and dataset whose practical advantage still needs demonstration. Each recommends substantial revision on the simulation’s fallback scale (major revision).

The panel was the software methods referee, skeptic and microscopy practitioner, with a defence pass. One agent read the briefs in turn after the fresh sessions failed. The assessments are non-independent.

## Part 1 — Referee reports

The supplied manuscript has the usual main sections in the cached eLife guidance. Its 261-word abstract exceeds the recorded normal 150–200 words. The guidance is advisory, and the current Tools and Resources instructions could not be checked. [eLife editorial process guidance as catalogued on 2026-11-15](https://reviewer.elifesciences.org/author-guide/editorial-process)

### Software methods referee

Penumbria combines a configurable 3D distance-map predictor with watershed instance reconstruction. Its use of common data folds and hard microscopy examples gives the benchmark a practical motivation. The package could be useful, but the available comparison and ablations leave the origins and reproducibility of the advantage uncertain.

**Assessment.** This could be a useful resource for volumetric microscopy. The comparative evidence is incomplete pending a reproducible scoring and baseline protocol and a controlled account of the module gain. The defence recognized the shared folds, score formula, joint intervention and stated hardware, leaving the comparability, assignment, component attribution and timing questions open.

**Strength.** “We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against.” Common assignments make paired comparisons possible (Training and Inference).

- **SW-1.** “The baseline methods were trained with their recommended settings (supplementary Material).” I need the configurations behind this comparison, including how preprocessing, tuning and selection were matched to the proposed method (Results, Consistent performance gains).
- **SW-2.** “MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives.” This describes a fixed-threshold detection score. Define matching and aggregation so the ranking can be reproduced (Results, Evaluation).
- **SW-3.** “the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset.” The reported effect is for the combination. Evidence for the routing mechanism needs a controlled contrast with training hints and simpler fusion (Scaled Grid GeoCaps Layer).
- **SW-4.** “on which Penumbria can be easily and quickly trained.” Give an end-to-end time and peak memory for a representative volume and configuration, or narrow the claim (Abstract).
- **SW-5.** “permitting end-to-end GPU inference.” The methods explain this for the auxiliary seed-detection variant. Put that condition next to the abstract claim and identify the variant used in the benchmark (Abstract and Materials and Methods).
- **SW-6.** “Our method is implemented in Python using PyTorch.” When the benchmark release is ready, name the exact revision and document the chain from input volumes to model outputs and scores (Code availability).

### Skeptical referee

This is a performance study of a native 3D microscopy segmenter. The reported comparisons give a useful starting point for datasets with difficult morphology, but they test narrower operating conditions than the claims imply. The physical and architectural explanations are plausible hypotheses whose support remains limited.

**Assessment.** The tool is potentially useful for difficult volumetric data. The robustness of its comparative ranking and the mechanisms claimed for its optical and routing modules remain insufficiently established. The defence found explicit target-data dependence, shared folds and overlapping tiles, which narrowed the scope, split and large-object concerns.

**Strength.** “Penumbria’s effectiveness depends on the availability of training data, as the morphological postprocessing parameters require tuning.” The paper gives readers an important condition for use (Discussion).

- **SK-1.** “a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy.” The evidence covers four selected, separately fitted benchmarks. Put the narrower scope and need for target labels beside the result (Abstract).
- **SK-2.** “Each algorithm is run 3 times on different folds for each dataset.” Show grouping by specimen and paired differences at the independent evaluation unit, so readers can evaluate leakage protection and variability (Training and Inference).
- **SK-3.** “This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain.” The reported segmentation changes do not demonstrate physical correction. Explain how the phase operation relates to imaging physics or describe it as a learned spectral preprocessing block (Results, Design choices).
- **SK-4.** “This design specifically addresses cases where cells are larger than the image crops fed into the network.” Overlapping tiles and heatmap feathering operate at inference. The text still needs evidence on whether GeoCaps itself helps connect or preserve those cells (Scaled Grid GeoCaps Layer).
- **SK-5.** “Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization.” Whole-instance overlap leaves local surface errors and their downstream consequences unmeasured (Abstract).
- **SK-6.** “Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory.” Document the selected StarDist grid and ray configuration before attributing the accuracy difference to an architectural limit (Discussion).

### Microscopy practitioner

Penumbria tackles a practical need in volumetric microscopy and reports results on heterogeneous and deliberately difficult data. A manually labeled zebrafish benchmark could be a useful community resource. The available evidence does not yet show when the tool is preferable to a suitable existing 3D workflow or what it costs a laboratory to adopt.

**Assessment.** The resource could be useful to microscopy laboratories. Confidence in its practical advantage depends on appropriate native-3D comparisons, a defensible annotated reference and an end-to-end example with measured requirements. The defence found desktop hardware details and a disclosed Cellpose-SAM failure, leaving the practical cost and failure attribution unresolved.

**Strength.** “The datasets cover multiple imaging modalities, cell types, and densities, and include cells with eccentric shapes, anisotropic resolution, and intracellular features such as nuclei, chromatin, and invaginations that can resemble cell boundaries.” These choices reflect recognizable problems in a microscopy laboratory (Results, Evaluation).

- **FP-1.** “on which Penumbria can be easily and quickly trained.” Show a desktop example from a raw stack and masks to instances, including the labels and weights needed and measured requirements (Abstract).
- **FP-2.** “we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].” EmbedSeg is a directly relevant practical alternative on the datasets attributed to it. A matched comparison would support the general accuracy claim (Results, Consistent performance gains). [EmbedSeg](https://doi.org/10.1016/j.media.2022.102523)
- **FP-3.** “We therefore report Cellpose-SAM zero-shot performance.” Show the fine-tuned and zero-shot results with their exact setups before drawing a conclusion about the release (Results, Consistent performance gains).
- **FP-4.** “our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy.” Define the annotation target and the rules for ambiguous and truncated objects so the reference can be interpreted (Data preprocessing).
- **FP-5.** “providing realistic obstacles that reveal performance differences and algorithmic limitations.” Quantifying splits, merges and misses would help readers choose when to use the tool and what to inspect manually (Results, Evaluation).
- **FP-6.** “Penumbria’s effectiveness depends on the availability of training data, as the morphological postprocessing parameters require tuning.” State the labeled-target prerequisite near the headline. If transfer is a use case, give the expected annotation and tuning burden (Discussion).

## Part 2 — What to fix, in order

### Fix now: the science and the evidence

1. **Comparator configurations leave the source of the reported advantage uncertain** (Major) The manuscript reads “The baseline methods were trained with their recommended settings (supplementary Material).”. The software methods referee and practitioner need exact, matched preprocessing and tuning, including the failed fine-tuned and zero-shot Cellpose-SAM runs. The skeptic asks whether the fourfold StarDist-3D downsampling was a property of the tested configuration. Both issues affect the same headline comparison. (SW-1, FP-3, SK-6) Publish the cited comparator settings, held-out rows and selection protocol. Test resolution-matched or tiled StarDist-3D where feasible and limit explanations to tested settings. This choice is yours.
   1. Provide matched comparator configurations, held-out reruns where needed, and both Cellpose-SAM results.
   2. Report the observed results for precisely named configurations and remove general architecture-level attributions.
2. **The evaluation does not establish independent test units or ranking stability** (Major) The manuscript reads “Each algorithm is run 3 times on different folds for each dataset.”. The skeptic credits the shared splits but could not establish how volumes and crops from each specimen were grouped. Figure 2 describes spread across images, which does not establish uncertainty for the between-method differences. (SK-2) Publish specimen-level fold assignments, independent unit counts and paired results. State which data drove configuration selection.
3. **Scope and implementation of the scoring rule need clarification** (Major) The manuscript reads “MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives.”. The software methods referee could recover the fixed-threshold detection score from its formula. How matches, empty volumes, averages and high-to-low ratios enter the ranking remains unclear. (SW-2) Give the matching and aggregation rules, name the score precisely, and provide raw threshold estimates or the scoring script.
4. **The joint intervention does not identify what improves large-object coherence** (Major) The manuscript reads “the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset”. The software methods referee and skeptic identified a gap between the combined score gain and the routing-specific explanation. Overlapping tiles and feathering can affect large-object connectivity independently of local routing. (SW-3, SK-4) Isolate routing from label hints under matched conditions and stratify split errors by object size and tile position, or describe the result as a combined change. This choice is yours.
   1. Run matched component ablations and report large-object and tile-boundary errors.
   2. Credit the score gain to the combined intervention and treat the routing mechanism as a hypothesis.
5. **The optical correction claim exceeds the segmentation ablation** (Major) The manuscript reads “This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain”. The skeptic found that applying a phase mask to a recorded intensity volume and observing a segmentation gain does not establish correction of a known pupil aberration or point spread function. (SK-3) Give the real-valued reconstruction and image-formation model, then validate known aberrations or present a learned spectral preprocessing block. This choice is yours.
   1. Evaluate recovery under known optical aberrations with a documented optical model.
   2. Describe the operation as learned spectral preprocessing and report its observed segmentation effect.
6. **Selected within-dataset benchmarks cannot support general-purpose superiority** (Major) The manuscript reads “a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy”. The skeptic and practitioner found that the results apply to the fitted domains, while the Discussion correctly acknowledges target training data. The abstract does not carry that prerequisite. (SK-1, FP-6) State the two tested comparator families, dataset scope and target-label needs beside the headline result. This choice is yours.
   1. Scope the conclusion to the four datasets, two comparator families and target-data fitting regime.
   2. Demonstrate broader independent generalization and comparison coverage before keeping the broad claim.
7. **A relevant native 3D embedding baseline is missing** (Major) The manuscript reads “we compared it against two established approaches”. The practitioner identified EmbedSeg as a relevant alternative for the two benchmark datasets attributed to it. Its relevance follows from the overlapping task and datasets described in the manuscript. Crossref verified the cited work’s identity. (FP-2) Compare with EmbedSeg under matched conditions or explicitly state that the superiority result is limited to the two tested families. This choice is yours.
   1. Compare against EmbedSeg on the shared datasets with matched splits and metrics.
   2. Limit superiority wording to the explicitly tested methods and settings.
8. **Unclear annotation rules limit interpretation of zebrafish overlap scores** (Major) The manuscript reads “our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy”. The practitioner could not identify the intended reference mask or how annotators handled contact, weak signal and truncation in dense stacks. (FP-4) State whether the mask target is a nucleus or an entire cell, then document annotation, review, ambiguous cases and available quality control.
9. **A microscopy lab cannot estimate the adoption burden** (Major) The manuscript reads “on which Penumbria can be easily and quickly trained.”. The software methods referee and practitioner found that the hardware names do not establish training time, memory, annotation burden or availability of usable weights. (SW-4, FP-1) Give a measured desktop example from labels and input stacks to segmented volumes, or drop the ease and speed language. This choice is yours.
   1. Report a timed desktop training, tuning and inference workflow with memory and annotation requirements.
   2. Remove the claims of ease and speed and document the demonstrated inputs and hardware.
10. **Instance-overlap curves leave practical error types unquantified** (Optional) The manuscript reads “providing realistic obstacles that reveal performance differences and algorithmic limitations.”. The practitioner found a useful description of a comparator false-positive mode. Quantifying the proposed method’s own errors would help readers choose when to use it. (FP-5) Where outputs permit, report missed objects, spurious detections, splits and merges by size, crowding and image condition.

### Then the writing

11. **Qualify the GPU-only path in the abstract** (Major) The manuscript reads “permitting end-to-end GPU inference.”. The software methods referee found that GPU-only inference belongs to the auxiliary thresholding variant. The manuscript’s main text explains the distinction. (SW-5) Name the thresholding variant in the abstract and identify which benchmark values were produced with it.
12. **Boundary applications are prospective** (Major) The manuscript reads “Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization.”. The skeptic found that stringent volume overlap measures agreement under a detection criterion. Surface placement and downstream biological measurements were outside the benchmark. (SK-5) Present membrane dynamics and protein localization as possible applications. Support stronger language with physical-unit surface errors and direct downstream validation.

### Also found, belongs to other checks

- **The manuscript needs a versioned, reproducible benchmark release** (Optional) The manuscript reads “Our method is implemented in Python using PyTorch.”. The software methods referee could identify the repository from the text but could not link the reported results to a particular tag, environment, checkpoint and split manifest. (SW-6) Archive the exact benchmark release and include an example evaluation command with expected outputs. (manuscript-reporting-check takes it.)

### Not checked

- Independent Codex referee and defence sessions: The nested bubblewrap sandbox rejected the app-server socket directory. The coordinator used the briefs and blind defence packet in sequential fallback. It leaves open: Independent convergence and independent defence.
- Benchmark tables, plots, images and Supplementary file 1: Their contents were outside the supplied manuscript copy. It leaves open: Exact comparator setups, error examples, plot uncertainty and supplemental ablations.
- Current eLife reviewer form and Tools and Resources rules: Only the dated plugin catalogue and the stated article type were available within the blind boundary. It leaves open: Exact current assessment language and article-specific submission requirements.
- Executable code, checkpoints and data releases: The supplied project contains the manuscript and configuration. It does not contain these inputs. It leaves open: Actual installation burden, scored configurations, release status and licenses.

## Also found in the integrity audit

The data availability statement says six zebrafish images, while the abstract and methods describe seven volumes. The integrity audit also covers the release locator and the end-stage code archive.

## What this review did not have

The supplied manuscript had captions only. Figure images, table rows, the supplementary PDF, benchmark data and runnable code were unavailable. The comparison settings and performance plots may address some questions that remain open in the text. EmbedSeg’s citation identity was verified in Crossref. The full cited work was unavailable to this run’s source check, so published scores were left out. The topic-only Europe PMC search supplied abstracts to the practitioner. The date of the draft was not stated, so recently indexed studies were treated as context without assuming the authors could have cited them.

Fresh Codex sessions were attempted for all three referees and the defender. Their file commands stopped with “error building bubblewrap command: app-server socket directory must be a user-owned directory with mode 0700.” One agent then read each brief in turn and performed the defence. The results are non-independent. Current eLife reviewer wording and submission rules were unavailable within the blind source boundary. Major revision is an internal simulation label, and the assessments above use qualitative prose.
