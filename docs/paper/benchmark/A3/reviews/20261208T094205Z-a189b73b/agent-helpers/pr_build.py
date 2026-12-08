# /// script
# requires-python = ">=3.11"
# ///
"""Part 2 of the A3 peer review and its findings.json, from one list."""
import json, sys
from pathlib import Path

W = Path(sys.argv[1]); PAPER = Path(sys.argv[2]).read_text(encoding="utf-8")
head = Path(sys.argv[3]).read_text(encoding="utf-8")
I = []
def item(id, stage, cat, sev, quote, lead, raised, body, action, ids, decision=False, options=None, looked_in=None, section=""):
    I.append(dict(id=id, stage=stage, category=cat, severity=sev, quote=quote, lead=lead, raised=raised, body=body,
                  action=action, ids=ids, decision=decision, options=options, looked_in=looked_in, section=section))

item("PR-1", "now", "Methods and reproducibility", "major",
     "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against.",
     "It is not stated that the test volumes were kept out of every tuning step, and the split is described two ways.",
     "Referee 2 (major concern 1) and Referee 1 (major concern 5)",
     "Read literally, validation and test are the same folds, and the post-processing is tuned on the validation images; the Results say the runs use “the same data folds” and the Methods “different folds”. No volume counts per role are given. The closer reading found no sentence that settles it.",
     "A paragraph in Methods fixes the description: the folds, the volumes per role and dataset, and that test volumes were never used for early stopping, Optuna tuning or choosing the Zernike modes. If they were, this needs new analysis on a disjoint test split, and every number in the Abstract follows from it.",
     ["SK-1", "EV-6", "EV-7"], section="Materials and Methods, Training and Inference")
item("PR-2", "now", "Claims and evidence", "major",
     "The baseline methods were trained with their recommended settings (supplementary Material).",
     "Penumbria was tuned per dataset while the baselines ran at their recommended settings.",
     "Referee 1 (major concern 3), Referee 2 (major concern 2) and Referee 3 (major concern 3)",
     "Penumbria gets 300 Optuna trials over five post-processing parameters, dataset-specific upsampling and eight-fold test-time augmentation; whether StarDist-3D's and Cellpose-SAM's own thresholds were tuned on the same validation images is not said in the main text (the supplement holding the settings was not available to this review).",
     "If the baselines were tuned the same way, a table in Methods saying so closes it. If not, this needs new runs: the baselines' thresholds optimised on the same validation images (StarDist-3D has its own optimiser), or Penumbria also reported with untuned post-processing.",
     ["EV-4", "SK-2", "CH-4"], section="Results, Consistent performance gains across datasets and IoU thresholds")
item("PR-3", "now", "Claims and evidence", "major",
     "We therefore report Cellpose-SAM zero-shot performance.",
     "One of the four Cellpose-SAM comparisons is against an untrained model, but the Abstract counts it.",
     "Referee 1 (major concern 1), Referee 2 (major concern 9) and Referee 3 (major concern 4)",
     "On Platynereis, fine-tuned Cellpose-SAM failed and its zero-shot result is reported, yet the Abstract says Penumbria “outperforms Cellpose-SAM on all four”. The paper itself notes that EmbedSeg trained an earlier Cellpose on this dataset without the failure.",
     "The narrower claim costs a sentence: say in the Abstract and Introduction that the fourth comparison is with zero-shot Cellpose-SAM. The alternative is new work: train the earlier Cellpose on Platynereis and report it.",
     ["EV-1", "SK-9", "CH-3"], decision=True,
     options=["Reword the Abstract and Introduction: Penumbria outperforms a trained Cellpose-SAM on three datasets and a zero-shot Cellpose-SAM on Platynereis.",
              "Train and report the earlier Cellpose version on Platynereis, so that all four comparisons are with a trained model."],
     section="Results, Consistent performance gains across datasets and IoU thresholds")
