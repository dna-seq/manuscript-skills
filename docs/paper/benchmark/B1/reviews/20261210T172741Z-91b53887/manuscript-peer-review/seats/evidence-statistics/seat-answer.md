I recommend **major revision** at the International Journal of Language & Communication Disorders. The sample and the test design are strong, but the group-difference claims don't hold as analysed. I wrote `criteria.md` (7 criteria, written before reading), and `findings.json` with 22 findings, 4 strengths and the report. I haven't run the panel's check script on the file (I was told not to run anything outside the workspace), so quotes and fields are unchecked.

There were no figure images (`figures/index.md` lists every figure as "no image"), and Supplementary Tables S1–S2 and Figures S1–S10 weren't supplied. I judged Figures 1 and 2 and the supplementary plots from their legends and the sentences that cite them.

**The main problems:**
- **Wrong unit of analysis (EV-1, EV-2).** The error degrees of freedom, F(·, 1728), equal 600 children × 3 construction types − 72 cells. So construction type, which varies within each child, was analysed as if each child's three scores came from different children. That roughly triples the sample size behind every F test for age, sex, socio-economic status (SES) and their interactions. The same applies to the analysis of the 11 sentence types.
- **Lenient post-hoc tests (EV-3).** The authors chose Fisher LSD because it gives the smallest critical difference, then applied it to about 90 within-family comparisons with no correction.
- **The "7 years" claims are weak (EV-4, EV-5, EV-6, EV-7).**
  - The SES gap "until 7 years" rests on an age × SES interaction with p = 0.066, read as significant at a 90% level after the fact.
  - Sex and SES gaps vanish where scores are near ceiling, yet the paper credits teacher input, which was never measured.
  - The sex difference at 6–7 years and the sex × SES interaction (p = 0.043) are not supported by per-age tests or by any correction across the eleven interaction terms.
- **SES measured at school level (EV-8, EV-9).** SES comes from the school's area, across only 21 schools and preschools, and neither school nor class is modelled. Four SES categories were collapsed to two by a rule the paper doesn't state.
- **Inconsistent numbers (EV-10, EV-11).**
  - The test-retest sample is 122 in the Abstract and Table 1 but 129 in the Results; the TROG-2 sample is 131 versus 129.
  - The p-values don't fit the correlations: r = 0.88 with a 95% CI of 0.83–0.91 is given p = 0.15, and r = 0.48 is given p = 0.17.
  - One F statistic, "F(1 6556)", is not a valid test result.
- **Reliability and validity (EV-12, EV-13, EV-14).**
  - Test-retest reliability rests on Pearson r rather than an agreement measure (ICC) with the measurement error per child.
  - The retest sample contains no disadvantaged children.
  - The TECS-E/TROG-2 correlation is called "in keeping with our hypothesis" whatever its size, and TECS-E "standard scores" are never defined.
- **Item design and response bias (EV-15, EV-16).** Connective and clause order go together by design: *if* items are mostly subordinate–main and *because* items mostly main–subordinate. That could produce the *because* > *if* difference the authors find "difficult to explain". The check for yes-bias was computed on group averages, not per child, and the text describing that plot contradicts itself.
- **Reproducibility and claims (EV-17 to EV-22).**
  - 306 of 906 tested children were dropped by a selection procedure that isn't described.
  - The score scale and the 0.358 threshold for a significant difference have no stated units.
  - The data, full item set, norms and analysis code are not released.
  - The clinical-use claim has no clinical sample behind it.
  - The age bins change width at 7 years.
  - The two internal-consistency figures (omega 0.77, alpha 0.924) disagree, and their inputs aren't defined.

**Strengths recorded:** opt-out recruitment (only one parent opted out), the added Bland–Altman agreement analysis, items balanced for event order and true/false answers, and the large sample with 100 children per age bin.

One process point: after reading, I appended a coverage note to `criteria.md` mapping each criterion to its findings, since every criterion had at least one. The seven criteria themselves are unchanged.
