# A5 (dbGIST): the blind run scored against the eLife reviews

Run: `reviews/20261210T160600Z-90647f87`, Claude Opus 5.5, plugin 0.80.0 from a frozen worktree (01cd073).
manuscript-integrity-check, manuscript-reference-check and manuscript-peer-review with the default panel
(software-methods, skeptic, practitioner) and the defender, each a fresh session; all three stages completed and
`runs.py validate --final` passed. The run paused five minutes for the account's usage limit, and the first three
seats were lost to it and run again. Reference: the eLife Assessment and three public reviews (eLife reviewed
preprint 111894, https://elifesciences.org/reviewed-preprints/111894), read after the run. Scored by the lead.

| Item | Point | Run | Where |
|---|---|---|---|
| R1.1 | One gene tested one way: no rescue, no second gene, nothing in vivo; one example is no method | full | PR-12, PR-1, PR-3 |
| R1.2 | A perfect AUC from one immune cell type, no error bars, few samples | full | PR-6, IC-6 |
| R1.3 | Small groups, p-values without effect sizes, no correction across the platform | full | PR-7, IC-3 |
| R1.4 | A drug result correlated with a model's predicted score | full | PR-14, IC-16 |
| R1.5 | The AI assistant untested; "fundamentally transforms" asserted | full | PR-10, RF-2 |
| R2.1 | Omics layers, pages and modules hard to relate | partly | PR-20 (counts named inconsistently) |
| R2.2 | A versioning statement for a live resource | full | PR-16, IC-24 |
| R2.3 | The API documented concretely | full | PR-19, IC-19 |
| R2.4 | Whether the processed matrices can be downloaded | partly | PR-22, IC-12 (in-house data and code), not the platform's processed matrices |
| R2.5 | Nominal or adjusted p-values | full | PR-7 |
| R2.6 | ROC sample sizes and intervals; not validated models | full | PR-6 |
| R2.7 | MCM7 as a proliferation signal, not tumour-specific | full | PR-1, IC-8 |
| R2.8 | What the drug-response metric is and which direction is better | partly | PR-14 (model unnamed), not the metric or its direction |
| R2.9 | Marker genes behind the single-cell annotation | partly | PR-16, PR-17 (parameters, doublets) |
| R2.10 | siRNA details, replicates, tests, wound quantification | full | PR-12, IC-10 |
| R2.11 | Wound healing cannot separate migration from proliferation | full | PR-11, IC-9 |
| R2.12 | LLM claims kept conservative | full | PR-10 |
| R3.1 | The harmonised matrices deposited independently of the web site | partly | PR-22, IC-12, IC-13 |
| R3.2 | What the LLM agent can do: tools, code, modules | full | PR-10 ("neither specified") |

**Totals:** 19 items: 14 full, 5 partly, 0 missed. The Assessment's four points: one gene one way (full), sample
sizes and correction (full), the LLM assistant unevaluated (full), matrices deposited apart from the web (partly).

## What the run raised that no referee did

The "resistance" comparison sets resistant against untreated tumours (PR-5, IC-5); figures show four cohorts where
the text reports three (PR-4, IC-2); single-cell clinical tests may count cells as samples (PR-9, IC-7); the
published code holds only the front end, and its chat calls the user's own computer (IC-13, IC-15); no
competing-interests statement (IC-26); reference 33 never cited (IC-21, RF-8). Not checked here.
