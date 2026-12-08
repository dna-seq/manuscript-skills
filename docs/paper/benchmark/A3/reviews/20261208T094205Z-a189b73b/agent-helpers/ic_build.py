# /// script
# requires-python = ">=3.11"
# ///
"""Build the integrity check's stage-report.md and findings.json from one list, so the
evidence quotes are the report's own sentences. Written for the A3 benchmark run."""
import json, sys
from pathlib import Path

RUN = Path(sys.argv[1])
OUT = RUN / "manuscript-integrity-check"
PAPER = Path(sys.argv[2]).read_text(encoding="utf-8")

F = []
def f(id, cat, section, quote, summary, lead, rest, action, sev, stage, conf, decision=False, options=None, looked_in=None):
    F.append(dict(id=id, category=cat, section=section, quote=quote, summary=summary, lead=lead, rest=rest,
                  action=action, severity=sev, stage=stage, confidence=conf, decision=decision,
                  options=options, looked_in=looked_in))

# ---------- Fix now ----------
f("IC-1", "Numbers and statistics", "Data availability",
  "6 annotated images of confocal h2bgcamp neurons in zebrafish.",
  "The zebrafish dataset is seven volumes in two places and six in a third.",
  "The released zebrafish dataset is described as seven volumes in the Abstract and Methods but as six images in the Data availability statement.",
  "The Abstract says “a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes” and Data preprocessing says “seven labeled image cubes from zebrafish neurons (N = 1,543)”, while Data availability says “6 annotated images of confocal h2bgcamp neurons in zebrafish.” A reader cannot tell whether one volume is withheld (for example a test volume) or whether one of the counts is wrong, and the dataset is a contribution the Abstract names.",
  "Give one count everywhere; if one volume is held back, say which and why, and give the neuron count of what is released.",
  "major", "now", "confirmed")
f("IC-2", "Reporting and availability", "Data availability", None,
  "The released zebrafish dataset has no location, though the Abstract presents it as released.",
  "The Abstract presents the zebrafish dataset as a released resource, but the Data availability statement names no repository, accession, DOI or link.",
  "The Abstract says “We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes”. For a paper submitted as a tool and resource, a dataset that a reader cannot find does not yet support that sentence, and the three public datasets are named only by citation, with no download location or version.",
  "Deposit the volumes and labels (Zenodo, the BioImage Archive or similar), give the DOI or accession in Data availability, and name where each of the three public datasets was downloaded from.",
  "major", "now", "confirmed", looked_in=["Abstract", "Data preprocessing", "Data availability", "Code availability", "Additional files"])
f("IC-3", "Claims and evidence", "Abstract",
  "Penumbria outperforms Cellpose-SAM on all four and StarDist-3D on three",
  "“Outperforms Cellpose-SAM on all four” counts a zero-shot Cellpose-SAM on Platynereis.",
  "The Abstract counts Platynereis among the four datasets where Penumbria outperforms Cellpose-SAM, but on that dataset the Results report Cellpose-SAM without training on it.",
  "The Results say: “Cellpose-SAM produced much lower results here when finetuned [...] We therefore report Cellpose-SAM zero-shot performance.” A model trained on the dataset is compared with one that never saw it, so this comparison shows a failure of the fine-tuned release, not that Penumbria is more accurate than a trained Cellpose. The sentence that EmbedSeg reported an earlier Cellpose without this failure is borne out by EmbedSeg's own table (Cellpose trained on Platynereis-Nuclei-CBG reaches 0.971 at the lowest threshold), which makes the gap more likely a property of this run than of Cellpose.",
  "Either report a trained Cellpose (the earlier Cellpose 3D model, as EmbedSeg did) on Platynereis, or say in the Abstract and Results that the Platynereis comparison is with zero-shot Cellpose-SAM and count three datasets, not four.",
  "major", "now", "confirmed", decision=True,
  options=["Train and report the earlier Cellpose version on Platynereis, so that all four comparisons are with a trained model.",
           "Keep the zero-shot result and reword the Abstract to say Penumbria outperforms a trained Cellpose-SAM on three datasets and a zero-shot Cellpose-SAM on the fourth."])