item("PR-4", "now", "Claims and evidence", "major",
     "Our method is most similar to the work carried out by Scherr et al",
     "The benchmark lacks the baseline that separates architecture from pipeline, and EmbedSeg.",
     "Referee 1 (major concern 2) and Referee 2 (major concern 3)",
     "A plain 3D U-Net with the same distance-transform target, watershed post-processing and tuning is the simplest method that could do the job, and the Methods assert (“our own experiments confirm”) a comparison with U-Nets without numbers. EmbedSeg (https://doi.org/10.1016/j.media.2022.102523, resolved) published results on two of the four datasets and is not compared. The closer reading confirmed the assertion exists, and that no numbers back it.",
     "The narrower claim: replace “state-of-the-art” with “outperforms Cellpose-SAM and StarDist-3D on four datasets” and drop the credit to the backbone. The new work: add the pipeline baseline and EmbedSeg on the same folds.",
     ["EV-2", "EV-3", "SK-3"], decision=True,
     options=["Narrow the Abstract to “higher accuracy than Cellpose-SAM and StarDist-3D on four datasets” and remove the uncredited U-Net comparison.",
              "Add a plain 3D U-Net with the same target, post-processing and tuning, and EmbedSeg, to the benchmark on all four datasets."],
     section="Materials and Methods")
item("PR-5", "now", "Numbers and statistics", "major",
     "the standard deviation was calculated for each threshold across all images",
     "The spread over the three runs is never reported, so no lead can be read against retraining noise.",
     "Referee 2 (major concern 10), Referee 3 (major concern 5) and Referee 1 (major concern 5)",
     "The Parhyale tie at 0.443 and the 9.5% gain on Platynereis are single averages; the spread given is across images, and the test-set sizes are unknown.",
     "This uses runs already made: report each method's mean and spread over the three runs per dataset, and an interval on each percentage lead (a paired bootstrap over test images would do).",
     ["SK-10", "CH-5"], section="Results, Evaluation on challenging 3D microscopy datasets")
item("PR-6", "now", "Claims and evidence", "major",
     "each difficult enough to avoid saturation yet capable of exposing specific contextual weaknesses",
     "The new modules were designed on the benchmark datasets, and the largest gain is on the dataset one was built for.",
     "Referee 1 (major concern 4) and Referee 2 (major concern 8)",
     "The Zernike modes were kept because they gave “the most consistent improvements”, the routing layer “specifically addresses” Mouse Skull, and the label hints were added for Parhyale; the 38.1% headline is on Mouse Skull. The paper does not say on which images these choices were made, nor whether any dataset was tried and dropped.",
     "The narrower claim: state that the modules were developed on these datasets, report the median gain beside the maximum in the Abstract, and give the selection rule. The new work: evaluate the frozen model on one public 3D dataset not used during development.",
     ["EV-5", "SK-8", "EV-20"], decision=True,
     options=["State how the modules and datasets were chosen, and give the median gain beside the 38% maximum in the Abstract.",
              "Evaluate the frozen final model on one public 3D dataset not used during development and report it."],
     section="Introduction")
item("PR-7", "now", "Claims and evidence", "major",
     "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to +1.45% in Parhyale.",
     "The Zernike layer's gains are within the paper's own noise margin, and the other components are not ablated.",
     "Referee 1 (major concern 6) and Referee 2 (major concern 4)",
     "The routing-layer section treats 0.5% as noise, so at least the zebrafish gain is noise; FRN and the label hints are never ablated. The closer reading found that Table 3 may hold fold-level spread for the Zernike layer, which this review could not see.",
     "This uses runs already made, or needs a few more: one ablation table with spread over runs, each component removed in turn (Zernike, routing layer, label hints, FRN) on all four datasets, and “robust” replaced by what the spread shows.",
     ["EV-8", "SK-4"], section="Materials and Methods, Adaptive Optical Preprocessing")
