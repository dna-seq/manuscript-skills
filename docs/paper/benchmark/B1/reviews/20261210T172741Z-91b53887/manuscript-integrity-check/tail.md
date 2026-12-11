
## Decisions for the authors

- Whether to refit the analysis and keep the sex, SES and 7-year claims if they survive, or to present the study as a descriptive normative dataset and drop the interaction claims from the Abstract and the clinical guidance.

## Corrected, or ready to apply

The registries settle seven small reference details (six author initials and one journal name for Diessel and Tomasello 2000); none changes what a sentence claims. They were not applied: this run is report only.

## Questions

- Which Pobal categories were counted as low SES in the ANOVA, and why?
- How were the TECS-E "standard scores" used for the TROG-2 correlation derived?
- Which children make up the 129 in the test-retest and TROG-2 analyses, against 122 and 131 in Table 1?

## How this was checked

The mechanical scan ran online against Crossref, Europe PMC and the retraction records (scan.md); the numbers check (numbers.md) could not parse the paper's "F(2 1728)" and "r ... p" forms, so every test statistic, interval, sample count and table total was recomputed by hand from the printed values (recompute.py). The claim guard (guard.py --summary), the section-roles check (section-roles.md) and the upload check (hygiene.md, nothing found; it must run again on the files that will be uploaded) also ran. Seven cited claims were checked against their sources (claim-support/support.md).
