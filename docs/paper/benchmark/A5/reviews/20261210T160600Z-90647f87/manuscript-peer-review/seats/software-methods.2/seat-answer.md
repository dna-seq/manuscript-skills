I've finished the review: `criteria.md` and `findings.json` (20 findings, 4 strengths and the report) are in the workspace. Every criterion has at least one finding, so `criteria.md` has no "nothing to raise" lines. My recommendation for eLife is **major revision**. In eLife Assessment terms the resource is *valuable* and the evidence is *incomplete*.

What I could not check:
- **Supplementary files:** the Supplementary Methods, Supplementary Tables S1–S6 and Supplementary Figures are not in the workspace. Where the paper relies on them (dataset manifest, single-cell settings, software versions), I raised the gap as an absence and listed where I looked.
- **Figures:** none of the seven figures has an image, so every figure point rests on the legends and the sentences that cite them.
- **Website and GitHub:** I opened neither, so the API and repository points rest on what the paper says.

**Main concerns**
- **Data access and versions:**
  - The main text has no dataset manifest; it is all deferred to the missing tables (SW-1).
  - Only "key code components" are released, to a GitHub repository with no archived version, database version or licence (SW-2).
  - The in-house proteomics and single-cell data have no repository accessions, which eLife's Tools and Resources policy requires (SW-3).
  - The API has no documentation in the paper (SW-19).
- **LLM layer:**
  - The model, version, prompts and settings are never named (SW-4).
  - Its interpretations are never evaluated, yet the Discussion says it "fundamentally transforms the user experience" (SW-5).
  - The claim that it "significantly lowers the barrier" for clinicians has no user study behind it (SW-6).
- **Reproducing the analyses:**
  - The survival cutpoint rule is not stated (SW-7).
  - No p-value comes with its test or sample sizes (SW-8).
  - The drug-response and deconvolution methods are not named (SW-13).
  - Single-cell settings are missing, including whether Figure 4 uses the Harmony-integrated data (SW-18).
- **How the case-study results are framed:**
  - The Figure 3C/E legends say four cohorts, but the text reports three significant ones and never mentions the fourth (SW-11).
  - The Figure 3H comparison is resistant versus *treatment-naive*, but the text calls it resistance (SW-10).
  - MCM7 and C6-ceramide are called resource-derived but were chosen without a stated screening rule or correction for the number of drugs tested (SW-12).
  - The AUC of 1.0 in Figure 3I is reported without sample sizes (SW-9).
- **Cell experiments:**
  - Cell-line source, STR authentication and mycoplasma status are missing, which eLife requires (SW-14).
  - No replicate numbers or statistical tests are given for the knockdown assays (SW-15).
  - siRNA sequences, primers and antibody details are missing, and there is no sign of a second independent siRNA (SW-16).
  - The wound-healing time points differ between Methods (48 h) and the Figure 7 legend (0, 24, 48 h), and the assay cannot separate migration from growth (SW-17).
- **Cohort names:** the in-house cohorts are named several different ways, and the module counts disagree (SW-20).

**Strengths I recorded:** statistical tests are run within each cohort rather than on pooled data; the LLM is kept out of all numerical results; the rule for which datasets count as GIST is explicit; and raw data were reprocessed where available.
