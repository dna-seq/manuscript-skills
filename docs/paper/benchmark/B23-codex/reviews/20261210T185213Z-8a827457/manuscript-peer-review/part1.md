# Simulated peer review for npj Precision Oncology

For the requested Article, the statistics referee recommends **major revision**, the skeptic recommends **reject**, and the bladder cancer practitioner recommends **major revision**. The referees saw a consistent direction of survival association across two external datasets. A revised submission needs to show whether the same score and threshold were tested across cohorts and how much the score adds to routine clinical predictors. The treatment claims need either narrower wording or evidence that treatment effects vary with the score.

Three simulated referees read separate workspaces through Codex CLI on GPT-6.2-Sol. The statistics referee received genomics and human-data questions about expression and clinical endpoints. The skeptic received the human-data questions about treatment claims. The practitioner received a filtered literature search on urothelial cancer and dasatinib. A fourth, fresh session tested the concerns against the manuscript without seeing the referee names, recommendations or journal brief. The panel used its own four-way recommendation scale. The venue brief used the requested journal and article type, with current rules and the journal's review form unavailable under the source restrictions. The reviews below incorporate the 10 December 2026 integrity and policy assessments where they bear on a referee's concern.

The defence found two concerns answered in the text, one with an unsupported premise, 43 partially answered and 23 unanswered. One comparison with a later publication was set aside before the defence read.

## Part 1. The referees' reports

### Referee 1 · Evidence and statistics

**Recommendation.** Major revision. Reconstruct the locked evaluation and show what the score adds to simple clinical predictors. Bring the clinical claims into line with the retrospective cohorts and the two experimental models. The defence confirmed that training was split for the named fits, that the paper states a numerical cutoff, and that response estimates and preclinical limits appear elsewhere. The remaining questions concern upstream use of test data, implementation of the fixed rule and differential treatment benefit.

**Summary.** The paper identifies two expression-defined groups, derives a nine-gene score, and uses it to study immune profiles and nominate dasatinib. The external survival results point in the same direction. I need to see how the fixed rule was developed and tested to interpret its performance.

**Strength.** The authors assessed prognosis beyond the development cohort. The Results report the direction and precision of both external associations, including “GSE31684: HR, 2.79 (95% CI, 1.39–5.61)” (37).

**Major concerns**

1. The Results say “Subsequently, 268 samples from the BLCA dataset were randomly selected” (35). The stated order puts feature discovery before the split, and survival appears in the account of the cluster choice. Show that internal test samples and their outcomes were held back from the full development pipeline, or limit the internal result to an exploratory analysis.
2. Methods says “the status of stemness subtypes was chosen as the outcome” (93). Specify the outcome and regression family for each fit, the final weights and the derivation of the “optimal cutoff value of 0.61078738” (37). Identify how this rule was applied on each platform.
3. Results says “the SRPI was well-performed and stable in predicting survival” (37). The reported hazard ratios support retrospective separation and the adjusted fit addresses conditional association. I would compare a locked clinical model and the same model with the score on identical held-out patients and report calibration if the rule is intended for individual outcome prediction.
4. Results concludes that the score “could help select the right patients for immunotherapy” (45). Because both cohorts received immunotherapy, the analysis estimates associations during treatment. Selection needs comparative evidence of a treatment-by-score interaction.
5. The Results say “The inhibitory effect of dasatinib on high-risk cells was more significant than that on low-risk cells” (53). Give a direct treatment contrast across the two lines with uncertainty. Establishing a score-dependent effect requires independent lines across the score range because each risk group here corresponds to one cell line.

**Other points.** Provide the cohort flow and the independent units for the animal and culture analyses. In Figure 7i, the statement “did not affect cell apoptosis” (53) should reflect the uncertainty around the nonsignificant result.

### Referee 2 · Skeptical assessment

**Recommendation.** Reject. The paper centers on using tumor differences to guide prognosis and treatment. Independent performance of the fixed score and its added value over clinical predictors remain unclear, the immunotherapy analyses lack a treatment comparison, and the dasatinib experiments confound score group with cell-line identity.

**Summary.** The external survival results and replication of response associations in treated cohorts give the study a starting point. I could not determine from the stated pipeline whether evaluation was independent of all the choices that produced the classifier.

**Strength.** The immunotherapy analysis assesses observed outcomes in two cohorts. Methods names “The IMvigor210 cohort (*n* = 298) and GSE176307 cohort (*n* = 103)” (77).

**Major concerns**

1. Results says the 268 training cases were selected “Subsequently” (35), after describing candidate filtering. It gives the “optimal cutoff value of 0.61078738” (37) without documenting its source and reuse. Show separations among feature discovery, training, normalization and external evaluation, including the sample and probe mapping audit.
2. Methods describes inputs to clustering as “the enrichment scores of 29 previously reported immune signatures” (89). Results instead names 189 stemness-index genes (23), and the drafting sequence uses survival curves in choosing the number of clusters. This uncertainty changes what the downstream immunity and survival comparisons establish.
3. The external assessment is described as “validated in two independent testing sets” (37). Show a comparison with age and stage on the same held-out cases so that the reader can judge incremental performance.
4. Results says it “could help select the right patients for immunotherapy” (45). Clinical differences among treated patients leave comparative benefit unresolved.
5. The Results says that the effect in high-risk cells “was more significant than that on low-risk cells” (53). T24 and RT4 differ in many ways, and the viability screen identified a third line, 5637, as most sensitive. Show how the relation between score and response behaves across independent lines before presenting the focused experiments as validation of stratified sensitivity.

### Referee 3 · Bladder cancer and translational evidence

**Recommendation.** Major revision. A reproducible score that adds to clinical factors could support the prognostic analysis. Checkpoint-inhibitor and dasatinib conclusions require narrower claims unless differential benefit and score-specific drug sensitivity can be established. The defence credited the written normalization steps, cutoff and broader viability dose range and narrowed the concern to whether the score transfers unchanged and the observed difference persists across relevant exposures.

**Summary.** The paper connects a retrospective expression score with several clinical and pharmacological observations. I would retain the external prognostic analyses and prioritize demonstrating the transportability of the score.

**Strength.** The authors provide multiple model readouts, including “Cell viability and dasatinib IC50 assay for indicated BC cell lines” (Figure 7, 53), and they report a distinct apoptosis comparison.

**Major concerns**

1. Methods reports that values were “log2 transformed and normalized using” the limma package (77). Report the exact normalized expression units, probe mapping, platform transformations and cutoff application, then compare the score against a clinical baseline in the same cohorts.
2. The abstract says the high-score patients “were less sensitive to commonly used chemotherapeutic agents, FGFR inhibitors, and EGFR inhibitors” (5). These are estimates transferred from cell lines. State the modeled endpoint and keep any clinical inference specific to the population actually evaluated.
3. Methods names “RT4 and T24 cell lines” as models of the two score groups (123). Repeating these same backgrounds in mice leaves line identity and score confounded. Report the limits of the model results and show vehicle matching for the colony assay. Assess exposure relevance if the manuscript retains claims that extend to patients.
4. Results says a phase II trial “demonstrated the safety and effectiveness of dasatinib” (53). Report the clinical outcomes in the context of the trial’s feasibility endpoint and biological assessments. [Hahn et al.](https://doi.org/10.1016/j.urolonc.2015.08.005)

**Question.** Does Figure 5 attribute panels h and i to the same treated cohort as panel f? The legend names IMvigor210 in both places.
