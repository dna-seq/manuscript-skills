# Reporting and access for an eLife Research Article

A reader can follow the sequencing pipeline but cannot reconstruct the analysis populations from this file. Start with one row per library linking donor, study, specimen, technical replicate group, eligibility and inclusion in each figure. That table would answer several questions at once.

For the sequencing and laboratory series I used the local [sequencing standard](https://doi.org/10.5281/zenodo.5706412) and [materials, design, analysis and reporting framework](https://doi.org/10.1073/pnas.2103238118) dated 15 October 2026 as guidance. No dedicated EQUATOR checklist covers this comparison, and the study does not evaluate diagnostic accuracy, train a predictor or use microarrays.

The passages below come from Methods (variance partition), Results (microbial reads), Methods (eligibility and processing), Results (library diversity), Data availability and Code availability, in that order.

## What to fix, in order

### Fix now: the science and the evidence

1. **The model population cannot be reconstructed.** (Major) The manuscript reads “The analysis was done on the full cohort of 2,356 samples.”. Methods limit cell deconvolution to selected cell-free RNA datasets, yet platelet contribution and phenotype enter the model. Phenotype was unavailable for 66 samples. A missing value, a zero and an unknown category have different meanings here. Give the fitted sample count, covariate completeness by specimen type, coding and exclusions, and the number of genes with successful fits. Reconcile this with the 1,586 selected plasma samples.
2. **The precision of the site and batch contrasts is unclear.** (Major) The manuscript reads “PKUFH vs. SMMU (EHBH) p = 2.4e-02”. The Chen comparisons, the site contrast in Moufarrej and the platelet comparison in Zhu lack independent donor counts and intervals here. Merging technical runs does not establish independence across samples. The number of tests affects interpretation of the nominal 0.024. Give donors and libraries per group, pairing, test statistic, tails, effect with interval, test family and adjustment or exploratory status. Explain how site clustering and repeated donors enter the inference.
3. **Readers cannot repeat the selection of studies.** (Major) The manuscript reads “We systematically included cfRNA-Seq datasets published prior to February 2024 that we identified as having publicly accessible raw FASTQ files.”. The eligibility date and exclusions are useful, but a reader cannot tell how the search found eligible studies or how protected access fit the rule. Sun, Tao and Wang carry 2024 dates, which alone cannot settle their eligibility. Give sources, queries, search date, date convention, eligibility decisions and the handling of protected and optimization datasets. Specify which exclusions preceded review of the results.

### Then the writing

4. **The printed settings leave the actual processing ambiguous.** (Minor) The manuscript reads “Mapped fragments were deduplicated using samtools “markDuplicates” or umiTools “UMI-dedup”, depending on the presence of UMIs in the library construction methods.”. The names do not identify the exact executed steps. The STAR string also prints “–outFilterType” with a different dash. This matters because several metrics depend on which duplicates were removed. Quote the recorded commands, versions and per-library choices from the run configuration. State whether duplicates were marked or removed before each count and how the DNA controls were processed. Include the random seed for the stochastic embedding.
5. **The summaries obscure variation across libraries and studies.** (Minor) The manuscript reads “WRR datasets, in contrast, displayed a substantially higher ratio (2.68 +/- 40.90)”. A median with a standard deviation this large gives little sense of a typical range. Methods average biotype percentages within batches while Results also quote medians. A reader cannot tell which units get equal weight. Define the unit, weighting, group size, box and whiskers, and give quartiles for skewed ratios. State the correlation type, precision and sample count behind the reported Gini correlation of −1.

### Before submission, once the code is final

6. **The access statement obscures a controlled dataset.** (Minor) The manuscript reads “All external sequencing datasets used in this paper are available from public repositories, as specified in the corresponding original study.”. Methods identify protected Decruyenaere data obtained by request. The statement points to the original studies but gives no direct route for this case. It does identify the internal series at https://www.ebi.ac.uk/ena/browser/view/PRJEB90290 and its alias. List the study accessions, application route for protected data and location of the processed matrices and sample key. Check these against Supplementary Table 1.
7. **The code links can change between runs.** (Optional) The manuscript reads “All code produced as part of this analysis is located in GitHub at the following URLs”. The three repository links and the development branch in Methods do not identify the snapshot used for the figures. For a low-cost reproducibility improvement, record the exact commits, environment and usage terms for https://github.com/Flomics/fl-cfRNAmeta, https://github.com/Flomics/fl-kraken2 and https://github.com/Flomics/fl-KrakenBAM.

### Not checked

- Repository contents and archive access: The blind review excludes opening the external code and data sites. It leaves open: Licences, releases, deposited sample counts and availability of processed files remain unverified.
- Supplementary material and journal form: Only links were supplied and the local eLife form contains no numbered questions. It leaves open: Tables may already contain some of the requested details. Current journal requirements remain unverified.

## Questions for the authors

Which donors contribute more than one library, and which records entered each comparison? Which analysis output establishes the software versions and the sample counts after exclusions? Was the family of comparisons specified in advance?
