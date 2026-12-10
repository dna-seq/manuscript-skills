# A3: what the run missed, and why

Each item the run missed (`score.md`) sorted by what it would take to catch it, read against the referee's own words
(eLife reviewed preprint 112118, public reviews of 2026-10-12):

- **taste**: the referee's view or preference; another careful referee need not raise it, and no check should.
- **field knowledge**: needs knowledge of the field's tools or practice that the text does not give; a check can
  only ask the question in general terms.
- **gap**: a general check the skills should run and do not; fixed in the skills.

| Item | Point | Kind | Why |
|---|---|---|---|
| R1.1 | Training data and pretrained generalists are the real bottleneck | taste | The referee: "This is not really a weakness but a general point". A framing preference. |
| R1.3.2 | Which of Cellpose-SAM's two 3D modes was used | field knowledge, with a gap | Knowing the two modes is field knowledge. The general question is not: a baseline that runs in several modes or variants must say which, since the choice moves its score. The skills asked for the baselines' settings (PR-2) but not for the mode. |
| R2.3 | 2D and 3D approaches not delineated | field knowledge | Needs to know that Cellpose-SAM is sequential 2D. |
| R2.m3 | Heatmap and distance regression used as one term | gap | Two named techniques used as synonyms is checkable from the text: the paper defines neither and swaps them. No check looks for one technical term standing in for another. |
| R2.m5 | "Replicated on multiple machines" | gap | A replication claim that does not say what was repeated over what (seeds, folds, machines) is checkable from the text. The reproducibility seat asks for the spread over runs, not what a stated replication varied. |
| R2.m6 | Brightness-based sampling could be augmentation | taste | A design alternative, offered as a question. |
| R2.m7 | "Bicubic" upsampling of one axis; integer factors | field knowledge | Needs image-processing practice: one axis is cubic, not bicubic. |
| R2.m8 | The Windows/Segmamba remark is out of place | taste | Whether a remark belongs is the referee's judgement. |
| R2.m9 | Downsampling by more than 2 with bicubic interpolation | field knowledge | Needs to know that large downsampling aliases without averaging. |

**Totals:** 9 misses: 3 taste, 4 field knowledge (one with a general question the skills lacked), 2 gaps. The
general questions go into the panel's seats (`skills/manuscript-peer-review/references/seats.md`): which mode or
variant each baseline ran in; a term used for two techniques; what a stated replication varied.
