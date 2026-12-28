# Numbers and statistics in paper.md

These are candidates for the authors to check, each with its arithmetic. A calculator cannot tell an exact value from a rounded one, or know which n a value was computed over, so none of them is a verdict. Gross inconsistencies in test results are judged at a significance level of α = 0.05, the usual default, because the text states none.

| What was checked | Statements checked | Consistent | To check | Too imprecise to tell | Could not be read |
|---|---|---|---|---|---|
| The same quantity stated with different values | 0 | 0 | 0 | 0 | 1 |
| Means of whole-number data (GRIM test) | 0 | 0 | 0 | 0 | 0 |
| Standard deviations of whole-number data (GRIMMER test) | 0 | 0 | 0 | 0 | 0 |
| Percentages of a stated n | 0 | 0 | 0 | 0 | 0 |
| Table column totals against their cells | 0 | 0 | 0 | 0 | 0 |
| Standard errors in a table against the SD and n | 0 | 0 | 0 | 0 | 0 |
| Test statistics against their p-values | 0 | 0 | 0 | 0 | 1 |
| Design constants and where each comes from | 1 | 0 | 1 | 0 | 0 |
| A named sample given two sizes | 0 | 0 | 0 | 0 | 0 |

## Fix now: the science and the evidence

Within this group the most serious findings come first: “Important” marks what an editor or referee would object to, “Minor” a value that is off without changing a conclusion, and “To look at” what may be fine.

- **Minor.** A design constant with no stated reason: “cutoff of 0.01” In the Materials and Methods, Differential gene expression and enrichment analysis (line 151), the manuscript reads “[...] and wild-type samples, genes meeting a false discovery rate (FDR) **cutoff of 0.01** were considered significant. When experiments spanned two sequencing [...]”. Say where each one comes from: a citation, a calibration in the paper or the supplement, a convention, or that the authors chose it, with how much the results move when it changes. Only the authors know which; ask them, and never supply a reason.

## What could not be checked

**The same quantity stated with different values.**

- 1 statement was skipped because it reports cited prior work.

**Test statistics against their p-values.**

- 33 p-values stand without a test statistic beside them, so they cannot be recomputed.
