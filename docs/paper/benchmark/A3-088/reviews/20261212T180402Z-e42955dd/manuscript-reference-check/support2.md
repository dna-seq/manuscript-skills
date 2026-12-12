# Do the cited sources contain the quoted passages?

This report covers the 43 claims in claims.yaml. For each claim it looks for the quoted passage in the source's text, then compares the claim's numbers and direction of effect with the passage. It is a mechanical check: a passage that was found still has to be read to decide whether it supports the claim.

For 4 claims, the quoted passage was found in the source and nothing was flagged. For 1 claim, the passage was found, but it points in a different direction from the claim. For 38 claims, no source text was available, so the check could not run.

## The reading's outcomes

Of the 43 claims read, 1 supported, 4 partly supported, 0 not supported, 38 could not be checked.
These count at the skeptic's stricter outcome, not the reading's: A11 (partly supported, the reading said supported); A22 (partly supported, the reading said supported). Where a passage the skeptic missed settles a claim, record that as the claim's outcome and drop its skeptic_outcome.

The check ran offline, so sources given only as an identifier were read from the local cache. A run with the online lookups fetches their open-access text.

## The passage points in a different direction from the claim (claim A22)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 33): “To stabilize the induced latent representation, we regularize the xLSTM input via localized feature distillation, which is loosely similar to teacher-student feature map distillation proposed by [[43]], except it provides individual shape hints.”

It cites reference 43. The source text was read from the supplied file sources/43.txt.

The quoted passage was found in the source: “using not only the outputs but also the intermediate representations learned by the teacher as hints to improve the training process and final performance of the student.”

The claim states no difference or association, but the passage states an increase. A word list cannot read every sentence, so read both and decide.

## This claim could not be checked: no source text was available (claim A1)

The manuscript says, under Introduction (paper.md, line 9): “Neural networks have helped to address some of these challenges through learned feature extraction and tailor-made training objectives [[1], [2]].”

It cites reference [1]; [2].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A3)

The manuscript says, under Introduction (paper.md, line 9): “However, this strategy is less feasible in biomedical imaging due to substantial shifts in data domains across microscopy modalities [[5]].”

It cites reference [5].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A4)

The manuscript says, under Introduction (paper.md, line 11): “In proposal-based pipelines, candidate regions are identified first, and masks are refined from those proposals, as in R-CNN and Fast R-CNN [[6], [7]].”

It cites reference [6]; [7].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A5)

The manuscript says, under Introduction (paper.md, line 11): “Focal loss [[8]] later addressed the persistent class imbalance between background and foreground pixels, helping drive the development of single-pass detectors such as YOLO [[9]].”

It cites reference [8]; [9].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A6)

The manuscript says, under Introduction (paper.md, line 11): “This chicken-and-egg problem, combined with the sequential evaluation of bounding boxes, limits both parallelization and training efficiency [[10], [11]].”

It cites reference [10]; [11].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A7)

The manuscript says, under Introduction (paper.md, line 13): “CellPose, for example, predicts flow fields from a heat-diffusion simulation and integrates them to recover cell shapes [[1]].”

It cites reference [1].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A8)

The manuscript says, under Introduction (paper.md, line 13): “EmbedSeg instead learns pixel embeddings that cluster by object identity, with offset vectors and anisotropic bandwidths to handle differences in cell size [[12], [13]].”

It cites reference [12]; [13].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A9)

The manuscript says, under Introduction (paper.md, line 13): “Watershed-based methods remain a practical choice for crowded scenes and are routinely applied as post-processing after heatmap regression [[14], [15], [16], [17], [18], [19], [20]].”

It cites reference [14]; [15]; [16]; [17]; [18]; [19]; [20].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A10)

The manuscript says, under Introduction (paper.md, line 13): “StarDist-3D represents cells as star-convex polyhedra, densely predicting boundary distances along rays evenly distributed over a reference ellipsoid fitted to the data, with final shapes obtained via non-maximum suppression [[21], [22]].”

It cites reference [21]; [22].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A12)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 23): “For shape flexibility, we employ a classic combination of heatmap regression followed by seeded watershed flooding [[14]].”

It cites reference [14].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A13)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 23): “We draw on methods developed by Luc Vincent, using the h-maxima transform for seed detection prior to watershed segmentation [[26], [27]].”