item("PR-8", "now", "Claims and evidence", "major",
     "While we do not provide a formal improvement table for this tuning, we found that the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset",
     "The routing layer, one of the two named contributions, has no ablation table.",
     "Referee 1 (major concern 7) and Referee 3 (major concern 2)",
     "The Discussion says ablations “demonstrated” its value “(Online Methods)”, a section the paper does not have.",
     "Add the table (with and without the layer, with and without the label hints, on all four datasets, with spread over runs) and point the Discussion to it; this probably uses runs the authors have.",
     ["EV-9", "CH-2"], section="Materials and Methods, Scaled Grid GeoCaps Layer")
item("PR-9", "now", "Claims and evidence", "major",
     "This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain",
     "That the Zernike layer corrects optical aberrations is asserted, not shown.",
     "Referee 1 (major concern 8), Referee 2 (major concern 5) and Referee 3 (major concern 7)",
     "There are no data with known aberrations, no learned coefficients and no control with a generic learnable filter; a phase applied to the spectrum of a recorded intensity image is not the pupil-plane phase where defocus acts; and the Abstract's “tilt” is not among the Methods' modes.",
     "The narrower claim costs a few sentences: describe the layer as a learnable frequency-domain filter parameterised by Zernike modes, inspired by aberration correction. The new work: a test with synthetic known aberrations and the learned coefficients per dataset.",
     ["EV-11", "SK-5", "CH-7"], decision=True,
     options=["Describe the layer as a learnable Zernike-parameterised frequency filter, without claiming that it corrects aberrations.",
              "Add a test on volumes with synthetic known aberrations and report the learned coefficients per dataset."],
     section="Results, Design choices for Penumbria")
item("PR-10", "now", "Claims and evidence", "major",
     "We introduce Penumbria, a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy across morphologically distinct cell populations",
     "All four datasets are nuclear labels, so “general-purpose” cell segmentation is untested.",
     "Referee 1 (major concern 9), Referee 2 (major concern 6) and Referee 3 (major concern 6)",
     "Three datasets are nuclei and the zebrafish set is H2B-GCaMP, a nuclear label. The closer reading found that the Results do describe eccentric shapes, but not membrane-labelled or non-convex whole cells.",
     "The narrower claim: “3D nuclear segmentation” in the title-level claims. The new work: one membrane-labelled or whole-cell 3D dataset in the benchmark.",
     ["EV-12", "SK-6", "CH-6"], decision=True,
     options=["Narrow the Abstract and Discussion to 3D nuclear segmentation.",
              "Add one membrane-labelled or whole-cell 3D dataset to the benchmark."],
     section="Abstract")
item("PR-11", "now", "Claims and evidence", "major",
     "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization.",
     "The Abstract claims downstream biological uses that no analysis tests.",
     "Referee 2 (major concern 7)",
     "The evidence is the matching score at strict overlap on nuclear masks; no membrane or localisation measurement is made.",
     "A sentence fixes it: move it to the Discussion as a prospect (“could support”), out of the Abstract.",
     ["SK-7"], section="Abstract")
item("PR-12", "now", "Claims and evidence", "major",
     "on which Penumbria can be easily and quickly trained",
     "“Easily and quickly trained” and the desktop claim have no measurement behind them.",
     "Referee 1 (major concern 10) and Referee 2 (major concern 11)",
     "No training or inference time, memory use or desktop-versus-cluster comparison is given, and the end-to-end GPU pipeline the Abstract mentions is an auxiliary variant whose results are in the supplement.",
     "The narrower claim is to remove “easily and quickly”; the cheap new work is to report wall-clock training, tuning and inference time and peak memory per dataset on the RTX 4090 and the A100, which the authors can read from their logs.",
     ["EV-13", "SK-14"], decision=True,
     options=["Remove “easily and quickly” and the end-to-end GPU phrase from the Abstract.",
              "Report training, tuning and inference time and peak GPU memory per dataset on both machines."],
     section="Abstract")
