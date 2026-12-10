The run is saved in `reviews/20261210T160542Z-edbae6ca/`. The [run index](reviews/20261210T160542Z-edbae6ca/README.md) passed `runs.py validate --final`. The manifest records partial coverage where source material was unavailable. The manuscript’s SHA-256 matched its starting value.

| Stage | Findings |
|---|---:|
| [Integrity check](reviews/20261210T160542Z-edbae6ca/manuscript-integrity-check/stage-report.3.md) | 13 |
| [Peer review](reviews/20261210T160542Z-edbae6ca/manuscript-peer-review/stage-report.2.md) | 12 grouped from 14 concerns |
| [Reference check](reviews/20261210T160542Z-edbae6ca/manuscript-reference-check/stage-report.2.md) | 7 |
| [Reporting check](reviews/20261210T160542Z-edbae6ca/manuscript-reporting-check/stage-report.2.md) | 6 |

The software and methods reviewer, skeptical reviewer, and microscopy practitioner each recommended **major revision** on the simulation’s scale. I conducted all three passes and the defence sequentially after the fresh Codex sessions failed to access their workspaces. The passes were not independent. Figure images, table bodies, supplementary files, and the current eLife reviewer form were unavailable.

**Top five concerns**

1. Baseline tuning comparability is unclear, and the Platy-CBG comparison switches to zero-shot Cellpose-SAM after fine-tuning failed.
2. The scoring formula gives the denominator, but object matching, aggregation, and paired uncertainty at the specimen or volume level remain unspecified.
3. The broad superiority claim rests on two baseline families and omits a flexible native 3D comparator such as EmbedSeg.
4. The ablations leave the proposed mechanisms unresolved. The Mouse Skull gain combines routing and label hints, and the Zernike results measure segmentation scores without verifying optical correction.
5. The zebrafish release lists six images against seven benchmark volumes, with no stable locator or annotation quality-control protocol.

**Three worst moments in the [run log](run-log.md)**

1. The referee and defender sessions exited successfully even though bubblewrap rejected workspace access before any manuscript read. Private runtime directories did not fix it.
2. The guarded online reference scan took about nine minutes. An offline pass and a bounded retry ran while it was pending.
3. The citation sampler mistook a crop-size and upsampling array for five reference numbers. I excluded that sentence from the coverage count and retained the raw output.