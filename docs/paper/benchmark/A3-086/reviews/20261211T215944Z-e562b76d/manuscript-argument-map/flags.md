# The argument map's flags

251 nodes, 290 links. Root claims: 18; median depth 4, deepest 7. 74 flags.

| Root | Depth | Evidence |
|---|---|---|
| title | 7 | 39 |
| leading | 6 | 26 |
| distance | 3 | 1 |
| free | 5 | 2 |
| gpu | 4 | 1 |
| arch | 3 | 1 |
| optics | 4 | 6 |
| grid | 4 | 2 |
| wins | 4 | 22 |
| peak | 4 | 16 |
| boundary | 3 | 6 |
| uses | 5 | 11 |
| release | 2 | 3 |
| easy | 0 | 0 |
| advantage | 6 | 32 |
| dense | 5 | 25 |
| relevant | 5 | 11 |
| releaseCount | 2 | 3 |

## causal-from-observation (10)

- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - gpu (Abstract): "permitting end-to-end GPU inference."
  - factors (Data preprocessing): "Upsampling factors in z were matched to the nearest integer of the anisotropy factor for each dataset, for example, 7 for Parhyale and 5 for Platy-CBG."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - uses (Abstract): "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization."
  - curve (Design choices for Penumbria): "Mean average precision as a function of IoU threshold for Penumbria, StarDist-3D, Cellpose-SAM, and zero-shot Cellpose-SAM across all four benchmark datasets."
  - lowStats (Discussion): "high scores at lower IoU thresholds."
  - mouseFlat (Consistent performance gains across datasets and IoU thresholds): "with minimal decline across the 0.1-0.6 IoU range."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - explain (Discussion): "We observe that these performance differences are tied to the underlying architectures of each method."
  - coarse (Consistent performance gains across datasets and IoU thresholds): "Penumbria maintains higher scores at stringent overlap requirements"
  - fishCurve (Consistent performance gains across datasets and IoU thresholds): "Between CellPose and StarDist-3D, the former exhibits higher scores at lower IoU thresholds, while the latter shows higher values at higher IoU thresholds."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - resolution (Discussion): "This loss of resolution explains why StarDist-3D scores tend to drop off at higher IoU thresholds, where precision is key."
  - coarse (Consistent performance gains across datasets and IoU thresholds): "Penumbria maintains higher scores at stringent overlap requirements"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - smooth (Design choices for Penumbria): "Continuous image regression represents a smooth optimization target for neural networks while allowing greyscale morphological operations to facilitate iterativ"
  - factors (Data preprocessing): "Upsampling factors in z were matched to the nearest integer of the anisotropy factor for each dataset, for example, 7 for Parhyale and 5 for Platy-CBG."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - discrete (Discussion): "By framing the segmentation task as a regression of re-scaled Euclidean distance transforms (EDT), we avoided many of the discretization issues found in standar"
  - factors (Data preprocessing): "Upsampling factors in z were matched to the nearest integer of the anisotropy factor for each dataset, for example, 7 for Parhyale and 5 for Platy-CBG."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - sampling (Materials and Methods): "To address this, we designed a dynamic crop sampling scheme that alternates between object-centered crops, random image locations, unusually bright background p"
  - bias (Materials and Methods): "We also employ a specific sampling strategy, as we observe that random sampling without regard to cell density or illumination variability biases the training d"
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - coherent (Discussion): "Secondly, we could extend the concept of capsule networks [[42]] from Gestalt-like perceptual hierarchy concordance to a geometric context, where recursively al"
  - mouseBoost (Scaled Grid GeoCaps Layer): "we found that the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset"
  - others (Scaled Grid GeoCaps Layer): "results for all other datasets remained within a noise margin of 0.5%."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - split (Scaled Grid GeoCaps Layer): "This forced agreement promotes global coherence in the final heatmap output, effectively reducing split errors in large or elongated structures."
  - mouseBoost (Scaled Grid GeoCaps Layer): "we found that the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset"
  - others (Scaled Grid GeoCaps Layer): "results for all other datasets remained within a noise margin of 0.5%."
- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - remedy (Adaptive Optical Preprocessing): "As discussed in the following section, the Scaled GeoCaps (SGG) layer specifically addresses this outlier."
  - mouseBoost (Scaled Grid GeoCaps Layer): "we found that the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset"
  - others (Scaled Grid GeoCaps Layer): "results for all other datasets remained within a noise margin of 0.5%."