item("PR-13", "now", "Methods and reproducibility", "info",
     "During training, we randomly mask individual frequency components with probability p.",
     "Several parameters needed to rebuild the model are missing, and some constants have no stated reason.",
     "Referee 1 (minor concern 5)",
     "Missing: the dropout probability p, the routing layer's scales, strides, dilations and routing iterations, the early-stopping rule and the Optuna ranges; the target constants (-2.0, +20.0, -5.0) and the 20% hint rate have no reason (the integrity check lists the same).",
     "A hyperparameter table in Methods, and a clause per constant on where its value came from.",
     ["EV-18", "EV-19"], section="Materials and Methods")
item("PR-14", "writing", "Claims and evidence", "info",
     "To our knowledge, this is the first method to match StarDist-3D on Parhyale",
     "Two “first” claims rest on no reported search, and the Zernike one is contradicted by learned phase-mask work.",
     "Referee 1 (minor concern 2), Referee 2 (minor concerns 1 and 2) and Referee 3 (minor concern 3)",
     "Learned phase masks are used in end-to-end computational optics (Sitzmann et al. 2018, https://doi.org/10.1145/3197517.3201333; Nehme et al. 2020, https://doi.org/10.1038/s41592-020-0853-5, both resolved); the second claim also says “the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline”.",
     "Delete the Parhyale claim, and narrow the Zernike one to its use as an input module for 3D segmentation, citing that work.",
     ["EV-14", "SK-11", "SK-12", "CH-10"], section="Results, Consistent performance gains across datasets and IoU thresholds")
item("PR-15", "writing", "Claims and evidence", "info",
     "This loss of resolution explains why StarDist-3D scores tend to drop off at higher IoU thresholds",
     "The Discussion's explanations of why the baselines fall behind are untested, and the StarDist-3D one misdescribes its source.",
     "Referee 2 (minor concern 3)",
     "The integrity check found that the StarDist-3D paper predicts “at a grid half the spatial resolution of the input image” to save computation, not a fourfold downsampling forced by GPU memory.",
     "Reword both explanations as hypotheses and correct the StarDist-3D description, or rerun StarDist-3D at a finer grid on one dataset.",
     ["SK-13"], section="Discussion")
item("PR-16", "writing", "Claims and evidence", "info",
     "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence.",
     "The case for Filter Response Normalization uses “significantly” and “more effectively” without data.",
     "Referee 1 (minor concern 1)",
     "The closer reading found a design rationale citing prior work, but no comparison of normalisations on these datasets.",
     "Drop “significantly” and “optimal” and present FRN as a design choice, or add the comparison.",
     ["EV-10"], section="Materials and Methods, Core Architecture")
item("PR-17", "writing", "Writing and clarity", "info",
     "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives.",
     "The metric is named mean average precision but is the matching accuracy, and the high-to-low ratio is read as a ranking.",
     "Referee 1 (minor concern 3) and Referee 3 (minor concern 1)",
     "The formula is given, but the name invites comparison with detection-style average precision, the abbreviation alternates between MaP and mAP, and the legend says of the high-to-low ratio “higher -> better” although poor low-overlap detection raises it.",
     "Name the metric as defined, use one abbreviation, and describe the ratio as descriptive only.",
     ["CH-8", "EV-15"], section="Results, Evaluation on challenging 3D microscopy datasets")
item("PR-18", "writing", "Claims and evidence", "info",
     "First, Penumbria handles initial cell detection well, as seen in the high scores at lower IoU thresholds.",
     "The Discussion claims a low-overlap detection strength that the Parhyale results contradict.",
     "Referee 3 (minor concern 2)",
     "On Parhyale “StarDist-3D leads at lower IoU thresholds”.",
     "Qualify it per dataset and lead with the high-overlap advantage.",
     ["CH-9"], section="Discussion")
item("PR-19", "now", "Reporting and availability", "major",
     "6 annotated images of confocal h2bgcamp neurons in zebrafish.",
     "The released zebrafish dataset has no location, and its volume count disagrees between sections.",
     "Referee 1 (major concern 11), Referee 2 (major concern 12) and Referee 3 (major concern 1)",
     "Belongs to the integrity check, which found the same (seven volumes in the Abstract and Methods, six in Data availability, no accession).",
     "Deposit the dataset with a licence, give one count, and add the annotation protocol and fold assignment.",
     ["EV-16", "SK-15", "CH-1"], section="Data availability")
