# Do the cited sources contain the quoted passages?

This report covers the 7 claims in claims-reviewed.json. For each claim it looks for the quoted passage in the source's text, then compares the claim's numbers and direction of effect with the passage. It is a mechanical check: a passage that was found still has to be read to decide whether it supports the claim.

For 5 claims, the quoted passage was found in the source and nothing was flagged. For 2 claims, no source text was available, so the check could not run.

## The reading's outcomes

Of the 7 claims read, 1 supported, 4 partly supported, 0 not supported, 2 could not be checked.

The check ran offline, so sources given only as an identifier were read from the local cache. A run with the online lookups fetches their open-access text.

## This claim could not be checked: no source text was available (claim C1)

The manuscript says, (paper.md, line 13): “StarDist-3D represents cells as star-convex polyhedra, densely predicting boundary distances along rays evenly distributed over a reference ellipsoid fitted to the data, with final shapes obtained via non-maximum suppression [[21], [22]].”

It cites reference 22 (https://doi.org/10.1109/WACV45572.2020.9093435).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim C5)

The manuscript says, (paper.md, line 99): “To adapt these traditionally 2D series for volumetric data, we apply Fischer decomposition to factorize polynomials on the unit ball into their radial and harmonic components [[41]].”

It cites reference 41.

This claim could not be checked. No source was given for this claim.

## The quoted passage was found in the source (claim C2)

The manuscript says, (paper.md, line 41): “Among these datasets, two were provided by [[12]]: Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG.”

It cites reference 12 (https://doi.org/10.1016/j.media.2022.102523). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “We apply our method to four 2D and seven 3D benchmark datasets”.

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim C3)

The manuscript says, (paper.md, line 41): “Furthermore, we benchmarked our model on the Parhyale-Nuclei-IGFL dataset [[44]] and our own dataset of confocal Zebrafish neurons.”

It cites reference 44 (https://doi.org/10.7554/eLife.19766). The full text was read from Europe PMC.

The quoted passage was found in the source: “using histone-EGFP to visualize all nuclei”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim C4)

The manuscript says, (paper.md, line 59): “The U-vixLSTM architecture is central to this approach; placing xLSTM blocks at the bottleneck enables the model to capture the global context needed to filter out false positives effectively [[28]].”

It cites reference 28 (https://arxiv.org/abs/2406.16993). The full text was read from arXiv.

The quoted passage was found in the source: “Our approach integrates CNNs with ViL for the first time (to our knowledge) for segmentation.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim C6)

The manuscript says, (paper.md, line 119): “Instead of traditional feature aggregation, we adopt the routing mechanism from Capsule Networks [[42]].”

It cites reference 42 (https://arxiv.org/abs/1710.09829). The full text was read from arXiv.

The quoted passage was found in the source: “we use an iterative routing-by-agreement mechanism”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim C7)

The manuscript says, (paper.md, line 127): “The implementation of VisionLSTM for segmentation by [[28]] has so far received modest attention; however, both the results reported in their paper and our own experiments confirm that it consistently yields a measurable improvement across datasets compared to, for instance, vanilla Unet-based approaches or even Segformer3d [[33]].”

It cites reference 28 (https://arxiv.org/abs/2406.16993). The full text was read from arXiv.

The quoted passage was found in the source: “Synapse [36], ISIC [37] and ACDC [38]”.

The passage around the quote cites or reports other work (“[36]”, “[37]” and “[38]”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.
