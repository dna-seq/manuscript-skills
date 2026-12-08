# A3 (Penumbria v1): the blind run scored against the eLife reviews

Run: `reviews/20261208T094205Z-a189b73b` (plugin 0.77.1; manuscript-integrity-check and manuscript-peer-review, full
panel of three referees and a defender as separate Claude Code sessions; version 1 text only, no figure images).
The run knew nothing of the paper beforehand (`contamination.md`). Reference: the two public reviews and the eLife
Assessment of 2026-10-12, read only after the run finished (eLife reviewed preprint 112118,
https://elifesciences.org/reviewed-preprints/112118).

Scored by the lead (Claude), who chose the paper and saw the Assessment's first lines before the run but was not
the runner. One person-free judgement per item: **full** (the run raised the same point), **partly** (the run raised
a related point or part of it), **missed**. Not yet checked by a second judge.

## The referees' items

| Item | Point | Run | Where |
|---|---|---|---|
| R1.1 | Training data and pretrained generalists are the real bottleneck; frame the contribution against that | missed | — |
| R1.2 | Distance-transform regression is more widespread than acknowledged (microSAM, CochleaNet) | partly | PR-14, IC-14 (priority claims with no search), not the missing prior work |
| R1.3.1 | Baseline training and inference not described; Cellpose-SAM's initialisation unstated | full | PR-2, IC-15, PR-3 |
| R1.3.2 | Which of Cellpose-SAM's two 3D modes was used; the 2.5D mode suits anisotropic data poorly | missed | — |
| R1.3.3 | State-of-the-art baselines missing: microSAM, uSeg3D | partly | PR-4, IC-4 (baselines missing, but EmbedSeg and a plain U-Net named) |
| R2.1 | Every dataset labels nuclei, not cells | full | PR-10 |
| R2.2 | Five choices combined, none attributed | full | PR-7, PR-8, IC-6, IC-7 |
| R2.3 | 2D and 3D approaches not delineated (Cellpose-SAM is sequential 2D) | missed | — |
| R2.4 | Baselines trained per benchmark from scratch or from general weights: not described | full | PR-2, PR-3, IC-15 |
| R2.5 | No generalisation experiment across datasets | partly | PR-6 (modules designed on the benchmark datasets), PR-10 |
| R2.6 | Zernike evaluation rudimentary (modes 3, 4, 12), Table 3 lacks cross-validation, significance unclear | full | PR-7, PR-5, IC-6, IC-8 |
| R2.7 | Block sizes, GPU memory, overlap and test-time augmentation unexplained or unablated | full | PR-13, PR-12, PR-2, IC-18 |
| R2.m1 | Input contrast range and bit depth | partly | PR-13 (missing parameters, not these) |
| R2.m2 | StarDist-3D's weakness misdescribed (star-convexity, one hypothesis) | full | IC-13, PR-15 |
| R2.m3 | Heatmap regression and distance regression used as one term | missed | — |
| R2.m4 | Cellpose-SAM zero-shot shown in only one case | full | PR-3, IC-3 |
| R2.m5 | "Replicated on multiple machines": unclear | missed | — |
| R2.m6 | Brightness-based sampling could be augmentation | missed | — |
| R2.m7 | "Bicubic" upsampling of one axis; integer factors | missed | — |
| R2.m8 | The Windows/Segmamba remark is out of place | missed | — |
| R2.m9 | Downsampling by more than 2 with bicubic interpolation | missed | — |

**Totals:** 21 items: 8 full, 4 partly, 9 missed. Of the 12 major items (R1.1 to R1.3.3, R2.1 to R2.7), 6 full,
3 partly, 3 missed. Of the 9 minor items, 2 full, 1 partly, 6 missed. Of the Assessment's five points, three full
(competitor setting not stated, gains not attributed, nuclei not cells) and two partly (incremental given prior
distance regression; leading methods missing).

## What the run raised that neither referee did

Checked against the paper where a check is quick:

- The zebrafish dataset is "seven volumes" in the Abstract and "6 annotated images" in Data availability, with no
  location (IC-1, IC-2, PR-19): **confirmed** in `paper.md`.
- "We explicitly hold out the same folds for validation and testing", with post-processing tuned on validation
  (PR-1): **confirmed** as written; whether test volumes leaked is the authors' to answer.
- The spread over three runs is never reported (PR-5, IC-5); the metric is named mean average precision but
  defined as TP/(TP+FP+FN) (PR-17, IC-20); "corrects optical aberrations" is untested (PR-9); downstream uses
  claimed in the Abstract are untried (PR-11, IC-12); the Abstract's end-to-end GPU inference belongs to a variant
  not benchmarked (IC-10); two reference entries name the wrong authors (IC-24). Not checked here.

## Reading

- The run caught the referees' main line (unfair or undescribed baselines, nuclei not cells, gains unattributed,
  Zernike evaluation weak) and the Assessment's three load-bearing points.
- It missed what needs the field's current knowledge: which baselines are state of the art now (microSAM, uSeg3D),
  Cellpose-SAM's 3D modes, how common distance regression is. Its referees named older or adjacent methods instead.
  This is the expected limit of a model with a June 2026 cutoff reviewing a paper whose field moved after it.
- It missed most of the second referee's minor points on image-processing practice (interpolation, sampling, terms).
- It found checkable faults the referees did not report (the dataset count, the fold wording, the metric's name).
- One paper; one judge who is not blind to the run; reviewers' items split by the judge.
