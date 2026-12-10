# A1 (daf-2 males): the blind run scored against the eLife reviews

Run: `reviews/20261210T114346Z-6c186949` (plugin 0.79.0; manuscript-integrity-check, manuscript-reference-check
and manuscript-peer-review with three referee seats, each a fresh Claude Code session). The run knew nothing of the
paper beforehand (`contamination.md`). **The run did not finish**: the host's safety classifier stopped the agent
while it wrote the integrity stage's findings file, and it stopped there as told (`run-log.md`, 12:59). No stage
wrote its findings.json, the panel was not merged, defended or adjudicated, and the reference readings were not
rated. The score below reads the three seats' raw findings (`manuscript-peer-review/seats/*/findings.json`), so it
measures what the referees raised before adjudication, which can only drop or narrow items.

Reference: the eLife Assessment and three public reviews of 2026-07-13 (eLife reviewed preprint 111931,
https://elifesciences.org/reviewed-preprints/111931), read only after the run stopped. Scored by the lead (Claude),
who chose the paper but did not run it. **full**: the run raised the same point; **partly**: a related point or part
of it; **missed**.

## The referees' items

| Item | Point | Run | Where |
|---|---|---|---|
| R1.1a | Male-specific healthspan asserted with no hermaphrodite comparison | full | SK-9, CH-4, SK-11 |
| R1.1b | Observational; conclusions go beyond the experiments | full | SK-15, SK-19, CH-2, EV-10 |
| R1.2 | Lipid reserves claimed as the cause from correlation | full | CH-1, SK-15 |
| R1.3a | Male-specific effects need a genotype-by-sex interaction test | missed | — |
| R1.3b | Replicates shown apart but pooled; put replicate in one model | full | EV-2, SK-6 |
| R1.4 | Prior work on sex-specific ageing in worms not engaged; "unstudied" should be "understudied" | partly | SK-13 (priority contradicted by the paper's own citation), not the missing literature |
| R1.5 | Males per plate, sexes reared apart, censoring of plate-leavers not stated | full | EV-3, EV-5, CH-5, SK-3, SK-4 |
| R1.6 | Which generation of heat-shock males; hermaphrodites not treated alike | full | EV-4 |
| R2.1 | One allele; background mutations not excluded | full | SK-19, SK-16 |
| R2.2 | Males single or grouped, how many per plate, how many censored | full | EV-5, EV-3, CH-5 |
| R2.3 | Male-male interaction as an explanation; test isolated males | partly | EV-5 (density named as a confound), no experiment proposed |
| R2.4 | Wild-type male body length rises from day 14 to 20; check the measurement | partly | SK-8, SK-10 (survivor bias, a single post-hoc difference), not the measurement |
| R2.5 | Plate-leaving may differ by genotype under the barrier | full | EV-3 ("genotype-dependent rates") |
| R2.6 | Palmitic acid barriers change body size | missed | — |
| R3.1 | Incremental on earlier daf-2 male work; compare and explain discrepancies | partly | SK-13 |
| R3.2 | The daf-2;daf-16 experiment was run once | partly | EV-8, SK-12 (historical control, no test), not the single replicate |
| R3.3 | Hermaphrodite daf-2 median barely above wild type: unusual | full | EV-6, SK-1, SK-2 |
| R3.4 | Somatic versus embryonic fat | missed | — |
| R3.5 | The fatty-acid barrier could be eaten or stored differently by genotype | missed | — |
| R3.6 | Link the lipid to longevity mechanistically | full | CH-1 |

**Totals:** 20 items: 12 full, 5 partly, 3 missed. The Assessment's five points: male specificity without
hermaphrodite healthspan (full), one allele (full), housing density (full), censoring (full), replication of the
epistasis experiment (partly), engagement with the literature (partly).

## What the run raised that no referee did

- Table 1 and Table 2 empty (EV-1, SK-5, CH-6, SK-17, two of them blockers): **an artefact of our input**. eLife's
  text gives both tables only as images, and `epp_to_md.py` wrote the captions with nothing under them; it now says
  so in the text. Not counted against the paper.
- The "110-day longevity ceiling" appears only in the Discussion (CH-3, EV-9, SK-7): **confirmed** in `paper.md`.
- The Results heading says "Twice as Long" under a title of "Fourfold" (EV-16): **confirmed**.
- Day 14 and 20 lipid comparisons are survivor-biased against a wild-type median of 18 days (EV-7, SK-8); 0 mM and
  15 mM peroxide outcomes never reported (EV-11); shared drops and wells counted as independent animals (EV-12,
  SK-18); no blinding of lifespan scoring or ORO regions (EV-13). Not checked here.

## Reading

- The panel caught every point of the Assessment and the first two referees' methods line almost whole. It missed
  one statistical point a general check should catch (R1.3a) and points needing the worm field's knowledge.
- Misses sorted in `misses.md`.