f("IC-4", "Claims and evidence", "Abstract",
  "achieves state-of-the-art accuracy across morphologically distinct cell populations and imaging conditions",
  "“State-of-the-art” rests on two baselines; EmbedSeg's own numbers on two datasets go unused.",
  "“State-of-the-art accuracy” rests on a comparison with two methods, while the paper takes two of its four datasets from EmbedSeg, whose authors published results on them, and compares with neither EmbedSeg nor other 3D methods it cites.",
  "EmbedSeg's paper (https://arxiv.org/abs/2101.10033) reports per-threshold scores for EmbedSeg, StarDist-3D and Cellpose on Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG; on Mouse-Skull its EmbedSeg row averages about 0.64 over the nine thresholds (0.837 at the lowest, 0.053 at the highest), against Penumbria's reported 0.732. Whether Penumbria leads EmbedSeg cannot be read from the paper, because the test images may differ and EmbedSeg was not run. PlantSeg, which the Introduction cites, and a plain 3D U-Net or nnU-Net with the same watershed are also absent. A claim of the best accuracy needs the strongest comparators on the same data.",
  "Either add EmbedSeg (and a plain 3D U-Net with the same post-processing) to the benchmark, or replace “state-of-the-art” with what was shown: higher mean average precision than Cellpose-SAM and StarDist-3D on these four datasets.",
  "major", "now", "confirmed", decision=True,
  options=["Add EmbedSeg and a plain 3D U-Net with the same watershed post-processing to the benchmark on all four datasets.",
           "Replace “state-of-the-art accuracy” in the Abstract with “higher accuracy than Cellpose-SAM and StarDist-3D on four datasets”."])
f("IC-5", "Numbers and statistics", "Results, Evaluation on challenging 3D microscopy datasets",
  "the standard deviation was calculated for each threshold across all images",
  "Three runs per method are made but their spread is never reported; no difference is tested.",
  "Each method ran three times per dataset, but the paper reports the spread across images only, never across runs, and gives no interval or test for any difference.",
  "Without the run-to-run spread a reader cannot tell whether “ties StarDist-3D at a mean mAP of 0.443”, the 9.5% lead on Platynereis or the per-layer gains are larger than retraining noise. The number of test images per dataset is not stated either, so the image-level standard deviation cannot be turned into an interval.",
  "Report each method's mean and spread over the three runs per dataset (or an interval from a paired bootstrap over test images), and the number of test images per dataset.",
  "major", "now", "confirmed")
f("IC-6", "Claims and evidence", "Materials and Methods, Adaptive Optical Preprocessing",
  "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to +1.45% in Parhyale.",
  "Zernike-layer gains of 0.11% to 1.45% are called robust, below the paper's own noise margin.",
  "The Zernike layer's gains of +0.11% to +1.45% are called “robust” and said to “confirm the utility” of the layer, while the next section treats changes within 0.5% as noise.",
  "The Scaled Grid GeoCaps section says “results for all other datasets remained within a noise margin of 0.5%”. By that yardstick at least the zebrafish gain is noise, and no spread over runs is given for any of them; the Discussion calls them “small but consistent”. The Zernike layer is one of the two contributions the Abstract names.",
  "Give the per-dataset gains with their spread over the three runs, and word the conclusion to match: a gain on the datasets where it exceeds the run-to-run spread, none shown elsewhere.",
  "major", "now", "confirmed")
f("IC-7", "Claims and evidence", "Materials and Methods, Scaled Grid GeoCaps Layer",
  "While we do not provide a formal improvement table for this tuning, we found that the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset",
  "The Scaled Grid GeoCaps layer's 15% gain has no table, yet the Discussion cites ablations.",
  "The second named contribution, the Scaled Grid GeoCaps layer, rests on a 15% gain on one dataset for which no table is given, yet the Discussion says ablation experiments demonstrated its value “(Online Methods)”.",
  "The Discussion reads: “Further ablation experiments demonstrated that this layer is particularly important for preserving coherent shapes of large objects beyond the network’s effective receptive field (Online Methods).” The paper has no section called Online Methods, and the Methods say no formal table is provided. The localized feature distillation, a part of the layer's training, is not ablated on its own.",
  "Add the ablation table (with and without the layer, and with and without the label hints, on all four datasets, with spread over runs), and point the Discussion to it by its table number.",
  "major", "now", "confirmed")