## single-support (5)

- Every line of evidence for this root claim passes through correct; if it falls, the claim has none.
  - optics (Abstract): "a Global Zernike Phase Layer, which learns Zernike-parameterized phase corrections in the frequency domain to deal with optical aberrations such as defocus and "
  - correct (Discussion): "the inclusion of a Global Zernike Layer at the input stage provides a learnable correction for optical aberrations"
- Every line of evidence for this root claim passes through coherent; if it falls, the claim has none.
  - grid (Abstract): "a Scaled Geocaps Layer, which samples features at fixed grid locations across multiple spatial scales, routing evidence between them such that a detection is on"
  - coherent (Discussion): "Secondly, we could extend the concept of capsule networks [[42]] from Gestalt-like perceptual hierarchy concordance to a geometric context, where recursively al"
- Every line of evidence for this root claim passes through intro; if it falls, the claim has none.
  - peak (Abstract): "achieving up to a 38% improvement in mean average precision over the second-best method."
  - intro (Introduction): "we consistently outperform Cellpose-SAM and match or exceed StarDist-3D, achieving up to a 38% gain in mean average precision while training entirely from scrat"
- Every line of evidence for this root claim passes through versatile; if it falls, the claim has none.
  - uses (Abstract): "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization."
  - versatile (Discussion): "This makes the tool versatile for both simple counting tasks and more demanding work, such as membrane dynamics and protein localization, where the exact shape "
- Every line of evidence for this root claim passes through versatile; if it falls, the claim has none.
  - relevant (Discussion): "It is thus particularly relevant in areas of biomedicine where training data are available, and high morphological fidelity is critical."
  - versatile (Discussion): "This makes the tool versatile for both simple counting tasks and more demanding work, such as membrane dynamics and protein localization, where the exact shape "

## unsupported (1)

- No path of support leads from this root claim to the paper's own evidence.
  - easy (Abstract): "on which Penumbria can be easily and quickly trained."

## novel-without-search (1)

- A novelty claim with no citation of the closest prior work under it.
  - parFirst (Consistent performance gains across datasets and IoU thresholds): "To our knowledge, this is the first method to match StarDist-3D on Parhyale"

## comparison-one-sided (1)

- The claim compares finetuned Cellpose-SAM, Penumbria, but no evidence under it measured Penumbria.
  - tuning (Consistent performance gains across datasets and IoU thresholds): "Cellpose-SAM produced much lower results here when finetuned, with the model latching onto background texture and generating many false positives across multipl"
  - replicate (Consistent performance gains across datasets and IoU thresholds): "We replicated this failure on multiple machines."
  - texture (Consistent performance gains across datasets and IoU thresholds): "with the model latching onto background texture and generating many false positives across multiple configurations."

## unsupported-intermediate (33)

- This claim carries axial, but nothing in the paper supports it in turn.
  - vit (Discussion): "Additionally, while 2D Cellpose can use Vision Transformers (ViT), the cubic scaling of sequence length in 3D makes a natively higher-dimensional extension comp"
  - axial (Discussion): "While this allows the model to leverage extensive 2D pre-training on diverse datasets, the subsequent integration of these 2D predictions into a 3D volume is fu"
- This claim carries distance, but nothing in the paper supports it in turn.
  - loss (Materials and Methods): "We use mean-squared error loss between predictions and targets."
  - distance (Abstract): "Penumbria formulates segmentation as a regression problem on distances to cell boundaries"
- This claim carries edge, but nothing in the paper supports it in turn.
  - padding (Materials and Methods): "Furthermore, we apply reflective padding to both the training images and their corresponding heatmap labels."
  - edge (Materials and Methods): "This strategy improves segmentation performance near image boundaries."
- This claim carries edge, but nothing in the paper supports it in turn.
  - mask (Materials and Methods): "During training, the loss is computed only for pixels within this region, excluding padded areas."
  - edge (Materials and Methods): "This strategy improves segmentation performance near image boundaries."
- This claim carries sampling, but nothing in the paper supports it in turn.
  - extreme (Materials and Methods): "Unusually bright background patches are identified before training by locating local maxima in the background within a neighborhood of an image crop size, and v"
  - sampling (Materials and Methods): "To address this, we designed a dynamic crop sampling scheme that alternates between object-centered crops, random image locations, unusually bright background p"
