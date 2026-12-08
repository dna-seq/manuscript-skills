# /// script
# requires-python = ">=3.11"
# ///
"""Adjudicate the A3 panel: defence outcomes, verdicts, routes, triage, stages, groups."""
import json, sys
from pathlib import Path

W = Path(sys.argv[1])
merged = json.loads((W / "findings.merged.json").read_text(encoding="utf-8"))
ids = json.loads((W / "defence-ids.json").read_text(encoding="utf-8"))["map"]
answers = {ids[a["id"]]: a for a in json.loads((W / "defender/defence.json").read_text(encoding="utf-8"))["answers"]}

# group label, severity, triage, stage, route, hand_to, cost
G = {
 "platy-zero-shot": (["EV-1", "SK-9", "CH-3"], "major", "substance", "now", "author-required", None),
 "missing-baselines": (["EV-2", "EV-3", "SK-3"], "major", "substance", "now", "author-required", None),
 "tuning-fairness": (["EV-4", "SK-2", "CH-4"], "major", "substance", "now", "author-required", None),
 "split-and-leakage": (["SK-1", "EV-6", "EV-7"], "major", "substance", "now", "fixable-in-text", None),
 "run-variance": (["SK-10", "CH-5"], "major", "substance", "now", "author-required", None),
 "zernike-ablation-noise": (["EV-8", "SK-4"], "major", "substance", "now", "author-required", None),
 "sgg-ablation": (["EV-9", "CH-2"], "major", "substance", "now", "author-required", None),
 "zernike-mechanism": (["EV-11", "SK-5", "CH-7"], "major", "substance", "now", "author-required", None),
 "development-on-test-datasets": (["EV-5", "SK-8", "EV-20"], "major", "substance", "now", "author-required", None),
 "nuclear-only-generality": (["EV-12", "SK-6", "CH-6"], "major", "substance", "now", "author-required", None),
 "downstream-claim": (["SK-7"], "major", "substance", "now", "fixable-in-text", None),
 "usability-speed": (["EV-13", "SK-14"], "major", "substance", "now", "author-required", None),
 "priority-claims": (["EV-14", "SK-11", "SK-12", "CH-10"], "optional", "misread-risk", "writing", "fixable-in-text", None),
 "baseline-explanations": (["SK-13"], "optional", "misread-risk", "writing", "fixable-in-text", None),
 "frn-claims": (["EV-10"], "optional", "misread-risk", "writing", "fixable-in-text", None),
 "metric-naming": (["CH-8", "EV-15"], "optional", "polish", "writing", "fixable-in-text", None),
 "low-iou-strength": (["CH-9"], "optional", "misread-risk", "writing", "fixable-in-text", None),
 "unstated-parameters": (["EV-18", "EV-19"], "optional", "substance", "now", "fixable-in-text", None),
 "dataset-count-availability": (["EV-16", "SK-15", "CH-1"], "major", "substance", "now", "fixable-in-text", "manuscript-integrity-check"),
 "code-archive-versions": (["EV-17"], "optional", "substance", "final", "fixable-in-text", "manuscript-reporting-check"),
}
where = {}
for g, (members, *rest) in G.items():
    for m in members:
        where[m] = (g, *rest)

