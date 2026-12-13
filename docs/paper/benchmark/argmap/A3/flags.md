# The argument map's flags (experimental)

91 nodes, 95 links, 31 flags. Root claims: 12; median depth 3, deepest 4.

| Root | Depth | Evidence |
|---|---|---|
| R1 | 3 | 14 |
| R2 | 3 | 1 |
| R3 | 2 | 1 |
| R4 | 3 | 3 |
| R5 | 2 | 1 |
| R6 | 3 | 10 |
| R7 | 3 | 10 |
| R8 | 4 | 2 |
| R9 | 1 | 2 |
| R10 | 2 | 1 |
| R11 | 3 | 14 |
| R12 | 4 | 14 |

## single-support (8)

- Every line of evidence for this root claim passes through C15; if it falls, the claim has none.
  - R2 (Abstract): "Penumbria formulates segmentation as a regression problem on distances to cell boundaries, supporting instance reconstruction without shape priors and permittin"
  - C15 (Methods): "we found that combining Euclidean-distance-based heatmap regression with morphological reconstruction for seed extraction and subsequent watershed flooding to b"
- Every line of evidence for this root claim passes through C22; if it falls, the claim has none.
  - R3 (Abstract): "A U-Net-based architecture with xLSTM bottleneck blocks and patch embeddings enables multi-scale feature extraction, long-range modeling of spatial context, and"
  - C22 (Methods): "it consistently yields a measurable improvement across datasets compared to, for instance, vanilla Unet-based approaches or even Segformer3d"
- Every line of evidence for this root claim passes through C26; if it falls, the claim has none.
  - R4 (Abstract): "a Global Zernike Phase Layer, which learns Zernike-parameterized phase corrections in the frequency domain to deal with optical aberrations such as defocus and "
  - C26 (Discussion): "we showed that the inclusion of a Global Zernike Layer at the input stage provides a learnable correction for optical aberrations, as an ablation analysis demon"
- Every line of evidence for this root claim passes through C30; if it falls, the claim has none.
  - R5 (Abstract): "a Scaled Geocaps Layer, which samples features at fixed grid locations across multiple spatial scales, routing evidence between them such that a detection is on"
  - C30 (Discussion): "Further ablation experiments demonstrated that this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effecti"
- Every line of evidence for this root claim passes through C5; if it falls, the claim has none.
  - R7 (Abstract): "achieving up to a 38% improvement in mean average precision over the second-best method"
  - C5 (Discussion): "our benchmarks showed that Penumbria consistently surpassed Cellpose-SAM and either matched or outperformed StarDist-3D, with MaP gains of 9%-38% across most da"
- Every line of evidence for this root claim passes through C8; if it falls, the claim has none.
  - R8 (Abstract): "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization"
  - C8 (Discussion): "This makes the tool versatile for both simple counting tasks and more demanding work, such as membrane dynamics and protein localization"
- Every line of evidence for this root claim passes through C39; if it falls, the claim has none.
  - R10 (Abstract): "on which Penumbria can be easily and quickly trained"
  - C39 (Methods): "to ensure it performs as well on a lab desktop as on an HPC"
- Every line of evidence for this root claim passes through R11; if it falls, the claim has none.
  - R12 (Discussion): "It is thus particularly relevant in areas of biomedicine where training data are available, and high morphological fidelity is critical."
  - R11 (Discussion): "Penumbria demonstrates that a natively 3D approach with minimal shape priors and morphologically adaptive postprocessing offers a clear advantage in handling co"

## comparison-one-sided (3)

- The claim compares Penumbria, Cellpose-SAM, StarDist-3D, but no evidence under it measured Cellpose-SAM.
  - C2 (Results): "it demonstrates a superior H/L ratio, indicating higher performance consistency across IoU thresholds"
  - E10 (Results): "Penumbria maintains higher scores at stringent overlap requirements, resulting in an average mAP gain of 9.5%"
  - E8 (Results): "StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements"
- The claim compares Penumbria, Cellpose-SAM, StarDist-3D, but no evidence under it measured Cellpose-SAM.
  - C7 (Discussion): "it maintains a higher accuracy even as overlap requirements become more stringent (IoU ≥ 0.6)"
  - E10 (Results): "Penumbria maintains higher scores at stringent overlap requirements, resulting in an average mAP gain of 9.5%"
  - E8 (Results): "StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements"
- The claim compares FRN, InstanceNorm, BatchNorm, GroupNorm, but no evidence under it measured InstanceNorm, GroupNorm.
  - C25 (Methods): "It represents the optimal normalization choice because it preserves absolute values (unlike InstanceNorm)"
  - E18 (Methods): "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence."

## novel-without-search (2)

- A novelty claim with no citation of the closest prior work under it.
  - C3 (Results): "To our knowledge, this is the first method to match StarDist-3D on Parhyale"
- A novelty claim with no citation of the closest prior work under it.
  - C28 (Methods): "To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline"

