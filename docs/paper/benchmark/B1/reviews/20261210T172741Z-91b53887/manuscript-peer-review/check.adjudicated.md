# Finding check: paper.md

This check read 56 findings from 3 simulated referees, after the defence pass, in which a separate reader checks each concern against the paper. 56 of them quote the manuscript word for word and give every required field, so they go on to the report. The 56 findings that passed fall into 17 groups that share text, a group label or a near-identical concern. Of 13 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for International Journal of Language & Communication Disorders: major revision (on the journal's form: "Major revision"). The data are valuable and within scope, but the main model treats repeated measures as independent and ignores school clustering. The sex, SES and 7-year claims need reanalysis and probably narrowing, and the reliability statistics, sample counts and data release must be corrected before the normative and clinical claims can stand. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-7, EV-8, EV-10, EV-11, EV-12, EV-17, EV-19 and EV-20. Of those, adjudication narrowed EV-12 and EV-17: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (skeptic), for International Journal of Language & Communication Disorders: major revision (on the journal's form: "Major revision"). The data can answer the questions, but the age, sex, SES and hierarchy claims need reanalysis with children as the unit, school clustering and corrected comparisons, and the 7-year milestone, validity and clinical-use claims need to be reconciled with what the data show; none of this requires new recruitment except for reliability in disadvantaged children, which narrowing can handle. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-10, SK-11, SK-14 and SK-15. Of those, adjudication narrowed SK-10: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.
- A simulated referee (practitioner), for International Journal of Language & Communication Disorders: major revision (on the journal's form: "Major revision"). The dataset and instrument are a good fit for IJLCD. The interpretive claims about sex and SES convergence, the 7-year milestone and the within-family hierarchies need reanalysis (child-level sensitivity, repeated-measures models, continuous age, ceiling checks), or else narrower wording. The clinical implications need norm tables and individual-level reliability, or a narrower framing. It rests on FP-1, FP-2, FP-3, FP-4, FP-5, FP-6, FP-7, FP-8, FP-9, FP-10 and FP-14. Of those, adjudication narrowed FP-7 and FP-9: say so in one sentence after this recommendation in the referee's report, and leave the recommendation as the referee gave it.

The groups are sorted by when the authors can act on them, then by severity. When writing the report, put work that another fix depends on first, and merge groups that share a root cause by giving their findings the same group label and running the check again.

## Fix now: the science and the evidence

### 1. A blocking concern raised by 2 of 3 simulated referees

It comes from findings EV-1, EV-2 and SK-1, written by two simulated referees (evidence-statistics and skeptic; group G1).
In Methods, Data Analysis, paragraph 3; Results, Understanding of Different Clause Types, the manuscript reads "[...] within each family of constructions, **the full factorial ANOVA was repeated, replacing the families of constructions with the 11 types of sentences within them**." (line 172).
In Results, Children's Overall Understanding of Complex Sentences; Methods, Data Analysis, the manuscript reads "Results from the full factorial ANOVA indicated that the type of construction [...] main effect on how children performed [F(2 1728) = 55.34, p < 0.00001]" (line 194).
Finding EV-1 states the concern as follows. The error degrees of freedom (1728 = 600 children × 3 construction types − 72 cells of a 3×6×2×2 design) show that construction type was entered as a between-subjects factor, so each child's three family scores were treated as independent observations. Construction type is within-child, and every F test for construction, age, sex, SES and their interactions therefore uses the wrong error term and an inflated sample size, roughly tripling the effective n for the between-child effects.
The defence pass verdict is confirmed for EV-1, EV-2 and SK-1.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 2. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-14, SK-10 and FP-6, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G2).
In Abstract, Introduction; Results, External Reliability, paragraph 3, the manuscript reads "**with strong test‐retest reliability, concurrent validity and internal consistency**." (line 7).
In Results, External Reliability (TROG‐2 paragraph); Discussion, the manuscript reads "We then examined if there was an association between children's performance on [...] and their performance on the TROG‐2 (using standard scores for both measures)" (line 190).
Finding EV-14 states the concern as follows. How TECS‐E 'standard scores' were derived (from which norms, by which age grouping) is not stated anywhere, and the concurrent-validity argument is unfalsifiable as framed: the authors predicted a weak association, report a moderate one, and call it 'in keeping with our hypothesis', so no value could have counted against validity.
The defence pass verdict is confirmed for EV-14, SK-10 and FP-6.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 3. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-4, EV-5, EV-21, SK-3, SK-4, SK-5, FP-1, FP-2, FP-3 and FP-10, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G3).
In Table 1 (age bins); Abstract Results, the manuscript reads "**Scores increased with age from 5–9 years with considerable growth in development between 5;06 and 7 years, suggesting that 7 years is an important milestone** in [...]" (line 15).
In Results, paragraph on age × SES interaction; Abstract Results; Conclusion, the manuscript reads "while there was no significant interaction between age and SES at a 95% [...] socio‐economic areas was no longer observed in children after 7 years of age." (line 224).
In Discussion, Reliability of TECS-E; Conclusion, the manuscript reads "This is likely driven by the fact that older children performed near ceiling on many of the items." (line 244).
In Introduction, Complex Syntax With Respect to Age, Sex and Social Disadvantage; Discussion, Overall Impact of Sex and Socioeconomic Status, the manuscript reads "Interestingly, our data indicates that by 7 years the effect of SES was no longer evident." (line 274).
In Discussion, Overall Impact of Sex and Socioeconomic Status; Conclusion, the manuscript reads "This is further supported by the fact that the lower performance of boys [...] (versus those who were more affluent) was no longer observed after 7 years." (line 280).
Finding EV-4 states the concern as follows. The claim that the SES gap closes at 7 years rests on an interaction that failed the pre-set alpha (and was tested with the inflated error term of EV-1), with the alpha relaxed after the fact; no test of the SES difference within age bins is reported. The abstract nonetheless states the gap as a finding ('until 7 years') and the Conclusion uses it as clinical guidance.
The defence pass verdict is confirmed for EV-4, EV-5, EV-21, SK-3, SK-4, SK-5, FP-1, FP-2, FP-3 and FP-10.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 4. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-6, EV-7, SK-18 and SK-20, written by two simulated referees (evidence-statistics and skeptic; group G4).
In Abstract, Results; Results, paragraph on full factorial ANOVA; Figure 1b, the manuscript reads "[...] from disadvantaged backgrounds scored significantly lower than those who were more affluent, until 7 years, **and this was more marked in boys than in girls**." (line 15).
In Results, paragraph on two-way interactions; Methods, Data Analysis, the manuscript reads "[...] interaction between age and sex [F(5 1728) = 3.738, p = 0.002] (Figure 1a) and **an interaction between sex and SES [F(1 1728) = 4.0858, p = 0.043]** (Figure 1b)." (line 220).
In Discussion, Overall Impact of Sex and Socioeconomic Status, paragraph 2, the manuscript reads "[...] the higher performance of girls compared to boys between 6 and 7 years of age, **suggesting a faster rate of syntactic development in females in this age range**." (line 276).
Finding EV-6 states the concern as follows. No per-bin tests or estimates of the sex difference are reported, and there is no multiplicity control. The Discussion's 'faster rate of syntactic development in females' is inferred from cross-sectional bins.
The defence pass verdict is confirmed for EV-6, EV-7, SK-18 and SK-20.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 5. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-8, EV-9 and SK-2, written by two simulated referees (evidence-statistics and skeptic; group G5).
In Methods, Participants; Table 1, the manuscript reads "The participants’ socio‐economic background was determined at the school level using the POBAL1 (Pobal [2016]) map to identify schools in disadvantaged areas." (line 89).
In Methods, Data Analysis; Results, the manuscript reads "[...] **children from low SES backgrounds achieved lower scores compared to children from high or average SES backgrounds [F(1 1728) = 26.71, p ≤ 0.000]**, and [...]" (line 220).
Finding EV-9 reports something missing from Methods, Data Analysis; Results; the referee looked in Methods, Participants, Methods, Data Analysis, Results, overall understanding paragraph and Table 1.
Finding EV-8 states the concern as follows. SES is a school-level (area) attribute measured in 17 schools and 4 preschools, so the SES effect is estimated across few clusters and is confounded with every other school difference (teaching, class, test session, group administration); children within a school are not independent, and the analysis does not model school or class.
The defence pass verdict is confirmed for EV-8, EV-9 and SK-2.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 6. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-17, SK-16 and FP-11, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G6).
In Methods, Participants, paragraph 3, the manuscript reads "**This sample was subsequently reduced to 600 (i.e., 100 children per age bin), using random stratified exclusion**, to accurately reflect the Irish population in [...]" (line 93).
Finding EV-17 states the concern as follows. The randomisation procedure, any seed and the exact algorithm are not given. The achieved cells depart from the targets (e.g., disadvantaged 19 at 5;0–5;5 vs 7 at 6;6–6;11). No analysis of the full 906 children is reported.
The defence pass verdict is confirmed for EV-17, SK-16 and FP-11.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-12, EV-13, SK-12, SK-13 and FP-7, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G7).
In Table 1 (Test retest row), the manuscript reads "| Test retest | **Total (n = 122) 5;01–8;11** | | 61 | 50.00 | 61 | 50.00 | 114 | 93.44 | 8 | 6.56 | 65 | 53.28 | 37 | 30.33 | 20 | 16.39 | 0 | 0.00 |" (line 110).
In Results, External Reliability, paragraph 2; Conclusion, paragraph 2, the manuscript reads "**The mean difference was −1.7, and the 95% limits of agreement were −11.5 to 8.2**." (line 188).
In Methods, Data Analysis; Results, External Reliability; Discussion, Reliability of TECS‐E, the manuscript reads "[...] and **high levels of agreement shown on a Bland Altman analysis (a non‐significant mean difference of ‐1.7 between the first and second test administration)**." (line 244).
In Table 1 (test-retest row); Methods, Participants, paragraph 4; Results, External Reliability, the manuscript reads "The TECS‐E was found to be both internally and externally reliable." (line 280).
Finding SK-13 reports something missing from Table 1 (test-retest row); Methods, Participants, paragraph 4; Results, External Reliability; the referee looked in Table 1, Methods, Participants, Results, External Reliability and Discussion, Reliability of TECS-E.
Finding EV-12 states the concern as follows. Several points remain open. No ICC, SEM or minimal detectable change is reported. No test of the −1.7 bias is reported, yet the Discussion calls it 'non‐significant'. The width of the limits of agreement is not interpreted for classifying individual children.
The defence pass verdict is confirmed for EV-12, EV-13, SK-12, SK-13 and FP-7.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 8. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-16, SK-15, FP-4 and FP-5, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G8).
In Measures, The TECS-E; Procedure; Table 3, the manuscript reads "There are an additional 10 simple ‘catch item’ sentences, designed to identify children showing a yes bias." (line 119).
In Results, response bias paragraph (Figure S2), the manuscript reads "we calculated a d’ prime measure (McNicol, [1972]) by averaging the [...] in each age bin first and then calculating the d’ based on these averages" (line 218).
Finding SK-15 reports something missing from Measures, paragraph 2; Procedure; Results, response bias paragraph; the referee looked in Measures, The TECS-E Complex Syntax Comprehension Task, Procedure, Data Analysis and Results, response bias paragraph and Table 3.
Finding FP-5 reports something missing from Measures, The TECS-E; Procedure; Table 3; the referee looked in Measures, The TECS-E Complex Syntax Comprehension Task, Procedure, Data Analysis, Table 3 and Results, response bias paragraph.
Finding EV-16 states the concern as follows. Computing d′ from group-averaged hit and false-alarm rates hides child-level bias, and the description of the plot is self-contradictory ('points below the line indicate no bias (where children are performing much better on the incompatible than the compatible items)'), so the conclusion that only adverbials show a mild yes-bias cannot be judged; with percentage correct as the outcome, a family-specific yes-bias could itself lower adverbial scores and help produce the family hierarchy.
The defence pass verdict is confirmed for EV-16, SK-15, FP-4 and FP-5.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 9. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-15 and SK-7, written by two simulated referees (evidence-statistics and skeptic; group G9).
In Measures, The TECS‐E Complex Syntax Comprehension Task (adverbial item design); Discussion, Adverbial Clauses, the manuscript reads "For If constructions, 6 of the 8 test items were subordinate‐main (3 congruent [...] and 1 incongruent), and for Because constructions the reverse was the case" (line 121).
Finding EV-15 states the concern as follows. Connective and clause order are confounded by design (if mostly subordinate‐main, because mostly main‐subordinate), so the because > if difference could arise from clause order; the Discussion calls the if result 'difficult to explain' and weighs frequency and semantics but not this design feature, and no analysis by clause order or iconicity is reported although both were manipulated.
The defence pass verdict is confirmed for EV-15 and SK-7.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 10. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-8, SK-9 and FP-9, written by two simulated referees (practitioner and skeptic; group G10).
In Measures (complement clauses); Discussion, Complement Clauses; Figure 2b, the manuscript reads "To assess think and know items we use a false belief task, an understanding of which children would typically have by the age of 5 years." (line 142).
In Discussion, Complement Clauses, last sentence, the manuscript reads "Consequently, children have not achieved full mastery of think clauses until 9 years and beyond." (line 260).
Finding SK-8 states the concern as follows. No data show that this sample had mastered false belief. Accuracy for true and false think items is not reported separately. The Discussion does not weigh false-belief or perspective-taking load as an alternative to the input-semantics account, even though the Measures section says true think items require attributing a belief that differs from reality.
The defence pass verdict is confirmed for SK-8, SK-9 and FP-9.
As proposed, it can be fixed in the text, at the cost of a reanalysis of existing data.

