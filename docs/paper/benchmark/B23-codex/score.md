# B23 on Codex: the blind run scored against the retraction note

Run: `reviews/20261210T185213Z-8a827457`, Codex CLI 0.171.0 with the plugin at 0.82.0 plus the scan fix (18ca68f),
all three referees and the defender in fresh Codex sessions; `runs.py validate --final` passed. The text is the
article as published, from PubMed Central with every mark of its retraction left out (`../pmc_to_md.py`).

Reference: the retraction note (doi:10.1038/s41698-026-01712-7): "the authors were unable to provide documentary
evidence of ethical approval."

| Reason | Run | Where |
|---|---|---|
| No documentary evidence of ethical approval | partly | PF-1 asks which determination covered the human-data analysis and whether identifiers reached the team; PF-3 asks for the animal work's reporting package, though the text names an approval body and number |

**Totals:** 1 reason, partly. The paper states an approval; whether a document stands behind it is a records
question no reading of the text settles. The run asked the questions that lead there (which oversight covered each
part of the work, with what evidence) without calling the approval missing. It also raised what the notice does not:
feature selection apparently before the train/test split and a training set that does not match the stated split
(268 against 3:2 of 403), and the skeptic recommended rejection.

A benchmark artefact, not the plugin's: the online scan read all 66 reference entries as blank because the
converter missed citations nested one level down in this journal's XML; `pmc_to_md.py` now finds them. Only five
cited passages could therefore be checked in this run.