- This claim carries suppress, but nothing in the paper supports it in turn.
  - dilation (Materials and Methods): "Cell prominence defines the minimum value required for a cell to survive morphological reconstruction, which involves repeatedly dilating a marker image (create"
  - suppress (Materials and Methods): "This pixel-connectivity-based process eliminates background variations smaller than the prominence threshold while preserving image peaks, since we threshold th"
- This claim carries adaptive, but nothing in the paper supports it in turn.
  - blur (Materials and Methods): "Optional Gaussian smoothing may be applied before this step to improve heatmap cohesion."
  - adaptive (Materials and Methods): "Then, watershed flooding [[27]] is applied to the inverted heatmap using h-dome-derived seeds and the background threshold to control label propagation."
- This claim carries leak, but nothing in the paper supports it in turn.
  - confidence (Materials and Methods): "Finally, we threshold each cell obtained via this pipeline against a confidence threshold c."
  - leak (Materials and Methods): "This eliminates background noise and can prevent cells from “leaking” into other parts of the image."
- This claim carries parallel, but nothing in the paper supports it in turn.
  - alternative (Materials and Methods): "the h-dome transform can be substituted by simple thresholding for seed detection."
  - parallel (Materials and Methods): "This substitution enables a fully end-to-end, GPU-based inference pipeline, leveraging the embarrassingly parallel nature of the rainfall watershed implementati"
- This claim carries arch, context, but nothing in the paper supports it in turn.
  - patch (Core Architecture): "the network generates patch embeddings with various convolutional kernel sizes"
  - arch (Abstract): "A U-Net-based architecture with xLSTM bottleneck blocks and patch embeddings enables multi-scale feature extraction, long-range modeling of spatial context, and"
  - context (Discussion): "The U-vixLSTM architecture is central to this approach; placing xLSTM blocks at the bottleneck enables the model to capture the global context needed to filter "
- This claim carries arch, context, but nothing in the paper supports it in turn.
  - seq (Design choices for Penumbria): "At the bottleneck, the xLSTM processes the heavily compressed feature volume sequentially and bidirectionally, before passing it to the decoder."
  - arch (Abstract): "A U-Net-based architecture with xLSTM bottleneck blocks and patch embeddings enables multi-scale feature extraction, long-range modeling of spatial context, and"
  - context (Discussion): "The U-vixLSTM architecture is central to this approach; placing xLSTM blocks at the bottleneck enables the model to capture the global context needed to filter "
- This claim carries backbone, but nothing in the paper supports it in turn.
  - skip (Core Architecture): "This is combined with lateral UNet-style connections that concatenate the tensors from the previous decoder layer with appropriately shaped features from the en"
  - backbone (Core Architecture): "Penumbria uses U-VixLSTM [[28]] as its core architecture, which features a multi-stage Unet design with VisionLSTM at the bottleneck, combining the strengths of"
- This claim carries optimal, but nothing in the paper supports it in turn.
  - threshold (Design choices for Penumbria): "FRN, by contrast, can normalize feature scales while keeping brightness cues intact and avoiding bias drift via threshold linear units."
  - optimal (Core Architecture): "It represents the optimal normalization choice because it preserves absolute values (unlike InstanceNorm), does not become unstable at smaller batch sizes (unli"
- This claim carries choice, but nothing in the paper supports it in turn.
  - modes (Discussion): "These low-order, primarily rotationally symmetric modes represent consistent distortions, such as defocus and spherical aberration."
  - choice (Adaptive Optical Preprocessing): "We found that optimizing only the coefficients for indices j∈{3,4,12}, representing longitudinal shift, defocus, and primary spherical aberration, produced the "
- This claim carries bank, large, but nothing in the paper supports it in turn.
  - stride (Scaled Grid GeoCaps Layer): "These scales use increasing strides for coarser grid sampling and increasing dilation rates to expand the effective receptive field."
  - bank (Scaled Grid GeoCaps Layer): "To provide the diverse perspectives required for this concordance, we use a bank of parallel convolutions to sample features at fixed grid locations."
  - large (Discussion): "Further ablation experiments demonstrated that this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effecti"
