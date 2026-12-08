My recommendation for eLife (Tools and Resources) is **major revision**. Penumbria is a useful tool, the new dataset is a real resource, and the core benchmark is fair. But three things need fixing before the main claims hold. I wrote 10 findings and 10 strengths, and the files are in the workspace: `criteria.md`, which has six criteria written before I read the paper plus a coverage line for C6, and `findings.json`.

I could not check the actual numbers. The figures have no images, Tables 1–3 appear only as captions, and Supplementary file 1 was not supplied. I could only confirm that the legends match the sentences that cite them; I did not see any plotted or tabulated values.

**Strengths**
- **New dataset:** 1,543 hand-labelled zebrafish neurons that are hard to segment (low signal-to-noise, densely packed).
- **Fair setup:** every method uses the same data folds, each pairing is run three times, and accuracy is reported across the full range of overlap thresholds (0.1–0.9).
- **Honest reporting:**
  - The tie with StarDist-3D on Parhyale is stated plainly.
  - The Cellpose-SAM fine-tuning failure was replicated on several machines and compared with earlier Cellpose results rather than left out.
  - The need for training data is stated as a limitation.
- **Practical design:** dynamic crop sampling, training on a single consumer GPU (RTX 4090), no Linux-only dependencies, and public code.
- **Most robust result:** the advantage at strict overlap thresholds (high IoU). The paper should lead with it.

**Major concerns**
- **CH-1, dataset not obtainable:** the Data availability statement gives no repository or licence. It also says "6 annotated images", while the Abstract and Methods say seven volumes.
- **CH-2, SGG layer not backed:** this is one of the two new layers the paper claims, yet the only evidence is the authors' own line: "we do not provide a formal improvement table". The Discussion nonetheless says ablations "demonstrated" its value.

**Question for the authors**
- **CH-4, baseline tuning:** Penumbria's five post-processing settings are tuned with Optuna on validation images. The paper does not say whether the baselines' thresholds were tuned the same way, which affects the size of the headline gains.

**Minor concerns (text fixes or small reanalyses)**
- **CH-3:** on Platy-CBG, Penumbria is compared with zero-shot Cellpose-SAM, which is not stated in the "outperforms on all four" wording.
- **CH-5:** variability is reported across images, not across the three runs.
- **CH-6:** all four benchmarks are nuclear stains, so the claims about membrane dynamics and non-convex cells go beyond what was tested.
- **CH-7:** nothing shows that the Zernike layer actually corrects an optical aberration; the small gains could come from extra frequency filtering.
- **CH-8:** the metric TP/(TP+FP+FN) is called "mean average precision", which could mislead comparisons with other benchmarks.
- **CH-9:** the claimed low-threshold detection strength conflicts with the Parhyale result.
- **CH-10:** the "first learnable Zernike phase mask" claim is probably too broad. I cite DeepSTORM3D as possible prior work but marked it unverified, since I did not resolve it.
