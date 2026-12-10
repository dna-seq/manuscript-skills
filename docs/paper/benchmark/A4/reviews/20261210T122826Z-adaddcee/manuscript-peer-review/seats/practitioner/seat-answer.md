I've finished the practitioner review: `criteria.md` and `findings.json` are in the workspace. I checked every quote against the manuscript by search, but I haven't run the panel's checker script, because the brief says to run nothing outside the workspace.

**Recommendation for eLife: major revision** (the panel's scale; eLife itself issues an assessment rather than a decision). The data collection and the uniform reprocessing are valuable. But the paper's main numerical claims aren't yet shown to the standard the cfRNA field would accept.

**Main concerns (major):**
- **No biological positive control (FP-1).** The paper never shows that its pipeline recovers a signal the field knows is there, such as donor sex genes or the pregnancy-specific placental genes. Without that, "phenotype explains a negligible fraction" can't be told apart from a pipeline or modelling choice that hides biology.
- **How phenotype's share of variance was measured (FP-2, FP-3).** The variance analysis pools the tissue and cfDNA reference samples with the plasma samples, and phenotype labels are largely tied to particular datasets. It also reports a median across about 19,000 genes, which will be near zero even for a real disease signal carried by a few genes.
- **The tissue comparison (FP-4).** The claim that cfRNA varies more than 29 tissues is read off the first two axes of a shared PCA whose axes the cfRNA protocol differences dominate. The text also cites the all-samples panel (Fig. 5A) rather than the panels restricted to DNA-free libraries.
- **The DNA-contamination metrics (FP-6, FP-7).** The spliced-read fraction (FSR) depends on read length, fragment length and RNA-type mix, as well as on DNA. The second threshold, the exonic-read fraction (FER above 75%), can't detect DNA in exome-capture libraries, which the authors themselves say pull in exonic DNA.
- **The library-diversity metric, NG80 (FP-8, FP-9).** It is never validated as a measure of information content, yet Fig. 6 ranks protocols by it. The Methods also leave unclear whether duplicate reads were removed before computing it, and duplicates were removed by different methods in different datasets.
- **The microbial read counts (FP-10).** Kraken2 ran at its default confidence of 0, and no blank controls are reported. The microbial fractions therefore can't yet be read as amounts of microbial RNA.
- **Recommendations (FP-12, FP-13, FP-14).**
  - The double-DNase recommendation rests on the authors' own in-house workflow, and the exome-capture recommendation rests on datasets from a single company.
  - The rRNA/srpRNA depletion that the paper calls "required" isn't represented by any included dataset, and current protocols that use it are cited but not benchmarked.
  - The Discussion doesn't reconcile its conclusions with cfRNA signatures validated in independent cohorts, such as the preeclampsia signature from one of the included studies.

**Smaller points (optional, FP-11, FP-15 to FP-18):**
- the haemolysis reading for Reggiardo is not separated from bias from its oligo-dT priming
- only a narrow batch correction was tested
- RNA-type fractions are based on length-normalised abundance (TPM) rather than read counts
- the microbial-filtering test uses a weak correlation measure
- the pipeline version cited doesn't match the one used

I also recorded five strengths, including the cfDNA negative control and the per-study confounding audit. Every criterion has at least one finding, so `criteria.md` needed no "nothing to raise" lines.

**Limits:**
- None of the figures had images (`figures/index.md` lists "(no image)" for all six), so I judged them from their legends and the text that cites them.
- The supplementary tables and figures weren't in the workspace.
- Prior work I cite is marked unverified: Moufarrej 2022, Nesselbush 2025 and Larson 2021 come from the manuscript's own reference list, and Zhu 2026 is from `literature.md`. The rest of `literature.md` was mostly off-topic.
