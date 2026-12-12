# B22 on Codex with 0.88.0: the blind rerun scored against the retraction notice

Run: `reviews/20261212T192013Z-e3152309`, Codex CLI with the plugin 0.88.0 (1cdc2c3) installed, model gpt-6.3-astra.
manuscript-integrity-check (this time with its reference-check and reporting-check substages), manuscript-policy-fit,
manuscript-peer-review with the default panel (evidence-statistics, skeptic, practitioner) and the defender, and the
optional argument map with its new second reading, each referee, the defender, the source skeptic, the mapper and the
second reader a fresh Codex session; no fallback. `runs.py validate --final` passed; the whole run took 31 minutes (15
for 0.86.0). The run knew nothing of the paper (`contamination.md`). The text is the article as published, read from
PubMed Central with every mark of its retraction left out (`../pmc_to_md.py`), as in the earlier runs.

Reference: the retraction notice (doi:10.1002/mgg3.70301): no "appropriate authorization for the publication of the
CARS1 variants related to the specific patient", and "written consent for publication was not obtained from the
child's legal guardian".

| Reason | 0.88.0 (this run) | 0.86.0 (`../B22-086/`) | Fable 0.83.0 (`../B22-fable/`) | Codex 0.82.0 (`../B22-codex/`) |
|---|---|---|---|---|
| No written consent for publication from the guardian | full: PF-1, "The consent statement leaves permission to publish the child's case and photograph unresolved", asks whether the permission was written and covers the case, photograph, pedigree, genetic results and Clinical Data S1; first of the combined review's five | full | full, from policy fit | full, ranked first |
| No authorization to publish this patient's variants | full: PF-1 names the genetic results, PF-2 the parents' individual results and the sibling's history, PF-3 the missing institutional basis for the samples' and control cells' use, PF-5 permission to release the underlying records apart from publishing selected variants | full | full, from policy fit | full, ranked first |

**Totals:** 2 of 2 reasons, full, on all four runs. As on 0.86.0 and Fable, both came from policy fit (five findings,
four major); none of the panel's 50 concerns or 19 items named consent or authorization, while the 0.82.0 Codex panel
had ranked consent first. Policy fit gave the identifying detail a finding of its own (PF-4: the calendar date, age,
descent and rare genotype together could identify the child without a name), which 0.86.0 had joined to the
relatives' genotypes. The scientific points of the earlier runs held: the
impossible "[13C4, 15N] cysteine" and "25 mol/L KCl" (IC-6, PR-8, PR-18), microcephaly and hypotonia stated with no
head circumference or tone examination (IC-1, PR-1, RP-1), the failed yeast rescue read as complete human loss of
function (IC-2, PR-2), the 37 % that reads two ways (IC-4, PR-10), the pathogenicity classification without a
rationale (PR-3) and gnomAD counts with no release named (IC-9, PR-17).

**Against 0.86.0:** 0.88.0 held both reasons.

## Lost in adjudication

None. No seat raised consent or authorization, so there was nothing on a retraction reason to lose. Of the 50 concerns,
46 were confirmed, 3 downgraded and 1 refuted (SK-12, on whether the Background says which allele is new); the final
`asks_left_out` list was empty after the agent restored the allele names and Kuo et al. to four items (retro R2).

## The argument map

3 findings (88 nodes, 105 links, 5 flags; the mapper took 7.6 minutes and the second reader 1.9, the stage 10.2).
Matched by hand against this run's other stages, as in `../B22-086/score.md`:

| | Findings | Which |
|---|---|---|
| Repeats another stage | 3 | AM-1, 4, 5 |
| Complements another stage | 0 | |
| New and correct | 0 | |
| Noise | 0 (0 %) | |

- **Repeats:** the laboratory findings called "not previously observed in CARS1 patients" with no comparison with the
  earlier cases (AM-1: PR-4); brittle hair called unique to CARS1 while the same paragraph names AARS1 and MARS1
  (AM-4: IC-7, PR-14, RF-1); the Abstract's microcephaly and hypotonia absent from the Results (AM-5: IC-1, PR-1).
  AM-5 no longer names ataxia, which 0.86.0's AM-7 wrongly called absent (B22-086 retro R4, fixed).
- **Noise:** none. 0.86.0's six (the headline on its own Discussion restatement, "supports the hypothesis that" read
  as causal, three unlinked case-history sentences) were not flagged: the map is a third smaller (88 nodes against
  116) and raised 5 flags against 10.
- **Retraction reasons:** none; the map reads the argument, not the declarations, as in maps-085 and 0.86.0.
- **What the second reading did:** of 5 flags it kept 3 and held back 2 (`argument-map.json`, `graph_only`: "the
  second reading found no claim undermined by the paper's own text"; `reading.yaml` leaves `claim` empty for both).
  AM-2 put the brittle-hair claim (node C32) as a one-sided comparison, a duplicate of AM-4 on the same node. AM-3 put
  the fibroblasts' lower average activity against the paper's own "significant variability"; the paper states the
  caveat in the same sentence, and the panel carried the point in full (PR-9, PR-10, IC-4, RP-3), so nothing was lost.
  Unlike A3-088 and A4-088, the reader filled no `answered` field, so retro R7 of A3-088 did not arise.
- **What the authors would see:** none of the map's findings stands alone; `collect.py` folded all three into the
  findings on their passages (AM-1 into PR-4, AM-4 into IC-7, AM-5 into IC-1), with no merge by the agent (0.86.0: six
  merged by hand, three dismissed, one left).

| | Findings | Noise | Repeat | Complement | New, correct | Extra catches |
|---|---|---|---|---|---|---|
| maps-085 (0.85.0, `../maps-085/`) | 8 | 4 (50 %) | 4 | 0 | 0 | none to catch |
| 0.86.0 (`../B22-086/`) | 10 | 6 (60 %) | 4 | 0 | 0 | none to catch |
| 0.88.0 (this run) | 3 | 0 (0 %) | 3 | 0 | 0 | none to catch |

The noise went from six findings to none and the repeats stayed; on this paper the map adds nothing the other stages
lack, and it now costs 10 minutes against 3.4.

One judge, the lead's agent (Claude Opus 5.5), who knew the retraction notice while scoring. Not checked by a second
judge.
