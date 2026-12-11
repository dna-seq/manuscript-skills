# The argument map's flags

75 nodes, 79 links. Root claims: 13; median depth 2, deepest 4. 20 flags.

| Root | Depth | Evidence |
|---|---|---|
| C0 | 1 | 0 |
| C1 | 3 | 12 |
| C2 | 2 | 10 |
| C3 | 1 | 2 |
| C4 | 4 | 4 |
| C5 | 1 | 2 |
| C5b | 1 | 1 |
| C6 | 2 | 1 |
| C7 | 2 | 1 |
| C8 | 2 | 1 |
| C10 | 2 | 1 |
| C9 | 4 | 12 |
| C11 | 4 | 4 |

## unsupported (1)

- No path of support leads from this root claim to the paper's own evidence.
  - C0 (Abstract): "3D cell segmentation remains a critical bottleneck due to diverse cell morphologies, low signal-to-noise ratios, and data scarcity"

## single-support (2)

- Every line of evidence for this root claim passes through D9; if it falls, the claim has none.
  - C4 (Abstract): "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization"
  - D9 (Discussion): "This makes the tool versatile for both simple counting tasks and more demanding work, such as membrane dynamics and protein localization"
- Every line of evidence for this root claim passes through D9; if it falls, the claim has none.
  - C11 (Discussion): "providing researchers with a versatile tool for effective 3D segmentation in dense samples"
  - D9 (Discussion): "This makes the tool versatile for both simple counting tasks and more demanding work, such as membrane dynamics and protein localization"

## unsupported-intermediate (4)

- This claim carries D11, but nothing in the paper supports it in turn.
  - I2 (Introduction): "aggregating 2D features for volumetric data remains no substitute for natively 3D expressive power"
  - D11 (Discussion): "the subsequent integration of these 2D predictions into a 3D volume is fundamentally limited by a lack of axial coherence"
- This claim carries D5, but nothing in the paper supports it in turn.
  - R4 (Results): "The former needs larger batch sizes to yield stable estimates of mean and variance across features, which is infeasible for true three-dimensional processing"
  - D5 (Discussion): "replacing BatchNorm with Filter Response Normalization (FRN) was a practical necessity for 3D work"
- This claim carries R3, but nothing in the paper supports it in turn.
  - M6 (Methods): "this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline"
  - R3 (Results): "we introduce two novel architectural contributions alongside a key modification"
- This claim carries D4, but nothing in the paper supports it in turn.
  - M7 (Methods): "This forced agreement promotes global coherence in the final heatmap output, effectively reducing split errors in large or elongated structures"
  - D4 (Discussion): "this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effective receptive field"

## citation-only (1)

- Everything under this claim is other work or a stated assumption; the paper shows none of it.
  - R1 (Results): "the h-maxima transform highlights local extrema that are not only significant but also well-connected, conferring robustness to internal brightness variabilitie"
  - CT1 (Results): "We draw on methods developed by Luc Vincent, using the h-maxima transform for seed detection prior to watershed segmentation"

## novel-without-search (2)

- A novelty claim with no citation of the closest prior work under it.
  - R8 (Results): "To our knowledge, this is the first method to match StarDist-3D on Parhyale"
- A novelty claim with no citation of the closest prior work under it.
  - M6 (Methods): "this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline"

## causal-from-observation (1)

- A causal claim whose evidence all observes, and none manipulates, the factor it names.
  - D12 (Discussion): "This loss of resolution explains why StarDist-3D scores tend to drop off at higher IoU thresholds"
  - E12 (Results): "the former exhibits higher scores at lower IoU thresholds, while the latter shows higher values at higher IoU thresholds"
  - E7 (Results): "StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements"

## not-shown (5)

- The paper reports this measurement but shows no figure, table or number for it.
  - E10 (Results): "We replicated this failure on multiple machines"
- The paper reports this measurement but shows no figure, table or number for it.
  - M1 (Methods): "both the results reported in their paper and our own experiments confirm that it consistently yields a measurable improvement across datasets"
- The paper reports this measurement but shows no figure, table or number for it.
  - M2 (Methods): "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence"
- The paper reports this measurement but shows no figure, table or number for it.
  - M4 (Methods): "We found that optimizing only the coefficients for indices j∈{3,4,12}, representing longitudinal shift, defocus, and primary spherical aberration, produced the "
- The paper reports this measurement but shows no figure, table or number for it.
  - M5 (Discussion): "including j=24 can introduce artificial ringing artifacts in the background"

## unanswered-attack (3)

- The paper states this against the claim and does not answer it: K3 (Results): "benchmarked an earlier Cellpose version on this dataset without the texture-latching failure".
  - C2 (Abstract): "Penumbria outperforms Cellpose-SAM on all four and StarDist-3D on three, with comparable accuracy on the fourth"
  - K3 (Results): "benchmarked an earlier Cellpose version on this dataset without the texture-latching failure"
- The paper states this against the claim and does not answer it: E7 (Results): "StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements"; E12 (Results): "the former exhibits higher scores at lower IoU thresholds, while the latter shows higher values at higher IoU thresholds".
  - D7 (Discussion): "Penumbria handles initial cell detection well, as seen in the high scores at lower IoU thresholds"
  - E7 (Results): "StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements"
  - E12 (Results): "the former exhibits higher scores at lower IoU thresholds, while the latter shows higher values at higher IoU thresholds"
- The paper states this against the claim and does not answer it: K8 (Methods): "While we do not provide a formal improvement table for this tuning".
  - D4 (Discussion): "this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effective receptive field"
  - K8 (Methods): "While we do not provide a formal improvement table for this tuning"

## conflicting-quantity (1)

- 'zebrafish dataset volumes' is given as seven volumes (C5, M10) and as 6 volumes (M11), which differ by more than rounding.
  - C5 (Abstract): "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes"
  - M10 (Methods): "we incorporate our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543)"
  - M11 (Data availability): "6 annotated images of confocal h2bgcamp neurons in zebrafish"
