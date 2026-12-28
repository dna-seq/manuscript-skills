# A8: what the run missed, and why

Sorted as in `../A4/misses.md`: **taste**, **field knowledge**, **gap** (a general check the skills lack, stated for any
paper, D9). The first two rows are the points on version 1. The others are the earlier asks that version 1 still leaves
open (`score.md`); they carry less weight, since the referees did not repeat them.

| Item | Point | Run | Kind | Why |
|---|---|---|---|---|
| R1.1 | Limited advance on unknown mechanisms | partly | taste | How much advance is enough is a judgement of value. What can be checked, which contribution is new against the closest earlier study, is already in the skill text (below) and was only half done. |
| R1.2 | Why two mutants that need the same regulator fall into different groups | partly | gap | The paper itself says that losing the regulator shortens life in both groups. Setting a grouping against a dependence the paper reports across groups needs no outside knowledge. No seat asks it of a grouping. |
| RC1.4 | The genes whose knockdown lengthens life | missed | gap | The screen gave hits in both directions and the paper followed one. No seat asks what the other hits mean. |
| RC1.6a | A drawing of the correlation analysis | partly | taste | The run asked for the test, inputs and threshold. Whether a drawing helps is a preference. |
| RC2.2 | Whether the two strategies add up or exclude each other | partly | taste | It asks for a new experiment on a question the paper names as open. The run asked for a different experiment. |
| RC2.3 | Why three lines tested the same way differ | partly | gap | The run set out the difference but did not ask the authors to explain it. |
| RC2.5 | Abbreviations not spelled out | missed | gap | A check exists in another skill, outside this run's stages. |
| RC2.8 | Stage of the animals in each survival assay | partly | field knowledge | The run asked when adult survival starts. The reporting guideline it used has the item; which stage matters in which assay is for the field. |

**Totals:** 8 items: 3 taste, 1 field knowledge, 4 gaps. On version 1 alone: 1 taste, 1 gap.

## The gaps, and what the skill text says now

1. **A grouping against what the paper says its members share** (R1.2). Not asked now. The nearest text, in the evidence
   seat of `skills/manuscript-peer-review/references/seats.md`, is about causes: "does the cause predict the pattern in
   every case the paper shows that has it". Missing check: *when the paper sorts its cases into groups, types or
   clusters, take the cases that share a cause, a mechanism or a dependence by the paper's own account or its citations.
   Where the grouping puts them apart, does the text say why? Where one factor matters in several groups, does the paper
   still claim that it sets one group apart?*
2. **Hits in the direction not followed** (RC1.4). Not asked now. The evidence seat asks whether "a negative or null
   result get the same care as a positive one", which does not cover a real effect of the opposite sign. Missing check:
   *when a screen, a comparison or a model gives effects in both directions and only one is followed up, does the paper
   report the other, say how many there were, and say why it was left?*
3. **Items tested the same way that behave differently** (RC2.3). Asked in part, by the same line on null results.
   Missing check: *when several items are put through one test as examples of one claim and they disagree, does the
   discussion offer an explanation for each exception, or only report it?*
4. **Abbreviations** (RC2.5). The check exists: `comprehension.py scan` in manuscript-story lists abbreviations never
   spelled out, and on this paper it finds AMPK, FOXO and KEGG. A run of the integrity check and the panel does not
   call it. This is a matter of which stage runs it, not a missing rule.

## Text that exists and was not followed through

- **Novelty** (R1.1). The claims-novelty seat asks, for each headline contribution, "which kind of novelty it claims and
  how known each part already is". The default panel gives that remit to the skeptic, whose line on it was "nothing to
  raise", since "No headline rests on priority". The full question is asked "with priority words or without". The
  reference check found the earlier study in the same run (RF-1). General fix: *a reference finding that an earlier
  study did the same comparison should be put to the adjudication as a question about the advance.*
- **Narrowing** (R1.2). A concern that used the paper's own caveat was narrowed because the defender quoted the caveat
  back. General fix: *a passage that the concern itself relies on is no answer to it.*