## citation-only (5)

- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C16 (Results): "the h-maxima transform highlights local extrema that are not only significant but also well-connected, conferring robustness to internal brightness variabilitie"
  - CT2 (Results): "We draw on methods developed by Luc Vincent, using the h-maxima transform for seed detection prior to watershed segmentation"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C21 (Discussion): "placing xLSTM blocks at the bottleneck enables the model to capture the global context needed to filter out false positives effectively"
  - CT4 (Methods): "both the results reported in their paper"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C23 (Results): "a neural network that remains highly competitive under various signal perturbations: U-vixLSTM"
  - CT5 (Results): "models based on hybrid architectures, such as Segmamba or Segformer, increasingly outperform single-paradigm methods"
  - CT6 (Results): "CNNs and sequential networks tackle different aspects of visual feature extraction, such as texture identification or global coherence, respectively"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C29 (Results): "acting as a physical pre-processor that standardizes volumes before they enter the main segmentation backbone"
  - CT8 (Results): "Its mathematical basis lies in the Zernike polynomials, which form an orthogonal basis on the unit disc"
- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - C32 (Methods): "This forced agreement promotes global coherence in the final heatmap output, effectively reducing split errors in large or elongated structures."
  - CT9 (Results): "This borrows the routing mechanism from Hinton’s Capsule Networks"

## unanswered-attack (6)

- The paper states this against the claim and does not answer it.
  - C19 (Methods): "because simple thresholding introduces minor performance fluctuations between different datasets, we treat this GPU-optimized pipeline as an auxiliary result"
  - R2 (Abstract): "Penumbria formulates segmentation as a regression problem on distances to cell boundaries, supporting instance reconstruction without shape priors and permittin"
- The paper states this against the claim and does not answer it.
  - C20 (Discussion): "Penumbria’s effectiveness depends on the availability of training data, as the morphological postprocessing parameters require tuning"
  - R1 (Abstract): "Penumbria, a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy across morphologically distinct cell populations and imaging"
- The paper states this against the claim and does not answer it.
  - C20 (Discussion): "Penumbria’s effectiveness depends on the availability of training data, as the morphological postprocessing parameters require tuning"
  - R10 (Abstract): "on which Penumbria can be easily and quickly trained"
- The paper states this against the claim and does not answer it.
  - E23 (Methods): "Note that the ablation was carried out against vanilla U-vixLSTM, while the SGG layer was ablated with the inclusion of the Zernike layer."
  - C26 (Discussion): "we showed that the inclusion of a Global Zernike Layer at the input stage provides a learnable correction for optical aberrations, as an ablation analysis demon"
- The paper states this against the claim and does not answer it.
  - E23 (Methods): "Note that the ablation was carried out against vanilla U-vixLSTM, while the SGG layer was ablated with the inclusion of the Zernike layer."
  - C30 (Discussion): "Further ablation experiments demonstrated that this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effecti"
- The paper states this against the claim and does not answer it.
  - C33 (Methods): "While we do not provide a formal improvement table for this tuning"
  - C30 (Discussion): "Further ablation experiments demonstrated that this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effecti"

## conflicting-quantity (3)

- 'aberration modes corrected' is given as defocus and tilt modes (R4) and as longitudinal shift, defocus, spherical aberration modes (E21).
  - E21 (Methods): "optimizing only the coefficients for indices j∈{3,4,12}, representing longitudinal shift, defocus, and primary spherical aberration, produced the most consisten"
  - R4 (Abstract): "a Global Zernike Phase Layer, which learns Zernike-parameterized phase corrections in the frequency domain to deal with optical aberrations such as defocus and "
- 'largest map gain over second-best' is given as 38 % (R7, C5) and as 38.1 % (E5).
  - C5 (Discussion): "our benchmarks showed that Penumbria consistently surpassed Cellpose-SAM and either matched or outperformed StarDist-3D, with MaP gains of 9%-38% across most da"
  - E5 (Results): "For Mouse Skull, Penumbria achieves an average MaP of 0.732, a 38.1% improvement over Cellpose-SAM"
  - R7 (Abstract): "achieving up to a 38% improvement in mean average precision over the second-best method"
- 'zebrafish labeled volumes' is given as 7 volumes (R9, E26) and as 6 volumes (E27).
  - E26 (Methods): "we incorporate our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy"
  - E27 (Data availability): "6 annotated images of confocal h2bgcamp neurons in zebrafish"
  - R9 (Abstract): "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes"

## unlinked (4)

- The paper states this but the map ties it to no claim.
  - C28 (Methods): "To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline"
- The paper states this but the map ties it to no claim.
  - C37 (Methods): "This strategy improves segmentation performance near image boundaries."
- The paper states this but the map ties it to no claim.
  - C38 (Methods): "enhancing generalizability and improving foreground-background separation"
- The paper states this but the map ties it to no claim.
  - E28 (Methods): "Training proceeds for up to 120,000 iterations with early stopping"
