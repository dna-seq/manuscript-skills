# Integrity check: Systematic cross-study assessment of RNA-Seq experimental workflows for plasma cell-free transcriptome profiling

Report only: paper.md was not changed. Checked on 2026-12-10 against eLife (Research Article, Reviewed Preprint).

## Where the paper stands

The paper is complete as a draft and its references are sound: all 44 resolve to the works named, none is retracted,
and the only reference repairs are author lists cut to one name. The work to do before submission is in the
evidence behind three headline sentences. The Abstract's comparison with human tissues rests on a joint PCA
picture; the statement that phenotype explains a negligible share of the variance comes from a model in which
phenotype is three pooled classes confounded with dataset; and the conclusion that only standardization can rescue
biomarker discovery rests on a test with no positive control. Checking the paper against its own repository found
that the 979 "healthy controls" include the 100 ENCODE tissue samples and 8 preterm deliveries, that serum and
buffy-coat libraries sit inside the "plasma cfRNA" set, and that the sample flow cannot be followed from 2,799 to
2,356. Each of these is fixable by reporting, a recount, or narrower wording; the authors decide where they would
rather add an analysis.

The smallest next steps: recount the healthy and plasma subsets from the per-sample table, add a sample-flow table,
correct the PCA total, and decide for each of the three headline claims between the analysis listed and the narrower
wording.

What was run: the mechanical scan with every identifier resolved online; the numbers check, plus the arithmetic
redone by hand (the PCA shares, the phenotype counts, the sample flow); the claims of the Title, Abstract and
Discussion read against the Results; the availability check; the upload check on the source; and eight claims about
the analysis checked against the code at https://github.com/Flomics/fl-cfRNAmeta.

## What to fix, in order

Each finding quotes the passage it concerns, says what is wrong and what to do. Report only: nothing in paper.md was changed.

### Fix now: the science and the evidence

1. **The Abstract's tissue comparison rests on a PCA picture, not a like-for-like measure.** (Major) The Abstract says the variation within plasma cfRNA exceeds that across human tissues. The evidence is one PCA fitted to all 2,356 libraries at once (Fig. 5A), in which 100 ENCODE libraries from 29 tissues of 4 people, made in one consortium with one protocol, are set against 2,166 libraries from 16 laboratories, many protocols and many diseases; the PCA axes are chosen by the cfRNA spread, so the tissues are bound to look compact. No dispersion statistic is given, and the Results sentence says 'even within the gDNA-free' datasets while citing Fig. 5A, which shows all datasets. The step from 'more spread in this PCA' to 'technical noise exceeds tissue biology' is a generalisation the analysis does not test. Either measure it (for example the median pairwise distance, or the share of variance, within the cfRNA set and within the ENCODE set, each computed in its own space or on the same genes, and for the gDNA-free subset alone) and cite the figure that shows the gDNA-free subset, or narrow the Abstract to what the PCA shows: that cfRNA libraries spread more widely than the ENCODE tissue panel in a joint PCA. This choice is yours.
   1. Add a dispersion measure for the cfRNA set, its gDNA-free subset and the ENCODE tissues, and keep the claim if it holds.
   2. Narrow the Abstract and Results to what the joint PCA shows, without saying that technical noise exceeds tissue biology.
