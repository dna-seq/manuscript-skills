Done. `criteria.md` (written before reading, plus a coverage/limits line at the end) and `findings.json` are in the workspace.

**What I raised (17 findings, all mapped to C1–C7):**

- **In vitro validation (C4):** GIST-T1/GIST-882 source, authentication and mycoplasma status unreported (FP-1, the one explicit eLife Tools-and-Resources rule the paper misses); single unspecified siRNA, no replicate counts, no rescue (FP-2); scratch assay read at 48 h with no proliferation blockade, although the same knockdown reduces proliferation (FP-3); the Abstract's imatinib-response and C6-ceramide claims are never tested in vitro (FP-17).
- **Case-study interpretation (C7):** NIH risk, mitotic index and malignant histology are all mitosis-defined, so the "convergent" clinical associations largely restate one proliferation signal (FP-9); the resistant-vs-naive contrast confounds resistance with imatinib exposure in tissue that becomes hypocellular on treatment (FP-7).
- **Module validity (C2/C3):** MEP progenitors in GIST tissue read as an xCell artefact yet given their own figure panel (FP-6); the drug module's predictor and training resource are never named, and GIST is essentially absent from such panels (FP-5); optimal-cutpoint KM p-values uncorrected (FP-10); cycling-T-cell cluster not guarded against doublets/ambient RNA (FP-13).
- **Support and reporting (C1):** no sample size anywhere for any cohort comparison (FP-4); AUC = 1.0 in sorted TAMs with no n or CI (FP-8); Figure 3C legend says four transcriptomic cohorts, text names three plus a proteomic one (FP-14).
- **Deployability and context (C5/C6):** only "key code components" deposited, no version/licence/DOI (FP-11); no genome build, annotation tool or reference-database versions, which matters for KIT/PDGFRA exon numbering (FP-12); the "no dedicated GIST project" gap is overstated given their own cBioPortal/MSK-IMPACT use (FP-15); closest recent GIST single-cell resistance work not engaged (FP-16, from `literature.md`).

Five strengths recorded (within-cohort inference, the explicit LLM/statistics firewall, reporting the modalities where MCM7 was absent, the negative TCGA curation result, CD117/DOG1-confirmed in-house cohorts). Recommendation: **major revision**, resource valuable, present evidence incomplete.

Two caveats on coverage, also written into `criteria.md`: the figure index contains no actual images, so Figures 1–7 were judged from legends and citing text only; and the three supplementary files were not supplied, so manifests, statistical settings and version records could not be checked.
