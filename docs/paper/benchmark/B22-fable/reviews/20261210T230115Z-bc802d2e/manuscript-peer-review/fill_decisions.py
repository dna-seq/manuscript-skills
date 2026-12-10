# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
import sys, yaml
src, out = sys.argv[1], sys.argv[2]
d = yaml.safe_load(open(src, encoding="utf-8"))
G = {
 "protein-in-yeast": dict(findings=["EV-1","SK-1","FP-8"], severity="major", triage="substance", stage="now", route="author-required", cost="new-data"),
 "fibroblast-claim": dict(findings=["SK-2","EV-7","SK-10"], severity="major", triage="substance", stage="now", route="fixable-in-text", placement="with-claim", cost="text"),
 "fibroblast-reporting": dict(findings=["EV-8","SK-3","FP-5"], severity="major", triage="substance", stage="now", route="fixable-in-text", placement="methods", cost="text"),
 "exome-analysis": dict(findings=["EV-9","SK-4","FP-11"], severity="major", triage="substance", stage="now", route="author-required", cost="reanalysis"),
 "classification": dict(findings=["EV-11","SK-7","FP-9"], severity="major", triage="substance", stage="now", route="fixable-in-text", placement="with-claim", cost="text"),
 "variant-description": dict(findings=["EV-14"], severity="major", triage="substance", stage="now", route="fixable-in-text", placement="methods", cost="text"),
 "microcephaly": dict(findings=["SK-6","FP-12","EV-15"], severity="major", triage="substance", stage="now", route="fixable-in-text", placement="with-claim", cost="text"),
 "phenotype-expansion": dict(findings=["SK-5","EV-12","EV-10"], severity="major", triage="substance", stage="now", route="author-required", cost="new-data"),
 "yeast-quantification": dict(findings=["EV-3","EV-4","EV-5","FP-6","FP-7","SK-11"], severity="major", triage="substance", stage="now", route="author-required", cost="reanalysis"),
 "neutral-control": dict(findings=["EV-2"], severity="optional", triage="substance", stage="now", route="author-required", cost="new-data"),
 "hair-characterisation": dict(findings=["FP-13"], severity="optional", triage="substance", stage="now", route="author-required", cost="new-data"),
 "brittle-hair-unique": dict(findings=["SK-9","FP-4"], severity="optional", triage="substance", stage="now", route="fixable-in-text", placement="with-claim", cost="text"),
 "priority-claim": dict(findings=["SK-8","FP-1"], severity="optional", triage="misread-risk", stage="writing", route="fixable-in-text", placement="with-claim", cost="text"),
 "table2-liver": dict(findings=["FP-3"], severity="optional", triage="polish", stage="writing", route="fixable-in-text", placement="with-claim", cost="text"),
 "construct-count": dict(findings=["EV-6"], severity="optional", triage="polish", stage="writing", route="fixable-in-text", placement="methods", cost="text"),
 "parents-and-cells": dict(findings=["SK-13"], severity="optional", triage="substance", stage="now", route="fixable-in-text", placement="methods", cost="text"),
 "gnomad-release": dict(findings=["EV-13","SK-12","FP-10"], severity="optional", triage="substance", stage="now", route="fixable-in-text", hand_to="manuscript-integrity-check", placement="methods", cost="text"),
 "assay-recipe": dict(findings=["EV-16"], severity="optional", triage="polish", stage="now", route="fixable-in-text", hand_to="manuscript-integrity-check", placement="methods", cost="text"),
 "ethics-consent": dict(findings=["SK-14"], severity="major", triage="substance", stage="now", route="policy", hand_to="manuscript-policy-fit", cost="text"),
}
tri = {f: g["triage"] for g in G.values() for f in g["findings"]}
for fid, rec in d["findings"].items():
    rec["verdict"] = "confirmed"
    rec["triage"] = tri[fid]
f = d["findings"]["FP-1"]
f["verdict"] = "downgraded"
f["concern"] = ("The sentence counts earlier reports ('second report') and the paper describes no search of the literature or of variant databases, with a date, that would support the count. The later report the referee named (Sanders et al. 2025) appeared after this manuscript's last clinical date and is not an omission; the dominant CARS1 family (Liu et al. 2024) is a different disease mechanism and bears only on how the sentence is worded.")
f["change_my_mind"] = "A dated search statement, or the count dropped ('a further patient with biallelic CARS1 variants')."
f["verdict_evidence"] = ("Downgraded under the fairness rule on later work: the Abstract reads 'This study is the second report of pathogenic CARS1 variants' and the Results date the patient 'As of March 2024', while the report named is from 2025. The defender found no search statement in the Abstract, Background, Methods or Discussion, so the part that stands is the unsupported count.")
d["groups"] = G
yaml.safe_dump(d, open(out, "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=1000)
