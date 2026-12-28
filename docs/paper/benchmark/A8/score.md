# A8 on Codex with 0.102.0: the blind run scored against the eLife reviews

Run: `reviews/20261228T092456Z-3f93f8c8`, Codex CLI 0.180.0 with the plugin 0.102.0 (b78b5c0, frozen), model
gpt-6.3-astra at xhigh effort, in a Codex home that held only the plugin. manuscript-integrity-check,
manuscript-reference-check, manuscript-reporting-check, manuscript-peer-review with the default panel
(evidence-statistics, skeptic, practitioner) and the defender, and the optional argument map with its second reading.
Each referee, the defender, the mapper and the second reader was a fresh Codex session; no fallback. The first mapper
session wrote nothing and was run again. The run took 47 minutes, 25 of them the map. Validation passed with partial
coverage of integrity, references and reporting. The run said it knew nothing of the paper (`contamination.md`).

Reference: the eLife Assessment and the two public reviews of version 1 (eLife reviewed preprint 112139, dated
2026-07-22). Scale as in `../A4-088/score.md`: **full** (the run raised the same point), **partly** (a related point or
part of it), **missed**. A point counts when it is in a stage report or a final finding.

**Read this first: version 1 was already a revised paper.** Review Commons referees had reviewed an earlier draft.
Version 1 holds the authors' answers to them, and the public reviews are comments on that revised text. Referee 1 left
two points open. Referee 2 left none: "The authors addressed my concerns successfully." So the table below has two
rows, and its totals say very little. The older asks are scored apart, after it, because most were already answered in
the text the run read. A run cannot catch a fault that is no longer there.

## The referees' points on version 1

| Item | Point | Run | Where |
|---|---|---|---|
| R1.1 | The mutants are well studied, so the advance on unknown ageing mechanisms is limited | partly | RF-1: "A cited study already compared gene expression across nine mutants", and "identify which grouping, contrast or perturbation is new". It questions what is new through one earlier study, not how little new mechanism the paper gives. PR-1 says only that the mechanism is open. The skeptic wrote "nothing to raise" on novelty |
| R1.2 | Discuss why *osm-5* and *daf-2* fall into two different groups | partly | PR-1: "Leave DAF-16 involvement in group 2 open"; AM-15 sets Figure 5's "utilize other pathways" against the caveat that losing *daf-16* shortens life in both groups. That is the tension behind the ask. No finding names the pair or asks why the grouping parts them. PR-3 questions the third group (*ife-2*), not this split |

**Totals:** 2 items: 0 full, 2 partly, 0 missed. R1.2 could be read as full, since the authors' answer in version 2 is
about exactly the DAF-16 question the run raised; the lower verdict was taken. Referee 2 made no ask on version 1.

## The asks on the earlier draft

These come from the Review Commons reports as the authors' response quotes them. "Open" means that version 1 still does
not do what was asked, by my reading of `paper.md`. Referee 2 was satisfied, and Referee 1 repeated only RC1.3, which
is R1.2 above. Listed from the reports before the run's findings were read. The run's verdict is given for open asks only.

| Earlier ask | Point | In version 1 | Run |
|---|---|---|---|
| RC1.1 | Compare with earlier expression studies of these mutants | answered (Figures S19–S25) | PR-15 questions how those lists were built |
| RC1.2 | Transcription factor analysis | answered (Figure S31) | PR-6 and IC-8 find faults in the answer |
| RC1.3 | *osm-5* and *daf-2* in different groups though both act through *daf-16* | open | as R1.2: partly |
| RC1.4 | Analyse the genes whose RNAi lengthens life | open; the authors declined | missed (PR-12 asks only that unconfirmed hits be called exploratory) |
| RC1.5 | Compare with expression changes in ageing (optional) | answered (Figure S32) | PR-15 questions the age list |
| RC1.6a | Make the correlation analysis of Figure 2 clear, with a drawing | open; no test or threshold is given | partly (PR-7, RP-2 ask for the inputs, test and threshold; no drawing) |
| RC1.6b | Colour the strains in Figure 2C–D | answered | — |
| RC1.7 | Percentages on the overlap bars | answered | IC-6 finds the wrong denominator in one legend |
| RC2.1 | Why three of the validated genes were followed up | answered in Results | PR-12 asks the same of the first seven |
| RC2.2 | Can the two strategies act together? Knock down group 2 genes in a group 1 mutant | open; named as future work | partly (PR-1 option 2 asks for a reversal in each group; nothing on adding or cancelling) |
| RC2.3 | Discuss why the three overexpression lines differ | open for *ugt-62*; K05C4.9 is discussed | partly (IC-13 sets out the divergence and asks to name which line showed both benefits; no explanation asked) |
| RC2.4 | Four missing citations | answered | — |
| RC2.5 | Spell out abbreviations at first use | open for several (AMPK, FOXO, KEGG; FUdR only in Methods) | missed |
| RC2.6a | Figure labels must match the text | open: Figure 10G says C07F11.7 | full (IC-12, PR-26) |
| RC2.6b | Name the promoters | answered | — |
| RC2.7 | Animals and independent replicates in every legend | open: Figure 8 gives no replicate number | full (RP-5, PR-13: independent units and arm sizes by trial) |
| RC2.8 | Developmental stage in the survival assays | open for lifespans without FUdR | partly (PR-13: "define entry and pre-adult losses") |

**Open earlier asks, without RC1.3:** 8: 2 full, 4 partly, 2 missed. This is a side count. It should not be added to the
first table: my reading decides what is open, and the referees did not ask for these again.

## The eLife Assessment's points

