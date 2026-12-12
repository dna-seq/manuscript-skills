# Simulated peer review of Penumbria

For the requested eLife Tools and Resources simulation, the software referee recommends **major revision**, the skeptical reader **major revision** and the microscopy practitioner **major revision**. The strongest result is a practical one. On Parhyale, the same mean conceals a change in which method performs best as the overlap requirement rises. The largest gain, on Mouse Skull, is harder to judge without the scoring and tuning records. Recover those records and identify the released labels first. Claims of optical correction, fewer splits and reliable membrane measurements would require targeted comparisons if retained.

Each referee read the paper in a separate Codex session. I used the software and methods questions because the manuscript offers a tool and a benchmark. A fourth session looked for answers to the anonymized concerns. The integrity, reference and reporting checks of 12 December 2026 and a separate argument map informed my assessment after the referee reads. The same model powered all sessions. The recommendations belong to the simulated referees and cannot predict an editorial decision.

The panel received the plugin’s dated extracts from the [editorial process](https://reviewer.elifesciences.org/author-guide/editorial-process) (15 November 2026) and [journal policies](https://reviewer.elifesciences.org/author-guide/journal-policies) (15 October 2026). No reviewer form was available. The simulation used accept, minor revision, major revision and reject. A five-referee panel would add an advocate for the paper and a reader focused on claims and novelty, at the cost of two more full reads.

## Part 1 · The referees’ reports

### Before review · Licence and format

The integrity check found a possible licence issue in a separate plugin note outside the catalogue supplied to the referees. The [Tools and Resources policy extract](https://reviewer.elifesciences.org/author-guide/journal-policies) dated 15 October 2026 says “relevant code must conform to the Open Source Definition and be deposited in an appropriate public repository”. Because Code availability says “under a non-commercial license” (line 151), verify the terms and the current rule before submission. The dated notes alone cannot establish eligibility.

The [editorial process extract](https://reviewer.elifesciences.org/author-guide/editorial-process) says “The abstract would normally be 150–200 words.” The integrity scan counted 261. This is guidance. The draft has the usual sections and a statement on AI assistance in Methods.

### Referee 1 · Software and methods

**Major revision.** I need identifiable splits, a reproducible metric, comparable tuning records and a way to regenerate the masks. Please reconcile the zebrafish collection and report paired component results or narrow the claims about what the new layers accomplish. The defence located common folds, a score formula, scaling factors, marker construction and successive controls, narrowing my requests to the missing assignments, aggregation, grid, seed and filter details, versioned settings and component effects.

**Summary.** Penumbria predicts a 3D distance map and recovers instances by seeded watershed. A phase filter and multiscale routing extend a recurrent U-Net. On four datasets the authors report gains of up to 38% and a tie with StarDist-3D. The comparison is useful, but I cannot reproduce the ranking from the text and captions.

**Strengths.** The evaluation samples “multiple imaging modalities, cell types, and densities” (Results). Methods specifies “the same folds for validation and testing” across tools, explains integer scaling and places the watershed search on validation images. Reporting the Parhyale tie “with complementary profiles” makes the comparison more useful.

**Major concerns**

1. Training says “3 times on different folds”. Which parent images entered each partition and which guided development? I need the split manifest to interpret performance on new specimens. The baselines’ “recommended settings” in Results leave their tuning opportunities open (SW-1, SW-5).
2. Evaluation counts “true positives” without telling me which prediction wins a contested match. Table 2 averages “percentage difference” yet also averages scores. Show the calculation and paired fold differences behind 38.1%, because Figure 2 reports spread “across images” (SW-2, SW-3, SW-4).
3. Testing just two workflows limits the Abstract’s “state-of-the-art accuracy”. Explain the comparator set and restrict the ranking to it or add the closest distance-regression pipeline (SW-8).
4. Data availability lists “6 annotated images”, while the Abstract gives “seven volumes”. Reconcile them and describe how the “hand-labeled” targets were delimited and checked (SW-9, SW-10).
5. Methods says “threshold the output of morphological reconstruction” and also “h-dome-derived seeds”. I could generate different masks from these descriptions. Give the marker calculation, confidence statistic and selected validation settings (SW-11, SW-12).
6. Optical preprocessing gives “indices j∈{3,4,12}” but leaves the sampled functions and real encoder input uncertain. Figure 4 says the layer “corrects optical aberrations”. Test recovery against known aberrations or present that as a hypothesis (SW-14, SW-16).
7. What enforces the routing section’s “only confident if evidence remains consistent” across both paths? Since the “15% performance increase” includes hints, I need a matched count by object size to infer fewer “split errors” (SW-17, SW-18, SW-19).
8. The Abstract proposes “quantifying membrane dynamics”. Report the observed strict overlaps and reserve this application for validation against membranes (SW-23).

**Minor concerns.** Results says “We therefore report Cellpose-SAM zero-shot performance.” Label the Platy-CBG comparison and leave the reason for the failure open (SW-6, SW-7). In Methods, clarify the grid for “foreground values rescaled” and the control behind “+0.11%” (SW-26, SW-15). In Core Architecture, substantiate “significantly reduces false positives” and “our own experiments” or give the rationale alone (SW-20, SW-21). Qualify “consistency over all IoU-thresholds” in Table 2 and “downsampling the image” in Discussion (SW-22, SW-27). In the Abstract, distinguish “end-to-end GPU inference” from the primary path and time “easily and quickly trained” or describe the setup. When ready, identify the tested release behind “Code is available” (SW-24, SW-25, SW-13).

### Referee 2 · Evidence for the claims

**Major revision.** The tuning comparison, matching rule, Fourier implementation and six-image versus seven-volume description materially affect interpretation and reuse. The defence identified the two tested tools, strict overlaps and a combined routing experiment, narrowing the outstanding issues to the wider ranking, membrane accuracy and the effect specific to routing.

**Summary.** Penumbria brings distance regression and watershed segmentation together with a Zernike filter and a routed multiscale branch. I see a useful comparison across four datasets, with the largest reported relative gain on Mouse Skull. The weak step is inferring physical correction, necessary agreement across scales and reliable membrane measurements from instance overlap.

**Strengths.** The Methods identify the closest predecessors as “Scherr et al” and “Lux and Matula”. Results reports a crossover where “StarDist-3D leads at lower IoU thresholds”, and discloses a failure “when finetuned”. These details let readers judge where each pipeline works well.

**Major concerns**

1. Results gives “0.732, a 38.1% improvement”. I would first compare the validation searches on Mouse Skull. Training refers to “different folds”, while Methods says “we developed these modifications in turn”. Which source images were held out throughout design? Show the parent units and timing (SK-1, SK-2, SK-3).
2. In Evaluation, “the number of true positives” depends on how competing matches are assigned. Figure 2 reports variation “across images”. Give the common assignment rule and paired fold differences before inferring consistency (SK-4, SK-5).
3. The Abstract’s “state-of-the-art accuracy” extends beyond the two methods tested. Explain the scope and the two architectural additions together (SK-6).
4. The Discussion’s “correction for optical aberrations” needs a direct test. The Methods phase equation ending in “eiΦ” also leaves open how the transformed spectrum becomes real input. Specify the grid and inverse before interpreting an improvement in the score (SK-9, SK-10).
5. The routing section attributes a gain to a layer “in combination with this regularization”. A comparison against direct fusion with the same hints could isolate routing. The words “only confident” require a rule constraining all paths. Measure “split errors” under fixed tiling before attributing shape preservation to routing (SK-13, SK-14, SK-15).
6. The Abstract’s “strong boundary accuracy” needs validation at the surface the authors intend to measure. Its “seven volumes” also need a crosswalk to “6 annotated images” in Data availability before I can assess reuse (SK-19, SK-20).

**Minor concerns.** The Platy-CBG result reports “zero-shot performance”, an exception that belongs with the headline comparison (SK-7). In Results and optical preprocessing, replace the two claims prefaced “To our knowledge” with the observed tie and the proposed module unless priority can be bounded (SK-8, SK-12). Separate dropout from phase in the “baseline network” comparison (Methods, SK-11). Core Architecture needs evidence for “optimal normalization” and “our own experiments”. Discussion should qualify “tied to the underlying architectures” (SK-16, SK-17, SK-18). In the Abstract qualify “GPU inference” and document or temper “easily and quickly” (SK-21, SK-22).

### Referee 3 · Microscopy and practical use

**Major revision.** I need to know which of the seven benchmark volumes I can obtain from the six listed images. I would find the resource useful with the claims limited to the tested workflows, labelled compartments and observed gains. The defence identified the nuclear datasets and the competing approaches already discussed, narrowing my questions to the zebrafish contour, downstream measurements and what the comparator set represents.

**Summary.** The authors separate cells by seeded watershed on 3D distance maps and supply hand-labelled zebrafish data. The four comparisons suggest an advantage over Cellpose-SAM and a lead or tie against StarDist-3D. For a lab choosing software, the important questions are what structures the labels represent and which measurements have been tested.

**Strengths.** Sampling “unusually bright background patches, and unusually dark foreground patches” in Methods addresses real confocal failure modes. The authors describe “overlapping tiles” at inference and show why the choice of overlap matters in Results, where “Penumbria maintains performance at stricter overlap requirements”.

**Major concerns**

1. Discussion proposes “membrane dynamics and protein localization”. Three of the four dataset names in Evaluation specify nuclei. Give the labelled compartment for every dataset and demonstrate the downstream measurement or describe a possible use (FP-1).
2. Given the Abstract’s “state-of-the-art accuracy” and the Introduction’s account of “EmbedSeg”, why are the two selected baselines representative? I would also need the “recommended settings” cited in Results and each method’s validation opportunities to interpret the margin (FP-2, FP-3).
3. Discussion cites “small but consistent performance gains” for optical correction. Adaptive Optical Preprocessing specifies a “learned phase mask” without a reproducible mapping back to intensities. Can the filter restore a known degradation before the network segments the image? (FP-7, FP-8)
4. In the routing section, “reducing split errors” is a measurable prediction. Test it by object extent, holding the tile and watershed steps fixed (FP-9).
5. To reconcile “6 annotated images” in Data availability with “seven labeled image cubes” in Preprocessing, trace each cube to its source fish, labels and fold. Given the reported “low SNR and dense cell packing”, how were touching, uncertain and dim objects reviewed? (FP-10, FP-11)
6. In Evaluation, “thresholds between 0.1 and 0.9” admit competing matches. State the common rule for a single prediction covering two objects (FP-12).

**Minor concerns.** Repeating a failure on “multiple machines” in Results cannot isolate a release effect (FP-4). In Discussion, separate “downsampling the image” from spacing the predictions and distinguish “eccentric” shapes from failures of star-convexity (FP-5, FP-6). In preprocessing, give the label interpolation and plane alignment behind “Upsampling factors in z” (FP-13).
