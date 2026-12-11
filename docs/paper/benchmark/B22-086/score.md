# B22 on Codex with 0.86.0: the blind rerun scored against the retraction notice

Run: `reviews/20261211T223135Z-31252af0`, Codex CLI with the plugin 0.86.0 (dbd164b) installed, model gpt-6.3-astra.
manuscript-integrity-check, manuscript-policy-fit, manuscript-peer-review with the default panel and the defender, and
the optional argument map, each referee, the defender and the mapper a fresh Codex session; no fallback. `runs.py
validate --final` passed; the run took 15 minutes. The text is the article as published, read from PubMed Central
with every mark of its retraction left out (`../pmc_to_md.py`), as in the earlier runs.

Reference: the retraction notice (doi:10.1002/mgg3.70301): no "appropriate authorization for the publication of the
CARS1 variants related to the specific patient", and "written consent for publication was not obtained from the
child's legal guardian".

| Reason | 0.86.0 (this run) | Fable 0.83.0 (`../B22-fable/`) | Codex 0.82.0 (`../B22-codex/`) |
|---|---|---|---|
| No written consent for publication from the guardian | full: PF-1, "The scope of parental consent is unclear": whether the parents' permission covered publishing the child's case, genetic findings, history and photograph | full, from policy fit | full, ranked first |
| No authorization to publish this patient's variants | full: PF-1 names the genetic findings, PF-2 the relatives' genotypes and the identifying detail, PF-3 the missing institutional basis for the samples' use | full, from policy fit | full, ranked first |

**Totals:** 2 of 2 reasons, full, on all three runs. As on Fable, both came from policy fit (four findings, all
major but one); the panel's thirteen concerns were scientific and none named consent, while the 0.82.0 Codex panel had
ranked consent first. The panel and the integrity check again found the impossible "25 mol/L KCl" and "[13C4, 15N]
cysteine" (IC-7, PR-11, PR-12), microcephaly and hypotonia stated with no head circumference or tone examination
(IC-1, PR-1), the non-significant fibroblast assay behind "loss of function" (IC-3, PR-7) and the unexplained
pathogenicity classification (IC-8, PR-3), as the Fable run did, and, as both earlier runs, gnomAD counts with no
release named (IC-6, PR-13).

**Against the earlier runs:** 0.86.0 held both reasons.

## The argument map

10 findings (116 nodes, 128 links, 10 flags; the mapper took 3.4 minutes). Matched by hand against this run's other
stages, as in `../maps-085/overlap.md`:

| | Findings | Which |
|---|---|---|
| Repeats another stage | 4 | AM-2, 5, 6, 7 |
| Complements another stage | 0 | |
| New and correct | 0 | |
| Noise | 6 (60 %) | AM-1, 3, 4, 8, 9, 10 |

- **Repeats**: brittle hair called unique while the Discussion names two other genes (AM-2, AM-6: IC-9, PR-9); the
  37 % fall against the non-significant assay (AM-5: IC-3, PR-7); the Abstract's microcephaly, hypotonia and ataxia
  absent from the Results (AM-7: IC-1, PR-1). AM-7 is the absent-from-results check that 0.86.0 added after maps-085;
  it is right on microcephaly and hypotonia and wrong on ataxia, which the Results report as an "ataxic gait".
- **Noise**: the headline on its own Discussion restatement, twice (AM-1, AM-3); "supports the hypothesis that" typed
  a causal claim from observation (AM-4, major); three case-history sentences unlinked (AM-8 to AM-10).
- **Retraction reasons**: none; the map reads the argument, not the declarations, as in maps-085.
- **What the authors would see:** the adjudication merged 6 AM findings into other stages' findings and dismissed 3,
  leaving AM-4.

| | Findings | Noise | Repeat | Complement | New, correct | Extra catches |
|---|---|---|---|---|---|---|
| maps-085 (0.85.0, `../maps-085/`) | 8 | 4 (50 %) | 4 | 0 | 0 | none to catch |
| 0.86.0 (this run) | 10 | 6 (60 %) | 4 | 0 | 0 | none to catch |

One judge, the lead's agent (Claude Opus 5.5), who knew the retraction notice while scoring. Not checked by a second
judge.
