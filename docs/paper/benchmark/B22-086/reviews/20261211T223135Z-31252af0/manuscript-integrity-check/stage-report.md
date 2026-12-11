# Submission audit

Revise before submission. The family results and the yeast observations support a clinical report. First document the headline examination findings and establish what the two functional comparisons actually measured. This review covers the supplied draft.

## What to fix, in order

### Fix now: the science and the evidence

1. **Two prominent clinical features lack supporting observations.** (Major) The manuscript reads “developmental delay, microcephaly, muscular hypotonia, brittle hair, and ataxia.”. The Abstract and Discussion list both features and the title names microcephaly. Clinical Data gives height and weight but no head circumference, reference percentile or tone examination. Reflex findings alone do not describe tone. Give the measurements, ages, reference and examination findings or point to the exact supporting entries in Clinical Data S1. Omit unsupported labels throughout.
2. **The conclusion loses the limits of the yeast result.** (Major) The manuscript reads “a complete loss‐of‐function effect for p.Arg370Trp *CARS1*.”. Functional Data qualifies this as “in this model.” The Abstract and Discussion risk implying zero human enzyme activity. Reduced growth against wild type cannot establish a zero effect relative to background. The patient cells carry both variants and the activity comparison was inconclusive. State the observed absence of detectable rescue in yeast, keep partial rescue in the same context and include the inconclusive fibroblast result in the Abstract.
3. **The enzyme percentage has two possible meanings.** (Major) The manuscript reads “decreased in the patient cells compared to controls (37%)”. In Functional Data, a 37% fall leaves 63% activity, whereas 37% remaining means a 63% fall. Enzyme Analysis mentions one control line. The Discussion reports no significant difference but gives no test or estimate of uncertainty. Check Figure S1 for the denominator, line and repeat counts, spread, test and result. Explain the basis for calling 80% similar. Treat repeated measurements of one donor descriptively where appropriate.
4. **The sample size behind the growth tests is unclear.** (Major) The manuscript reads “Replicates were averaged to get final values.”. Yeast Spot Quantification leaves unclear what entered the analysis of variance. Methods reports two constructs per variant and three experiments with multiple colonies. Figure 2 distinguishes two constructs only for Arg370Trp. Shared wild-type normalization could couple measurements within runs. Reconcile the construct counts and identify the observations, pairing, normalization denominator and independent n per group. Give run-level results, effect sizes, uncertainty, test statistic, degrees of freedom and analysis software. Check the inference accounts for clustering or present descriptive contrasts.
5. **The proposed clinical expansion lacks a direct comparison.** (Major) The manuscript reads “Other phenotypes observed in this case, while not previously observed in *CARS1* patients, have been observed in patients with biallelic variants in other tRNA synthetases (Table 2).”. Discussion already lists liver dysfunction among shared findings. Table 2 compares other genes and cannot show which traits earlier CARS1 reports assessed or excluded. A single child cannot settle attribution. Compare each proposed addition directly with the earlier cases, separating absent from unreported findings. Describe newly observed features as candidates and drop the Abstract’s “second report” unless a dated literature check supports it.
6. **The population counts need a traceable database release.** (Major) The manuscript reads “The p.Arg341His variant is present in gnomAD at a low frequency (26/599,544), as is the p.Arg370Trp variant (5/1,526,966).”. Variant Data cites a resource paper describing 125,748 exomes and 15,708 genomes (https://doi.org/10.1038/s41586-020-2308-7). Even twice their sum is 282,912, below both denominators. A later release could explain this. Table 1 lacks notes a through c here. Restore the notes with transcript version, build, database release, dataset and filters for each count. Verify the different denominators and homozygote counts against the actual queries.
7. **The assay description contains suspect units and chemical labels.** (Major) The manuscript reads “12 mmol/L MgCl, 25 mol/L KCl”. Enzyme Analysis switches concentration units by a factor of 1,000. The magnesium formula and the four-carbon isotope label for cysteine also warrant source checks. A transcription problem could obscure what was measured. Verify the units, chemical identities and isotope notation against the original laboratory record before correcting the text.
8. **The route from two variants to pathogenicity is incomplete.** (Major) The manuscript reads “data was processed through PhenoSystems by GensearchNGS.”. Exome Sequencing names a tool but gives no coverage, filtering, alternative candidates or classification rationale. Variant Data supports opposite parental inheritance, while the Abstract calls the variants pathogenic. Give the calling and prioritization criteria, relevant alternatives and evidence for each classification, including limits on functional evidence. Use qualified language where classification remains open.
9. **The hair claim contradicts the preceding comparison.** (Major) The manuscript reads “the brittle hair phenotype currently remains unique to *CARS1* patients.”. Discussion also says brittle hair “has also been described in patients with *AARS1‐* and *MARS1‐*associated trichothiodystrophy”. Botta links both genes to that syndrome (https://doi.org/10.1093/hmg/ddab123). Remove uniqueness or define a distinct, documented hair finding and its comparison group.

### Then the writing

10. **The follow-up description obscures ongoing deficits.** (Minor) The manuscript reads “neurological assessment shows no measurable residual disease.”. Clinical Data still reports delayed speech and fine motor skills. The reader cannot tell what resolved. Clinical Methods also lists echocardiography twice, including under neuropsychological assessment. Name the specific normal findings and retain the persisting deficits. Check the test headings and report relevant developmental scores or direct readers to their location.

### Before submission, once the code is final

11. **Readers lack a data access statement.** (Minor) Looked for in: Declarations; Supporting information. The supplement list does not say which quantitative results readers can inspect or what restrictions cover individual data. Describe access to the underlying assay summaries and the actual limits on clinical and genetic data separately.

### Looked at and set aside

- The Abstract identifies the model: “Yeast complementation assays showed” already introduces the result that Figure 2 describes as “in yeast complementation assays.” The remaining concern is the meaning of complete loss.
- Generic software and style warnings: No new software release is claimed. Punctuation and abbreviated author lists do not establish an error.

### Not checked

- Figures, supplements and the final upload: Only Markdown and captions were supplied. Repeat the file check on the submission package. It leaves open: image content, additional measurements, metadata and reproducibility of reported tests.
- Current Clinical Report rules and priority: The blind protocol excluded journal pages and independent searches. It leaves open: article limits, declarations, checklist obligations and priority.
- Full source support: Only eight of 21 Crossref records supplied abstracts. The Kuo records lacked them. It leaves open: the earlier case comparison, the assertion about all 37 enzymes and most Table 2 entries.

## Checks and corrections

Both Table 1 frequencies round correctly. Dividing 26 by 599,544 gives 0.00004337 and 5 by 1,526,966 gives 0.00000327. The source check found no hidden prompts or secrets. The one clear cross-reference repair is in Variant Data. “Both variants fall within the catalytic domain of the CARS1 protein (Figure 1D)” points to sequencing. The caption assigns the domain diagram to Figure 1E. Nothing was edited.

The identity scan covered 21 entries. Crossref and Europe PMC disagree on the spacing of LaCroute in Boeke, so retain it pending verification. Of 23 cited passages screened, one had direct support, four had partial support and 18 could not be settled. None was shown false. The partial matches concern the database description, the hair comparison and two Table 2 rows. Evidence for one gene does not verify a whole row. For example, https://doi.org/10.1186/s12920-023-01662-0 describes thyroid dysfunction more generally than hypothyroidism.

The CARE checklist (https://www.care-statement.org/checklist) is guidance here. If following it, add the article type and keywords, make treatment outcomes easier to follow and include a family perspective if appropriate and authorized. Confirm funding and applicable disclosures at submission.

## Questions for the authors

Which clinical entries document head size and tone? What do the enzyme percentages denote, and which independent observations entered each analysis? Which database queries and classification records underlie Table 1 and the Abstract?
