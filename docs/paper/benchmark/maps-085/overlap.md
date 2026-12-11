# The argument maps against the same runs' other stages: repeats, complements, disagreements

Each of the 158 `AM` findings of the eight blind maps (0.85.0) was matched by hand against the findings of the same
paper's run (the newest `findings*.json` of each stage under `../<run>/reviews/*/`: integrity check IC, reference
check RF, reporting check RP, policy fit PF, peer review PR), on the same passage or the same point:

- **repeat**: another stage makes the same point (on the same passage or another);
- **complement**: another stage's finding is on the same passage or claim and makes a different point;
- **disagreement**: another stage says the opposite, or dismissed what the map raises;
- **own**: no stage has it (right or noise; `score.md` sorts these).

One judge, the lead's agent, as in `score.md`.

| Paper (run) | AM | Repeat | Complement | Disagreement | Own, right | Own, noise | Folded by collect.py |
|---|---|---|---|---|---|---|---|
| A1 (A1-fable) | 27 | 12 | 3 | 1 | 2 | 9 | 10 |
| A3 (A3-codex-4) | 20 | 12 | 2 | 0 | 3 | 3 | 10 |
| A4 (A4) | 32 | 12 | 6 | 0 | 6 | 8 | 5 |
| A5 (A5) | 13 | 7 | 3 | 0 | 1 | 2 | 5 |
| B1 (B1) | 16 | 9 | 3 | 0 | 1 | 3 | 5 |
| B21 (B21-codex) | 23 | 10 | 4 | 0 | 0 | 9 | 10 |
| B22 (B22-fable) | 8 | 4 | 0 | 0 | 0 | 4 | 1 |
| B23 (B23-codex) | 19 | 10 | 5 | 0 | 1 | 3 | 5 |
| All | 158 | 76 (48 %) | 26 (16 %) | 1 | 14 | 41 | 51 |

The one disagreement is also counted as noise in `score.md` (42 noise there = 41 here + the disagreement).

## Examples

**Repeats** (the same point twice, which an author would read twice):

- A1 AM-7 "A comparison whose evidence measured only one side" on "it fuels a male-specific metabolic reprogramming
  that uncouples aging from stunted growth"; IC-6 "Lipid, growth, motility and stress results are called
  male-specific, but only males were measured" and PR-6, on the same sentence.
- A3 AM-20 "One quantity is given two different values" (seven volumes, 6 volumes); IC-2 "Reconcile six released
  images with seven annotated volumes" and PR-23.
- A4 AM-22 on "Rigorous DNase treatment, not the choice of enrichment chemistry"; PR-6 "DNase and capture cannot be
  told apart in these data, yet the paper names DNase as the cause".
- A5 AM-10 and AM-11, three cohorts in the text and four in the legend; IC-2 and PR-4.
- B1 AM-15 and AM-16, the sample sizes 122 against 129 and 131 against 129; IC-3 and PR-8 (a retraction reason).
- B21 AM-18 on "Our low desistence numbers might be related to the discussion on social transition"; IC-4 "Chart
  trajectories cannot assess whether social transition or puberty suppression consolidates identity" and RF-8.
- B22 AM-8 on the brittle hair said to be unique to CARS1; IC-2 and PR-10.
- B23 AM-18, 189 genes against 218; IC-3 "Reconcile the clustering inputs" and PR-7.

**Complements** (the same claim, another point; worth keeping, but next to the other):

- A1 AM-6 "Every line of evidence ... passes through R4" (the DAF-16 claim rests on one experiment); PR-5 "The
  DAF-16 experiment has no daf-2 males of its own".
- A4 AM-16 on "a targeted sub-analysis restricted to healthy controls (N=979)": a causal reading from observation;
  IC-4 on the same sentence: the 979 "healthy controls" include ENCODE tissue and preterm deliveries.
- A5 AM-7 "no dedicated GIST cohort was identified" never shown; IC-23 and PR-18: the gap claim overlooks cBioPortal.
- B23 AM-19, higher mRNAsi with earlier stage, tied to no claim; PR-8 "Clinical stage and bulk tumor composition can
  explain parts of the stemness signal".

**The disagreement**: A1 AM-26 "One quantity is given two different values" ('male wt median lifespan' 18 days in
Figure 1, 19 days in Figure 4, major). The integrity check listed the same difference and dismissed it: two
experiments, each internally consistent. The integrity check is right; the map named two cohorts' medians as one
quantity. No stage said the opposite of a map finding otherwise, and no map finding contradicted another stage.

## What the authors would see, and the fix

On the dashboard every one of these is a separate problem: on A1, IC-6, PR-6 and AM-7 are three rows saying one
thing. The dashboard already merges records two ways: the adjudication's `merges.json` (a reasoned merge of reworded
repeats), and `restates` (word-for-word repeats of an earlier run's marked items). The smallest general mechanism
that covers the map is between the two: **`collect.py` now folds an AM finding into another stage's finding when
both quote one passage** (eight words in a row shared, or the whole of a shorter quote of five or more words), after
the adjudication's merges. The kept finding keeps its own summary, severity and decision; the map's skill, source
and evidence join it, and its point is added to the detail ("The argument map raises this passage too (AM-7): A
comparison whose evidence measured only one side."), so a complement on the same passage is still read, once, in
the right place. Decisions, edits and the map's flag follow the folded finding (the flag in the Argument map tab
opens the kept finding). `collect.py` lists what it folded (`folded`).

Measured on these eight runs, the rule folds 51 of the 158 AM findings: 47 repeats or complements and 4 noise
findings on a passage another stage read right (A1 AM-5, AM-23, B21 AM-6, AM-10, now a line under that stage's
finding), and none of the 14 right points no stage raised; the next-best candidate rule, six words in a row,
would also have joined B23's "may help select the right patients for dasatinib" to "could help select the right
patients for immunotherapy", which is why it needs eight. The other 55 repeats and complements quote another
sentence than the stage that made the point (the map quotes the claim, the integrity check the number); a passage
rule cannot see them, so they stay the adjudication's: manuscript-argument-map's and manuscript-peer-review's
SKILL.md now say to merge an AM finding that makes another stage's point into that finding in `merges.json`, and to
dismiss one with the reason another stage dismissed it (A1 AM-26). Tests: `tests/test_argmap.py`
(`test_an_am_finding_on_another_stages_passage_folds_into_it`).