f("IC-8", "Methods and reproducibility", "Materials and Methods, Adaptive Optical Preprocessing",
  "representing longitudinal shift, defocus, and primary spherical aberration",
  "The Zernike modes j=3, 4, 12 are named three different ways and their index convention is not stated.",
  "The three Zernike modes the layer uses are named differently in three places, and the paper does not say which index convention j follows.",
  "Methods: indices j∈{3,4,12} are “longitudinal shift, defocus, and primary spherical aberration”; the Discussion: “low-order, primarily rotationally symmetric modes [...] such as defocus and spherical aberration”; the Abstract: “optical aberrations such as defocus and tilt”. Tilt is not rotationally symmetric, and in the common single-index conventions j=3 is a tilt (Noll) or an astigmatism (OSA/ANSI), not a longitudinal shift; primary spherical aberration is j=11 in Noll's convention. The layer uses the 3D extension on the unit ball (Canterakis), whose indexing is different again. A reader cannot rebuild the layer from the text.",
  "State the convention (Noll, OSA/ANSI or the 3D indexing of Canterakis) and the (n, m) or (n, l, m) of each mode used, and make the Abstract, Results and Discussion name the same modes.",
  "major", "now", "confirmed")
f("IC-9", "Claims and evidence", "Results, Design choices for Penumbria",
  "This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain",
  "That the Zernike layer corrects optical aberrations is asserted, not tested.",
  "That the Zernike layer corrects optical aberrations is stated as what it does, but nothing in the paper tests it: the only evidence is a small change in segmentation accuracy.",
  "The layer multiplies the Fourier transform of the intensity volume by a learned phase, which is a learned filter on the image; whether its learned coefficients match the aberrations of each microscope, or whether it helps more on aberrated data, is not shown (no synthetic aberration, no learned coefficients per dataset, no comparison with an unconstrained learned filter). The Abstract repeats it as a capability (“to deal with optical aberrations such as defocus and tilt”).",
  "Either show it (apply known defocus or spherical aberration to a dataset and report what the layer learns and recovers), or describe the layer as a learnable frequency-domain filter parameterised by Zernike modes, inspired by aberration correction.",
  "major", "now", "candidate", decision=True,
  options=["Add a test with synthetic known aberrations and report the learned coefficients per dataset.",
           "Describe the layer as a learnable Zernike-parameterised frequency filter inspired by aberration correction, without claiming that it corrects aberrations."])
f("IC-10", "Claims and evidence", "Abstract",
  "supporting instance reconstruction without shape priors and permitting end-to-end GPU inference",
  "The Abstract's end-to-end GPU inference belongs to an auxiliary variant the benchmark did not use.",
  "The Abstract presents end-to-end GPU inference as a property of Penumbria, but the Methods say it holds only for an auxiliary variant with simple thresholding, whose results are only in the supplement.",
  "Methods: “because simple thresholding introduces minor performance fluctuations between different datasets, we treat this GPU-optimized pipeline as an auxiliary result”. The benchmarked pipeline uses the h-dome transform, and no runtime of either is reported.",
  "Say in the Abstract that a GPU-only variant exists with lower or less stable accuracy, or move the phrase out of the Abstract; report inference time and memory for the benchmarked pipeline.",
  "major", "now", "confirmed")
f("IC-11", "Claims and evidence", "Abstract",
  "on which Penumbria can be easily and quickly trained",
  "“Easily and quickly trained” and “as well on a lab desktop” are unmeasured.",
  "The Abstract says Penumbria “can be easily and quickly trained”, and the Methods that it was trained on an RTX 4090 “to ensure it performs as well on a lab desktop as on an HPC”, but no training time, memory use or desktop-versus-cluster comparison is reported.",
  "This run could not check either claim against anything in the paper. Training runs “for up to 120,000 iterations” with 300 Optuna trials for post-processing, which a reader cannot translate into hours. For a tool paper, the cost to a new user is part of the claim.",
  "Report training and post-processing time and peak GPU memory per dataset on both machines, or remove “easily and quickly” and the desktop sentence.",
  "major", "now", "confirmed")
