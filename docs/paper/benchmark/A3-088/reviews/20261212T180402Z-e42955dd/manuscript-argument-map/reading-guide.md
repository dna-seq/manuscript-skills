# What the argument map asks about Penumbria

After the first reader traced 18 headline claims through 127 statements and 137 links, the checker grouped 34 flags into 27 questions. A second reader received the manuscript and worksheet alone. Of the 27 entries, two had answers in the paper and nine called for no separate change. The 16 questions below survived. Numbering follows the worksheet, so gaps are intentional.

The graph describes the support the manuscript offers. A broken link can point to an imprecise sentence or missing material in this copy. In particular, the graph cannot establish that six images and seven cubes refer to different material. The [full record](stage-report.md) includes the precise passages, [worksheet](reading.yaml) and [graph](graph.html).

## Four questions that add to the panel

- **Shape assumptions (AM-2).** The Abstract says “without shape priors” and the Discussion says “minimal shape priors”. Explain that the method avoids a fixed geometric template while still assuming that peaks locate cell centres.
- **Counting (AM-13).** The Discussion mentions “simple counting tasks”. The score uses “true positives, false positives, and false negatives”. Two volumes with the same score could have count errors of opposite sign. Report predicted minus reference counts by volume or keep counting as a possible use.
- **Discretization (AM-14).** The Discussion says “we avoided many of the discretization issues”. Integer scaling in Data preprocessing still matters. Identify which errors the continuous target avoids and compare discrete and continuous targets at fixed scaling. The checker grouped four other statements here, but the second reader selected this claim.
- **Seed robustness (AM-16).** Results says “guarding against erroneous splitting”. Suppressing shallow peaks does not by itself establish the split rate on cells with uneven brightness. Compare those rates by seed rule or describe the operation alone.

## Twelve questions shared with the other checks

- **Routing (AM-6).** The Abstract says “only confident where concordance holds”. What imposes this restriction when the signal also travels along “the longer Unet encoder path”?
- **Membrane measurements (AM-9).** The Abstract proposes “quantifying membrane dynamics or protein localization”. Overlap thresholds do not measure error in either quantity. Present these as prospective uses.
- **Time and effort (AM-10).** The Abstract says “easily and quickly trained”. The limit of “120,000 iterations” in Training gives no elapsed time. Supply a timed example including setup and tuning or describe the hardware alone.
- **Parhyale priority (AM-11).** Results calls this “the first method to match StarDist-3D on Parhyale”. Report the observed 0.443 tie unless a search identifies comparable earlier tests.
- **Backbone effect (AM-18).** Core Architecture attributes “reducing false positives” to the recurrent blocks. Test them with normalization held fixed or describe the design rationale.
- **Filter priority (AM-19).** Methods claims “the first instance of using a learnable Zernike phase mask”. The cited mathematical ingredients leave priority open. Define the contribution without historical priority or document a bounded comparison.
- **Resolution (AM-22).** Discussion says “This loss of resolution explains why StarDist-3D scores tend to drop off”. Test two resolutions with other settings fixed or label this a hypothesis.
- **Shape class (AM-23).** Discussion links “eccentric or non-convex shapes” to violation of star-convexity. An elongated ellipsoid still fits. Examine errors by actual shape class.
- **Fine-tuning (AM-24).** Results cites “many false positives across multiple configurations” on Platy-CBG but reports zero-shot performance. Give false positives by machine and setting, with example errors.
- **Backbone comparison (AM-25).** Core Architecture says “our own experiments confirm” an advantage, but the ablation uses “vanilla U-vixLSTM”, which already has the recurrent component. Give matched U-Net and SegFormer3D results or limit this to motivation. The checker labels this group with its first passage, “We replicated this failure on multiple machines”. The second reader selected its third passage about VisionLSTM. The four passages concern replication, seed variants, backbone performance and normalization.
- **Splits in large cells (AM-26).** Discussion claims “preserving coherent shapes of large objects” while Methods reports “a 15% performance increase” for routing with hints. Compare split rates by size as each component changes.
- **Zebrafish counts (AM-27).** Methods lists “seven labeled image cubes” and Data availability lists “6 annotated images”. Show which cubes came from which images and what the release includes.
