# Numbers and statistics in paper.md

These are candidates for the authors to check, each with its arithmetic. A calculator cannot tell an exact value from a rounded one, or know which n a value was computed over, so none of them is a verdict. Gross inconsistencies in test results are judged at a significance level of α = 0.05, the usual default, because the text states none.

| What was checked | Statements checked | Consistent | To check | Too imprecise to tell | Could not be read |
|---|---|---|---|---|---|
| The same quantity stated with different values | 3 | 2 | 1 | 0 | 2 |
| Means of whole-number data (GRIM test) | 0 | 0 | 0 | 0 | 0 |
| Standard deviations of whole-number data (GRIMMER test) | 0 | 0 | 0 | 0 | 0 |
| Percentages of a stated n | 0 | 0 | 0 | 0 | 0 |
| Table column totals against their cells | 0 | 0 | 0 | 0 | 0 |
| Standard errors in a table against the SD and n | 0 | 0 | 0 | 0 | 0 |
| Test statistics against their p-values | 0 | 0 | 0 | 0 | 3 |
| Design constants and where each comes from | 0 | 0 | 0 | 0 | 0 |

## Fix now: the science and the evidence

Within this group the most serious findings come first: “Important” marks what an editor or referee would object to, “Minor” a value that is off without changing a conclusion, and “To look at” what may be fine.

- **Important.** 'samples' is stated with different values: Methods, Initial processing of external sequencing data, Collection and curation of clinical and experimental metadata states 66. In the Methods, Initial processing of external sequencing data, Collection and curation of clinical and experimental metadata (line 139), the manuscript reads “[...] al. study^[39]^. Phenotype information could not be inferred for a total of **66** samples from the Chalasani, Ibarra and Toden datasets. Both Giráldez batches [...]”. 'samples' is stated as 17 in Results, Lack of standardization in pre-analytical and library preparation protocols (line 25), 2,356 in Results, Determinants of cfRNA profile variation are predominantly technical (line 87) and Methods, Variance partition analysis (line 224), 1,586 in Results, Determinants of cfRNA profile variation are predominantly technical (line 101), 66 in Methods, Initial processing of external sequencing data, Collection and curation of clinical and experimental metadata (line 139), 2,747 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 143), 3 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 146), 6 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 152), 2 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 156), 30 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 156), 4 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 158), 11 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 158), 69 in Methods, Initial processing of external sequencing data, Dataset and sample inclusion criteria (line 160) and 44 in Methods, Flomics cfRNA-Seq library preparation (line 176). Check each value against the data. If both are right (a subset, an exclusion, another dataset), say which population or analysis each describes where it is stated.

## What could not be checked

**The same quantity stated with different values.**

- 1 statement was skipped because it reports cited prior work.
- 3 statements were skipped because they report background in the Introduction.

**Test statistics against their p-values.**

- In the Results, Determinants of cfRNA profile variation are predominantly technical (line 95), “…plementary fig. 1B](#supp4)) below 100 bp (median r=0.61), compared to longer fragments (median r=0.96;…”, could not be checked (test statistic and p-value could not be parsed together).
- In the Results, Determinants of cfRNA profile variation are predominantly technical (line 95), “…ian r=0.61), compared to longer fragments (median r=0.96; p < 2.2e-16, Wilcoxon rank sum test, [Supplem…”, could not be checked (test statistic and p-value could not be parsed together).
- 8 p-values stand without a test statistic beside them, so they cannot be recomputed.