f("IC-12", "Claims and evidence", "Abstract",
  "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization.",
  "Downstream uses (membrane dynamics, protein localisation) are claimed but never tried.",
  "The Abstract and Discussion say Penumbria's boundary accuracy supports measuring membrane dynamics and protein localisation, but no such analysis is in the paper.",
  "The evidence is a higher mean average precision at strict overlap thresholds on nuclear and neuronal datasets; none of the four datasets is a membrane stain, and no downstream measurement is compared between methods (a measured surrogate presented as the outcome).",
  "Write “could support” and name it as a prospect in the Discussion, or add one downstream measurement whose error is compared across the three methods.",
  "major", "now", "confirmed")
f("IC-13", "References", "Discussion",
  "Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory.",
  "The Discussion's account of StarDist-3D's weakness contradicts the StarDist-3D paper.",
  "The Discussion explains StarDist-3D's drop at high overlap thresholds by a fourfold downsampling forced by GPU memory, which the StarDist-3D paper does not describe.",
  "The StarDist-3D paper (reference 22, https://arxiv.org/abs/1908.03636) says “We predict at a grid half the spatial resolution of the input image, except for the anisotropic Z axis of Parhyale” and gives the reason as “To save computation and memory [...] since a dense (i.e., per input pixel) output is often not necessary”; the input image is not downsampled, and 97 is 96 rays plus one probability, a number the source does not print. The paper does not say which grid its own StarDist-3D runs used, and the sentence “This loss of resolution explains why StarDist-3D scores tend to drop off at higher IoU thresholds” is an explanation no experiment in the paper tests. The parallel explanation for Cellpose (“fundamentally limited by a lack of axial coherence”) is untested in the same way.",
  "State the StarDist-3D grid used in the benchmark, correct the description to the source's, and present both architectural explanations as hypotheses, or test one (StarDist-3D at grid 1 on a cropped volume).",
  "major", "now", "confirmed")
f("IC-14", "Claims and evidence", "Results, Consistent performance gains across datasets and IoU thresholds",
  "To our knowledge, this is the first method to match StarDist-3D on Parhyale",
  "Two priority claims (“first”) rest on no reported search.",
  "Two priority claims rest on no reported literature search: “the first method to match StarDist-3D on Parhyale” and “the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline”.",
  "The first is also hard to state at all, since results on Parhyale depend on the split and metric (the StarDist-3D paper introduced the dataset's benchmark with its own split). Learned phase masks are common in computational microscopy, so the second needs the search that rules out prior learnable Zernike-parameterised layers. “To our knowledge” does not replace the search.",
  "Remove both “first” sentences, or report the search (databases, terms, date) that supports each.",
  "major", "writing", "confirmed")
f("IC-15", "Methods and reproducibility", "Consistent performance gains across datasets and IoU thresholds",
  "The baseline methods were trained with their recommended settings (supplementary Material).",
  "Penumbria's post-processing is tuned for 300 trials per dataset; the baselines' tuning is not described.",
  "Penumbria's watershed parameters are tuned with 300 Optuna trials on each dataset's validation images and it uses eight-fold test-time augmentation, while the baselines ran with “their recommended settings”, described only in a supplement this run did not have.",
  "Equal tuning effort is what makes a benchmark fair: StarDist-3D, for one, has its own threshold optimisation on validation data, and whether it ran, and whether the baselines used test-time augmentation, decides how much of the gap is the model and how much the tuning. The “multiple configurations” tried for Cellpose-SAM on Platynereis are not described either.",
  "In the main Methods, state for each baseline its version, training length, the thresholds tuned and on which images, and whether test-time augmentation was used; if the baselines were not tuned as much, tune them or say so beside the results.",
  "major", "now", "candidate")