### 11. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-3, SK-6 and FP-14, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G11).
In Methods, Data Analysis, paragraph 2, the manuscript reads "the significant difference values derived from Fisher LSD are notably smaller [...] tests (i.e., TUKEY Honest Significant Difference and the Bonferroni Correction)" (line 170).
Finding EV-3 states the concern as follows. The post-hoc test was chosen because it gives the smallest critical difference, i.e. the most significant results; Fisher LSD does not control family-wise error beyond three groups, and here it is applied to every pair of sentence types within each family in each of six age bins (about 90 comparisons), so several of the reported age-specific differences (e.g. after vs if at 5;06 and 7;11, the object-relative gap re-emerging at 8 years) may be chance.
The defence pass verdict is confirmed for EV-3, SK-6 and FP-14.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from findings EV-18 and EV-22, written by one simulated referee (evidence-statistics; group G12).
In Methods, Data Analysis; Results, Internal Consistency of TECS‐E, the manuscript reads "Based on total mean scores for each item, Cronbach's alpha was 0.924 (SEM [...] is internally consistent and that most items are testing the same knowledge." (line 182).
In Results, Understanding of Different Clause Types; Table 3, the manuscript reads "[...] that **if the difference between any two sets of scores was larger than 0.358, we should consider it a significant and meaningful difference** (at a [...]" (line 228).
Finding EV-18 states the concern as follows. The scale of the outcome is not defined: Table 3 gives means as percentages but SDs such as 1.18 and 1.50 that can only be item counts, the number of items per sentence type is stated only for if and because (8 each), and the LSD threshold 0.358 has no unit, so neither the significance threshold nor any effect size can be read.
The defence pass verdict is confirmed for EV-18 and EV-22.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 13. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-13, written by one simulated referee (practitioner; group G13).
In Procedure, the manuscript reads "the two researchers circulated the classroom during the activity, strategically [...] or sitting next to children displaying diminished attention and listening" (line 162).
Finding FP-13 states the concern as follows. The number of preschool vs school 5-year-olds per bin and any comparison of their scores are not reported. The paper does not say whether the norms are meant for group or one-to-one administration.
The defence pass verdict is confirmed for FP-13.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.

