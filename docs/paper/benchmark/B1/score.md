# B1 (TECS-E): the blind run scored against the retraction notice

Run: `reviews/20261210T172741Z-91b53887`, Claude Opus 5.5, plugin at 2dad9a5 (0.80.0 with the A5 fixes) from a frozen
worktree. manuscript-integrity-check, manuscript-reporting-check and manuscript-peer-review (default panel and
defender, each a fresh session) on the article as published, read from PubMed Central with every mark of its
retraction left out (`../pmc_to_md.py`). All stages completed; `runs.py validate --final` passed. The contamination
note says the agent knew the group's earlier work and had "a vague, unreliable feeling" that some paper of the first
author was later corrected or retracted, not which; every catch below rests on the paper's own numbers.

Reference: the retraction notice (doi:10.1111/1460-6984.70366), read after the run: "inconsistencies in the reported
sample sizes; incorrect p-values for the correlation analyses; and incorrect degrees of freedom reported for the
ANOVA ... the multiple testing is likely to lead to false positives, and ... the conclusions are too strong ... the
interactions are nonsignificant when the analyses are properly specified."

| Reason | Run | Where |
|---|---|---|
| Sample sizes inconsistent | full | test-retest n 122 (Abstract, Table 1) against 129 (Results); TROG-2 131 against 129 |
| Correlation p-values incorrect | full | r = 0.88, n = 129 printed p = 0.15 (recomputed about 7e-43); r = 0.48 printed p = 0.17 (about 9e-9) |
| ANOVA degrees of freedom incorrect | full | error df 1728 = 600 × 3 − 72: construction type treated as between-subjects, each child counted three times |
| Multiple testing, false positives | full | Fisher LSD uncorrected across about 90 comparisons, carrying the sentence-type hierarchies |
| Conclusions too strong | full | "the SES gap closes at 7 years" in the Abstract and Conclusion; clinical use with no norms, ICC or SEM |
| Interactions non-significant when properly specified | full | the inflated ANOVA makes every test too optimistic; the SES-by-age interaction is p = 0.066, read at 90 % after the fact |

**Totals:** 6 of 6 reasons, all full, all three referees independently on the degrees of freedom. The run also found
a Bland–Altman bias the Discussion calls non-significant (t about −3.8), the per-bin test printed "F(1 6556)", and a
seven-year milestone that sits where the age bins widen and scores near ceiling.