f("IC-16", "References", "Materials and Methods, Core Architecture",
  "both the results reported in their paper and our own experiments confirm that it consistently yields a measurable improvement across datasets compared to, for instance, vanilla Unet-based approaches or even Segformer3d",
  "Reference 28 tested U-vixLSTM on organ and skin datasets, not against Segformer3d; the own experiments are not shown.",
  "The choice of U-vixLSTM is justified by results in its paper and by the authors' own experiments, but the cited paper evaluates it on organ and skin-lesion datasets (Synapse, ISIC, ACDC), not on microscopy and not against Segformer3d, and the own experiments are not reported.",
  "The cited paper's claim is: “The U-VixLSTM exhibits superior performance compared to the state-of-the-art networks in the publicly available Synapse, ISIC and ACDC datasets.” (https://arxiv.org/abs/2406.16993, now published in Neural Networks 2025, https://doi.org/10.1016/j.neunet.2025.107925). Without a backbone comparison on cell data a reader cannot tell how much of Penumbria's lead comes from the backbone, the three additions or the post-processing.",
  "Report the backbone comparison on the four datasets (U-vixLSTM against a 3D U-Net with the same training and post-processing), or narrow the sentence to what reference 28 shows.",
  "minor", "now", "confirmed")
f("IC-17", "Claims and evidence", "Discussion",
  "preserves the brightness cues that EDT regression relies on more effectively than other normalization methods",
  "FRN's advantages are asserted without data; the citation supports only that FRN does not subtract the mean.",
  "The case for Filter Response Normalization rests on assertions without data: it “preserves the brightness cues [...] more effectively than other normalization methods”, “significantly reduces false positives” and “represents the optimal normalization choice”.",
  "Reference 38 (https://arxiv.org/abs/1911.09737) supports only part of it: “One of the main differences in our proposal is that we do not remove the mean prior to normalization.” FRN still divides each channel by its own second moment, so absolute brightness is not kept as such. No comparison of normalisations on these datasets is reported, and “significantly” implies a test that is not there.",
  "Add the normalisation comparison you ran (FRN against BatchNorm, GroupNorm, InstanceNorm) or reword to what reference 38 shows and drop “significantly” and “optimal”.",
  "minor", "now", "confirmed")
f("IC-18", "Methods and reproducibility", "Materials and Methods",
  "with foreground values rescaled between -2.0 and +20.0 per cell and background set at -5.0",
  "Several design constants are given without where their values come from.",
  "Several constants that shape the method are given without a reason for their value: the heatmap target range (−2.0 to +20.0, background −5.0), label hints “during 20% of training”, the learning rate of 1e-4 with SGD, 120,000 iterations, 300 Optuna trials, and skipping test-time augmentation on “the darkest percentile”.",
  "Referees read an unexplained constant as tuning on the test data. The crop sizes and upsampling factors do have a reason (divisibility by 32 and the anisotropy), and the Zernike indices one by experiment; the others do not. Only you know where each value came from.",
  "For each, say in a clause whether it came from a source, a pilot on validation data, or was chosen by hand, and whether results move when it changes.",
  "minor", "now", "candidate")
f("IC-19", "Methods and reproducibility", "Training and Inference",
  "Each algorithm is run 3 times on different folds for each dataset.",
  "The folds are described two ways, and the test-set sizes are missing.",
  "The split is described two ways: “We evaluated each algorithm on the same data folds across runs” and “Each algorithm is run 3 times on different folds for each dataset.”",
  "The likely meaning is three folds, the same three for every method, but the reader also needs the number of training, validation and test volumes per dataset, and whether the reported numbers pool the three folds. For EmbedSeg's datasets, saying whether its published split was kept would let readers compare with EmbedSeg's numbers.",
  "Describe the split once in Methods: folds, volumes per role and dataset, and whether EmbedSeg's and StarDist-3D's published splits were used.",
  "minor", "now", "confirmed")