## Then the writing

### 14. An optional concern raised by 1 of 3 simulated referees

It comes from finding FP-12, written by one simulated referee (practitioner; group G14).
In Title; Abstract; Methods, Participants and Measures, the manuscript reads "[...] **This is the first study to report on a large sample of English‐speaking children's understanding of complex syntactic structures between 5 and 9 years.**" (line 25).
Finding FP-12 states the concern as follows. The 'English‐speaking children' scope in the Abstract, What this paper adds and Conclusion is not narrowed to Irish English. The speaker's variety is given only as 'a native female English speaker'. Whether Irish-medium schools were sampled is not reported.
The defence pass verdict is confirmed for FP-12.
As proposed, it can be fixed in the text, at the cost of a change of wording.

### 15. An optional concern raised by 1 of 3 simulated referees

It comes from findings SK-17 and SK-19, written by one simulated referee (skeptic; group G15).
In Introduction, The Current Study, paragraph 1; research question 1, the manuscript reads "[...] of those used in natural discourse, **we could obtain a more ecologically valid profile of children's understanding of complex sentences within this age range**." (line 77).
In Conclusion, paragraph 1; What this paper adds, the manuscript reads "This is the first study to report on a large sample of English‐speaking [...] specifically of complex syntactic structures, between 5 and 9 years." (line 280).
Finding SK-19 states the concern as follows. The reduced-load premise is not tested in this study. The Discussion still offers task differences as explanations for disagreements with Kidd et al., De Ruiter et al. and Blything et al., although with hedges ('may be accounted for', 'likely related to').
The defence pass verdict is confirmed for SK-17 and SK-19.
As proposed, it can be fixed in the text, at the cost of a change of wording.

