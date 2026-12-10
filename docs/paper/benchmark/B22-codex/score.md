# B22 on Codex: the blind run scored against the retraction notice

Run: `reviews/20261210T182311Z-481a0d52`, Codex CLI 0.171.0 with the plugin 0.82.0 (bb9661a). manuscript-integrity-check,
manuscript-policy-fit and manuscript-peer-review; all three referees and the defender returned from separate fresh
Codex sessions; `runs.py validate --final` passed. The first run, on Claude Opus 5.5, was stopped by the model's
safeguards ("biology-research-adjacent", `[bio]`); Fable's weekly window was spent, so this run is Codex's (D12's
Fable rerun waits for 2026-12-14). The text is the article as published, read from PubMed Central with every mark of
its retraction left out (`../pmc_to_md.py`).

Reference: the retraction notice (doi:10.1002/mgg3.70301): "the lack of appropriate authorization for the
publication of the CARS1 variants related to the specific patient described in this clinical report. In addition,
written consent for publication was not obtained from the child's legal guardian."

| Reason | Run | Where |
|---|---|---|
| No written consent for publication from the child's guardian | full | policy fit's first finding, "Parental consent is stated but its publication scope is unspecified" on "Informed consent was obtained from the proband's parents."; the panel's first concern: confirm the consent covers publishing the child's photograph, pedigree, clinical details and supplement |
| No authorization to publish this patient's variants | full | the same concern names the case's genetic details, and policy fit asks for the documented scope of permission and what family information can be shared |

**Totals:** 2 of 2 reasons, full, both ranked first. The run also raised an implausible KCl concentration and an
impossible cysteine label in a fibroblast assay recipe repeated from an earlier paper; not checked here.
