# The planned figures and tables

![Figure 1. The 19 skills by what they do, run as stages by manuscript-improve, with the plugin's size and tests.](../../figures/figure-1.png)

![Figure 2. A run's record from the draft to the corrected version, and the replay of Paper 1's v0.6 run.](../../figures/figure-2.png)

**Table 1. What the checks found on the maintainers' own drafts.**

| Problem | Where | What the check found |
|---|---|---|
| Evaluation numbers not reproduced | Paper 2's evaluation table | On Paper 2 (a knowledge-module authoring tool paper), a fresh scorer run over the committed corpus did not reproduce the manuscript's evaluation table: the table gave pair recall 0.67, 1.00 and 1.00, the scorer gave 0.3333, 1.00, 0.3333, with citation recall 1.00, 1.00, 0.50. |
| Stale journal facts | Paper 2's submission strategy | Reading the journals' live pages corrected stale strategy figures: Database's 2025 impact factor was 2.7, not the 3.6 the existing strategy used, with a 63-day median first decision, so Database was excluded under either floor. |
| Detail in the wrong section | Paper 1 v0.6 | The section-roles check found every misplaced detail the authors had moved by hand and nothing after the repair: 12 candidates on Paper 1 v0.6 before the repair, none after, and one passage across 38 other manuscript files. |
| The section-roles check on a seeded case | an evaluation case | On a paired evaluation, the skill with the section-roles rule passed all rubric items on the seeded case where the earlier skill and no skill passed 3, while its clean control first raised three false passages, cleared in 0.48.1. |

**Table 2. One referee panel run on Claude and Codex, its severity and what adjudication kept.**

| | Claude referees | Codex referees |
|---|---|---|
| Concerns raised | 44 | 18 |
| Called major | 17 | 15 |
| Major after adjudication | 12 | 8 |
| Distinct problems raised (of 29; 10 by both) | 27 | 12 |

![Figure 3. What a blind run caught of the problems people raised on Paper 1's drafts.](../../figures/figure-3.png)

![Figure 4. Each open-review run's score on every referee point and on the sound ones.](../../figures/figure-4.png)

![Figure 5. Each retracted paper's score on the reasons its notice gives.](../../figures/figure-5.png)
