I've written `criteria.md` and `findings.json`. My recommendation for eLife is **major revision**: the data collection and uniform reprocessing are valuable, but the headline numbers are stated more strongly than the analyses support. I haven't run the checking script, because the brief keeps me inside the workspace.

I couldn't look at any figures. `figures/index.md` has no images, and the supplementary figures and tables weren't supplied. So my comments on Figs. 1–6 rest on their legends and the sentences that cite them.

**Major findings (7)**
- **SK-1, "phenotype explains negligible variance":** the variance analysis pools all 2,356 samples. Most studies compare one disease with healthy controls, so disease status sits almost entirely inside dataset, and the dataset and protocol terms absorb its variance. It also uses a coarse three-level label (healthy, cancer, other disease). I ask for the same analysis within each study, starting with Moufarrej, the study the paper itself calls well balanced.
- **SK-2, "library diversity is the main driver":** NG80, the spliced-read fraction and platelet share are calculated from the same reads whose variance is being split up. They describe the profile rather than cause it, so their large share is partly built in.
- **SK-3, "more variation than across 29 tissues":** this sets data from many labs and protocols against tissues from one consortium using one protocol. It is judged by eye from a PCA whose axes come from the cfRNA samples. The figure cited also shows all datasets, not the gDNA-free subset the sentence describes, and no artefact check is reported.
- **SK-4, protocol ranking:** each protocol comes from very few labs. All three exome-capture datasets share one company origin, and the oligo-dT group is a single dataset, so protocol and laboratory can't be separated.
- **SK-5, double-DNase recommendation:** this rests only on the authors' own in-house dataset, with nothing to compare it against.
- **SK-7, "benchmark":** there is no ground truth, only quality proxies. The paper answers which protocol gives diverse, DNA-free libraries, not which one best supports biomarker discovery.
- **SK-9, "standardization is the only reliable path":** this rests on one two-covariate regression, and no standard batch-correction method was tried.

**Optional findings (5)**
- **SK-6:** the claim that DNase treatment, not capture chemistry, keeps libraries DNA-free is untested. The two always occur together in the data, and the Toden study's DNase step is inferred, not reported.
- **SK-8:** the quality thresholds behind the protocol ranking are not justified, and no sensitivity analysis is shown.
- **SK-10:** "demonstrate … jeopardizing validity" goes further than the metadata confounding shown.
- **SK-11:** the "first" claims overlap the paper's own reference 12 (Verwilt 2020, DOI 10.1073/pnas.2001675117). I marked that work unverified because I didn't resolve the identifier.
- **SK-12:** the microbial cross-mapping check is weak. A genome-wide correlation stays high even when some genes are distorted, and reads Kraken2 can't classify are never removed.

Several of these can be fixed by narrowing the wording instead of new analysis (SK-2, 4, 5, 9, 10, 11). SK-1, SK-3 and SK-7 need reanalysis of the existing data.

**Strengths:** every study was reprocessed against one reference genome and annotation, cfDNA samples serve as a negative control, the Zhu result is reported with appropriate caution, and the code is released.

**Coverage:** criterion C7 (statistics) has nothing major to raise, and its coverage line is in `criteria.md`.
