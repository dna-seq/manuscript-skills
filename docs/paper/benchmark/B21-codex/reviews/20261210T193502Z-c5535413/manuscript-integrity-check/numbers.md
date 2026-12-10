# Numbers and statistics in paper.md

These are candidates for the authors to check, each with its arithmetic. A calculator cannot tell an exact value from a rounded one, or know which n a value was computed over, so none of them is a verdict. Gross inconsistencies in test results are judged at a significance level of α = 0.05, the usual default, because the text states none.

| What was checked | Statements checked | Consistent | To check | Too imprecise to tell | Could not be read |
|---|---|---|---|---|---|
| The same quantity stated with different values | 1 | 1 | 0 | 0 | 0 |
| Means of whole-number data (GRIM test) | 0 | 0 | 0 | 0 | 0 |
| Standard deviations of whole-number data (GRIMMER test) | 0 | 0 | 0 | 0 | 0 |
| Percentages of a stated n | 14 | 14 | 0 | 0 | 0 |
| Table column totals against their cells | 1 | 1 | 0 | 0 | 1 |
| Standard errors in a table against the SD and n | 0 | 0 | 0 | 0 | 0 |
| Test statistics against their p-values | 3 | 2 | 1 | 0 | 1 |
| Design constants and where each comes from | 2 | 1 | 1 | 0 | 0 |
| A named sample given two sizes | 3 | 0 | 3 | 0 | 0 |

## Fix now: the science and the evidence

Within this group the most serious findings come first: “Important” marks what an editor or referee would object to, “Minor” a value that is off without changing a conclusion, and “To look at” what may be fine.

- **Minor.** A design constant with no stated reason: “persons under 18” In the Abstract, Methods (line 11), the manuscript reads “The cohort included all 1258 **persons under 18** years at referral to the NCGI from 2000 to 2020. Trajectories were registered until end of 2023.” Say where each one comes from: a citation, a calibration in the paper or the supplement, a convention, or that the authors chose it, with how much the results move when it changes. Only the authors know which; ask them, and never supply a reason.
- **Minor.** The sample named “AFAB” is given 2 sizes: n = 827 in Table 1, row “% of AFAB >16 years at 31.12.23 N = 827” (line 109); n = 759 in Table 1, row “% of AFAB >18 years at 31.12.23 N = 759” (line 113), Table 1, row “% of AFAB >18 years at 31.12.23 N=759” (line 117), Table 1, row “% of AFAB >18 years at 31.12.23 N = 759” (line 120). In Table 1, row “% of AFAB >18 years at 31.12.23 N = 759” (line 113), the manuscript reads “% of AFAB >18 years at 31.12.23 N = **759** |  | 44.5% |  |”. The arithmetic: “AFAB”: 827, 759. Say which n each analysis used and why they differ (drop-out, exclusions, a subsample), or correct the one that is wrong.
- **Minor.** The sample named “AMAB” is given 2 sizes: n = 344 in Table 1, row “% of AMAB >16 years at 31.12.23 N = 344” (line 111); n = 322 in Table 1, row “% of AMAB >18 years at 31.12.23 N = 322” (line 115), Table 1, row “% of AMAB >18 years at 31.12.23 N = 322” (line 121). In Table 1, row “% of AMAB >18 years at 31.12.23 N = 322” (line 115), the manuscript reads “% of AMAB >18 years at 31.12.23 N = **322** |  |  | 22.1% |”. The arithmetic: “AMAB”: 344, 322. Say which n each analysis used and why they differ (drop-out, exclusions, a subsample), or correct the one that is wrong.
- **Minor.** The sample named “OUS” is given 2 sizes: n = 135 in RESULTS, Gender‐affirming medical treatment, Gonadotropin‐releasing hormone agonists (GnRHa) (line 99); n = 783 in RESULTS, Gender‐affirming medical treatment, Gender‐affirming hormonal treatment (GAHT) (line 156). In the RESULTS, Gender‐affirming medical treatment, Gender‐affirming hormonal treatment (GAHT) (line 156), the manuscript reads “[...] in 143/783 (18.3%). Of these, 103/143 (72.0%) had GAHT continued by an endocrinologist at OUS and were included in the total treatment sample N = **783**.” The arithmetic: “OUS”: 135, 783. Say which n each analysis used and why they differ (drop-out, exclusions, a subsample), or correct the one that is wrong.
- **Minor.** The reported p does not match the p recomputed from the test statistic and df (the conclusion at α = 0.05 is unchanged). In the RESULTS, Gender‐affirming surgery (line 160), the manuscript reads “[...] AFAB were significantly older when undergoing external genital surgery (22.6 years (SD 2.3)) compared to AMAB (21.4 years (SD 2.6), **t (99) =2.17, p ≤ 0.03**).” The arithmetic: t(99) = 2.17 gives a two-tailed p of 0.0320–0.0328 (allowing for the rounding of the statistic); one-tailed 0.0160–0.0164. Reported: p ≤ 0.03. The value matches a one-tailed test, which the text does not state. Recheck the statistic, the df and the p against the analysis output.

## What could not be checked

**Table column totals against their cells.**

- In Table 1, row “Total of those >18 years at 31.12.23 N = 1081” (line 119), “Total N = 1258”, could not be checked (Table 1, column 'Total N = 1258': cell '135 (10.7%)' (row 'GnRHa of total') is not a plain number).

**Test statistics against their p-values.**

- 5 p-values stand without a test statistic beside them, so they cannot be recomputed.
