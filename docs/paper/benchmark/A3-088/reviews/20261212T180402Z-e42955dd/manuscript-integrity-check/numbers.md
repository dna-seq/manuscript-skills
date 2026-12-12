# Numbers and statistics in paper.md

These are candidates for the authors to check, each with its arithmetic. A calculator cannot tell an exact value from a rounded one, or know which n a value was computed over, so none of them is a verdict. Gross inconsistencies in test results are judged at a significance level of α = 0.05, the usual default, because the text states none.

| What was checked | Statements checked | Consistent | To check | Too imprecise to tell | Could not be read |
|---|---|---|---|---|---|
| The same quantity stated with different values | 0 | 0 | 0 | 0 | 0 |
| Means of whole-number data (GRIM test) | 0 | 0 | 0 | 0 | 0 |
| Standard deviations of whole-number data (GRIMMER test) | 0 | 0 | 0 | 0 | 0 |
| Percentages of a stated n | 0 | 0 | 0 | 0 | 0 |
| Table column totals against their cells | 0 | 0 | 0 | 0 | 0 |
| Standard errors in a table against the SD and n | 0 | 0 | 0 | 0 | 0 |
| Test statistics against their p-values | 0 | 0 | 0 | 0 | 0 |
| Design constants and where each comes from | 5 | 1 | 4 | 0 | 0 |
| A named sample given two sizes | 0 | 0 | 0 | 0 | 0 |

## Fix now: the science and the evidence

Within this group the most serious findings come first: “Important” marks what an editor or referee would object to, “Minor” a value that is off without changing a conclusion, and “To look at” what may be fine.

- **Minor.** A design constant with no stated reason: “IoU ≥ 0.6” In the Discussion (line 69), the manuscript reads “[...] a higher accuracy even as overlap requirements become more stringent (**IoU ≥ 0.6**). This makes the tool versatile for both simple counting tasks and more [...]”. Say where each one comes from: a citation, a calibration in the paper or the supplement, a convention, or that the authors chose it, with how much the results move when it changes. Only the authors know which; ask them, and never supply a reason.
- **Minor.** A design constant with no stated reason: “set at -5.0” In the Materials and Methods (line 85), the manuscript reads “[...] values rescaled between -2.0 and +20.0 per cell and background **set at -5.0**. We use mean-squared error loss between predictions and targets. [...]”. Say where each one comes from: a citation, a calibration in the paper or the supplement, a convention, or that the authors chose it, with how much the results move when it changes. Only the authors know which; ask them, and never supply a reason.
- **Minor.** A design constant with no stated reason: “margin of 0.5” In the Materials and Methods, Scaled Grid GeoCaps Layer (line 123), the manuscript reads “[...] this regularization, led to a 15% performance increase on the Mouse Skull dataset, while results for all other datasets remained within a noise **margin of 0.5**%.” Say where each one comes from: a citation, a calibration in the paper or the supplement, a convention, or that the authors chose it, with how much the results move when it changes. Only the authors know which; ask them, and never supply a reason.
- **Minor.** A design constant with no stated reason: “learning rate of 1e-4”, “momentum of 0.9” In the Materials and Methods, Training and Inference (line 131), the manuscript reads “We train the network using the SGD optimizer with a **learning rate of 1e-4 and a momentum of 0.9**. We explicitly hold out the same folds for validation and [...]”. Say where each one comes from: a citation, a calibration in the paper or the supplement, a convention, or that the authors chose it, with how much the results move when it changes. Only the authors know which; ask them, and never supply a reason.