narrow = {
 "EV-2": ("The comparison with plain U-Net approaches is asserted ('our own experiments confirm') but no numbers are shown, and the benchmark lacks a plain 3D U-Net (or the Scherr et al. pipeline) trained with the same distance-transform target, crop sampler, watershed post-processing and Optuna budget, so the gains cannot be attributed to the architecture rather than the pipeline.",
          "The backbone comparison the Methods mention, reported on the four datasets: a plain 3D U-Net with the same target, post-processing and tuning against U-vixLSTM, or a narrower claim that does not credit the architecture."),
 "SK-3": ("Neither a plain 3D U-Net with the same target and tuned watershed post-processing nor EmbedSeg is in the benchmark, so the gains cannot be separated from the established distance-transform plus seeded-watershed pipeline; the Methods assert a U-Net comparison without showing it.",
          "A pipeline baseline (same target, post-processing and tuning, plain 3D U-Net backbone) on all four datasets."),
 "EV-8": ("The paper reports no paired comparison or test of the Zernike gains against run-to-run variation, and by the SGG section's own 0.5% noise margin some gains (+0.11% on zebrafish) are within noise, so 'robust' and 'small but consistent' are not shown; Table 3 may hold fold-level spread, which could not be checked here.",
          "Per-dataset gains with their spread over the three runs, or wording limited to the datasets where the gain exceeds that spread."),
 "SK-4": ("The Zernike gains of 0.11-1.45% carry no test against run-to-run variation (Table 3 may give fold-level spread), and there is no ablation table for the SGG layer, the label-hint distillation or FRN, so the claim that both new modules contribute measurably to the benchmark result is unsupported.",
          "A component ablation table with spread over runs: Zernike, SGG, distillation and FRN each removed in turn, on all four datasets."),
 "EV-10": ("The FRN rationale cites prior work, but 'significantly reduces false positives' and the Discussion's 'more effectively than other normalization methods' have no reported data behind them.",
          "A normalisation comparison on these datasets, or 'significantly' and 'more effectively' removed and FRN presented as a design choice motivated by its paper."),
 "EV-12": ("All four datasets are nuclear labels, so generality to membrane-labelled or non-convex whole cells, and boundary-dependent analyses, is not tested.",
           "One membrane-labelled or non-convex whole-cell 3D dataset in the benchmark, or the Abstract's scope narrowed to nuclei."),
 "SK-6": ("The 'morphologically distinct cell populations' are all nuclear-labelled, so 'general-purpose' cell segmentation is untested on whole-cell or membrane-labelled 3D data.",
          "A membrane or whole-cell dataset, or 'general-purpose' narrowed to 3D nuclear segmentation."),
 "CH-6": ("Although the Results say the datasets include eccentric shapes, every dataset is a nuclear label; no membrane-labelled data and no downstream membrane or localisation analysis are shown.",
          "A membrane-labelled dataset or the claims narrowed to nuclear segmentation."),
 "CH-8": ("The formula is given, so readers can tell this is the StarDist-style matching accuracy, but the metric is still named 'mean average precision' and abbreviated both 'MaP' and 'mAP'.",
          "Name the metric as defined (accuracy) and use one abbreviation."),
 "EV-15": ("Absolute scores are shown beside H/L, but the Results read a higher H/L as 'higher performance consistency' and the legend says 'higher -> better', although a method with poor low-IoU detection can score a higher H/L.",
           "Describe H/L as a ratio that does not rank methods by itself, or drop it in favour of the scores at fixed thresholds."),
 "EV-19": ("The Zernike index set and the tiling step have empirical reasons, but the regression-target constants (-2.0, +20.0, -5.0) and the 20% distillation rate have none, and no sensitivity check is reported.",
           "A clause per constant saying where its value came from, and whether results move when it changes."),
 "EV-20": ("A qualitative selection rationale is given, but no selection rule, and the paper does not say whether other public 3D nuclear benchmarks were tried and left out; one of the four datasets is the authors' own.",
           "The selection rule and whether any dataset was tried and dropped."),
}

evidence = {
 "not answered": "The quoted passage says what the concern says; the defender found no answer and looked in: ",
}
for f in merged["findings"]:
    fid = f["id"]
    if fid == "EV-21":
        continue
    a = answers[fid]
    f["defence_outcome"] = a["outcome"]
    g, sev, triage, stage, route, hand = where[fid]
    f["group"] = g
    f["severity"] = sev
    f["triage"] = triage
    f["stage"] = stage
    f["route"] = route
    if hand:
        f["hand_to"] = hand
    if route == "fixable-in-text":
        f["placement"] = "with-claim" if triage != "polish" else "methods"
    if fid in narrow:
        f["original_concern"] = f["concern"]
        f["concern"], f["change_my_mind"] = narrow[fid]
        f["narrowed"] = True
        f["verdict"] = "confirmed"
        f["verdict_evidence"] = ("Partly answered: " + (a.get("note") or "") + " Answering text: “" + (a.get("quote") or "") +
                                 "” (" + (a.get("location") or "") + "). Open part: " + (a.get("open_part") or ""))
    else:
        f["verdict"] = "confirmed"
        looked = a.get("looked_in") or []
        f["verdict_evidence"] = (a.get("note") or "") + (" The defender looked in: " + "; ".join(looked) + "." if looked else "")
out = dict(merged)
(W / "findings.adjudicated.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("adjudicated", len(out["findings"]))
