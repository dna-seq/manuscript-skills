# The argument maps (0.85.0) scored against the referees and the retraction notices

Eight blind maps built with the released manuscript-argument-map (0.85.0), one per benchmark paper, each by a fresh
agent that read only the skill and the paper (`<P>/log.md`). Their `AM` findings (`<P>/run/manuscript-argument-map/
findings.json`, 158 in all) are scored here two ways:

1. **Extra catches.** For each referee item or retraction reason that the paper's panel run missed or caught only
   partly (from that run's `score.md`), does an AM finding raise it (full / partly / no)? Panel runs compared:
   A1 → `../A1-fable/`, A3 → `../A3-codex-4/`, A4 → `../A4/`, A5 → `../A5/`, B1 → `../B1/`, B21 → `../B21-codex/`,
   B22 → `../B22-fable/`, B23 → `../B23-codex/`.
2. **Noise and new points.** Each AM finding is either noise (wrong, or an artefact of the map or of the method), or
   right; a right one is either raised by another stage of the same run (see `overlap.md`), raised by a referee only,
   or raised by nobody.

One judge, the lead's agent (Claude Opus 5.5), who knew the referees' reports and the retraction notices while
scoring, as in the other score files. Not checked by a second judge.

## Extra catches beyond the panel

### A1 (panel A1-fable: 18 full, 1 partly, 1 missed)

| Item | Point | Panel | AM | AM finding |
|---|---|---|---|---|
| R2.4 | Wild-type body length rising late | partly | no | none on body length |
| R3.4 | Somatic versus embryonic fat | missed | no | AM-9, AM-18, AM-20 ask whether lipid causes longevity, not where the fat is |

### A3 (panel A3-codex-4: 6 full, 9 partly, 6 missed)

| Item | Point | Panel | AM | AM finding |
|---|---|---|---|---|
| R1.1 | Training data is the real bottleneck | partly | no | AM-1 flags the bottleneck sentence as unsupported: an artefact of the background rule, not the referee's point |
| R1.2 | Distance regression is widespread | partly | partly | AM-7, AM-10: "A novelty claim cites no closest prior work" (the panel's point already) |
| R1.3.2 | Which Cellpose-SAM 3D mode | partly | no | AM-17 is about the earlier Cellpose, not the mode |
| R1.3.3 | State-of-the-art baselines missing | partly | no | none |
| R2.1 | Nuclei, not cells | partly | no | none |
| R2.3 | 2D and 3D not delineated | missed | **partly** | AM-4 on "aggregating 2D features for volumetric data remains no substitute for natively 3D expressive power": "A step of the argument carries other claims with nothing beneath it" |
| R2.5 | No generalisation experiment | partly | no | none |
| R2.m1 | Contrast range, bit depth | missed | no | none |
| R2.m2 | StarDist misdescribed | partly | partly | AM-8 on "This loss of resolution explains why StarDist-3D scores tend to drop off": causal from observation (the panel's PR-5 says the same) |
| R2.m3 | Heatmap and distance terms | missed | no | none |
| R2.m5 | "Replicated on multiple machines" | missed | partly | AM-12 on "We replicated this failure on multiple machines": "Evidence the paper reports but never shows". The panel's PR-3 quotes the same sentence and asks to make it auditable, which the A3-codex-4 scoring counted as missed; read alike, the two are equal, so this is no extra catch |
| R2.m6 | Brightness sampling | partly | no | none |
| R2.m7 | "Bicubic" for one axis | missed | no | none |
| R2.m8 | The Windows remark | missed | no | the remark is not in this text |
| R2.m9 | Downsampling beyond 2 | partly | partly | AM-8 (as R2.m2), no more than the panel |

### A4 (panel A4: 11 full, 2 partly, 1 missed)

| Item | Point | Panel | AM | AM finding |
|---|---|---|---|---|
| R1.2a | High NG80 put down to gDNA | partly | partly | AM-6, AM-22: the DNase attribution rests on observation (the panel's PR-6) |
| R1.2b | What NG80 adds | partly | partly | AM-8 "NG80 offers important advantages ... nothing in the paper supports it": the same point as the panel's IC-12, which the A4 scoring had not counted |
| R1.3b | Centre and phenotype associated in the cellular-origin analysis | missed | **partly** | AM-11 on "inter-sample heterogeneity was primarily driven by pre-analytical variables rather than donor phenotype": "A causal claim rests on observation only"; it questions the attribution, without naming the centre-phenotype association |

### A5 (panel A5: 14 full, 5 partly, 0 missed)

| Item | Point | Panel | AM | AM finding |
|---|---|---|---|---|
| R2.1 | Layers, pages and modules hard to relate | partly | no | none |
| R2.4 | Processed matrices downloadable | partly | no | AM-8 (the API is not shown) is not about deposit |
| R2.8 | Drug-response metric and its direction | partly | no | none |
| R2.9 | Marker genes behind the annotation | partly | no | none |
| R3.1 | Matrices deposited apart from the site | partly | no | AM-5 asks for evidence of a transferable framework, not for a deposit |

### B1, B21, B22, B23 (retraction reasons)

B1 (6 of 6 full), B21 (2 of 2) and B22 (2 of 2) leave nothing to catch. B23's one reason, no documentary evidence of
ethical approval, was partly caught by policy fit; no AM finding touches ethics (the map reads the argument, not the
declarations).

### Totals

| | Items the panel missed or caught partly | AM full | AM partly | Extra catches |
|---|---|---|---|---|
| A1 | 2 | 0 | 0 | 0 |
| A3 | 15 | 0 | 5 | 1 partly (R2.3) |
| A4 | 3 | 0 | 3 | 1 partly (R1.3b) |
| A5 | 5 | 0 | 0 | 0 |
| B23 | 1 | 0 | 0 | 0 |
| All | 26 | 0 | 8 | 2 partly |

The map raised no referee point in full that the panel missed. It added two in part: A3's 2D-versus-3D point and
A4's confounding in the cellular-origin analysis, both as a structural question about a claim the referees then
argued with field knowledge. Its other partial matches restate the panel's own partial catches.

## Noise and new points

| Paper | AM findings | Noise | Right: another stage raised it | Right: a referee only | Right: nobody else |
|---|---|---|---|---|---|
| A1 | 27 | 10 | 15 | 0 | 2 |
| A3 | 20 | 3 | 14 | 1 | 2 |
| A4 | 32 | 8 | 18 | 2 | 4 |
| A5 | 13 | 2 | 10 | 0 | 1 |
| B1 | 16 | 3 | 12 | 0 | 1 |
| B21 | 23 | 9 | 14 | 0 | 0 |
| B22 | 8 | 4 | 4 | 0 | 0 |
| B23 | 19 | 3 | 15 | 0 | 1 |
| All | 158 | 42 (27 %) | 102 (65 %) | 3 (2 %) | 11 (7 %) |

**Noise, by cause** (42): Abstract or Introduction background sentences made roots and flagged unsupported or
citation-only (A1 AM-2 to AM-4 and AM-14, A3 AM-1, B1 AM-6, B21 AM-1, B22 AM-1: 8); hedged guesses in the Discussion
("could be", "may reflect", "we posit") flagged as causal claims from observation (A4 AM-2, AM-3, AM-29, B1 AM-12,
B21 AM-5, AM-7, AM-9, AM-12, B23 AM-3: 9); variance-decomposition wording ("the primary driver", "a strong
contributor") typed causal (A4 AM-7, AM-13, AM-14, AM-17, AM-21: 5); a headline resting on its own Results finding
flagged single-support (A1 AM-1, AM-5, B1 AM-1, B22 AM-2, B23 AM-2: 5); comparisons with a cited cohort flagged
one-sided (B21 AM-6, AM-8, AM-10: 3); a median and a mean, or two experiments, under one quantity name (A1 AM-23,
AM-26: 2; IC had dismissed AM-26's point for that reason); case-report prose flagged not shown (B22 AM-3, AM-4: 2);
method rationale with a citation flagged (A3 AM-5, AM-6: 2); map wiring (A1 AM-16, B21 AM-4: 2); a maintenance note
read as an attack (A5 AM-9: 1); a future-work sentence (B23 AM-13: 1); unlinked context with nothing to ask (A1
AM-27, A5 AM-12: 2).

**Right, raised by nobody else** (11): A1 AM-13 (a "blueprint for biomarkers" resting only on the novelty claim),
AM-21 (the males' optical opacity reported with no figure or number); A3 AM-16 (the j=24 ringing artefact never
shown), AM-18 ("handles initial cell detection well, as seen in the high scores at lower IoU thresholds" while
StarDist-3D leads at those thresholds); A4 AM-10 (low library diversity "a direct consequence" of abundant RNAs,
from observation), AM-12 (centrifugation differences between two collection sites named as the cause of the
platelet difference), AM-24 (the EB recommendation's "systematically discards all genes" with nothing beneath),
AM-30 ("we confirm the significant influence of platelet RNA contamination" against the paper's own "cannot
conclusively rule out a genuine biological signal"); A5 AM-6 (a "scalable and transferable framework" from one
system); B1 AM-13 (the paper's own "task differences" undercut its claim to contradict the premise); B23 AM-5 (a
"novel" index with no prior index cited). All minor; none is a point a referee or a retraction notice made.

**Right, raised by a referee but by no stage**: A3 AM-4 (R2.3), A4 AM-11 (R1.3b), A4 AM-31 (the Zhu platelet
difference may be biology, the second referee's R2.1 in other words).

## After the RM11 fixes

Run again on the same eight maps, unchanged (`argmap.py check` at this branch), the findings fall from 158 to 120:
three or more flags of one kind under one root are one finding (A4: 32 to 13), and 38 findings are no longer raised
as they were, 22 of them noise (hedged guesses, a headline on its own finding, background roots, which now become
minor citation-only findings until a map marks them `background: true`) and 16 right ones that other stages raised
too. None of the 14 right points raised by no stage is lost. One new finding: B22's title and Abstract name
microcephaly, muscular hypotonia and ataxia, which its Results never report (the Fable and Codex panels raised the
first two; the 0.85.0 map could not). The method's new rules (background, quantity names per statistic and cohort,
`about` on cited comparators, `parts` for totals, `shown_in: text` for case prose) take effect on the next maps
built, so they are not in these numbers.

## Reading

The argument map is a second reader of the same claims the panel reads, and on these eight papers it mostly
agreed: two thirds of its findings make a point another stage of the same run made, one in four is noise, and one in
fourteen is a right point nobody else raised, all minor. It caught no referee point in full that the panel missed and
two in part. Its value on this benchmark is the structure it shows (which headline rests on what, which caveat the
paper leaves open) and the arithmetic and list checks it now does, not extra referee catches; the overlap is what
`overlap.md` folds away.