2. **'Phenotype explains a negligible fraction' cannot be read off a model where phenotype and dataset are confounded.** (Major) The variance partition puts Dataset, Phenotype and protocol category in one mixed model as random effects, with phenotype collapsed to healthy, cancer or non-cancer disease (Methods). Most datasets hold one or two phenotypes and Fig. 1C shows phenotype confounded with collection centre within datasets, so variance shared by phenotype and dataset cannot be credited to phenotype; three coarse classes that pool preeclampsia, Alzheimer's disease, NAFLD and many cancers would explain little of any gene's variance even if each disease had a strong signal. The Abstract's 'typically explains a negligible fraction' and the Results' 'only a negligible fraction' therefore describe the model's set-up as much as the biology. 'Significant contributions' is also stated without a test. Say in the Results and the Abstract that the phenotype term is three pooled classes in a model where it is partly confounded with dataset, and add the within-dataset view the claim needs: a variance partition (or a per-gene test) inside each dataset that has two phenotypes, which the repository's variance_partition_perdataset.R suggests was run. Replace 'significant' with the variance fractions, or give the test. This choice is yours.
   1. Add the within-dataset variance partition for each dataset with two or more phenotypes and report it beside the pooled one.
   2. Keep the pooled analysis and narrow the Abstract to 'phenotype, as three pooled classes, explained little of the variance across datasets'.
3. **'Standardization is the only reliable path' rests on a test with no positive control.** (Major) The Discussion concludes from the failed regression of NG80 and FSR that experimental standardization is the only reliable path to biomarker discovery. The test asked whether a PCA across datasets of different diseases would separate phenotypes after correction; no analysis checks whether a known within-study signal (for example the preeclampsia or cancer genes the source studies report) survives the pipeline before or after correction. Without that positive control, the failure to see clustering cannot tell 'the signal is masked' from 'there was no shared signal across these phenotype classes to find'. Either add a positive control (recover a published within-dataset signal, such as the Moufarrej preeclampsia genes or a cancer-versus-healthy contrast in one dataset, with and without correction), or write 'these results suggest that experimental standardization is needed' and drop 'the only reliable path'. This choice is yours.
   1. Add a within-dataset positive control and report whether a published signal survives, before and after correction.
   2. Narrow the Discussion to 'suggest that experimental standardization is needed' and leave out 'the only reliable path'.