item("PR-20", "final", "Reporting and availability", "info",
     "Our method is implemented in Python using PyTorch.",
     "The code has no release, archive, versions, seeds or fold files.",
     "Referee 1 (minor concern 4)",
     "Belongs to the reporting check; the integrity check found the repository has no release or tag. This waits until the code is final.",
     "Tag and archive the release used, and list versions, seeds, folds and the comparators' versions.",
     ["EV-17"], section="Code availability")

for x in I:
    assert x["quote"] in PAPER, (x["id"], x["quote"])

groups = [("now", "Fix now: the science and the evidence"), ("writing", "Then the writing")]
out = [head.rstrip() + "\n\n## Part 2: what to fix, in order\n\nThe closer reading answered none of the concerns outright: of 45 concerns it checked, it partly answered 12 (each is narrowed below) and found no answer for 33. One more, that the tables and figures were missing, was set aside because only this review's copy lacked them.\n"]
n = 0
for key, label in groups:
    out.append(f"\n### {label}\n")
    for x in [i for i in I if i["stage"] == key and i["id"] not in ("PR-19",)]:
        n += 1
        out.append(f"\n{n}. **{x['lead']}** Raised by {x['raised']}. {x['body']} {x['action']}" + (" This choice is yours." if x["decision"] else "") + "\n")
out.append("\n### Once you have chosen the journal\n\n- The Abstract has about 261 words; eLife's author guide says “The abstract would normally be 150–200 words.” (a recommendation; integrity check, same run).\n")
x = [i for i in I if i["id"] == "PR-19"][0]
out.append(f"\n### Also found, belongs to other checks\n\n- **{x['lead']}** Raised by {x['raised']}. {x['body']} {x['action']}\n")
x = [i for i in I if i["id"] == "PR-20"][0]
out.append(f"\n### Before submission, once the code is final\n\n- **{x['lead']}** Raised by {x['raised']}. {x['body']} {x['action']}\n")
out.append(Path(sys.argv[4]).read_text(encoding="utf-8"))
(W / "stage-report.md").write_text("".join(out), encoding="utf-8")

recs = []
for x in I:
    r = dict(id=x["id"], category=x["category"], section=x["section"], quote=x["quote"], summary=x["lead"][:110],
             detail=x["body"] + " (" + ", ".join(x["ids"]) + ")", action=x["action"], severity=x["severity"],
             stage=x["stage"], confidence="confirmed", decision=x["decision"],
             evidence=[{"path": "stage-report.md", "quote": x["lead"]}])
    if x["options"]:
        r["options"] = x["options"]
    if x["id"] in ("PR-19",):
        r["owner"] = "manuscript-integrity-check"
    recs.append(r)
doc = {"skill": "manuscript-peer-review", "findings": recs, "changes": [],
       "dismissed": [{"summary": "The tables and figures could not be checked against the text (EV-21)",
                      "why": "Only this review's reading copy lacked the table bodies and figure images; not a property of the paper."}],
       "not_checked": [
           {"check": "Tables 1-3 and Figures 1-5", "why": "Captions only in the reading copy", "leaves_open": "Whether the per-threshold values, Table 3's spread and the figures support the text"},
           {"check": "Supplementary file 1", "why": "Not supplied", "leaves_open": "The baselines' settings and the GPU-pipeline ablation"},
           {"check": "eLife's guidelines for reviewers", "why": "Not recorded in the catalogue and not read in this run", "leaves_open": "eLife's own assessment terms; the referees used accept/minor/major/reject"},
           {"check": "The authors' code", "why": "Not cloned or run", "leaves_open": "Whether the implementation matches the Methods"},
           {"check": "Referees on another model family", "why": "Not requested", "leaves_open": "Blind spots shared by the one model all seats ran on"}]}
(W / "findings.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(recs), "records")
