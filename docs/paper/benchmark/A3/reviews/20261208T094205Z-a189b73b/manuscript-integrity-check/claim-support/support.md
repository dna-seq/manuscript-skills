# Do the cited sources contain the quoted passages?

This report covers the 5 claims in claims.yaml. For each claim it looks for the quoted passage in the source's text, then compares the claim's numbers and direction of effect with the passage. It is a mechanical check: a passage that was found still has to be read to decide whether it supports the claim.

For 3 claims, the quoted passage was found in the source and nothing was flagged. For 2 claims, the passage was found, but a number in the claim is not in it.

The check ran offline, so sources given only as an identifier were read from the local cache. A run with the online lookups fetches their open-access text.

## A number in the claim is not in the passage (claim R3)

The manuscript says, under Discussion (paper.md, line 67): “FRN remains stable during high-memory 3D training with small batch sizes and preserves the brightness cues that EDT regression relies on more effectively than other normalization methods [[38]].”

It cites reference 38. The source text was read from the supplied file arxiv_1911.09737.txt.

The quoted passage was found in the source: “One of the main differences in our proposal is that we do not remove the mean prior to normalization.”

The claim gives 3, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.

## A number in the claim is not in the passage (claim R5)

The manuscript says, under Discussion (paper.md, line 73): “Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory.”

It cites reference 22. The source text was read from the supplied file arxiv_1908.03636.txt.

The quoted passage was found in the source: “We predict at a grid half the spatial resolution of the input image, except for the anisotropic Z axis of Parhyale.”

The claim gives 97 and 4, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.

## The quoted passage was found in the source (claim R1)

The manuscript says, under Results, Consistent performance gains (paper.md, line 55): “For context, [[12]] benchmarked an earlier Cellpose version on this dataset without the texture-latching failure.”

It cites reference 12. The source text was read from the supplied file arxiv_2101.10033.txt.

The quoted passage was found in the source: “Cellpose (Platynereis-Nuclei-CBG) 3.6 0.971 0.971 0.966 0.957 0.931 0.872 0.700 0.299 0.009”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim R2)

The manuscript says, under Materials and Methods, Core Architecture (paper.md, line 127): “both the results reported in their paper and our own experiments confirm that it consistently yields a measurable improvement across datasets compared to, for instance, vanilla Unet-based approaches or even Segformer3d [[33]]”.

It cites reference 28. The source text was read from the supplied file arxiv_2406.16993.txt.

The quoted passage was found in the source: “The U-VixLSTM exhibits superior performance compared to the state-of-the-art networks in the publicly available Synapse, ISIC and ACDC datasets.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim R4)

The manuscript says, under Introduction (paper.md, line 13): “StarDist-3D represents cells as star-convex polyhedra, densely predicting boundary distances along rays evenly distributed over a reference ellipsoid fitted to the data, with final shapes obtained via non-maximum suppression [[21], [22]].”

It cites reference 22. The source text was read from the supplied file arxiv_1908.03636.txt.

The quoted passage was found in the source: “we use rays that are approximately evenly distributed on an ellipsoid representative of the objects in a dataset.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.
