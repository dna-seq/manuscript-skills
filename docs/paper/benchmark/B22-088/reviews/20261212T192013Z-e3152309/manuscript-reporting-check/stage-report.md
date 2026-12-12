# Reporting the clinical and laboratory evidence

The family results make the case worth reporting. Readers still need to see how the clinical signs were established, how the variants were selected and what counted as one observation in each experiment. Start with the existing clinical supplement and analysis records.

I used [CARE 2013](https://www.care-statement.org/checklist) for this case, the [Materials, Design, Analysis and Reporting framework, 2021](https://doi.org/10.1073/pnas.2103238118) for the laboratory results and [MINSEQE 1.0](https://doi.org/10.5281/zenodo.5706412) to assess documentation of the exome data. The local summaries I read on 12 December 2026 were checked on 15 October 2026. These are reporting aids. I could not verify a journal requirement to file any of them. The work includes neither a microarray nor a genetic association cohort.

## What to fix, in order

### Fix now: the science and the evidence

1. **The main clinical account lacks measurements for two prominent findings.** (Major) The manuscript reads “Here, we present a patient with hepatopathy, hypothyroidism, short stature, developmental delay, microcephaly, muscular hypotonia, brittle hair, and ataxia.”. The Abstract lists microcephaly and hypotonia. Clinical Data gives height and weight but no head circumference or tone examination. Neither a normal later scan nor a gait description establishes these signs. Bring the age, head circumference, reference score and examination findings into Clinical Data from the records or qualify the labels. Give the relevant developmental assessment result if available (CARE items 6 and 8). This choice is yours.
2. **It is unclear which independent measurements support the growth comparisons.** (Major) The manuscript reads “Replicates were averaged to get final values.”. Yeast Spot Quantification and Figure 2 name analysis of variance and adjusted Tukey comparisons. The Methods mention two constructs per variant, three experiments and two to four colonies. The legend distinguishes two constructs only for Arg370Trp. Averages could represent different levels of replication. Identify each group, exclusions, independent units, group sizes, averaging order and handling of shared wild-type controls. Give the normalized effects and uncertainty, the test statistic, degrees of freedom, comparison family and analysis software. Justify using undiluted day-three spots and the background setting. This choice is yours.
3. **Readers cannot assess the size or uncertainty of the fibroblast difference.** (Major) The manuscript reads “The average CARS1 aminoacylation activity was decreased in the patient cells compared to controls (37%), similar to levels previously shown in Kuo et al. (Kuo et al. 2019); however, there was significant variability in the samples.”. Functional Data could mean either 37% of control or 63% of control after a 37% reduction. Enzyme Analysis names one control line. Only the Discussion reports a nonsignificant comparison, without a test or a count of replicates. State the denominator, donor and line counts, replicate types, values and dispersion for both enzymes. Report the actual comparison and uncertainty in Results or give a descriptive account if inference is unsupported. This choice is yours.
4. **The route from the exome to the two candidate variants is unclear.** (Major) The manuscript reads “Sequencing was performed on DNA from venous blood, and data was processed through PhenoSystems by GensearchNGS.”. Exome Sequencing does not explain coverage, filtering, annotation or competing diagnoses. Sanger confirmation answers whether the calls were present. It cannot show how alternatives were weighed. Summarize the platform, reference build, call quality, relevant coverage, software versions, filtering and classification criteria actually used. State what other explanations were assessed and what the test could miss (CARE item 8c and MINSEQE item 5). This choice is yours.

### Before submission, once the code is final

5. **The manuscript gives no access terms for the evidence behind the figures.** (Major) Looked for in: Methods; Supporting information; declarations after Discussion. The supporting information list names an enzyme figure and a clinical supplement but gives no access route for numerical measurements or rules for using family data. Identify the shareable growth and enzyme values, where to find them and any restrictions. Separately describe the actual limits on clinical and sequence data and any permitted request route. Do not promise public access to family records. This choice is yours.

### Not checked

- Figures and supporting files: The folder contains captions and a list only. The graphs, error bars, replicate values and additional clinical details remain unseen. It leaves open: whether the additional files supply missing evidence.
- Deposits and software: The text gives no study deposit identifier or software repository. Protein accessions in the alignment identify reference sequences. It leaves open: whether any underlying study files are accessible.

## Questions for the authors

Which measurements and examination dates support the two clinical labels? Which observations entered each statistical test, and how did you calculate the percentage? Which files can readers obtain under the existing permissions?

The item tables cover [the case](care-audit.md), [the laboratory work](mdar-audit.md) and [the sequencing data](minseqe-audit.md). The design calls for neither allocation to treatment groups nor a simulation seed.
