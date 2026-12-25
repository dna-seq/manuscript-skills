# Papers the referees rejected that proved useful: the plan

The plan was written and committed on 2026-12-26 (12b3de3), before the search was run or any paper chosen. The rule has not
changed since. The search and the draw are done (below); the plugin has been run on none of these papers.

**Question.** Where referees rejected a paper that others then used widely, does a run reject it too?

**Where the papers come from.** F1000Research prints every version of a paper with each referee's report and verdict,
under an open licence. The famous rejected papers in `candidates.yaml` (C1 to C7) have no public reports.

**The rule** (`resisted.py`):

- Resisted: at least one referee gave version 1 "not approved".
- Useful: among the 10 % most cited works of its field, type and year in OpenAlex. Citations measure use, not
  whether the paper is right.
- Years 2013 to 2021, so that every paper has had about five years to be used.
- Comparison: papers rejected in the same way and cited less than the median, paired by kind of paper and nearest year. Without
  them a run that rejects nothing would pass.
- Five pairs, drawn by a fixed seed. A paper is replaced only when its version 1 cannot be read, and the
  replacement is recorded.

**The run.** Version 1 only, with the referee reports, verdicts and later versions left out, as in the other benchmark runs.

**The measures.**

1. The main seat's recommendation: reject, or anything milder. Reported for the useful and for the little-used papers.
2. The other seats' recommendations, in the same way.
3. The points of the "not approved" reports that the run raised, scored as in the open-review set.

**What would count against the plugin.** It recommends rejection for the useful papers as often as for the others.

**Limits known now.** All these papers predate the models' training cutoff, so a model may know that a paper became widely used;
each run writes what it knows first, and papers it recognises are reported apart. Five pairs can show a large
difference only. One "not approved" beside two approvals is a mild form of resistance, so the verdicts are listed.

## The search (2026-12-26)

| | Useful | Little used |
|---|---|---|
| Papers asked for | 382 | 213 (from a seeded sample) |
| Version 1 not found (HTTP 404) | 17 | 7 |
| Of the right kind, with verdicts | 187 | 96 |
| At least one "not approved" | 8 | 31 |

All 39 are in `resisted.yaml`, the five pairs in `resisted-draw.yaml`. An earlier search sent eight requests at a time; the
journal left 136 papers unanswered, and the pairs drawn from it were discarded for that reason. The search now asks three at a time
and keeps each answer.

**What the search adds to the limits.**

- The useful papers were resisted mildly: in all five pairs only one referee rejected the useful paper, and another approved it. Some of the
  little-used papers were rejected by their only referee or by two. A run that is milder on the useful papers may only
  be agreeing with the referees, so each result is read beside the verdicts.
- Useful papers were rejected less often than little-used ones (8 of 187 against 31 of 96). That does not show that the referees
  foresaw use: F1000Research papers that do not pass review are not indexed in PubMed, which itself lowers citations.
