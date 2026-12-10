# A3 on Codex, fourth run: the first independent Codex panel, scored

Run: `reviews/20261210T172338Z-7ade4276`, Codex CLI 0.171.0 with the plugin at 321a361 (0.80.0 plus the A5 fixes and
the nested-sandbox change). **All three referees and the defender ran as separate fresh Codex sessions**: inside
Codex, `models.py` now starts a Codex seat without a sandbox of its own, the outer sandbox confining its writes.
Integrity check and peer review completed; `runs.py validate --final` passed. Scored by the lead against the 21
referee items of `../A3/score.md`.

| Item | Codex, independent seats (this run) | Codex, one agent in turn (`../A3-codex/`) | Claude 0.77.1 (`../A3/`) |
|---|---|---|---|
| R1.1 training data is the bottleneck | partly (PR-20, IC-16: training effort unmeasured) | partly | missed |
| R1.2 distance regression widespread | partly (PR-22, IC-17: priority claims) | partly | partly |
| R1.3.1 baseline training and inference | full (PR-2, PR-3) | full | full |
| R1.3.2 Cellpose-SAM's 3D mode | partly (PR-3: the substitution auditable) | partly | missed |
| R1.3.3 state-of-the-art baselines | partly (PR-8: broaden the comparisons) | partly | partly |
| R2.1 nuclei, not cells | partly (IC-6: "especially in nuclear datasets") | full | full |
| R2.2 choices not attributed | full (PR-9, PR-12) | full | full |
| R2.3 2D and 3D not delineated | missed | missed | missed |
| R2.4 baselines from scratch or weights | full (PR-2, PR-3) | full | full |
| R2.5 no generalisation experiment | partly (PR-8) | full | partly |
| R2.6 Zernike evaluation | full (PR-10, PR-11) | full | full |
| R2.7 block sizes, overlap, TTA | full (PR-17, PR-18, PR-6) | full | full |
| R2.m1 contrast range, bit depth | missed | partly | partly |
| R2.m2 StarDist misdescribed | partly (IC-11) | full | full |
| R2.m3 heatmap and distance terms | missed | missed | missed |
| R2.m4 zero-shot in one case | full (PR-3) | full | full |
| R2.m5 "replicated on multiple machines" | missed | missed | missed |
| R2.m6 brightness sampling | partly (PR-18: the darkest-percentile rule) | missed | missed |
| R2.m7 "bicubic" for one axis | missed | missed | missed |
| R2.m8 the Windows remark | missed | missed | missed |
| R2.m9 downsampling beyond 2 | partly (PR-5: StarDist at fourfold downsampling) | partly | missed |

**Totals:** this run 6 full, 9 partly, 6 missed; the one-agent Codex run 9, 6, 6; Claude 0.77.1 8, 4, 9. The
independent panel caught as many points as before but fewer in full: three referees reading apart raised more points
in part (26 grouped findings) and stated the nuclei point only in passing. The misses are the same field-knowledge
and minor points as every A3 run.
