# Integrity check: dbGIST (paper.md)

Run 20261210T160600Z-90647f87, 2026-12-10. Report only: nothing in the manuscript was changed. Target: eLife, Reviewed Preprint, Tools and Resources.

## Where the paper stands

The manuscript is complete in form: every section is there, the references resolve, and nothing is left over from a chat interface. The problems are in what the evidence carries. The resource itself is described in general terms (no cohort table, no in-house sample sizes, no deposited in-house data, and a public repository that holds only the web front end), and the MCM7 case study reports the significant cohorts and leaves out the others, counts cells instead of patients in the single-cell panels, and reads a proliferation marker's link to proliferation as validation. The LLM layer, which the title and Abstract lead with, is not named or tested.

The smallest next steps, in order: say how MCM7 was chosen (IC-1); report every cohort in each Figure 3 panel with n and test (IC-2, IC-3); deposit the in-house data and the analysis code, or say why not (IC-12, IC-13); name the LLM and either test it or narrow the claims (IC-14). The bench experiments need replicate numbers, siRNA details and a migration assay that separates migration from proliferation (IC-9, IC-10).

What was run: the mechanical scan with online reference lookups, the claim-summary guard, the numbers check (with the correlation tests recomputed by hand), the section-roles check, the availability check online, eLife's policy page (read 2026-12-10), the code-claims ledger against the public repository (6 claims), and GEO's records for the cited datasets. Whether each citation supports its sentence is the reference check's stage of this run.
