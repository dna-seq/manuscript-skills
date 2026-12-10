Review complete. Both files are written.

**`criteria.md`** — seven criteria fixed before reading (unit of analysis, fair comparators, randomisation/blinding/exclusions, multiplicity and effect sizes, result-to-claim step, internal numerical consistency, repeatability). All seven ended up with findings, so no coverage-only lines were needed.

**`findings.json`** — 16 findings, 6 strengths, and a report recommending major revision at eLife.

The ones that drive the recommendation:

- **EV-1 (blocker)** — Tables 1 and 2, which the text says hold every survival statistic, are legends with no rows. No per-group n, deaths, censored counts or confidence intervals anywhere.
- **EV-4** — daf-2 males came from spontaneous males; daf-16 and double-mutant males from parental heat shock at 30 °C; the method for wild-type males is not stated. Genotype is confounded with how the males were obtained.
- **EV-5** — worms per plate, group vs single housing and mating opportunity are never given, although the Discussion itself names "density-dependent stress" and mating cost as the main non-genetic determinants of male worm lifespan.
- **EV-8** — the daf-16 epistasis claim's key contrast is untested; the daf-2 curve in Figure 4 is, by its own legend, "appended from [figure 1] for visual reference", i.e. a non-contemporaneous control.
- **EV-6** — the authors' hermaphrodite daf-2 median is 14.5 vs 14 days, so the positive control does not reproduce the canonical twofold extension that the "amplification" claim is measured against.
- **EV-7** — day 14/20 lipid and length comparisons are made when wild-type males are past their median lifespan, so selective mortality can produce the divergence.
- **EV-9** — the "110-day longevity ceiling" appears only in the Discussion; no maximum lifespan is reported anywhere.
- **EV-11** — 0 mM and 15 mM peroxide conditions are in the Methods but their outcomes never appear in the Results.
- **EV-12** — worms assayed in shared drops and shared wells are analysed as independent units.

Strengths recorded include the blinded thrashing scoring, three independent lifespan replicates shown separately, the quantile-regression treatment of maximal lifespan, Otsu thresholding without manual adjustment, PCR genotype confirmation, and exact P values given for the null results in the epistasis experiment.

Two caveats on what I could check: `figures/index.md` lists all four figures as "(no image)", so I judged each figure from its legend and the sentences citing it rather than from the page; and no supplementary files were supplied, so "Figure S1", referenced in the Table 1 legend, could not be assessed.
