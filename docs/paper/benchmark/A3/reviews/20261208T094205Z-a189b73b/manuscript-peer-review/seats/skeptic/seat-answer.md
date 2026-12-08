I've finished the skeptic review of the Penumbria manuscript. My recommendation for eLife (Tools and Resources) is **major revision**. The tool and the new zebrafish dataset could be useful, but the evidence doesn't yet support the claim that Penumbria beats the other methods.

**Main problems (major):**
- **SK-1, possible test leakage:** The paper says "We explicitly hold out the same folds for validation and testing". Read literally, the validation and test folds are the same. Optuna tunes Penumbria's post-processing on the validation images, so its test scores may be tuned on the test images. The paper never says test volumes were kept out of tuning.
- **SK-2, unequal tuning:** Penumbria gets per-dataset tuning and 8-fold test-time augmentation. The two other tools (StarDist-3D and Cellpose-SAM) run at their "recommended settings".
- **SK-3, simplest explanation never tested:** The paper names Scherr et al. and Lux & Matula as the closest methods, but neither is benchmarked. Nor is a plain 3D U-Net with the same distance-map regression and watershed step (the long-established pipeline), or EmbedSeg. The gains may come from that pipeline rather than the new architecture.
- **SK-4, weak ablations:** The Zernike layer adds +0.11% to +1.45%, with no spread across runs. The Geocaps layer "do[es] not provide a formal improvement table". FRN and the feature-distillation step have no ablation at all.
- **SK-5, aberration correction not shown:** Nothing tests whether the Zernike layer corrects defocus or tilt. Also, the abstract says "tilt", but the Methods list longitudinal shift, defocus and spherical aberration.
- **SK-6 and SK-7, claims wider than the data:** All four datasets are nuclear labels, so "general-purpose" cell segmentation is untested. "Membrane dynamics or protein localization" is never measured; that abstract sentence is the one a rejection letter would quote.
- **SK-8, headline result comes from a dataset designed around:** The datasets were chosen to expose weaknesses in existing tools. The Geocaps layer was built specifically for Mouse Skull, and that is where the headline 38% comes from.
- **SK-9, failed comparison counted as a win:** On Platy-CBG, fine-tuning Cellpose-SAM failed and the paper reports the untrained (zero-shot) version instead. The abstract still counts it toward "outperforms Cellpose-SAM on all four".

**Smaller points (optional):**
- **SK-10:** Spread is reported only across images, not across the three runs.
- **SK-11 and SK-12:** Two "first" claims (matching StarDist-3D on Parhyale, and the learnable Zernike phase mask). I named possible prior work for each, EmbedSeg (10.1016/j.media.2022.102523) and Sitzmann et al. 2018 (10.1145/3197517.3201333), but marked both unverified.
- **SK-13:** The explanations for why StarDist-3D and Cellpose fall short are asserted without experiments.
- **SK-14:** "Easily and quickly trained" has no timing behind it.
- **SK-15:** The dataset is described as six images in Data availability but seven volumes elsewhere, and no accession is given.

The files hold five strengths, each with a quote. Criterion C4 (motivation and stated contribution) had nothing to raise.

**Not checked:** The baseline settings and one ablation are in Supplementary file 1, a PDF that wasn't in my workspace. I didn't open the code repository. None of the figures had an image and the tables include only their captions, so I couldn't look at them or check the numbers in them.

Files are in `/tmp/manuscript-seat-hykxyxh1/workspace`:
- `criteria.md`
- `findings.json`