It cites reference [26]; [27].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A14)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “Complementing this algorithmic choice is a neural network that remains highly competitive under various signal perturbations: U-vixLSTM [[28]].”

It cites reference [28].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A15)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “It represents the product of focused research into expressive sequence modeling using recurrent networks and a well-established multi-scale feature extraction via a Unet architecture [[29], [30], [31]].”

It cites reference [29]; [30]; [31].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A16)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “This is part of a broader pattern currently emerging in computer vision, as we see models based on hybrid architectures, such as Segmamba or Segformer, increasingly outperform single-paradigm methods [[32], [33]].”

It cites reference [32]; [33].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A17)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “This is no coincidence, as CNNs and sequential networks tackle different aspects of visual feature extraction, such as texture identification or global coherence, respectively [[34], [35], [36]].”

It cites reference [34]; [35]; [36].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A18)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 27): “First, we replace BatchNorm with Filter Response Normalization (FRN) [[37], [38]].”

It cites reference [37]; [38].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A19)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 29): “Its mathematical basis lies in the Zernike polynomials, which form an orthogonal basis on the unit disc (i.e., the microscope lens) [[39], [40]].”

It cites reference [39]; [40].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A20)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 29): “Traditionally defined in 2D, these polynomials can be extended to 3D [[41]].”

It cites reference [41].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A21)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 31): “This borrows the routing mechanism from Hinton’s Capsule Networks [[42]], but transfers it from a semantic context, where capsules establish agreement between object-part relationships, to a geometric one, where agreement is sought between the same spatial location observed at different scales.”

It cites reference [42].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A23)

The manuscript says, under Results, Evaluation on challenging 3D microscopy datasets (paper.md, line 41): “Among these datasets, two were provided by [[12]]: Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG.”

It cites reference [12].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A24)

The manuscript says, under Results, Evaluation on challenging 3D microscopy datasets (paper.md, line 41): “Furthermore, we benchmarked our model on the Parhyale-Nuclei-IGFL dataset [[44]] and our own dataset of confocal Zebrafish neurons.”

It cites reference [44].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A25)

The manuscript says, under Results, Consistent performance gains across datasets and IoU thresholds (paper.md, line 49): “To evaluate Penumbria, we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].”

It cites reference [22]; [24].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A26)

The manuscript says, under Results, Consistent performance gains across datasets and IoU thresholds (paper.md, line 55): “For context, [[12]] benchmarked an earlier Cellpose version on this dataset without the texture-latching failure.”

It cites reference [12].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A28)

The manuscript says, under Discussion (paper.md, line 65): “Secondly, we could extend the concept of capsule networks [[42]] from Gestalt-like perceptual hierarchy concordance to a geometric context, where recursively aligning coarse-to-fine grid structures on regularly sampled frequencies improves spatial coherence when regularized by local feature distillation in the form of occasionally injected label hints.”

It cites reference [42].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A29)

The manuscript says, under Discussion (paper.md, line 67): “FRN remains stable during high-memory 3D training with small batch sizes and preserves the brightness cues that EDT regression relies on more effectively than other normalization methods [[38]].”

It cites reference [38].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A30)

The manuscript says, under Materials and Methods (paper.md, line 79): “Our method is most similar to the work carried out by Scherr et al [[20]] and Lux and Matula [[14]].”

It cites reference [14]; [20].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A31)

The manuscript says, under Materials and Methods (paper.md, line 83): “Furthermore, we buttress our pipeline with an emerging powerhouse of visual feature extraction: U-VixLSTM [[28]].”

It cites reference [28].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A32)

The manuscript says, under Materials and Methods (paper.md, line 89): “After training is complete, we perform tiled inference on validation images and optimize five watershed postprocessing hyperparameters using Optuna [[45]]: cell prominence (h-value for hdome transform [[26]]), minimum cell confidence, background threshold, preliminary Gaussian smoothing, and simple thresholding.”

It cites reference [26]; [45].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A33)

The manuscript says, under Materials and Methods (paper.md, line 89): “Then, watershed flooding [[27]] is applied to the inverted heatmap using h-dome-derived seeds and the background threshold to control label propagation.”

