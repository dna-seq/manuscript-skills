# Numbers and statistics in paper.md

These are candidates for the authors to check, each with its arithmetic. A calculator cannot tell an exact value from a rounded one, or know which n a value was computed over, so none of them is a verdict. Gross inconsistencies in test results are judged at a significance level of α = 0.05, the usual default, because the text states none.

| What was checked | Statements checked | Consistent | To check | Too imprecise to tell | Could not be read |
|---|---|---|---|---|---|
| The same quantity stated with different values | 1 | 1 | 0 | 0 | 0 |
| Means of whole-number data (GRIM test) | 0 | 0 | 0 | 0 | 0 |
| Standard deviations of whole-number data (GRIMMER test) | 0 | 0 | 0 | 0 | 0 |
| Percentages of a stated n | 0 | 0 | 0 | 0 | 0 |
| Table column totals against their cells | 0 | 0 | 0 | 0 | 0 |
| Standard errors in a table against the SD and n | 0 | 0 | 0 | 0 | 0 |
| Test statistics against their p-values | 0 | 0 | 0 | 0 | 7 |
| Design constants and where each comes from | 1 | 0 | 1 | 0 | 0 |

## Fix now: the science and the evidence

Within this group the most serious findings come first: “Important” marks what an editor or referee would object to, “Minor” a value that is off without changing a conclusion, and “To look at” what may be fine.

- **Minor.** A design constant with no stated reason: “grow until reaching over 90%” In section 4.8, Wound healing assay (line 143), the manuscript reads “[...] plates at a density of 1 × 105 cells per well and allowed to **grow until reaching over 90%** confluence. A uniform wound was created in the monolayer by [...]”. Say where each one comes from: a citation, a calibration in the paper or the supplement, a convention, or that the authors chose it, with how much the results move when it changes. Only the authors know which; ask them, and never supply a reason.

## What could not be checked

**Test statistics against their p-values.**

- In the section “2. Results, 2.2. Exploring the multi-omics functions of dbGIST using MCM7 as an illustrative example, 2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75), “r = 0.41, p = 0.00071”, could not be checked (no degrees of freedom stated).
- In the section “2. Results, 2.2. Exploring the multi-omics functions of dbGIST using MCM7 as an illustrative example, 2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75), “r = 0.37, p = 0.0065”, could not be checked (no degrees of freedom stated).
- In the section “2. Results, 2.2. Exploring the multi-omics functions of dbGIST using MCM7 as an illustrative example, 2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75), “r = -0.43, p = 0.00044”, could not be checked (no degrees of freedom stated).
- In the section “2. Results, 2.2. Exploring the multi-omics functions of dbGIST using MCM7 as an illustrative example, 2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75), “r = -0.54, p =3.9e-05”, could not be checked (no degrees of freedom stated).
- In the section “2. Results, 2.2. Exploring the multi-omics functions of dbGIST using MCM7 as an illustrative example, 2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75), “r = -0.64, p = 1.1e-07”, could not be checked (no degrees of freedom stated).
- In the section “2. Results, 2.2. Exploring the multi-omics functions of dbGIST using MCM7 as an illustrative example, 2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75), “r = -0.72, p = 5.3e-07”, could not be checked (no degrees of freedom stated).
- 16 p-values stand without a test statistic beside them, so they cannot be recomputed.
