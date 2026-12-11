# A3 argument map: log

- Model: Claude Opus 5.5 (claude-opus-5-5), as a subagent, plugin frozen at 0.85.0.
- Time: 04:11 to 04:14 CET on 2026-12-11 by `date` for the writing, checking and findings. The run was interrupted
  by a usage limit after the files were read and before anything was written, and resumed afterwards. Reading
  and planning the map before the interruption are not counted.
- Read: SKILL.md, references/method.md, docs/paper/benchmark/maps-085/A3/paper.md only.
- Check: exit 0 on the second run. 75 nodes, 79 links, 13 roots, median depth 2, deepest 4, 20 flags. Findings: 20
  (2 major, 18 minor).

## Where the method was unclear, and what I decided

- **Title as a root.** "Advanced 3D cell segmentation" names the paper and makes no claim the Abstract does not
  make more specifically, so I gave it no node.
- **Every Abstract claim is a root.** The Abstract's background sentence ("3D cell segmentation remains a critical
  bottleneck...") and its descriptions of the design ("enables multi-scale feature extraction", "routing evidence ...
  only confident where concordance holds") became roots, as the rule says. The background root has only a citation
  under it, so it is flagged `unsupported`. That flag comes from the rule, and it is the weakest flag in the set.
- **Design of a benchmark comparison.** Running several methods on the same folds is neither a mutant nor an
  observation. I typed it `intervention`, because the method is what the paper changes. The comparison between
  StarDist-3D's IoU profile and its downsampling is `observation` on the link, because downsampling was never
  varied.
- **"Up to 38 % over the second-best method".** At first I gave `compares` the paper's words, which have no group
  with that name in any evidence, and the check flagged it as one-sided. Table 2's caption defines the percentage
  lead as the gap between the best and second-best methods, so I added "second-best method" to Table 2's `about`
  and linked it. That is the paper's own wording, not a group I invented.
- **A number given only in the text** ("a 15% performance increase on the Mouse Skull dataset", no table) is not
  "no figure, table or number", so it is not `shown_in: none`. The paper's own caveat that it gives no table is a
  caveat attacking the SGG claim.
- **A statement that is not support.** I dropped a node for the training hardware (cluster and RTX 4090). The paper
  does not offer it for "easily and quickly trained", and the hardware is not a measurement, so `shown_in: none`
  would have flagged it wrongly.
- **Answered attacks.** The paper answers the zero-shot Cellpose-SAM substitution on Platynereis by replicating the
  failure. I counted that replication as its answer. The paper does not answer its own remark that an earlier
  Cellpose had no such failure (ref 12), so that attack is left open.
- **Results restated.** The Introduction and the Discussion restate the benchmark result, so their sentences are
  nodes carried by the Results claim, not new evidence.
