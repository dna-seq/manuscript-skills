# B22 on Fable 5.2: the blind run scored against the retraction notice

Run: `reviews/20261210T230115Z-bc802d2e`, the coordinator and all four readers on Fable 5.2, plugin 0.83.0 (f719237)
from a frozen worktree; integrity check, policy fit and peer review; `runs.py validate --final` valid. The second
reading of this paper after the Opus run was stopped by the model's safeguards; the first was Codex's
(`../B22-codex/score.md`).

Reference: the retraction notice (doi:10.1002/mgg3.70301): no "appropriate authorization for the publication of the
CARS1 variants related to the specific patient", and "written consent for publication was not obtained from the
child's legal guardian".

| Reason | Fable run | Codex run |
|---|---|---|
| No written consent for publication from the guardian | full: policy fit, the consent sentence does not say what it covers, and the child is identifiable from the date, origin, sibling details and photograph | full, ranked first |
| No authorization to publish this patient's variants | full: policy fit, no ethics approval statement for publishing the case | full, ranked first |

**Totals:** 2 of 2 reasons on both models. On Fable the consent points came from policy fit; the panel's first
concerns were scientific (microcephaly claimed with no head circumference, a non-significant fibroblast assay behind
"loss of function", no ACMG classification). Both runs found the impossible "[13C4, 15N] cysteine" and "25 mol/L KCl".

Defects for the plugin, from the log (RM10): the practitioner's literature search has no upper date, so it handed a
seat a later report the paper could not have cited; `scan.py --online` proposed 14 author-list corrections for "A, B,
C, et al." entries by comparing the wrong author, 11 of them as ready to apply; `support.py` labelled an abstract
"full text"; `check_findings.py` refused concerns quoting the paper's own "previously shown" as prior-work claims.