It asks for nothing. It calls the study "valuable" and the evidence "solid", and says that some long-lived animals share
changes "while others appear to use opposing strategies". The run agrees that the contrast in expression is the
paper's best result, but its three referees each recommend major revision, and its first finding is that opposing
expression does not show opposing strategies. The run is harsher than the editors and both referees. It read legends
without figures or Tables S1–S7, so some of what it calls unspecified may be in those tables.

## Lost in adjudication

Of 77 concerns, 64 were confirmed, 11 downgraded and 2 refuted. No referee point was lost.

- EV-6 (overlap tests against random lists) and FP-3 (tissue composition) were refuted because each misread a sentence.
  Their sound halves stay in the report through SK-5 and FP-5 (PR-5) and through EV-28 (PR-16).
- EV-11 first said "disrupting daf-16 can shorten life in both groups and wild type". The defender quoted that same
  sentence of the paper as a partial answer, and the narrowing removed it from the concern. It and FP-11 are the nearest
  any referee came to R1.2. The map's AM-15 kept it in the record.
- EV-16 first named the unconfirmed "apparent lifespan increases". The final PR-12 speaks of the whole screen. This
  is the nearest the run came to RC1.4.

## The argument map

8 findings, from 144 nodes, 169 links and 17 flags; the second reader held back nine. Matched by hand against this
run's other stages.

| | Findings | Which |
|---|---|---|
| Repeats another stage | 6 | AM-7, 8, 9, 10, 16, 17 |
| Complements another stage | 1 | AM-15 |
| New and correct | 1 | AM-14 |
| Noise | 0 | |

- **Repeats:** opposing expression as cause (AM-7, AM-9; PR-1, IC-4), the screen's reach (AM-8; IC-10, PR-17), "central
  regulators of longevity" (AM-10; SK-20 quotes the same sentence), six or seven mutants behind Figure 7B (AM-16; IC-7),
  33 factors against 25 and 5 (AM-17; IC-8).
- **Complement:** AM-15 pairs Figure 5's claim with the paper's own *daf-16* caveat. The panel's report asks for the
  same change but quotes neither. It is the map's one help on a referee point (R1.2), and does not change the verdict.
- **New and correct**, minor: *eat-2* is called "relatively unique" from Figure 3, which counts only changes in the same
  direction. The paper's own Figure 4 shows that *eat-2* and *osm-5* share many genes with group 1 in the opposite
  direction (AM-14).

## What the run found that no referee raised

Each was checked against `paper.md`; the p-values were computed again.

- **The correlations in Figure 2 are probably mislabelled** (IC-1, PR-23). The paper gives "R-squared values as high as
  0.901 (p=0.0004)" and 0.833 (p=0.0028). If these are R², nine or ten points give p-values 4 to 15 times
  smaller. If they are r with ten points, the p-values are 0.00037 and 0.0028, which match both printed values. So the
  numbers are most likely r, and the true R² about 0.81 and 0.69. **Confirmed** as arithmetic; only the authors' data can
  settle it. Nine strains are named, so the tenth point (wild type?) is also unexplained.
- **33 factors, but 25 opposite and 5 the same** (IC-8): three have no stated direction. **Confirmed.** The text also
  counts them for two groups and the legend of Figure S31 for all three.
- **Four of six strains behind the main numbers** (PR-4, IC-3): the 507 and 498 genes leave out *clk-1* and *sod-2*.
  **Confirmed.** Table S4 is said to cover all six; the run could not open it.
- **Figure S27 contradicts itself** (IC-6): *eat-2* overlaps only *osm-5* and *ife-2*, yet *daf-2* overlaps all others.
  It also divides by "upregulated genes" in a figure of downregulated genes. **Confirmed.**
- **Six or seven mutants** (IC-7, PR-9): Results gives the enrichment for "seven or more", Figure 7B for "6 or more".
  **Confirmed.**
- **52 + 63 = 115, not 116 clones** (IC-9). **Confirmed.**
- **The Discussion says the three knockdowns shorten *eat-2* life** (IC-11), while Results calls K05C4.9 a trend and
  Figure 9C excludes it. **Confirmed.**
- **A heading claims genes are required for "resistance to stress"** (IC-10, PR-18), but knockdown was tested on lifespan
  alone. **Confirmed.**
- **The claimed gap** (RF-1): the Introduction says a direct comparison across a large panel "has not been possible",
  while the abstract of the paper's own reference 27 reports "gene expression in a panel of nine long‐lived
  Caenorhabditis elegans mutants". **Confirmed** in the run's saved record of that abstract.
- **A citation against its claim** (RF-2): reference 33's abstract says *aak-2* "was not required for lifespan extension"
  in germline-deficient mutants; the paper lists *glp-1* among those affected. **Confirmed** from the abstract; a loss
  of absolute lifespan could still fit.
- **Study and temperature** (PR-2, IC-2): three sequencing series, and *glp-1* raised at 25°C, with no word on its RNA
  control. **Confirmed** as unstated.

Weak findings: IC-17 asks the authors to confirm "any reportable use of AI" with no sign of any in the paper. RP-9 (no
competing interests statement) may only reflect the text export, since eLife shows that statement apart.

## Reading

- This paper is a poor test of what the run misses. It is a fair test of what the referees left: two rounds of review
  passed over at least eight internal contradictions that the run found from the text alone.
- No seat asked about the advance. The reference check found the earlier nine-mutant study; the skeptic, who holds the
  novelty remit in the default panel, had nothing to raise, and nothing joined the two.

One judge, the lead's agent (Claude Opus 5.6), who had read the referees' reports and the authors' response before the
run's findings, and knew them while scoring. Not checked by a second judge.