It cites reference [27].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A34)

The manuscript says, under Materials and Methods, Data preprocessing (paper.md, line 95): “We generally follow the preprocessing strategy described in [[12]].”

It cites reference [12].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A35)

The manuscript says, under Materials and Methods, Adaptive Optical Preprocessing (paper.md, line 99): “This layer models optical aberrations using Zernike polynomials [[39], [40]].”

It cites reference [39]; [40].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A36)

The manuscript says, under Materials and Methods, Adaptive Optical Preprocessing (paper.md, line 99): “To adapt these traditionally 2D series for volumetric data, we apply Fischer decomposition to factorize polynomials on the unit ball into their radial and harmonic components [[41]].”

It cites reference [41].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A38)

The manuscript says, under Materials and Methods, Scaled Grid GeoCaps Layer (paper.md, line 119): “Instead of traditional feature aggregation, we adopt the routing mechanism from Capsule Networks [[42]].”

It cites reference [42].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A39)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “Penumbria uses U-VixLSTM [[28]] as its core architecture, which features a multi-stage Unet design with VisionLSTM at the bottleneck, combining the strengths of both more local feature extractors (CNNs) and global view modelers (xLSTM).”

It cites reference [28].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A40)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “The implementation of VisionLSTM for segmentation by [[28]] has so far received modest attention; however, both the results reported in their paper and our own experiments confirm that it consistently yields a measurable improvement across datasets compared to, for instance, vanilla Unet-based approaches or even Segformer3d [[33]].”

It cites reference [28]; [33].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A41)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “Furthermore, it is not confined to Linux-based environments such as Segmamba [[32]], an important consideration given that biologists often work with Windows machines.”

It cites reference [32].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A42)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “It represents the optimal normalization choice because it preserves absolute values (unlike InstanceNorm), does not become unstable at smaller batch sizes (unlike BatchNorm, which is crucial for 3D segmentation), and has smaller memory requirements than GroupNorm [[48], [49]].”

It cites reference [48]; [49].

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A43)

The manuscript says, under Materials and Methods, Training and Inference (paper.md, line 131): “Training proceeds for up to 120,000 iterations with early stopping, and postprocessing parameters are optimized using Optuna [[45]] on the validation images for 300 iterations.”

It cites reference [45].

This claim could not be checked. No source was given for this claim.

## The quoted passage was found in the source (claim A2)

The manuscript says, under Introduction (paper.md, line 9): “In conventional real-world image tasks, a popular approach is to pre-train on large image datasets to learn relevant, reusable features [[3], [4]].”

It cites reference 4. The source text was read from the supplied file sources/4.txt.

The quoted passage was found in the source: “This technique is ubiquitous because of its great advantages in achieving high performance while saving training time, memory, and effort in network design. In this paper, we investigate how to select the best pre-trained model that meets the target domain requirements for image classification tasks. In our study, we refined the output layers and general network parameters to apply the knowledge of eleven image processing models, pre-trained on ImageNet, to five different target domain datasets.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A11)

The manuscript says, under Introduction (paper.md, line 15): “Recently, CellPose has integrated SAM [[23], [24], [25]] to leverage large-scale pretraining.”

It cites reference 24. The source text was read from the supplied file sources/24.txt.

The quoted passage was found in the source: “To obtain a model that generalizes better we adapted the pretrained transformer backbone of a foundation model (SAM) to the Cellpose framework.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A27)

The manuscript says, under Discussion (paper.md, line 59): “The U-vixLSTM architecture is central to this approach; placing xLSTM blocks at the bottleneck enables the model to capture the global context needed to filter out false positives effectively [[28]].”

It cites reference 28. The source text was read from the supplied file sources/28.txt.

The quoted passage was found in the source: “The Vision-xLSTM blocks capture the temporal and global relationships within the patches extracted from the CNN feature maps.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A37)

The manuscript says, under Materials and Methods, Adaptive Optical Preprocessing (paper.md, line 111): “The DC component is always preserved to maintain stable global intensity scales, following established regularization techniques [[46], [47]].”

It cites reference 47. The source text was read from the supplied file sources/47.txt.

The quoted passage was found in the source: “dynamically adjusts dropout rates based on the spectral characteristics of network gradients.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.
