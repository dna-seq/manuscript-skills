I've finished the review. `criteria.md` and `findings.json` are written: 21 findings (EV-1 to EV-21), 5 strengths and the report. My recommendation for eLife (Tools and Resources) is **major revision**.

**Main concerns, the ones the recommendation rests on:**
- **Platy-CBG comparison isn't like-for-like (EV-1):** Penumbria is trained on this dataset but Cellpose-SAM is run untrained (zero-shot). The abstract still counts it as beating Cellpose-SAM "on all four" datasets.
- **No baseline that separates the architecture from the pipeline (EV-2):** nobody ran a plain 3D U-Net with the same distance-map target, the same watershed post-processing and the same tuning search. So the gains can't be credited to the new architecture.
- **Missing comparator (EV-3):** EmbedSeg created two of the benchmark datasets and is widely used for this task, but it isn't compared. Without it, the "state-of-the-art" claim isn't supported.
- **Tuning effort may be unequal (EV-4):** Penumbria gets up to 120,000 training iterations, a 300-trial post-processing search, resampling and test-time averaging. The comparators get "recommended settings", described only in a supplement I didn't have.
- **Possible test-set leakage (EV-5):** the Zernike settings and the SGG layer were developed in turn, the SGG layer specifically to fix Mouse Skull results. The paper doesn't say on which data those choices were made, which matters for both the 38% and the 15% Mouse Skull gains.
- **Unit of analysis and uncertainty (EV-6):** test-set sizes per fold are never given. The spread shown is across images, not across runs.
- **Weak ablations (EV-8, EV-9):** the Zernike layer's gains (0.11–1.45%) are mostly within the authors' own 0.5% "noise margin". The SGG ablation is reported only in a sentence.
- **Claims go beyond what was measured (EV-11, EV-12):**
  - Nothing tests whether the Zernike layer actually corrects optical aberrations.
  - All four datasets show nuclei, including the H2B-labelled zebrafish set. That doesn't support claims about varied cell shapes or membrane-dynamics analysis.
- **Released resources can't be cited or repeated (EV-16, EV-17):**
  - The zebrafish dataset is "seven volumes" in the abstract and methods but "6 annotated images" in Data availability, with no accession number and no description of how it was annotated.
  - The code is a GitHub repository with no fixed version or archive, and no software versions, seeds or fold assignments are given.

**Smaller points (optional):** unmeasured claims about speed and ease of training, a new consistency metric (H/L ratio) that can reward poor detection, an unsupported "first method to match StarDist-3D on Parhyale" claim, missing hyperparameters, constants with no stated reason, and no rule for how the four datasets were chosen.

**What I couldn't check (EV-21, marked uncertain):** the tables contain only their legends and no figure images were available, so I couldn't check the numbers quoted in the text against Tables 2–3 or Figure 2.

**Strengths:** all methods use the same data splits, results are reported across the full range of overlap thresholds, the Cellpose-SAM failure is disclosed openly, the order of the ablations is stated plainly, and the new zebrafish dataset is useful.

Every criterion except C7 has at least one finding. C7 (methods and results in the wrong sections) gets a coverage line in `criteria.md` instead, because its substance is already in EV-1, EV-8 and EV-9.
