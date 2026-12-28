# Reporting for a Research Article at eLife

Start with a table that links each donor to fusions, clones, cultures and readings. It would resolve much of the uncertainty about replication. The statistical methods need enough detail for a reader to reconstruct the two donor correlations and the variant screen.

I used the plugin’s 15 October 2026 records of [STROBE 2007](https://doi.org/10.1371/journal.pmed.0040296) for the cross-sectional human data, [STREGA 2009](https://doi.org/10.1371/journal.pmed.1000022) for the genetic comparison and [MDAR 2021](https://doi.org/10.1073/pnas.2103238118) for laboratory work. These are reporting recommendations. The catalogue links an [eLife form](https://elife-cdn.s3.amazonaws.com/xpub/guides/eLife_MDAR_checklist.pdf) but omits its items. The blind review precluded a live check. No test of diagnostic accuracy or artificial intelligence system calls for a diagnostic checklist here.

## What to fix, in order

### Fix now: the science and the evidence

1. **Replication is unclear at the level where conclusions are drawn.** (Major) The manuscript reads “n measurements from 2 biological replicates with 3 technical replicates.” (Figure 4B). Figure 4B measures one clone per donor. Figure 3A uses two biological replicates of clone 1 at different passage ranges. Figures 2D and 3F count 47–63 or 94–116 nuclei. None of those counts establishes independent donor or fusion replication. It is unclear which values entered each test. Give the independent n per comparison and the mapping from donor through fusion, clone and culture to technical readings or nuclei. State how repeated values were combined or modelled. If groups have only one independent unit, present those data descriptively.
2. **Readers cannot reproduce the donor correlations or age adjustment.** (Major) The manuscript reads “Correlation between lymphocyte TL (in kb, adjusted to 50 yo) and average mitochondrial superoxide production measured in cybrids from the corresponding donors.” (Figure 4C). The legends for Figures 3B and 4A,C omit the correlation statistic, interval and precise set of pairs. The MedCalc reference intervals do not specify how a measurement becomes a length at age 50. The reported null relationship with complex I needs the same precision as the positive findings. Give the age transformation, model settings, software version, donor-level pairs, correlation method, coefficient, interval and exact P for each plot. Identify the clones and passages paired across assays and show how sensitive the fit is to individual donors.
3. **The selection process leaves the study populations unclear.** (Major) The manuscript reads “To this end, we selected individuals with long, average or short telomeres from our Flow-FISH curves” (Results, establishment of reference curves). The 491 donors set reference curves. Selection within age and length groups, recruitment dates, exclusions, family recruitment and overlap with the separate screens or outside cohorts are unclear. European origin alone cannot rule out population differences. Give criteria, dates, sample-size rationale and numbers eligible, screened, excluded and analysed per cohort. Show age, sex, ancestry ascertainment and relatedness for analytic subsets, how missing values were handled and which comparisons were exploratory.
4. **The stated tests do not identify the contrasts behind the conclusions.** (Major) The manuscript reads “Normality of the data was always checked before statistical tests.” (Statistics). Several legends define standard errors and omnibus tests. They do not specify how individual cybrid differences were established, how the two expression comparisons in Figure 3C were paired or grouped, or which tests shared an error correction. A normality check cannot establish independence. Link each difference to its test and comparison, giving the independent group sizes, effect and interval. Identify primary contrasts, post hoc procedures and multiplicity handling, or mark unadjusted analyses as exploratory.
5. **Variant identification and frequency estimates lack a reproducible reference.** (Major) The manuscript reads “MtDNA subhaplogroups were identified using MITOMASTER tool” (Methods, mitochondrial subhaplogroup identification). Sanger sequencing and database names are given. Readers cannot trace the calls, sublineages or very low frequencies to a reference sequence, release, quality criterion or mixture detection limit. Specify reference accession and version, database date and denominators, calling and confirmation rules, attempted and successful calls, limits for mixed sequences, and how donor, clone and family samples were matched. Point to existing quality records where available.

### Then the writing

6. **Clarify which approvals covered residual samples and family data.** (Minor) The manuscript reads “For children below 18, left-over blood samples were obtained through the Cliniques universitaires Saint-Luc after screening for inclusion.” (Methods, human study participants). The preceding sentence reports ethics committee approval and adult consent. It leaves the reference number and arrangements for minors and family or external samples unclear. Report the approval identifier if issued and specify the scope and actual consent or waiver arrangements. This is a question about documentation.
7. **Document the cell stock and scoring procedures.** (Minor) The manuscript reads “All cell lines were regularly checked for mycoplasma contamination.” (Methods, cell culture and immunofluorescence). The contamination check is useful. It leaves the source and authentication of the 143B stocks, antibody identifiers, image sampling, blinding and rules for excluding fields unclear. Give stock and reagent identifiers and describe how fields, thresholds and scoring were chosen, including whether scoring was blinded. Indicate where the lines or protocols can be obtained.

### Before submission, once the code is final

8. **The data statement covers only two panels.** (Major) The manuscript reads “[Table S1](#supp1) contains the numerical data used to generate the Flow-FISH curves of [Figure 1A](#fig1) and [Figure 1B](#fig1).” (Data availability). The statement locates the curve inputs. It gives no access route for the remaining measurements, genotype and family summaries, clone selection records, images or analyses behind Figures 2–4. Map each figure to its supporting values and analysis files, with a controlled route or explicit restrictions for sensitive records. Check the fitted centiles or their calculation and the linked protocols in the final supplement.

### Looked at and set aside

- The automatic check suggested there was no source for the curves: Table S1 is named for the input values. The actual table and any fitted values were unavailable.

### Not checked

- Supplement and figure contents: Only legends and a relative link were supplied. Details may be present in the missing materials.
- Journal form: The blind review used the plugin’s dated catalogue. The live form and its current status remain unverified.

## Questions for the authors

Which fusions and cultures were independent, and how were exclusions decided? Which donor records overlap across analyses? Which existing files contain the fitted curves, paired measurements and selection counts?

The item tables cover 52 human and genetic reporting items and 18 laboratory items. The data statement names no external archive identifier to resolve. The catalogue’s software licence note applies to Tools and Resources. This submission is a Research Article.