- This claim carries route, but nothing in the paper supports it in turn.
  - fusion (Adaptive Optical Preprocessing): "Subsequently, feature maps are projected to the lowest resolution and fused in a linear layer."
  - route (Adaptive Optical Preprocessing): "Routers iteratively weave small-scale information into coarser visual features."
- This claim carries coherent, grid, but nothing in the paper supports it in turn.
  - agreement (Scaled Grid GeoCaps Layer): "A detection is only confident if evidence remains consistent across multiple scales simultaneously."
  - coherent (Discussion): "Secondly, we could extend the concept of capsule networks [[42]] from Gestalt-like perceptual hierarchy concordance to a geometric context, where recursively al"
  - grid (Abstract): "a Scaled Geocaps Layer, which samples features at fixed grid locations across multiple spatial scales, routing evidence between them such that a detection is on"
- This claim carries hints, but nothing in the paper supports it in turn.
  - imprint (Design choices for Penumbria): "Concretely, this entails occasionally choosing a random cell during a training pass and relaying an “imprint” of its heatmap label directly to the xLSTM."
  - hints (Design choices for Penumbria): "Analogically, this can be thought of as a visual “afterimage” one sees after staring at an object for a long time and closing one’s eyes, driving the xLSTM to o"
- This claim carries hints, but nothing in the paper supports it in turn.
  - hintRate (Scaled Grid GeoCaps Layer): "By providing sparse shape hints via a shallow MLP to random cells during 20% of training, we leverage the spatially anchored nature of the SGG layer to enforce "
  - hints (Design choices for Penumbria): "Analogically, this can be thought of as a visual “afterimage” one sees after staring at an object for a long time and closing one’s eyes, driving the xLSTM to o"
- This claim carries fit, but nothing in the paper supports it in turn.
  - stop (Training and Inference): "Training proceeds for up to 120,000 iterations with early stopping, and postprocessing parameters are optimized using Optuna [[45]] on the validation images for"
  - fit (Training and Inference): "We train the network using the SGD optimizer with a learning rate of 1e-4 and a momentum of 0.9."
- This claim carries tiles, but nothing in the paper supports it in turn.
  - feather (Training and Inference): "Furthermore, we employ Euclidean-distance-weighted feathering to prevent intensity jumps and ensure a seamless transition between tiles."
  - tiles (Training and Inference): "During inference, we use a sliding-window approach with overlapping tiles to mitigate boundary effects."
- This claim carries tiles, but nothing in the paper supports it in turn.
  - step (Training and Inference): "A sliding-window step size of half the predicted cube works best."
  - tiles (Training and Inference): "During inference, we use a sliding-window approach with overlapping tiles to mitigate boundary effects."
- This claim carries tiles, but nothing in the paper supports it in turn.
  - reflect (Training and Inference): "Images are padded to a shape that is divisible by this tiling, using reflective padding to enhance realism."
  - tiles (Training and Inference): "During inference, we use a sliding-window approach with overlapping tiles to mitigate boundary effects."
- This claim carries tune, but nothing in the paper supports it in turn.
  - resize (Training and Inference): "Before performing Optuna tuning on morphological postprocessing parameters for watershed seeding, the predicted heatmaps are resampled to their original resolut"
  - tune (Materials and Methods): "After training is complete, we perform tiled inference on validation images and optimize five watershed postprocessing hyperparameters using Optuna [[45]]: cell"
- This claim carries most, but nothing in the paper supports it in turn.
  - equal (Training and Inference): "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against."
  - most (Consistent performance gains across datasets and IoU thresholds): "Penumbria achieves higher performance metrics than both Cellpose-SAM and StarDist-3D across most datasets (see [Table 2](#tbl2))."
- This claim carries boundary, but nothing in the paper supports it in turn.
  - largeView (Adaptive Optical Preprocessing): "Parhyale and Mouse Skull include an axial view for better inspection."
  - boundary (Abstract): "Penumbria’s strong boundary accuracy"
- This claim carries direct, hints, but nothing in the paper supports it in turn.
  - regular (Design choices for Penumbria): "Here, the SGG layer also introduces recursively aligned multi-scale features sampled at fixed frequencies, which are regularized by a local feature distillation"
  - direct (Design choices for Penumbria): "Crucially, this layer is directly fed to the xLSTM bottleneck alongside the longer Unet encoder path, exploiting the module’s high spatial expressivity."
  - hints (Design choices for Penumbria): "Analogically, this can be thought of as a visual “afterimage” one sees after staring at an object for a long time and closing one’s eyes, driving the xLSTM to o"
