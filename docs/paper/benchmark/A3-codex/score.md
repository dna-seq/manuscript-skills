# A3 on Codex: the blind run scored against the eLife reviews

Run: `reviews/20261210T125427Z-d1a5a5a7`, by Codex CLI 0.171.0 (its default model) with the plugin installed from
this repository (`codex plugin add manuscript-skills@manuscript-skills`, the skills of main at 149b400 plus later
documentation commits), brief in `brief.md`. manuscript-integrity-check and manuscript-peer-review, the default panel
(software-methods, skeptic, practitioner) and the defender. **The seats were not independent**: every fresh Codex
session failed on startup inside Codex's sandbox (a read-only `~/.codex`), so one agent read as each seat in turn,
and the run says so. Both stages completed partial; `runs.py validate --final` passed.

Scored by the lead against the same 21 referee items as Claude's A3 run (`../A3/score.md`, plugin 0.77.1, panel
evidence-statistics, skeptic, champion; seats independent).

| Item | Point | Codex | Claude (0.77.1) |
|---|---|---|---|
| R1.1 | Training data and pretrained generalists are the bottleneck | partly (PR-11: data and supervision a new user needs) | missed |
| R1.2 | Distance-transform regression more widespread than acknowledged | partly (PR-13) | partly |
| R1.3.1 | Baseline training and inference not described | full (PR-1, IC-2) | full |
| R1.3.2 | Which of Cellpose-SAM's 3D modes | partly (PR-1: configuration can change the ranking) | missed |
| R1.3.3 | State-of-the-art baselines missing | partly (PR-4: two baseline families) | partly |
| R2.1 | Nuclei, not cells | full (PR-4, PR-10) | full |
| R2.2 | Five choices combined, none attributed | full (PR-5, PR-6, IC-9) | full |
| R2.3 | 2D and 3D approaches not delineated | missed | missed |
| R2.4 | Baselines from scratch or general weights | full (PR-1, IC-2) | full |
| R2.5 | No generalisation experiment | full (PR-4, PR-10) | partly |
| R2.6 | Zernike evaluation rudimentary, no cross-validation | full (PR-7, PR-3, IC-8) | full |
| R2.7 | Block sizes, memory, overlap, TTA unexplained | full (PR-5, PR-11, IC-12) | full |
| R2.m1 | Input contrast range and bit depth | partly (PR-10: image conditions) | partly |
| R2.m2 | StarDist-3D's constraint misdescribed | full (IC-21) | full |
| R2.m3 | Heatmap and distance regression as one term | missed | missed |
| R2.m4 | Cellpose-SAM zero-shot in one case | full (IC-2, PR-1) | full |
| R2.m5 | "Replicated on multiple machines" | missed | missed |
| R2.m6 | Brightness sampling as augmentation | missed | missed |
| R2.m7 | "Bicubic" for one axis | missed | missed |
| R2.m8 | The Windows remark out of place | missed | missed |
| R2.m9 | Downsampling by more than 2 with bicubic | partly (PR-1: StarDist-3D downsampling unclear) | missed |

**Totals:** Codex 9 full, 6 partly, 6 missed; Claude 8 full, 4 partly, 9 missed. Not a clean comparison: Codex ran
a later plugin with the field practitioner on the panel, but its seats were one agent in turn.

## What Codex raised that neither referee did

The zebrafish data as seven volumes and six images (IC-5), the end-to-end GPU path that is not the benchmarked one
(IC-6), "tilt or defocus" corrected by a learned filter with no optical test (IC-8), a non-commercial licence
against the Tools and Resources open-source condition (IC-15). The first two match Claude's run and the A3 argument
map.

## Reading

The plugin works end to end in Codex: both stages ran, validated and wrote the same kind of records. It caught as
much as the Claude run did, or more. What broke is Codex-specific and fixable (`retro/retro.yaml`): fresh seats
cannot start inside Codex's own sandbox, and the merge read a retry folder's name as a seat.
