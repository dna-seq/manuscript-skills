# Do the cited sources contain the quoted passages?

This report covers the 46 claims in claims-reviewed.yaml. For each claim it looks for the quoted passage in the source's text, then compares the claim's numbers and direction of effect with the passage. It is a mechanical check: a passage that was found still has to be read to decide whether it supports the claim.

For 3 claims, the quoted passage was found in the source and nothing was flagged. For 1 claim, the passage was found, but it points in a different direction from the claim. For 5 claims, the quoted passage was not found in the source text. For 37 claims, no source text was available, so the check could not run.

The check ran offline, so sources given only as an identifier were read from the local cache. A run with the online lookups fetches their open-access text.

## The quoted passage was not found in the source (claim A15-R30)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “It represents the product of focused research into expressive sequence modeling using recurrent networks and a well-established multi-scale feature extraction via a Unet architecture [[29], [30], [31]].”

It cites reference 30 (https://arxiv.org/abs/2406.04303). The full text was read from arXiv.


No quote was given. Locate the passage that carries the claim and add it.

## The quoted passage was not found in the source (claim A22-R43)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 33): “To stabilize the induced latent representation, we regularize the xLSTM input via localized feature distillation, which is loosely similar to teacher-student feature map distillation proposed by [[43]], except it provides individual shape hints.”

It cites reference 43 (https://arxiv.org/abs/1412.6550). The full text was read from arXiv.


No quote was given. Locate the passage that carries the claim and add it.

## The quoted passage was not found in the source (claim A27-R28)

The manuscript says, under Discussion (paper.md, line 59): “The U-vixLSTM architecture is central to this approach; placing xLSTM blocks at the bottleneck enables the model to capture the global context needed to filter out false positives effectively [[28]].”

It cites reference 28 (https://arxiv.org/abs/2406.16993). The full text was read from arXiv.


No quote was given. Locate the passage that carries the claim and add it.

## The quoted passage was not found in the source (claim A31-R28)

The manuscript says, under Materials and Methods (paper.md, line 83): “Furthermore, we buttress our pipeline with an emerging powerhouse of visual feature extraction: U-VixLSTM [[28]].”

It cites reference 28 (https://arxiv.org/abs/2406.16993). The full text was read from arXiv.


No quote was given. Locate the passage that carries the claim and add it.

## The quoted passage was not found in the source (claim A44-R49)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “It represents the optimal normalization choice because it preserves absolute values (unlike InstanceNorm), does not become unstable at smaller batch sizes (unlike BatchNorm, which is crucial for 3D segmentation), and has smaller memory requirements than GroupNorm [[48], [49]].”

It cites reference 49 (https://arxiv.org/abs/1607.08022). The full text was read from arXiv.


No quote was given. Locate the passage that carries the claim and add it.

## The passage points in a different direction from the claim (claim A30-R14)

The manuscript says, under Materials and Methods (paper.md, line 79): “Our method is most similar to the work carried out by Scherr et al [[20]] and Lux and Matula [[14]].”

It cites reference 14 (https://arxiv.org/abs/2004.01607). The full text was read from arXiv.

The quoted passage was found in the source: “A pair of CNNs predicts for each pixel probabilities of being a marker, and of being a cell mask.”

The claim states no difference or association, but the passage states an association. A word list cannot read every sentence, so read both and decide.

## This claim could not be checked: no source text was available (claim A3-R5)

The manuscript says, under Introduction (paper.md, line 9): “However, this strategy is less feasible in biomedical imaging due to substantial shifts in data domains across microscopy modalities [[5]].”

It cites reference 5 (https://doi.org/10.1148/ryai.220080).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A7-R1)

The manuscript says, under Introduction (paper.md, line 13): “CellPose, for example, predicts flow fields from a heat-diffusion simulation and integrates them to recover cell shapes [[1]].”

It cites reference 1 (https://doi.org/10.1038/s41592-020-01018-x).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A8-R12)

The manuscript says, under Introduction (paper.md, line 13): “EmbedSeg instead learns pixel embeddings that cluster by object identity, with offset vectors and anisotropic bandwidths to handle differences in cell size [[12], [13]].”

It cites reference 12 (https://doi.org/10.1016/j.media.2022.102523).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A8-R13)

The manuscript says, under Introduction (paper.md, line 13): “EmbedSeg instead learns pixel embeddings that cluster by object identity, with offset vectors and anisotropic bandwidths to handle differences in cell size [[12], [13]].”

It cites reference 13 (https://doi.org/10.1109/cvpr.2019.00904).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A10-R21)

The manuscript says, under Introduction (paper.md, line 13): “StarDist-3D represents cells as star-convex polyhedra, densely predicting boundary distances along rays evenly distributed over a reference ellipsoid fitted to the data, with final shapes obtained via non-maximum suppression [[21], [22]].”

It cites reference 21 (https://doi.org/10.1007/978-3-030-00934-2_30).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A10-R22)

The manuscript says, under Introduction (paper.md, line 13): “StarDist-3D represents cells as star-convex polyhedra, densely predicting boundary distances along rays evenly distributed over a reference ellipsoid fitted to the data, with final shapes obtained via non-maximum suppression [[21], [22]].”

It cites reference 22 (https://doi.org/10.1109/WACV45572.2020.9093435).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A13-R26)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 23): “We draw on methods developed by Luc Vincent, using the h-maxima transform for seed detection prior to watershed segmentation [[26], [27]].”

It cites reference 26 (https://doi.org/10.1109/83.217222).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A13-R27)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 23): “We draw on methods developed by Luc Vincent, using the h-maxima transform for seed detection prior to watershed segmentation [[26], [27]].”

It cites reference 27 (https://doi.org/10.1201/9781482277234-12).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A15-R29)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “It represents the product of focused research into expressive sequence modeling using recurrent networks and a well-established multi-scale feature extraction via a Unet architecture [[29], [30], [31]].”

It cites reference 29 (https://doi.org/10.1007/978-3-319-24574-4_28).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A15-R31)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “It represents the product of focused research into expressive sequence modeling using recurrent networks and a well-established multi-scale feature extraction via a Unet architecture [[29], [30], [31]].”

It cites reference 31 (https://doi.org/10.52202/079017-3417).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A16-R32)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “This is part of a broader pattern currently emerging in computer vision, as we see models based on hybrid architectures, such as Segmamba or Segformer, increasingly outperform single-paradigm methods [[32], [33]].”

It cites reference 32 (https://doi.org/10.1007/978-3-031-72111-3_54).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A16-R33)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “This is part of a broader pattern currently emerging in computer vision, as we see models based on hybrid architectures, such as Segmamba or Segformer, increasingly outperform single-paradigm methods [[32], [33]].”

It cites reference 33 (https://doi.org/10.1109/cvprw63382.2024.00503).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A17-R34)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “This is no coincidence, as CNNs and sequential networks tackle different aspects of visual feature extraction, such as texture identification or global coherence, respectively [[34], [35], [36]].”

It cites reference 34.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A17-R35)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “This is no coincidence, as CNNs and sequential networks tackle different aspects of visual feature extraction, such as texture identification or global coherence, respectively [[34], [35], [36]].”

It cites reference 35.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A17-R36)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “This is no coincidence, as CNNs and sequential networks tackle different aspects of visual feature extraction, such as texture identification or global coherence, respectively [[34], [35], [36]].”

It cites reference 36.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A18-R37)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 27): “First, we replace BatchNorm with Filter Response Normalization (FRN) [[37], [38]].”

It cites reference 37.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A18-R38)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 27): “First, we replace BatchNorm with Filter Response Normalization (FRN) [[37], [38]].”

It cites reference 38 (https://doi.org/10.1109/cvpr42600.2020.01125).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A19-R39)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 29): “Its mathematical basis lies in the Zernike polynomials, which form an orthogonal basis on the unit disc (i.e., the microscope lens) [[39], [40]].”

It cites reference 39 (https://doi.org/10.1016/s0031-8914(34)80259-5).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A19-R40)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 29): “Its mathematical basis lies in the Zernike polynomials, which form an orthogonal basis on the unit disc (i.e., the microscope lens) [[39], [40]].”

It cites reference 40.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A20-R41)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 29): “Traditionally defined in 2D, these polynomials can be extended to 3D [[41]].”

It cites reference 41.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A21-R42)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 31): “This borrows the routing mechanism from Hinton’s Capsule Networks [[42]], but transfers it from a semantic context, where capsules establish agreement between object-part relationships, to a geometric one, where agreement is sought between the same spatial location observed at different scales.”

It cites reference 42.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A23-R12)

The manuscript says, under Results, Evaluation on challenging 3D microscopy datasets (paper.md, line 41): “Among these datasets, two were provided by [[12]]: Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG.”

It cites reference 12 (https://doi.org/10.1016/j.media.2022.102523).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A24-R44)

The manuscript says, under Results, Evaluation on challenging 3D microscopy datasets (paper.md, line 41): “Furthermore, we benchmarked our model on the Parhyale-Nuclei-IGFL dataset [[44]] and our own dataset of confocal Zebrafish neurons.”

It cites reference 44 (https://doi.org/10.7554/eLife.19766).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A25-R22)

The manuscript says, under Results, Consistent performance gains across datasets and IoU thresholds (paper.md, line 49): “To evaluate Penumbria, we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].”

It cites reference 22 (https://doi.org/10.1109/WACV45572.2020.9093435).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A25-R24)

The manuscript says, under Results, Consistent performance gains across datasets and IoU thresholds (paper.md, line 49): “To evaluate Penumbria, we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].”

It cites reference 24 (https://doi.org/10.1101/2025.04.28.651001). Only the abstract was read from bioRxiv.

This claim could not be checked. The full-text XML could not be fetched, so only the abstract was read.

Only the abstract was available and no quote was given; read the full text.

## This claim could not be checked: no source text was available (claim A26-R12)

The manuscript says, under Results, Consistent performance gains across datasets and IoU thresholds (paper.md, line 55): “For context, [[12]] benchmarked an earlier Cellpose version on this dataset without the texture-latching failure.”

It cites reference 12 (https://doi.org/10.1016/j.media.2022.102523).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A28-R42)

The manuscript says, under Discussion (paper.md, line 65): “Secondly, we could extend the concept of capsule networks [[42]] from Gestalt-like perceptual hierarchy concordance to a geometric context, where recursively aligning coarse-to-fine grid structures on regularly sampled frequencies improves spatial coherence when regularized by local feature distillation in the form of occasionally injected label hints.”

It cites reference 42.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A29-R38)

The manuscript says, under Discussion (paper.md, line 67): “FRN remains stable during high-memory 3D training with small batch sizes and preserves the brightness cues that EDT regression relies on more effectively than other normalization methods [[38]].”

It cites reference 38 (https://doi.org/10.1109/cvpr42600.2020.01125).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A30-R20)

The manuscript says, under Materials and Methods (paper.md, line 79): “Our method is most similar to the work carried out by Scherr et al [[20]] and Lux and Matula [[14]].”

It cites reference 20 (https://doi.org/10.1101/2021.06.26.450019). Only the abstract was read from bioRxiv.

This claim could not be checked. The full-text XML could not be fetched, so only the abstract was read.

Only the abstract was available and no quote was given; read the full text.

## This claim could not be checked: no source text was available (claim A32-R26)

The manuscript says, under Materials and Methods (paper.md, line 89): “After training is complete, we perform tiled inference on validation images and optimize five watershed postprocessing hyperparameters using Optuna [[45]]: cell prominence (h-value for hdome transform [[26]]), minimum cell confidence, background threshold, preliminary Gaussian smoothing, and simple thresholding.”

It cites reference 26 (https://doi.org/10.1109/83.217222).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A32-R45)

The manuscript says, under Materials and Methods (paper.md, line 89): “After training is complete, we perform tiled inference on validation images and optimize five watershed postprocessing hyperparameters using Optuna [[45]]: cell prominence (h-value for hdome transform [[26]]), minimum cell confidence, background threshold, preliminary Gaussian smoothing, and simple thresholding.”

It cites reference 45 (https://doi.org/10.1145/3292500.3330701).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A33-R27)

The manuscript says, under Materials and Methods (paper.md, line 89): “Then, watershed flooding [[27]] is applied to the inverted heatmap using h-dome-derived seeds and the background threshold to control label propagation.”

It cites reference 27 (https://doi.org/10.1201/9781482277234-12).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A38-R41)

The manuscript says, under Materials and Methods, Adaptive Optical Preprocessing (paper.md, line 99): “To adapt these traditionally 2D series for volumetric data, we apply Fischer decomposition to factorize polynomials on the unit ball into their radial and harmonic components [[41]].”

It cites reference 41.

This claim could not be checked. No source was given for this claim.

## This claim could not be checked: no source text was available (claim A39-R46)

The manuscript says, under Materials and Methods, Adaptive Optical Preprocessing (paper.md, line 111): “The DC component is always preserved to maintain stable global intensity scales, following established regularization techniques [[46], [47]].”

It cites reference 46 (https://doi.org/10.1016/j.neunet.2018.09.009).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A39-R47)

The manuscript says, under Materials and Methods, Adaptive Optical Preprocessing (paper.md, line 111): “The DC component is always preserved to maintain stable global intensity scales, following established regularization techniques [[46], [47]].”

It cites reference 47 (https://doi.org/10.3390/info16060475).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A43-R32)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “Furthermore, it is not confined to Linux-based environments such as Segmamba [[32]], an important consideration given that biologists often work with Windows machines.”

It cites reference 32 (https://doi.org/10.1007/978-3-031-72111-3_54).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A44-R48)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “It represents the optimal normalization choice because it preserves absolute values (unlike InstanceNorm), does not become unstable at smaller batch sizes (unlike BatchNorm, which is crucial for 3D segmentation), and has smaller memory requirements than GroupNorm [[48], [49]].”

It cites reference 48 (https://doi.org/10.1007/978-3-030-01261-8_1).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## The quoted passage was found in the source (claim A12-R14)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 23): “For shape flexibility, we employ a classic combination of heatmap regression followed by seeded watershed flooding [[14]].”

It cites reference 14 (https://arxiv.org/abs/2004.01607). The full text was read from arXiv.

The quoted passage was found in the source: “The method combines the strengths of marker-controlled watershed transformation and a convolutional neural network (CNN).”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A14-R28)

The manuscript says, under Results, Design choices for Penumbria (paper.md, line 25): “Complementing this algorithmic choice is a neural network that remains highly competitive under various signal perturbations: U-vixLSTM [[28]].”

It cites reference 28 (https://arxiv.org/abs/2406.16993). The full text was read from arXiv.

The quoted passage was found in the source: “The volumetric samples of Synapse and ACDC are processed by the 3D version of U-VixLSTM while the 2D version is trained using the samples from ISIC dataset.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A41-R28)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “Penumbria uses U-VixLSTM [[28]] as its core architecture, which features a multi-stage Unet design with VisionLSTM at the bottleneck, combining the strengths of both more local feature extractors (CNNs) and global view modelers (xLSTM).”

It cites reference 28 (https://arxiv.org/abs/2406.16993). The full text was read from arXiv.

The quoted passage was found in the source: “The volumetric samples of Synapse and ACDC are processed by the 3D version of U-VixLSTM while the 2D version is trained using the samples from ISIC dataset.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.