f("IC-20", "Writing and clarity", "Results, Evaluation on challenging 3D microscopy datasets",
  "Performance was measured using mean average precision (MaP) at intersection-over-union (IoU) thresholds between 0.1 and 0.9",
  "The metric is called mean average precision but defined as TP/(TP+FP+FN); MaP and mAP alternate.",
  "The metric is called mean average precision but is defined as “dividing the number of true positives by the sum of true positives, false positives, and false negatives”, which is the matching accuracy used by StarDist and EmbedSeg, not average precision in the object-detection sense.",
  "The paper writes it both “MaP” and “mAP”. The “percentage lead” is “the average percentage difference between the best and second-best methods, computed by averaging MaPs across all IoU thresholds”, which leaves open whether it is the ratio of the averages or the average of the per-threshold ratios; the two differ when scores near 0.9 are close to zero. The new high-to-low ratio is introduced without saying why a reader should prefer it to the scores at 0.5 and 0.75.",
  "Name the metric as defined (accuracy, as in StarDist), use one abbreviation, give the formula for the percentage lead, and say what the high-to-low ratio adds.",
  "minor", "writing", "confirmed")
f("IC-21", "Claims and evidence", "Discussion",
  "Finally, it is worth noting that Penumbria’s effectiveness depends on the availability of training data, as the morphological postprocessing parameters require tuning.",
  "The training-data limitation is stated without what it costs a user.",
  "The limitation that Penumbria needs training data is stated without its cost to a user: how many annotated cells or volumes a new dataset needs, and what happens without them.",
  "Cellpose-SAM is offered zero-shot; Penumbria is trained from scratch per dataset, so a user without labels cannot use it at all. The zebrafish set of 1,543 neurons gives one data point, but no learning curve is shown.",
  "Add one clause with the cost (no pretrained model; each dataset needs labelled volumes, at least N cells in this paper), from the training sets you used.",
  "minor", "writing", "confirmed")
f("IC-22", "Misplaced detail", "Materials and Methods, Adaptive Optical Preprocessing",
  "Ablation results against the baseline network ([Table 3](#tbl3)) confirm the utility of the Zernike phase layer.",
  "Ablation results sit in Methods (Zernike layer and Scaled Grid GeoCaps layer).",
  "Both ablation results, the Zernike layer's gains with Table 3 and the Scaled Grid GeoCaps layer's 15% on Mouse Skull, are reported only in Methods, where a reader of the Results will not find them.",
  "The Results section reports only the comparison with the baselines, so the evidence for the two named contributions never appears in the section that presents results.",
  "Move both ablations to a Results subsection; Methods keeps how each ablation was run and a pointer.",
  "minor", "writing", "confirmed")
f("IC-23", "Writing and clarity", "Materials and Methods",
  "[[7], [1], [1]]: [128, 128, 128]",
  "The upsampling factors are written like citation brackets, and module names vary.",
  "The upsampling factors and crop sizes are written as “[[7], [1], [1]]: [128, 128, 128]”, which renders as citations of references 7 and 1; and the two new layers carry several names.",
  "The mechanical scan read “[128]” as a citation of a reference that does not exist. The input layer is the “Global Zernike Phase Layer”, “Global Zernike Layer” and “Zernike phase layer”; the other is the “Scaled Geocaps Layer”, “Scaled Grid Geocaps” and “Scaled GeoCaps (SGG)”, and Core Architecture says “adding the Zernike phase layer on top of a Scaled GeoCaps (SGG) layer”, although one sits at the input and the other feeds the bottleneck. The equation names its output “Xaberrated” for what the text calls a correction, and leaves out the inverse transform.",
  "Write factors as (7, 1, 1) and sizes as 128 × 128 × 128; pick one name per layer; fix the “on top of” sentence and the equation.",
  "minor", "writing", "confirmed")
f("IC-24", "References", "References",
  "39. von (1934). Beugungstheorie des schneidenverfahrens und seiner verbesserten form der phasenkontrastmethode.",
  "Two reference entries name the wrong authors (Zernike as “von”; U-Net without Ronneberger).",
  "Two reference entries name the wrong authors: Zernike's 1934 paper is attributed to “von”, and the U-Net paper to “Fischer, Brox” without its first author, Ronneberger.",
  "Both DOIs resolve to the intended works (https://doi.org/10.1016/s0031-8914(34)80259-5 and https://doi.org/10.1007/978-3-319-24574-4_28). Seven other entries have no identifier (Geirhos 2018, Xiao 2021, d’Ascoli 2021, Ioffe 2015, Schwiegerling 2016, Canterakis 1999, Sabour 2017); they are known works, mostly conference papers Crossref does not index, so this is a matter of adding the arXiv or proceedings links.",
  "Correct the two author lists and add identifiers to the seven entries.",
  "minor", "writing", "confirmed")
