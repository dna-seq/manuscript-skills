I've written `defence.json` with one entry for each of the 45 concerns (D1–D45). It contains no scores and no overall verdict. Every quote is copied from `manuscript.md`. Supplementary file 1 wasn't supplied and no table contents were available, so I couldn't check anything that depends on them.

| Outcome | Count | IDs |
|---|---|---|
| Premise not supported | 0 | — |
| Partly answered | 12 | D9, D15, D21, D24, D25, D26, D33, D34, D35, D36, D38, D44 |
| Not answered | 33 | all the rest |

**Where a premise is partly wrong (noted in the entry, not grounds to reject the concern):**
- **D21:** The title ("Penumbria: Advanced 3D cell segmentation for biomedical imaging") doesn't claim general-purpose or state-of-the-art performance; only the Abstract does.
- **D33/D36:** The Table 3 legend ("Evaluation of stability and performance…") and the sentence "The layer also generally stabilizes performance across data folds" suggest some fold-level spread is reported for the Zernike ablation. I couldn't confirm this without the table contents.
- **D38:** The paper does give brief empirical reasons for two of the constants the concern lists: the Zernike set j∈{3,4,12} ("produced the most consistent improvements") and the half-cube tiling step ("works best").

**What the partial answers rest on:**
- **D9/D44:** Core Architecture claims unshown "own experiments" against vanilla U-Net approaches.
- **D15/D21/D25:** The Results say the datasets "include cells with eccentric shapes" and multiple cell types, but all four are nuclear labels.
- **D24:** FRN has a design rationale from prior work, but no ablation.
- **D26:** The metric's formula is stated explicitly, even though it's misnamed "MaP".
- **D34:** A selection rationale is given, but no selection rule.
- **D35:** Absolute MaP is reported alongside H/L.

**Confirmed and not answered anywhere in the manuscript:**
- **Volume count mismatch (D5/D17/D39):** Methods says "seven labeled image cubes" but Data availability says "6 annotated images", and no accession is given.
- **Folds (D12):** The fold description contradicts itself.
- **Test-set separation (D41):** No sentence says the test volumes were kept separate from tuning.
- **Zero-shot comparison (D16/D31/D42):** It's disclosed in the Results but not in the Abstract.
- **Aberration correction (D2/D3/D45):** No test shows that the Zernike layer corrects an aberration.
