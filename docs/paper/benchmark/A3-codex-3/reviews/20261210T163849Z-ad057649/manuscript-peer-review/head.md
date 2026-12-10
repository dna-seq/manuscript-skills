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