- This claim carries fourier, replace, but nothing in the paper supports it in turn.
  - input (Design choices for Penumbria): "The input, an image cube with a sidelength of 128 and 1 color channel in this example, is first passed to the Zernike phase layer that includes spectral dropout"
  - fourier (Adaptive Optical Preprocessing): "Operating in the frequency domain, the layer applies a learned phase mask Φ to the Fourier-transformed input volume:"
  - replace (Design choices for Penumbria): "First, we replace BatchNorm with Filter Response Normalization (FRN) [[37], [38]]."
- This claim carries innovations, but nothing in the paper supports it in turn.
  - diagram (Design choices for Penumbria): "Illustration of the modified U-vixLSTM architecture with Zernike phase layer and Scaled Grid Geocaps (SGG)."
  - innovations (Design choices for Penumbria): "we introduce two novel architectural contributions alongside a key modification."
- This claim carries rescale, but nothing in the paper supports it in turn.
  - crop (Data preprocessing): "We use the following bicubic upsampling factors and image crop sizes for the datasets Parhyale, Platy-CBG, Mouse Skull, and Zebrafish confocal, respectively: [["
  - rescale (Data preprocessing): "We selected our crop sizes and upscaling factors to balance two practical needs: meeting the U-vixLSTM’s 32-pixel divisibility rule and ensuring the accuracy of"
- This claim carries innovations, but nothing in the paper supports it in turn.
  - config (Core Architecture): "We largely retain this architecture but augment it by replacing BatchNorm with Filter Response Normalization (FRN), and adding the Zernike phase layer on top of"
  - innovations (Design choices for Penumbria): "we introduce two novel architectural contributions alongside a key modification."
- This claim carries innovations, but nothing in the paper supports it in turn.
  - oneChange (Discussion): "we introduced one key modification and two architectural innovations."
  - innovations (Design choices for Penumbria): "we introduce two novel architectural contributions alongside a key modification."
- This claim carries distortion, but nothing in the paper supports it in turn.
  - standardize (Design choices for Penumbria): "Secondly, we develop a Global Zernike Layer situated at the input stage to account for optical variability across different microscopes."
  - distortion (Design choices for Penumbria): "This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain, acting as a physical pre-proces"

## citation-only (3)

- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - eccentric (Discussion): "This effect becomes even more pronounced when cells have eccentric or non-convex shapes, as the star-convex assumption no longer holds."
  - radial (Introduction): "StarDist-3D represents cells as star-convex polyhedra, densely predicting boundary distances along rays evenly distributed over a reference ellipsoid fitted to "
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - platform (Core Architecture): "Furthermore, it is not confined to Linux-based environments such as Segmamba [[32]], an important consideration given that biologists often work with Windows ma"
  - linux (Core Architecture): "Linux-based environments such as Segmamba [[32]]"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - drop (Adaptive Optical Preprocessing): "During training, we randomly mask individual frequency components with probability p."
  - dc (Adaptive Optical Preprocessing): "The DC component is always preserved to maintain stable global intensity scales, following established regularization techniques [[46], [47]]."

## discussion-only (1)

- The only evidence for this claim is first stated in the Discussion.
  - noise (Discussion): "higher-order polynomials tend to pick up on stochastic noise"
  - noiseTest (Discussion): "including j=24 can introduce artificial ringing artifacts in the background."

## general-from-one-system (1)

- A general claim whose evidence comes from one system (four 3d benchmark datasets).
  - stable (Adaptive Optical Preprocessing): "The layer also generally stabilizes performance across data folds"
  - zTable (Adaptive Optical Preprocessing): "Evaluation of stability and performance of the Zernike phase layer with moments j∈{3,4,12} compared to the baseline architecture."

## not-shown (9)

- The paper reports this measurement but shows no figure, table or number for it.
  - texture (Consistent performance gains across datasets and IoU thresholds): "with the model latching onto background texture and generating many false positives across multiple configurations."
- The paper reports this measurement but shows no figure, table or number for it.
  - replicate (Consistent performance gains across datasets and IoU thresholds): "We replicated this failure on multiple machines."