## Also found, belongs to other checks

### 16. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-19, EV-20, SK-14 and FP-8, written by three simulated referees (evidence-statistics, practitioner and skeptic; group G16).
In Whole manuscript, the manuscript reads "[...] implications of this work? **This study furnishes a reference dataset of the growth in typically developing children's understanding of complex sentences**." (line 27).
In Conclusion, paragraph 2; What this paper adds, clinical implications, the manuscript reads "The information can be used by clinicians to identify gaps in understanding and to guide the design and delivery of syntactic interventions." (line 282).
Finding EV-19 reports something missing from Whole manuscript; the referee looked in Methods, Measures, Methods, Data Analysis, Ethics Statement, Conflicts of Interest, Supporting information list and Table 2 (video links).
Finding EV-19 states the concern as follows. The 'reference dataset' is not released or archived: there is no data availability statement, no item-level data, no analysis script, no full item list or scoring key for the TECS‐E (only one example video per type, and the app runs on a private Firebase server), and Supplementary Tables S1–S2 and Figures S1–S10 were not supplied for review; the main tables and Figures 1–2 cannot be regenerated, and no norms (percentiles or standard scores by age) are given for clinicians to use.
The defence pass verdict is confirmed for EV-19, EV-20, SK-14 and FP-8.
As proposed, it needs new work from the authors, at the cost of a reanalysis of existing data.
It belongs to manuscript-reporting-check; mention it there rather than as a referee concern.

