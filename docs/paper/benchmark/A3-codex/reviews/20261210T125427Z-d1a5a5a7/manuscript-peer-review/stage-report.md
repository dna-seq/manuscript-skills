# Simulated eLife peer review

All three simulated referees recommend major revision on the panel’s scale. eLife publishes an assessment for a Reviewed Preprint. The plugin did not contain the eLife reviewer form, and this blind run did not retrieve it, so the scale here represents advice to the authors.

The four-dataset comparison and the tie at the reported average on Parhyale give the paper a basis for a useful Tools and Resources contribution. Its clearest result is the performance of the configured pipeline. Fair baseline settings and independent test units need to be auditable before the authors can defend the strongest comparative claims.

The panel used the software and methods, skeptical, and microscopy practitioner briefs. One agent read the briefs in turn and handled the defence pass, so the readings were not independent. Separate Codex sessions could not start in this environment.

## Part 1 — Referee reports

### Editor’s desk screen

The recorded Tools and Resources condition says “relevant code must conform to the Open Source Definition and be deposited in an appropriate public repository”. The paper describes a “non-commercial license” in Code availability (151), which would conflict with the saved condition if the license is as described. The policy notes are dated 15 October 2026. [eLife journal policies](https://reviewer.elifesciences.org/author-guide/journal-policies)

The script counted 261 abstract words. The saved guidance dated 15 November 2026 says “The abstract would normally be 150–200 words.” The manuscript contains the four expected main sections. [eLife editorial process](https://reviewer.elifesciences.org/author-guide/editorial-process)


### Referee 1 — Software and methods

**Major revision.** The main quantitative result depends on comparable baseline configurations and an auditable set of held-out volumes. A matched simple architecture would also make the architectural contribution interpretable.

This work combines three-dimensional distance regression, a revised U-Net backbone and configurable seeded watershed. Evaluating several volumetric datasets using the same nominal folds is valuable. I cannot yet tell which part of the accuracy gain is attributable to the method rather than to configuration or evaluation choices, and the paper needs a reproducible benchmark protocol.

#### Strengths

- The paper identifies the data role and tuning budget for the Penumbria postprocessor. The manuscript says “postprocessing parameters are optimized using Optuna [[45]] on the validation images for 300 iterations.” (Methods, Training and Inference (131)).
- The methods distinguish the acceleration variant from the main seed extraction pipeline. The manuscript says “we treat this GPU-optimized pipeline as an auxiliary result” (Methods (91)).

#### Major concerns

- The manuscript says “We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against.” (Training and Inference (131)). The Methods state that Optuna used validation images and the compared models shared folds. Split membership and independence at the specimen or acquisition level remain unclear. Give the split manifest and grouping, and rerun any comparison where the manifest reveals reuse of test information. (SW-1)
- The manuscript says “The baseline methods were trained with their recommended settings (supplementary Material).” (Results, Consistent performance gains (49)). The study names shared folds and recommended baseline settings. The supplied text cannot establish whether baseline preprocessing and validation tuning support a fair comparison with the heavily tuned proposed pipeline. Provide configurations and comparable tuning and data treatment, and repeat affected comparisons if the protocols differ materially. (SW-2)
- The manuscript says “MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives.” (Results, Evaluation (45)). The plotted standard deviation is across images. The one-to-one matching rule, aggregation order and variability of the paired comparison across test folds remain unclear. Define matching and aggregation and report the paired fold-level scores. (SW-3)
- The manuscript says “We use eight-fold test-time augmentation (TTA) in 3D by rotating the image crop axially and radially and averaging predictions.” (Methods, Training and Inference (133)). The module comparisons address parts of the architecture, but do not establish the performance of a simpler backbone with the same targets, preprocessing and postprocessing. Compare against a matched 3D distance-transform U-Net or attribute the improvement only to the whole configured pipeline. (SW-4)
- The manuscript says “We trained Penumbria with mixed precision on both the MPCDF Raven cluster (A100s) and a local RTX 4090 (GPU memory requirements depend on configuration and dataset)” (Methods, Training and Inference (133)). Training was run on two GPU types. Without time and peak memory for stated inputs and pipeline variants, the speed and resource implications remain unknown. Report wall time and peak memory for both training and full-volume inference, or remove the speed claim. (SW-6)

#### Minor concerns

- The manuscript says “By providing sparse shape hints via a shallow MLP to random cells during 20% of training” (Methods, Scaled Grid GeoCaps Layer (123)). The label hints are supplied during training. The reader needs the exact validation and inference behavior of the hint branch to reproduce the pipeline. Specify the hint branch's inference input or bypass and whether that same path is used for validation. (SW-5)

#### Question for the authors

Which validation and test volumes went into each compared run, and can you share the configurations with the split manifest?

The defence found relevant qualifications in the manuscript and narrowed some premises for this recommendation. The remaining questions still affect it (SW-1, SW-2, SW-4).

### Referee 2 — Evidence and interpretation

**Major revision.** The empirical result is worth retaining, but the physical interpretation, component attribution and comparator-resolution explanation require either targeted controls or substantially narrower conclusions.

The study proposes a flexible three-dimensional instance segmentation pipeline and reports useful comparative results at multiple overlap cutoffs. The result is most persuasive as an evaluation of the configured pipeline across four datasets. The optical and architectural explanations are stronger than the supplied controls, especially when preprocessing or regularization differs between conditions.

#### Strengths

- Reporting a tie and the crossover in overlap cutoffs helps explain where the method may matter. The manuscript says “Penumbria ties StarDist-3D at a mean mAP of 0.443, with complementary profiles” (Results, Consistent performance gains (53)).

#### Major concerns

- The manuscript says “a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy” (Abstract (5)). The Discussion qualifies training dependence. The Abstract should still scope its general-purpose accuracy claim to the tested tasks and configurations. State that the reported models were separately trained and tuned on the evaluated datasets. Add a held-out-domain test only if claiming transfer. (SK-1)
- The manuscript says “provides a learnable correction for optical aberrations” (Discussion (61)). Training against a segmentation objective can select a useful phase perturbation even if it recovers no actual aberration. The physical interpretation requires knowing how a unit-modulus frequency mask can reverse the relevant measured degradation for these images. Use a measured or controlled aberration with a correction reference, describe the real-valued inverse transform and show phase-only versus dropout-only controls, or call the layer learned Fourier preprocessing. (SK-2)
- The manuscript says “the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset” (Methods, Scaled Grid GeoCaps Layer (123)). The reported 15% applies to GeoCaps plus label hints. That leaves the independent contribution of routing and its effect on large-object splits unresolved. Show branch and hint controls and split errors by size, or describe the gain of the combined additions only. (SK-3)
- The manuscript says “replacing BatchNorm with Filter Response Normalization (FRN) was a practical necessity for 3D work.” (Discussion (67)). A single selected training regime cannot establish necessity. The supplied paper does not quantify the comparison with GroupNorm or show whether lower false-positive rates reflect brightness retention. Report matched normalization controls at the same batch size and memory budget, or describe FRN as the chosen implementation. (SK-4)
- The manuscript says “Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory.” (Discussion (73)). The paper presents four-fold downsampling as inherent to StarDist-3D, without showing the ray-count, hardware, crop or tiled-inference alternatives. A different resolution on the largest gain dataset can change strict overlap scores independently of the shape prior. State the configuration and run a practical matched-resolution or tiled StarDist-3D control, or limit attribution to the tested resource and preprocessing settings. (SK-5)
- The manuscript says “more demanding work, such as membrane dynamics and protein localization, where the exact shape of the cell boundary is the primary focus.” (Discussion (69)). High mask overlap does not establish a membrane-local distance error or a reliable protein-localization measurement. The provided labels often represent nuclei. Present these as possible applications or demonstrate a boundary-distance metric and an exemplar downstream measurement on appropriate membrane labels. (SK-6)

#### Minor concerns

- The manuscript says “Our method is most similar to the work carried out by Scherr et al [[20]] and Lux and Matula [[14]].” (Materials and Methods (79)). The Methods distinguishes the closest prior methods. Bringing the concrete distinction into the Introduction would help readers identify the paper's contribution sooner. Move or summarize the existing target, seed-extraction and architecture comparison in the contribution statement. (SK-7)

#### Question for the authors

Which architectural claims would you retain if the evidence supports the combined pipeline only?

The defence found relevant qualifications in the manuscript and narrowed some premises for this recommendation. The remaining questions still affect it (SK-3).

### Referee 3 — Microscopy practitioner

**Major revision.** The current manuscript does not give enough evidence to choose the tool for a new imaging or annotation regime, especially where cell boundaries or large objects matter.

I would use a method that tolerates dense, anisotropic fluorescence volumes and permits custom training. This paper addresses that need with a useful set of benchmark cases and a neuronal annotation resource. I would need clearer label definitions, an applicable 3D comparator, and examples of errors and deployment effort to decide where it would improve my workflow.

#### Strengths

- Accounting for axial sampling is an important practical point in comparing volumetric methods. The manuscript says “Upsampling factors in z were matched to the nearest integer of the anisotropy factor for each dataset” (Methods, Data preprocessing (95)).
- The paper reports a practical fine-tuning failure instead of hiding why a different configuration is shown. The manuscript says “We therefore report Cellpose-SAM zero-shot performance.” (Results, Consistent performance gains (55)).

#### Major concerns

- The manuscript says “The datasets cover multiple imaging modalities, cell types, and densities” (Results, Evaluation (41)). The nuclear datasets and a zebrafish confocal dataset are named, but readers need the labeled structure, specimen unit, voxel spacing and annotation rules to know which data the result applies to. Provide dataset and label definitions and summarize the important strata or conditions in the benchmark. (FP-1)
- The manuscript says “we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].” (Results, Consistent performance gains (49)). For nuclear datasets inherited from EmbedSeg the study would be more informative against EmbedSeg itself or another applicable native 3D microscopy comparator. The comparisons currently tell me how the tool fares against these two configurations, while the Abstract makes a broader superiority claim. Limit the comparison to the named tools or benchmark a competent native 3D nuclear segmentation baseline on the same splits. (FP-2)
- The manuscript says “Cellpose-SAM produced much lower results here when finetuned, with the model latching onto background texture and generating many false positives across multiple configurations.” (Results, Consistent performance gains (55)). The draft reports a plausible texture failure, but the Platynereis result changes to zero-shot after fine-tuning. The evidence cannot distinguish the proposed release-specific behavior from the treatment of the baseline. Report paired zero-shot and fine-tuned results with preprocessing, thresholds and failure cases, and describe the release explanation as a hypothesis unless controlled. (FP-3)
- The manuscript says “it maintains a higher accuracy even as overlap requirements become more stringent (IoU ≥ 0.6).” (Discussion (69)). Averages cannot tell me whether strict-overlap gains come from fewer merges, fewer splits, better z-axis contours or slightly larger masks. For dense neuroimaging, those failure modes change whether the masks can be used without manual corrections. Show representative failure cases and break out merge, split, missed-cell and boundary errors by sample or object stratum, or present the result as an overlap advantage only. (FP-4)
- The manuscript says “on which Penumbria can be easily and quickly trained.” (Abstract (5)). The manuscript acknowledges training and tuning dependence. The ease and time needed to obtain an adequate fit with a new dataset remain unsupported. Report annotation, setup and tuning effort for a documented use case or remove the ease and speed claims. (FP-5)
- The manuscript says “cells are larger than the image crops fed into the network, such as in the Mouse Skull dataset” (Methods, Scaled Grid GeoCaps Layer (121)). The pipeline blends overlapping tile heatmaps and then applies watershed. It remains unclear how well that preserves objects spanning multiple tiles. Measure split or merge errors by object size and tile overlap, or qualify the claim about objects larger than a crop. (FP-6)

#### Question for the authors

What is the exact label target in the new zebrafish data, and what steps would a lab follow to train and validate the model on a new stack?

The defence found relevant qualifications in the manuscript and narrowed some premises for this recommendation. The remaining questions still affect it (FP-1, FP-6).

## Part 2 — What to fix in order

### Fix now: the science and the evidence

1. **Show that the lead survives comparable baseline configurations** (Major) The software referee, skeptic and practitioner point to different ways baseline configuration can change the ranking, especially the zero-shot substitution on Platynereis and four-fold StarDist downsampling. Reported settings and shared folds only partly answer the concern. (SW-2, SK-5, FP-3) Qualify the headline as performance under the stated configurations, or document and run comparable validation-tuned baselines and a resolution sensitivity check where feasible. This choice is yours.
2. **Establish disjoint test units for the paired benchmark** (Major) The software referee notes that shared folds and validation-only tuning are reported, while the independent specimen or acquisition unit and split membership remain unclear. (SW-1) Publish the split manifest first. If it reveals test information entered model selection or tuning, rerun on independent held-out units or narrow the claim to the observed sample. This choice is yours.
3. **Make the overlap score and paired uncertainty reproducible** (Major) The software referee notes that image-level spread does not establish fold-level variability and that the score depends on the matching rule and aggregation order. The integrity audit identified the same issue. (SW-3) Report the implementation, per-volume and per-fold paired values, matching and aggregation, and what the plotted intervals summarize.
4. **Scope the comparison to evaluated tasks and baselines** (Major) The skeptic and practitioner flag the breadth of an accuracy claim supported by selected, largely nuclear datasets and two baseline families. A comparison with EmbedSeg would be informative for datasets it introduced. (SK-1, FP-2) State the evaluated datasets and two baseline families or add a relevant native 3D comparator to defend the broader claim. This choice is yours.
   1. Restrict the accuracy claim to the tools, conditions and datasets tested.
   2. Benchmark a relevant native 3D method such as EmbedSeg using the same splits and evaluation protocol.
5. **Separate architecture gains from inference and postprocessing gains** (Major) The software referee notes that the complete system changes the backbone, inference ensemble and postprocessing together, so its score alone does not establish the need for the more complex backbone. (SW-4) Attribute the gains to the full pipeline or compare a simpler distance-transform U-Net with the same inference and postprocessing budget. This choice is yours.
6. **Isolate GeoCaps routing from label hints and check large-object splits** (Major) The skeptic and practitioner note that a combined gain does not establish the role of routing or error reduction for objects that span tiles. Overlap and feathering give a plausible mechanism to test. (SK-3, FP-6) Describe the combined ablation as such, or compare the matched branch and hint conditions and give size-stratified split rates on tiled volumes. This choice is yours.
7. **Test the physical interpretation of the learned phase filter** (Major) The skeptic notes that training for segmentation and reporting overlap gains leave the optical mechanism untested. The filter also uses spectral dropout during training. (SK-2) Call it learned Fourier preprocessing, or demonstrate correction on known or measured aberrations and include matched phase and dropout comparisons. This choice is yours.
8. **Limit the claimed necessity of Filter Response Normalization** (Major) The skeptic finds no matched normalization comparison to support its asserted necessity, false-positive advantage or brightness mechanism. (SK-4) Describe the chosen normalization or supply matched alternatives at the same batch size and memory budget. This choice is yours.
9. **Connect segmentation results to boundary-dependent use** (Major) The skeptic and practitioner note that strict overlap scores do not reveal which boundary and instance error modes matter for the cited biological uses. (SK-6, FP-4) State the measured overlap advantage and describe the applications as prospective. To retain a demonstrated-use claim, report boundary and split or merge errors and validate a representative biological readout. This choice is yours.
10. **Specify the biological target and image conditions in each dataset** (Major) The practitioner could identify the nuclear datasets and confocal modality but could not extract the annotated target for the zebrafish data or match its acquisition and specimen structure to likely use cases. (FP-1) Give the exact structures annotated, voxel spacing, specimen and volume counts, and annotation procedure, and use those conditions to describe applicability.
11. **Quantify the resources and supervision needed to adopt the tool** (Major) The software referee and practitioner find that hardware names and a tuning budget do not answer how much data, setup time, wall time and memory a new user needs. (SW-6, FP-5) Describe the supported steps and available resources without an ease or speed claim, or report a reproducible representative training and inference run with time, memory and annotation burden. This choice is yours.

### Then the writing

12. **Describe how the shape-hint branch behaves during inference** (Optional) The software referee found the training restriction in the text but could not reconstruct how the validation and inference computation treats the hint input. (SW-5) State which tensors the branch receives during validation and testing, and where the training-only path is disabled or replaced.
13. **Put the difference from prior watershed pipelines in the contribution statement** (Optional) The skeptic found the comparison in Methods. Readers first encounter the contribution in the Introduction. (SK-7) Summarize the difference in regression targets, seeding and feature extraction near the Introduction’s contribution statement, with the supporting comparison in Methods.

### Not checked

- Fresh referee and defender sessions: The nested Codex CLI failed at startup, including retries, because it needed writable state on a read-only filesystem. It leaves open: Independent convergence across readers. All four roles were read sequentially by one agent.
- Figures, tables, supplement and source code: The input contained captions and manuscript text only, and the blind scope excluded opening linked artifacts. It leaves open: Visual and tabular performance, third-party reproduction, and whether the supplement answers some configuration questions.
- Current reviewer form and live policy: The blind benchmark relied on the installed venue catalogue and saved policy notes. It leaves open: Exact current venue instructions and assessment form.

## What this review did not have

The review used captions and the manuscript text. Figure images, table bodies, the referenced supplementary PDF and source data were absent. This limits conclusions about visual performance and leaves open whether the supplement supplies missing baseline or ablation details. The benchmark code was neither inspected nor run under the blind-review source rules.

All three referee starts and retries, and both defender starts, failed with a read-only filesystem error. The same agent used each generated brief sequentially and assessed the anonymized defence packet. The coordinator had already read the paper during the integrity audit. Agreement between these passes carries no independent weight.

The practitioner used a topic search that excluded the manuscript and returned 25 records. EmbedSeg and the two cited watershed precedents were resolved to their named works. The CellSeg3D identifier appeared in the topic search but the identifier check did not resolve it independently. The current eLife reviewer form and policies were outside this blind run.