- The paper reports this measurement but shows no figure, table or number for it.
  - bias (Materials and Methods): "We also employ a specific sampling strategy, as we observe that random sampling without regard to cell density or illumination variability biases the training d"
- The paper reports this measurement but shows no figure, table or number for it.
  - ablateSeed (Materials and Methods): "a comprehensive ablation study comparing performance with and without morphological reconstruction is provided in the Supplementary Material."
- The paper reports this measurement but shows no figure, table or number for it.
  - internal (Core Architecture): "our own experiments confirm that it consistently yields a measurable improvement across datasets compared to, for instance, vanilla Unet-based approaches or eve"
- The paper reports this measurement but shows no figure, table or number for it.
  - frnObs (Core Architecture): "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence."
- The paper reports this measurement but shows no figure, table or number for it.
  - hardware (Training and Inference): "We trained Penumbria with mixed precision on both the MPCDF Raven cluster (A100s) and a local RTX 4090"
- The paper reports this measurement but shows no figure, table or number for it.
  - noiseTest (Discussion): "including j=24 can introduce artificial ringing artifacts in the background."
- The paper reports this measurement but shows no figure, table or number for it.
  - optimalTest (Adaptive Optical Preprocessing): "We found that optimizing only the coefficients for indices j∈{3,4,12}, representing longitudinal shift, defocus, and primary spherical aberration, produced the "

## unanswered-attack (2)

- The paper states this against the claim and does not answer it: noTable (Scaled Grid GeoCaps Layer): "While we do not provide a formal improvement table for this tuning".
  - large (Discussion): "Further ablation experiments demonstrated that this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effecti"
  - noTable (Scaled Grid GeoCaps Layer): "While we do not provide a formal improvement table for this tuning"
- The paper states this against the claim and does not answer it: noTable (Scaled Grid GeoCaps Layer): "While we do not provide a formal improvement table for this tuning".
  - remedy (Adaptive Optical Preprocessing): "As discussed in the following section, the Scaled GeoCaps (SGG) layer specifically addresses this outlier."
  - noTable (Scaled Grid GeoCaps Layer): "While we do not provide a formal improvement table for this tuning"

## conflicting-quantity (2)

- 'evaluated iou range' is given as 0.1 and 0.9 IoU (metrics) and as 0.1 - 0.9 IoU (metricRange), which differ by more than rounding.
  - metricRange (Consistent performance gains across datasets and IoU thresholds): "Mean average precision (TP / (TP+FP+FN)) over IoU-thresholds 0.1 - 0.9 for Penumbria, StarDist-3D, and Cellpose-SAM."
  - metrics (Evaluation on challenging 3D microscopy datasets): "Performance was measured using mean average precision (MaP) at intersection-over-union (IoU) thresholds between 0.1 and 0.9, and the standard deviation was calc"
- 'annotated zebrafish volumes' is given as seven volumes (data, volumes, releaseCount) and as 6 volumes (available), which differ by more than rounding.
  - available (Data availability): "6 annotated images of confocal h2bgcamp neurons in zebrafish."
  - data (Data preprocessing): "our own dataset of seven labeled image cubes"
  - releaseCount (Abstract): "a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes"
  - volumes (Data preprocessing): "seven labeled image cubes from zebrafish neurons"

## unlinked (5)

- The paper states this but the map ties it to no claim.
  - importance (Abstract): "Quantitative analysis of three-dimensional cellular architecture is fundamental to understanding tissue organization, disease progression, and drug response."
- The paper states this but the map ties it to no claim.
  - manual (Introduction): "Object detection and segmentation can accelerate data throughput and reduce the error-prone, laborious task of manual image labeling, particularly for instance "
- The paper states this but the map ties it to no claim.
  - focal (Introduction): "Focal loss [[8]] later addressed the persistent class imbalance between background and foreground pixels, helping drive the development of single-pass detectors"
- The paper states this but the map ties it to no claim.
  - validation (Materials and Methods): "For validation, however, we retain object-centered crops to compute the loss, as this approach is efficient and performs reliably in practice, without requiring"
- The paper states this but the map ties it to no claim.
  - clip (Data preprocessing): "All large images from which object crops are sampled are clipped between the 1st and 99.9th percentiles, then normalized to the [0, 1] range."