f("IC-25", "Journal fit", "Abstract",
  "Quantitative analysis of three-dimensional cellular architecture is fundamental to understanding tissue organization, disease progression, and drug response.",
  "The Abstract has 261 words; eLife suggests 150 to 200.",
  "The Abstract has about 261 words; eLife's author guide says “The abstract would normally be 150–200 words.”",
  "This is a recommendation, not a limit (eLife author guide, https://reviewer.elifesciences.org/author-guide/editorial-process, as recorded in the plugin's catalogue on 2026-11-15; the page was not re-read in this run). The two architecture sentences are the easiest to shorten.",
  "Shorten the Abstract to about 200 words once the claims above are settled.",
  "minor", "journal", "confirmed")
f("IC-26", "Submission package", "Additional information", None,
  "No competing-interests statement; the code has no release or archive, under a non-commercial licence.",
  "There is no competing-interests statement, and the code repository has no release, tag or archived copy; its licence is described as non-commercial and GitHub does not recognise the licence file.",
  "These wait until the code and results are final. Whether eLife accepts a non-commercial licence for a Tools and Resources paper was not checked in this run, because its software policy page was not read.",
  "Before submission: add a competing-interests statement, tag the release used for the paper, archive it (Zenodo or Software Heritage) and cite the DOI; check eLife's software and licence policy.",
  "minor", "final", "confirmed", looked_in=["Additional information", "Code availability", "Funding", "Author Contributions"])

# ---------- write findings.json and the report ----------
for x in F:
    if x["quote"] is not None:
        assert x["quote"] in PAPER, (x["id"], x["quote"])

groups = [("now", "Fix now: the science and the evidence"), ("writing", "Then the writing"),
          ("journal", "Once you have chosen the journal"), ("final", "Before submission, once the code is final")]
sevword = {"blocker": "Blocker", "major": "Major", "minor": "Minor", "info": "Optional"}

head = Path(sys.argv[3]).read_text(encoding="utf-8")
tail = Path(sys.argv[4]).read_text(encoding="utf-8")
out = [head.rstrip() + "\n"]
for key, label in groups:
    items = [x for x in F if x["stage"] == key]
    if not items:
        continue
    out.append(f"\n## {label}\n")
    order = {"blocker": 0, "major": 1, "minor": 2, "info": 3}
    for x in sorted(items, key=lambda x: order[x["severity"]]):
        q = f" The passage ({x['section']}): “{x['quote']}”" if x["quote"] else f" Looked in: {', '.join(x['looked_in'])}."
        out.append(f"\n**{sevword[x['severity']]}.** {x['lead']}{q} {x['rest']} What to do: {x['action']}" +
                   (" This is your decision." if x["decision"] else "") + f" ({x['id']})\n")
out.append("\n" + tail.strip() + "\n")
report = "".join(out)
rp = OUT / sys.argv[5]
rp.write_text(report, encoding="utf-8")

recs = []
for x in F:
    r = {k: x[k] for k in ("id", "category", "section", "quote", "summary", "action", "severity", "stage",
                           "confidence", "decision")}
    r["detail"] = x["rest"] if len(x["rest"]) < 700 else x["rest"][:x["rest"].rfind(". ", 0, 690) + 1]
    if x["looked_in"]:
        r["looked_in"] = x["looked_in"]
    if x["options"]:
        r["options"] = x["options"]
    r["evidence"] = [{"path": "stage-report.md", "quote": x["lead"]}]
    recs.append(r)
dismissed = json.loads(Path(sys.argv[6]).read_text(encoding="utf-8"))
doc = {"skill": "manuscript-integrity-check", "findings": recs, "changes": [],
       "dismissed": dismissed["dismissed"], "not_checked": dismissed["not_checked"]}
(OUT / sys.argv[7]).write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(recs), "findings;", rp)