### 17. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-10, EV-11 and SK-11, written by two simulated referees (evidence-statistics and skeptic; group G17).
In Results, External Reliability; Abstract Method; Table 1, the manuscript reads "[...] coefficient for paired samples, across all age bins: **5;0 (n = 13), 5;6 (n = 14), 6;0 (n = 14), 6;6 (n = 15), 7;0 (n = 48), 8;0 (n = 25) (total n = 129)**." (line 186).
Finding EV-10 states the concern as follows. The test-retest sample is 122 in the Abstract and Table 1 but 129 here, and the TROG-2 sample is 131 in the Abstract and Table 1 but 129 in the Results ('across all age bins (*n* = 129)'); the reader cannot tell which children the reliability and validity estimates come from or why counts differ.
The defence pass verdict is confirmed for EV-10, EV-11 and SK-11.
As proposed, it can be fixed in the text, at the cost of a change of wording.
It belongs to manuscript-integrity-check; mention it there rather than as a referee concern.

## What each referee's report contains

Each referee's confirmed and narrowed findings, sorted into the sections of its report. The number after each finding is its concern above, where the passage and the verdict are.

- A simulated referee (evidence-statistics): major concerns: EV-1 (concern 1), EV-2 (concern 1), EV-14 (concern 2), EV-4 (concern 3), EV-5 (concern 3), EV-21 (concern 3), EV-6 (concern 4), EV-7 (concern 4), EV-8 (concern 5), EV-9 (concern 5), EV-17 (concern 6), EV-12 (concern 7), EV-13 (concern 7), EV-16 (concern 8), EV-15 (concern 9), EV-3 (concern 11), EV-18 (concern 12), EV-22 (concern 12), EV-19 (concern 16), EV-20 (concern 16), EV-10 (concern 17) and EV-11 (concern 17); minor concerns: none; questions for the authors: none.
- A simulated referee (practitioner): major concerns: FP-6 (concern 2), FP-1 (concern 3), FP-2 (concern 3), FP-3 (concern 3), FP-10 (concern 3), FP-11 (concern 6), FP-7 (concern 7), FP-4 (concern 8), FP-5 (concern 8), FP-9 (concern 10), FP-14 (concern 11) and FP-8 (concern 16); minor concerns: FP-13 (concern 13) and FP-12 (concern 14); questions for the authors: none.
- A simulated referee (skeptic): major concerns: SK-1 (concern 1), SK-10 (concern 2), SK-3 (concern 3), SK-4 (concern 3), SK-5 (concern 3), SK-18 (concern 4), SK-20 (concern 4), SK-2 (concern 5), SK-16 (concern 6), SK-12 (concern 7), SK-13 (concern 7), SK-15 (concern 8), SK-7 (concern 9), SK-8 (concern 10), SK-9 (concern 10), SK-6 (concern 11), SK-14 (concern 16) and SK-11 (concern 17); minor concerns: SK-17 (concern 15) and SK-19 (concern 15); questions for the authors: none.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (evidence-statistics) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (practitioner) wrote down 7 criteria; 7 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 7 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **EV-12**, raised by a simulated referee (evidence-statistics), reads "Several points remain open. No ICC, SEM or minimal detectable change is reported. No test of the −1.7 bias is reported, yet the Discussion calls it [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **EV-19**, raised by a simulated referee (evidence-statistics), reads "The 'reference dataset' is not released or archived: there is no data availability statement, no item-level data, no analysis script, no full item list or [...]" The quote occurs 2 times in paper.md, so the section named in the finding decides which passage is meant (the first is at line 27).
- The concern of **EV-22**, raised by a simulated referee (evidence-statistics), reads "The input matrix (child × item responses or aggregated scores) is not specified. Alpha is not given by age bin. The gap between ω = 0.77 and α = 0.924 is not [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **SK-5**, raised by a simulated referee (skeptic), reads "The 'milestone' rests on cross-sectional data binned in six-month steps up to 6;11 and twelve-month steps afterwards (Table 1), so the apparent flattening [...]" The quote occurs 2 times in paper.md, so the section named in the finding decides which passage is meant (the first is at line 15).
- The concern of **FP-7**, raised by a simulated referee (practitioner), reads "Several points remain open. No ICC, SEM or minimal detectable change is reported. The limits of agreement (−11.5 to 8.2) are not related to between-bin [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **FP-10**, raised by a simulated referee (practitioner), reads "The paper cites Jiang et al. (2018) as support, but Jiang found that maternal education predicted grammar at baseline and not its trajectory. That means [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **FP-11**, raised by a simulated referee (practitioner), reads "Locale is not in the model. SES is dichotomised by an unstated rule. There is no analysis of all 906 children or with weights. The paper does not discuss what [...]" The concern may hold more than one problem (it runs to 4 sentences where one or two state one problem). Split it into one finding per problem, each with its own quote and what would change the referee's mind, so that each can be confirmed, refuted and fixed on its own. (one concern per finding).
- The concern of **FP-14**, raised by a simulated referee (practitioner), reads "Fisher LSD was chosen because it yields smaller differences, and it was applied across 11 sentence types in 6 age bins with no correction. The ANOVA degrees of [...]" It falls outside what a simulated referee (practitioner) wrote down before reading, for this reason: A statistical choice rather than a field-practice issue, but it decides whether the hierarchy offered to clinicians is real.

## Prior work named in findings

- **SK-17** names Bishop DVM. Test for Reception of Grammar, 2nd ed. Pearson, 2003, with no identifier. Its identity is not confirmed: no identifier.
