My review is done: 19 findings and 5 strengths, with a major-revision recommendation for eLife. Everything is in `findings.json`, and `criteria.md` holds the eight criteria plus the coverage line for the one with nothing to raise. I haven't run the findings checker on the file, so the quotes haven't been machine-checked against the manuscript. The figure images and the supplementary tables and figures weren't in the workspace, so I judged figure panels only from their legends and the text that cites them.

**Major concerns (8):**
- **EV-1: Phenotype and dataset can't be separated.** The claim that donor phenotype explains a "negligible fraction" of variation comes from a variance partition where phenotype largely coincides with dataset. Phenotype is coded only as healthy, cancer or other disease, so the model can't say how much shared variance belongs to biology.
- **EV-2: No positive control.** There is nothing to show what a known biological signal, such as donor sex or pregnancy, would explain on the same scale.
- **EV-3: The reference samples are in the variance partition.** It includes the 90 cfDNA and 100 tissue libraries, which inflates the share credited to protocol category. Each protocol category is also nested within datasets, with one dataset for some categories.
- **EV-4: The "more variation than across 29 tissues" claim is visual.** It is a reading of two PCA axes fitted mostly on cell-free data, it cites the all-datasets panel rather than the subset the text names, and no dispersion statistic is given.
- **EV-5: Protocol comparisons are really laboratory comparisons.** Each protocol group has very few datasets (the three exome-capture datasets come from one lab), yet the comparisons are summarised over individual samples.
- **EV-6: "DNase, not capture" can't be tested with these data.** Every exome-capture dataset is treated as DNase-treated, Toden's only by inference. The argument also overlooks that capture alone discards the non-exonic 98% or so of genomic DNA.
- **EV-7: The double-DNase recommendation may rest on one dataset.** The only dataset that can be identified as using double DNase is the authors' own.
- **EV-10: "Standardization is the only reliable path" overreaches.** It rests on a single two-covariate correction judged by eye.

**Major concern on the gDNA measure (EV-8):** the fraction of spliced reads also depends on fragment length and on the share of unspliced RNA types. Some of the variance credited to "gDNA contamination" may therefore come from those instead.

**Optional or open points (11, EV-9 and EV-11 to EV-19):**
- Cut-offs with no stated reason.
- Two claims about microbial reads that the analyses don't fully support.
- An undescribed dataset search.
- How the ENCODE and cfDNA reference samples were chosen.
- Code linked to an unarchived development branch.
- Pipeline version given as 3.8.1 in the Methods but 3.18.0 in the reference.
- Whether the diversity metric (NG80) uses deduplicated counts, and its claimed advantage over existing measures.
- Sample counts that don't reconcile between the abstract and the Methods.

**Strengths:** all raw data were reprocessed through one pipeline, the paper checks for each dataset whether phenotype is confounded with how samples were handled, and it tests directly whether microbial reads distort human gene counts.

I recommend major revision rather than reject because the resource and the descriptive results are sound. The headline claims need reanalysis within each dataset, run on plasma-only libraries and with a positive control, or narrower wording.