4. **The 979 'healthy controls' include 100 ENCODE tissue samples and 8 preterm deliveries.** (Major) The repository's per-sample table (https://github.com/Flomics/fl-cfRNAmeta, tables/cfRNA-meta_per_sample_metadata.tsv) labels 953 samples Healthy, 11 G-CSF-treated donors, 7 healthy pregnant women and 8 pregnant women who delivered preterm, which sum to 979; 100 of the 953 are the ENCODE bulk tissue samples. The recoding in src/variance_partition.R line 52 looks for 'Healthy pregnant woman who delivered preterm' but the table says 'women', so the preterm cases stay healthy. The sub-analysis 'restricted to healthy controls (N=979)' then mixes 29 tissues with plasma, and the same N=979 is quoted again inside the gDNA-free plasma subset of 1,586, which cannot hold the tissue samples or the healthy donors of the gDNA-contaminated datasets. The claim that batch effects persist 'within a biologically more homogeneous cohort' rests on these sub-analyses. Fix the label match, recount the healthy plasma donors (without ENCODE, Wei and the preterm cases), give the n actually used in each healthy-only analysis (Supplementary fig. 7B and the gDNA-free version), and rerun them if the sets change.
5. **Serum and buffy-coat libraries sit inside the 'plasma cell-free' set.** (Major) The title and Abstract describe 2,166 plasma cfRNA-Seq samples. The repository's per-sample table holds 87 Ibarra serum and 28 Ibarra buffy-coat libraries among them; buffy coat is the cellular fraction of blood, not cell-free RNA. The paper names these batches only once, in the Methods of the linear-model correction, which excludes them; the PCA, the variance partition and the comparison with tissues are said to use all samples. A reader cannot tell which other analyses include them. State in the Results which analyses include the serum and buffy-coat batches, and either leave them out of the plasma analyses or call the set 'blood-derived' where they are included; check whether the tissue comparison and the variance partition change without them.
6. **The sample flow from 2,799 to 2,356 libraries cannot be followed.** (Major) The Methods say the 15 studies gave 2,747 samples after merging, plus 52 Flomics samples, 2,799 in all, then list exclusions. The exclusions other than ENCODE sum to 443 (3, 12, 277, 6, 3, 24, 2, 30, 4, 11, 69, 2), and 2,799 - 443 = 2,356, the final total, which already contains 100 ENCODE and 90 Wei samples; yet ENCODE is listed with its own exclusion of 1,494 and Wei (cfDNA) is not one of the 15 cfRNA studies cited. The repository's per-sample table has 2,355 rows, one fewer than the paper. The dataset of Ngo et al. (reference 9, 15 samples in the table) is counted among the 15 studies but never named in the text, figures or the gDNA-free list. Give a sample-flow table per dataset (downloaded, merged, excluded with reason, analysed, and how many entered each analysis: the gDNA-free set, the deconvolution, the PCA, the variance partition), name the Ngo dataset where datasets are listed, and reconcile 2,356 with the repository's 2,355.
7. **PC1 and PC2 add up to 65.35%, not the 68.35% stated.** (Minor) 42.89% + 22.46% = 65.35%, so either a component's share or the total is mistyped. Correct the total, or the component, from the PCA output.
8. **The DNase recommendation rests on one assumed protocol and one in-house dataset.** (Major) The Recommendations say rigorous DNase treatment, not capture chemistry, decides whether a library is gDNA-free, and that double DNase gives the most consistent libraries among non-exome protocols. In the data, every exome-capture dataset comes from one company's workflow and one of the three (Toden) does not report DNase at all, which the paper fills in by inference; no exome-capture dataset without DNase exists to separate the two causes. The double-DNase protocol appears in one dataset only, the authors' own Flomics set of 52 samples from two biobanks. A recommendation drawn from one dataset per arm is a generalisation from a single study. Say in the Recommendations that the DNase conclusion rests on two datasets that report DNase and one inferred, and that the double-DNase observation comes from one laboratory's 52 samples; or confirm Toden's DNase step with its authors (as was done for its collection centres) and cite it.
9. **The thresholds that define 'gDNA-free' and 'high-quality' have no stated source.** (Major) Batches are 'gDNA-free' at median FSR above 10% or FER above 75%, libraries 'high-quality' at NG80 above 1,000 and FSR above 20% (Fig. 6), major cell types at 10% abundance in 10% of samples, Kraken2 filtering is judged at 100 bp, and the variance partition drops variables at a canonical correlation of 0.999. None says where its value comes from or how results move when it changes, and the two FSR cut-offs (10% and 20%) differ without comment. The gDNA-free set feeds the deconvolution, Fig. 3D, Fig. 5E-F and the 1,586-sample PCA, and Fig. 6 is the basis of the protocol recommendations. For each threshold, say where it comes from (a calibration in the data, such as the FSR of the cfDNA libraries, a convention, or the authors' choice) and how the dataset classification and Fig. 6 change at nearby values; explain why the two FSR cut-offs differ.
10. **Medians are paired with standard deviations, and several comparisons are called significant without a test.** (Major) Summary values are given as 'median +/- SD' throughout, which mixes a robust centre with a spread that outliers dominate: '261 +/- 1,023' for gDNA-free whole-cfRNA NG80 and '2.68 +/- 40.90' for the NP80/NG80 ratio give an SD many times the median, so the reader cannot judge the spread. 'Significantly lower mapping rates' (WRR against ENCODE) and the variance partition's 'significant contributions' come with no test, and the eight Mann-Whitney p-values carry no n per group, no effect size and no word on correction for the many comparisons made. Report the median with the interquartile range (or the mean with the SD), give n per group and the test for every 'significantly', state whether p-values were corrected and how, and replace 'significant' in the variance partition with the variance fractions.
11. **NG80 is computed on raw counts with no common depth, yet read as information content.** (Major) The repository's src/ng80.R counts the genes needed to reach 80% of each library's reads directly from the count matrix, with no subsampling to a common depth, while depth varies widely across datasets (Supplementary fig. 1A) and the variance partition finds that depth still explains much variance. NG80 is called 'a faithful proxy to a library's information content' and the main driver of PC1. Without a depth-matched NG80 (or a check that NG80 does not track depth), part of its effect may be depth. Show NG80 against mapped fragments per dataset, or recompute it after subsampling each library to a common number of reads, and say in the Results whether the ranking of protocols changes.
12. **The case for NG80 over Shannon entropy and the Gini index is not shown.** (Minor) A correlation of R=-1 with the Gini index across 2,356 libraries would mean the two are interchangeable, which reads as a rounding of a rank correlation; and 'mathematically bounded' is no advantage over the Gini index (0 to 1) or Shannon entropy (0 to log of the gene count), both also bounded. Give the correlation type and its unrounded value, and state NG80's advantage as what it is (a count of genes a reader can picture) rather than boundedness.
13. **The nf-core/rnaseq version in the Methods (3.8.1) differs from the cited release (3.18.0).** (Minor) The Methods say version 3.8.1, while reference 31 is the Zenodo record of nf-core/rnaseq v3.18.0. The repository's nextflow/base.config also configures processes the standard pipeline does not have (for example FLOMICS_UMI_DEDUP_QC), while the NG80 Methods speak of 'the standard nf-core/rnaseq pipeline'. Cite the Zenodo record of the release actually run, and say whether a modified pipeline was used and where its code is.
14. **Two code claims could not be confirmed from the repository.** (Minor) The variance partition is said to drop variables whose canonical correlation with BPC or Dataset exceeds 0.999, but src/variance_partition.R computes the correlations (line 137) and then fits every variable in its lists, with no threshold. The model is said to use 'the full cohort of 2,356 samples', but the repository's per-sample table holds 2,355 rows and the script drops rows with missing values before fitting, printing a count that is not stored. Say which variables the 0.999 rule removed and where that step is, and give the number of samples and genes the fitted model used.
15. **The Discussion speaks of microbial gDNA, but the paper measured microbial reads.** (Minor) Kraken2 classifies reads; it cannot say whether microbial reads came from DNA or RNA, and the paper only argues that fungal and bacterial sequences are contamination. 'Microbial gDNA' adds a claim the data do not test. Write 'human gDNA and microbial sequences'.

### Then the writing

16. **Values given as contamination are FSR, and one 'respectively' has no list.** (Minor) 'A much higher gDNA contamination level ... (18.8% vs 32.3%)' gives fraction of spliced reads, where the lower value means more gDNA, so the numbers read backwards; and 'Custom protocols ... (median fraction: 83.5%, 60.7% and 53.3%, respectively)' names no datasets for the three values. Write 'a lower FSR (18.8% vs 32.3%)', and name the three custom-protocol datasets the medians belong to.
17. **A STAR option is written with an en dash, which STAR would not read.** (Minor) Every other option has two hyphens; a reader copying the command gets an error. Write --outFilterType.

### Once you have chosen the journal

18. **Main text and Abstract run slightly over eLife's recommended lengths.** (Optional) The Abstract has 202 words against the 150 to 200 eLife says is normal, and the main text from Introduction to Discussion, legends left out, about 5,450 words against a suggested 5,000 (both recommendations, read in the plugin's venue catalogue on 2026-11-15 from https://reviewer.elifesciences.org/author-guide/editorial-process; not re-read for this check). Trim two words from the Abstract; the main text may stay, since eLife sets no maximum.

### Also found, belongs to other checks

- **Donor consent for the Flomics plasma samples is not stated.** (Minor) The Methods give the biobanks' approval codes but do not say that donors consented to research use; that is for the ethics and consent check to judge. State the consent under which the biobanks released the samples. (manuscript-policy-fit takes it.)

### Before submission, once the code is final

19. **No competing-interests statement, though most authors work for Flomics.** (Major) The in-house dataset, two pipelines and the analysis repository are Flomics's, the funding lists industrial doctorates and Torres Quevedo contracts, and the Recommendations favour the double-DNase random-primed workflow that matches the Flomics protocol. Readers and eLife will expect the relationship declared. Add a competing-interests statement naming each author's relationship with Flomics.
20. **The three repositories have no release or archive, two have no licence.** (Minor) fl-cfRNAmeta, fl-kraken2 and fl-KrakenBAM are cited without a tag, commit or archive, and the Methods link scripts on the moving dev branch; GitHub reports no licence for fl-kraken2 and fl-KrakenBAM. Once the code is final, tag a release of each, archive it (Zenodo or Software Heritage), cite the DOI and commit, and add a licence to the two that lack one.

### Looked at and set aside

- number_check: 'samples' stated with fifteen different values.: The values are different populations (exclusion counts per dataset, the phenotype-missing subset, the gDNA-free subset); the real inconsistency is the sample flow, raised as its own finding.
- check_availability: 'Version 2.1.2 of Flomics/fl-kraken2 does not exist'.: 2.1.2 is the version of Kraken2, not of the fl-kraken2 pipeline; the sentence names both.
- check_availability: the Decruyenaere data offered only on request.: These are another group's data in the European Genome-phenome Archive under controlled access; access by request is the archive's route, not the authors' choice.
- section_roles: the 0.999 canonical-correlation sentence as a result in Methods.: It states the rule; it reports no outcome.
- scan: stock phrases and hype words ('serves as a', 'novel', 'diagnostic').: Style only; the two 'first' claims are taken up by the reference check as priority claims.
- scan: retraction status of the nf-core/rnaseq Zenodo record not checked.: A software archive record; retraction registries do not cover DataCite and nothing argues from it.

### Not checked

- The live eLife author guide and guidelines for reviewers: This benchmark run may not open elifesciences.org; venue rules come from the plugin's catalogue (read 2026-11-15). It leaves open: Whether eLife's current pages add requirements (a competing-interests form, a reporting checklist) beyond those listed.
- Figures and supplementary tables and figures: Only the captions are available; Supplementary tables 1-3 and the Supplementary Figures PDF were not supplied. It leaves open: Whether the figures show what the text says, and every number given only in the supplement.
- The analysis code as it stood when the paper was posted: The repository's head commit (2026-12-02) is later than the posted version; the check read only that head, and did not run any code. It leaves open: Whether the code used for the posted results differs from the code read.

## Decisions for the authors

- For the tissue comparison, the phenotype share and the standardization conclusion: add the analysis named in each
  finding, or narrow the sentence to what the current analysis shows.
- Whether the serum and buffy-coat batches stay in the plasma analyses or the set is described as blood-derived.

## Corrected, or ready to apply

All 44 references resolve to the works they name and none carries a retraction or an expression of concern (the
Zenodo record of nf-core/rnaseq could not be checked, since no registry covers it). 36 entries name fewer authors
than the registry records without saying "et al." (for example "Nesselbush, et (2025)" and "Van, et (2024)", where
the record names Van Paemel and 46 others); 32 of these are confirmed by Crossref and Europe PMC together and 4 rest on
one record. None changes what a sentence claims. Under report-only mode nothing was applied.

## Questions

- Where do the thresholds come from (median FSR above 10% or FER above 75% for "gDNA-free"; NG80 above 1,000 and FSR
  above 20% for "high-quality"; 10% of reads in 10% of samples for a major cell type; 100 bp for Kraken2 filtering;
  0.999 for collinearity), and how do the dataset classes and Fig. 6 change at nearby values?
- Which variables did the 0.999 collinearity rule remove, and on how many samples and genes was the variance
  partition fitted?
- Did Toden et al. treat their RNA with DNase? The paper infers it; a confirmation from the authors, as for the
  collection centres, would settle the exome-capture argument.
