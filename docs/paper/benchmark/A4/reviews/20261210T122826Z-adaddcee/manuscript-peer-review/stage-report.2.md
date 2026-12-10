# Simulated peer review: plasma cfRNA-Seq workflows across 15 studies

Simulated as a Research Article (Reviewed Preprint) at eLife, the three referees each recommend major revision. All
three value the curated, uniformly reprocessed collection of about 2,200 libraries, the per-study confounding audit
and the cfDNA control for the spliced-read metric, and none disputes the qualitative message that laboratory and
protocol dominate cfRNA profiles. What they do not accept as shown are the quantitative headline statements: that
donor phenotype explains a negligible share of the variance, that cfRNA variation exceeds variation across human
tissues, that experimental standardization is the only reliable path, and the protocol recommendations, which rest
on few laboratories per protocol and on two metrics (NG80 and FSR) that have not been validated against an
independent truth. Most of these can be met with analyses of the data the authors already hold (within-dataset
variance partitions, a positive control such as donor sex, a dispersion statistic for the tissue comparison); each
also has a cheaper alternative, narrower wording.

The journal and the panel. eLife was the journal named for this run. The referees were told what the plugin's venue
catalogue records about eLife (length and structure, read on 2026-11-15 from
https://reviewer.elifesciences.org/author-guide/editorial-process). eLife's guidelines for reviewers were not read
for this review, so its form is not known: the recommendations use the panel's own scale (accept, minor revision,
major revision, reject), although eLife gives reviewed preprints an assessment rather than a decision. Three
simulated referees read the paper, each in its own fresh session with no access to the authors' setup or to each
other: an expert on evidence and statistics who also carried the genomics reviewer questions on batch effects and
references (loaded because the paper reanalyses genome-scale expression data), a hard expert reader looking for
the reason to reject, and a scientist who works on plasma cfRNA sequencing and was given a literature search on the
topic. A fourth reader then checked every concern against the paper. The software-and-methods and clinical question
banks were not loaded: the methods compared are laboratory protocols run through standard software, and the paper
makes no clinical claim. A five-referee panel (two more whole-paper reads) can be run on request.

These are simulated referees sharing one model (Claude Opus 5.5); their recommendations are not a prediction of the
editor's decision.

## Part 1: the referees' reports

There is no desk-screen rule this draft fails: eLife's length limits are recommendations ("There is no maximum length
for Research Articles"), and the draft has the four sections eLife lists.

### Referee 1: evidence and statistics, with the genomics questions

**Recommendation:** Major revision. "Several headline statements (phenotype negligible, BPC primary, variation
exceeding tissues, DNase rather than capture) need reanalysis within datasets and on plasma-only libraries with a
positive control, or narrower wording. The resource and descriptive findings are sound enough to justify revision
rather than rejection." The paper partly answers four of the concerns this rests on (the shared exome-capture
workflow, the Toden inference, the strandedness check on FSR, and the stated limit on batch-correction methods), but
in each case the open part still bears on the headline claim.

**Summary.** The authors reprocess about 2,200 public and in-house plasma cfRNA-Seq libraries through one pipeline,
describe quality metrics by protocol and dataset, and use PCA and variance partitioning to argue that technical
factors dominate and phenotype explains a negligible share. The uniform reprocessing, the confounding audit and the
direct test of microbial cross-mapping are valuable. The quantitative headline claims rest on analyses that cannot
carry them as stated.

**Strengths.**
- The per-dataset confounding audit is concrete, as Results, Confounding pre-analytical factors shows: "was
  completely confounded in the Reggiardo study (score = 1.0)".
- The cfDNA libraries validate the spliced-read metric, as the gDNA section shows: "cfDNA samples from the Wei study
  consistently exhibited near-zero FSR".

**Major concerns.**
1. In Methods, Variance partition analysis, "Categorical variables (Dataset, Phenotype, and BPC) were modelled as
   random effects." Phenotype is largely aliased with Dataset and coded as three pooled classes, so the variance the
   two share is not identifiable, and the model also includes the 90 cfDNA and 100 ENCODE tissue libraries ("The
   analysis was done on the full cohort of 2,356 samples."). I would ask for within-dataset variance partitions and a
   plasma-only fit.
2. "while the donor phenotype accounted for only a negligible fraction of the total variance" (Results) has no
   reference point: disease signals involve a few hundred genes, so a genome-wide median is small even when a signal
   is real. A positive control on the same scale, such as donor sex or pregnancy, is needed.
3. The tissue comparison ("the variation observed even within the gDNA-free cfRNA-Seq datasets was larger than that
   observed across 29 different tissues") is read by eye from a joint PCA, cites the all-datasets panel, and gives no
   dispersion statistic.
4. FSR is the paper's gDNA measure ("FSR is inversely correlated with the level of gDNA contamination"), but its
   dependence on fragment length and biotype share is not shown, and the variance attribution is not repeated with a
   splicing-independent proxy.
5. "Rigorous DNase treatment, not the choice of enrichment chemistry per se, is the determinant of a gDNA-free
   library." The Toden step is inferred, and the paper does not estimate how far capture alone, which keeps only
   exon-overlapping gDNA, would cut the gDNA fraction.
6. The double-DNase recommendation names no dataset; the only one identifiable is the authors' own Flomics set.
7. The protocol recommendations ("as they consistently produced the most diverse and gDNA-free") summarise per sample,
   not per dataset or laboratory, and do not give the number of independent laboratories per category.
8. The thresholds ("an NG80 of more than 1,000 and an FSR greater than 20%") have no source or sensitivity analysis.
9. "experimental standardization is the only reliable path" rests on one two-covariate correction with no dataset
   term and no within-dataset test of phenotype separation.

**Minor concerns.** The microbial test uses a whole-transcriptome Pearson r on log counts, which can stay high when a
subset of genes shifts, and the explanation for the drop below 100 bp is untested. The dataset search and the choice
of the 100 ENCODE libraries are not described. Whether NG80 uses deduplicated counts is unclear. "Mathematically
bounded" does not set NG80 apart from the Gini index, and "R=-1" needs its type and unrounded value. The phenotype
counts appear to include the cfDNA and tissue libraries. The pipeline version (3.8.1) differs from the cited release
(3.18.0), and the scripts point to a moving branch.

### Referee 2: a hard expert reader

**Recommendation:** Major revision. "The resource and the qualitative message are sound, but the claim that phenotype
explains negligible variance needs within-study estimates, and the benchmark and recommendation language must be
narrowed to what quality proxies from lab-confounded protocols can show." The paper partly answers three concerns
this rests on (NG80 is treated as downstream of protocol, the laboratories behind the exome-capture data are named,
and other correction methods are named as future work); what stays open is the wording that still treats NG80 as a
driver and the protocol effects as protocol effects.

**Summary.** The curation and uniform reprocessing are a valuable resource, and the descriptive findings on gDNA,
microbial reads and biotypes are convincing. The headline quantitative claims are weaker than stated.

**Strengths.**
- The authors flag their own Toden inference in the figure legend rather than hiding it.
- The Moufarrej design is credited as balanced, which shows the confounding audit can tell good design from bad.

**Major concerns.**
1. The pooled variance partition nests phenotype in Dataset; a three-level label pooling unrelated diseases cannot be
   expected to explain genome-wide variance. Within-study estimates are needed.
2. NG80 and FSR are computed from the reads whose variance is decomposed; the paper calls NG80 "the primary driver"
   while the recorded protocol category ranks first.
3. The tissue comparison sets many laboratories against one consortium's protocol and is read off a PCA whose axes
   the cfRNA samples define.
4. Protocol is confounded with laboratory: all three exome-capture datasets share one origin and oligo-dT has one
   dataset, and within-lab contrasts in the data (Giráldez standard and phospho-RNA-Seq) are not used.
5. The double-DNase recommendation rests on the authors' own single dataset.
6. "Rigorous DNase treatment ... is the determinant of a gDNA-free library" is stated as a finding while DNase and
   capture are collinear in the data.
7. The benchmark has no ground truth: "we have compiled our main quality metrics into a comprehensive figure that
   scores methodologies according to their performance", but no protocol is scored on recovering a known signal.
8. The Fig. 6 thresholds decide the ranking and differ from the gDNA-free definition.
9. "the only reliable path" does not follow from one linear adjustment judged by cross-study separability.

**Minor concerns.** The Abstract says "we demonstrate that critical pre-analytical factors are often confounded with
patient phenotypes, jeopardizing the validity of biomarker discovery efforts" while the Results word the consequence
as a possibility. "We show for the first time on a large scale" is not set against Verwilt et al. 2020
(https://doi.org/10.1073/pnas.2001675117).

### Referee 3: a scientist who works on plasma cfRNA sequencing

**Recommendation:** Major revision. "The resource and the reprocessing suit eLife, but the claims that phenotype is
negligible and that cfRNA variation exceeds tissue variation need a positive biological control, a plasma-only and
within-study variance analysis, and validated gDNA and diversity metrics." The paper partly answers three concerns
this rests on (the FER arm and strandedness check, the use of FSR beside FER for capture libraries, and the shared
exome-capture workflow), but the per-dataset values that would settle them are not in the main text.

**Summary.** The uniform reprocessing, the per-study confounding audit and the cfDNA negative control are valuable,
and the message that batch and protocol dominate matches what practitioners see. The headline quantitative claims
rest on metrics and models the field would not yet accept as shown.

**Strengths.**
- One pipeline for every dataset, with configuration files public.
- The cross-mapping test removes reads and requantifies, a direct test rather than an argument.

**Major concerns.**
1. No positive control: the pipeline is never shown to recover a signal known to be in plasma cfRNA, such as donor
   sex (XIST, RPS4Y1) or placental transcripts in the pregnancy cohorts.
2. The variance partition includes tissue and cfDNA libraries and a three-level phenotype nested in Dataset; and a
   genome-wide median ("Variables are sorted in descending order by median variance explained across genes") hides
   the few genes where a disease signal lives.
3. The tissue comparison is read off two PCs set by cfDNA and cfRNA protocol differences.
4. FSR is not normalised for fragment or read length, which differ widely between datasets, and enters the variance
   partition uncorrected.
5. For the exome-capture datasets, per-dataset FSR and antisense fractions are not shown, so whether each passes the
   gDNA-free rule on FSR rather than FER cannot be checked.
6. NG80 is never validated against an independent measure of information content, and whether it uses deduplicated
   counts is unclear.
7. The double-DNase recommendation does not list which datasets used which DNase scheme.
8. The Discussion does not engage validated signatures such as the preeclampsia signature of Moufarrej et al. 2022
   (https://doi.org/10.1038/s41586-022-04410-z), the closest counter-evidence to "technical variation masks
   phenotype".
9. Which Ibarra batches (plasma, serum, buffy coat) enter each analysis is not stated.

**Minor concerns.** Kraken2 at default confidence gives false-positive microbial calls and no blanks are reported,
so microbial fractions are not yet levels of microbial RNA. The Reggiardo erythrocyte signal may reflect oligo-dT
priming rather than haemolysis. The paper does not say why depletion-based workflows such as Larson et al. 2021
(https://doi.org/10.1038/s41467-021-22444-1) are absent while recommending depletion. TPM inflates short abundant
RNAs in the biotype fractions. The correlation test is dominated by zero and very abundant genes. The pipeline
version conflict leaves deduplication settings unclear.

## Part 2: what to fix, in order

One item per root cause, merging the three referees, in the order the authors can act. Of the 49 concerns, the paper already partly answers 19 on a closer reading and one rests on a misreading; none is fully answered.

### Fix now: the science and the evidence

1. **'Phenotype explains a negligible share' comes from a model where phenotype cannot win.** (Major) The pooled variance partition fits Dataset, protocol category and a three-class phenotype together as random effects; phenotype is nested in Dataset, the classes pool unrelated diseases, the fit includes the cfDNA and ENCODE libraries, and the figure reports the genome-wide median, which is near zero even for a real signal carried by a few hundred genes. Raised by Referee 1 (major concern 1), Referee 2 (major concern 1) and Referee 3 (major concern 2). This needs reanalysis of data the authors hold: a plasma-only fit, a variance partition inside each dataset with two or more phenotypes using its own disease labels, and the upper tail of the phenotype distribution (genes where phenotype explains more than 10%). The cheaper alternative is to narrow the Abstract to 'phenotype, as three pooled classes, explained little of the variance across datasets'. (EV-1, EV-3, SK-1, FP-2, FP-3) Either narrow the Abstract and Results to what the pooled model shows, or add plasma-only and within-dataset variance partitions with the upper tail reported. This choice is yours.
   1. Narrow the Abstract and Results to say that phenotype, coded as three pooled classes, explained little variance in the pooled model.
   2. Add a plasma-only fit and within-dataset variance partitions with each study's own labels, and report the genes where phenotype explains more than 10%.
2. **No positive control shows the pipeline can see biology that is known to be there.** (Major) The paper never shows that its reprocessing recovers a signal the field knows is in plasma cfRNA (donor sex through XIST and RPS4Y1, placental transcripts in the pregnancy cohorts, or a published within-study signature such as the Moufarrej preeclampsia genes), and the protocol benchmark scores only composition proxies, so it answers 'which protocol gives diverse, spliced libraries' rather than 'which supports biomarker discovery'. Raised by Referee 1 (major concern 2), Referee 2 (major concern 7) and Referee 3 (major concerns 1 and 8). Computing the variance explained by donor sex in the same model, and testing whether one published signature is recovered, is a reanalysis of existing data; without it, the conclusion that technical noise masks phenotype cannot be told from a modelling choice. (EV-2, FP-1, SK-7, FP-14) Either add a positive control (donor sex in the same model; one published signature recovered per dataset), or say in the Discussion that no positive control was run and narrow 'masking' to 'exceeding in the pooled analysis'. This choice is yours.
   1. Add donor sex and one published within-study signature as positive controls, per dataset and per protocol.
   2. State that no positive control was run and narrow the Discussion's masking claim to the pooled analysis.
3. **The tissue comparison is read by eye from a joint PCA.** (Major) The comparison sets variation pooled across many laboratories against ENCODE's 29 tissues from 4 people under one protocol, on PC1 and PC2 of a PCA whose axes the cfRNA and cfDNA samples set; the sentence speaks of gDNA-free datasets but cites the all-datasets panel (Fig. 5A), and no dispersion statistic is given. Raised by all three referees (Referee 1 major concern 3, Referee 2 major concern 3, Referee 3 major concern 3). A dispersion measure on a common gene set (pairwise correlation distances within datasets, between datasets and between tissues) is a short reanalysis; narrowing the Abstract sentence is the alternative. (EV-4, SK-3, FP-4) Either compute within-dataset, between-dataset and between-tissue dispersion on a common gene set and cite the gDNA-free panel, or narrow the Abstract to 'cfRNA libraries spread more widely than the ENCODE tissue panel in a joint PCA'. This choice is yours.
   1. Add a dispersion statistic for within-dataset, between-dataset and between-tissue variation and keep the claim if it holds.
   2. Narrow the Abstract and Results to what the joint PCA shows.
4. **'The only reliable path' rests on one two-covariate correction.** (Major) The paper already says more advanced batch correction was not evaluated, but keeps the categorical conclusion. The one correction tried regresses NG80 and FSR with no dataset term and is judged by whether phenotypes separate in a cross-study PCA, which measures how well the technical covariates were removed. Raised by Referee 1 (major concern 9), Referee 2 (major concern 9) and Referee 3 (minor concerns). Narrowing the sentence is a text fix; a within-dataset test of phenotype separation, or one standard method such as ComBat-seq or RUV, is the analysis alternative. (EV-10, SK-9, FP-15) Either write 'regressing out NG80 and FSR did not restore phenotype separation' and drop 'the only reliable path', or add a within-dataset or dataset-corrected test of phenotype separation. This choice is yours.
   1. Narrow the Discussion to the correction actually tested.
   2. Add a within-dataset or dataset-corrected test of phenotype separation, with one standard batch-correction method.
5. **The protocol recommendations treat a few laboratories as protocols.** (Major) The paper says the three exome-capture datasets share one workflow and that oligo-dT has one dataset, but it does not give the number of independent laboratories per protocol category, summarises metrics per sample rather than per dataset, and leaves unused the within-laboratory contrast the data hold (Giráldez standard against phospho-RNA-Seq). Raised by Referee 1 (major concern 7) and Referee 2 (major concern 4). (EV-5, SK-4) Give the number of datasets and laboratories per category beside each recommendation, summarise Fig. 3 and Fig. 6 per dataset, and word the recommendations as observations about those laboratories' workflows; use the Giráldez contrast where it applies. This choice is yours.
   1. Reword the recommendations as observations from the named laboratories, with dataset-level summaries.
   2. Keep protocol-level recommendations and add the within-laboratory contrast and per-dataset spread that support them.
6. **DNase and capture cannot be told apart in these data, yet the paper names DNase as the cause.** (Major) Every exome-capture dataset is treated as DNase-treated, Toden by inference; the paper flags that inference but still states the attribution as a finding, does not estimate how far capture of only exon-overlapping gDNA would cut the gDNA fraction by itself, and gives no per-dataset FSR or antisense fraction for the three capture datasets. Raised by Referee 1 (major concern 5), Referee 2 (major concern 6) and Referee 3 (major concern 5). (EV-6, SK-6, FP-7) Either confirm Toden's DNase step with its authors and show per-dataset FSR and antisense fractions for the capture datasets, or word the attribution as a reasoned expectation rather than a finding. This choice is yours.
   1. Reword the DNase attribution as an expectation and say that DNase and capture are collinear in these data.
   2. Confirm Toden's DNase step with its authors and add per-dataset FSR and antisense fractions for the capture datasets.
7. **The double-DNase recommendation rests on the authors' own single dataset.** (Major) The text never names which datasets used double DNase; the only one identifiable is the Flomics set (bovine DNase I and HL-dsDNase), so the step is aliased with one laboratory, kit, cohort and centrifugation protocol. Raised by Referee 1 (major concern 6), Referee 2 (major concern 5) and Referee 3 (major concern 7). A single-versus-double DNase comparison on the same plasma would settle it; naming the datasets and saying the double-DNase observation comes from the authors' own workflow is a text fix. (EV-7, SK-5, FP-12) List which datasets used single or double DNase; either add a same-plasma comparison, or say the observation comes from one in-house dataset. This choice is yours.
   1. Name the datasets per DNase scheme and say the double-DNase observation comes from the authors' one in-house dataset.
   2. Run single and double DNase on the same plasma in one laboratory and report the comparison.
8. **FSR, the gDNA measure, may also track fragment length and biotype mix.** (Major) The paper adds the exonic fraction and strandedness as checks, which answers part of this, but FSR is not normalised for effective fragment or read length, which differ widely between datasets, and the variance and PCA attribution to gDNA rests on FSR alone. Raised by Referee 1 (major concern 4) and Referee 3 (major concern 4). (EV-8, FP-6) Recompute FSR on multi-exon protein-coding genes at a common read length, check it against a splicing-independent readout (intergenic fraction, antisense fraction), and repeat the variance attribution with that readout; or call the variable 'FSR' rather than 'gDNA contamination' in the variance results. This choice is yours.
   1. Validate FSR against a splicing-independent gDNA readout and repeat the variance attribution with it.
   2. Name the variable FSR in the variance results and state its dependence on fragment length as a limitation.
9. **NG80 is not validated as information content, and its counts are unclear.** (Major) NG80 is maximal for gDNA, driven by srpRNA, computed on counts with no common depth, and defined on deduplicated reads although the Salmon counts in nf-core/rnaseq come from the transcriptome BAM; yet it is called 'a faithful proxy to a library's information content', 'the primary driver' of variation, and sets the Fig. 6 ranking. Raised by Referee 2 (major concern 2) and Referee 3 (major concern 6), with Referee 1's minor concern on deduplication. (FP-8, SK-2, EV-17, FP-9) State which counts NG80 uses; recompute it at a common subsampled depth and show it tracks a measure a biomarker study needs (protein-coding genes detected, replicate reproducibility in the Chalasani and Toden replicates); call NG80 and FSR descriptors of the profile rather than drivers. This choice is yours.
   1. Validate NG80 at a common depth against detected protein-coding genes and replicate reproducibility.
   2. Describe NG80 as a composition summary, stop calling it information content or a driver, and say which counts it uses.
10. **The gDNA-free and high-quality thresholds have no source or sensitivity analysis.** (Major) The gDNA-free filter uses a batch median FSR above 10%, Fig. 6 a per-library FSR above 20% with NG80 above 1,000; with WRR libraries at a median NG80 near 261, the 1,000 cut-off largely decides the ranking. Raised by Referee 1 (major concern 8) and Referee 2 (major concern 8). The integrity check of this run raised the same point. (EV-9, SK-8) Give the source of each cut-off and recompute Fig. 6 at neighbouring values (FSR 10/20/30%, NG80 500/1,000/2,000), or with NG80 computed without rRNA and srpRNA genes.
11. **The microbial cross-mapping test is too coarse for the claim it carries.** (Minor) A whole-transcriptome Pearson r on log counts stays high when a subset of genes shifts, and the drop below 100 bp (median r 0.61) is explained by misclassification without a test, which the Recommendations then generalise to 'regardless of fragment length'. Raised by Referee 1 (minor concerns) and Referee 3 (minor concerns). (EV-11, FP-17, EV-12) Report per sample the number of genes changing more than two-fold after filtering (on expressed genes), break the removed reads in short-fragment samples into unclassified and microbial, and restrict the robustness claim to EFL of at least 100 bp unless that breakdown supports it. This choice is yours.
   1. Restrict the robustness claim to fragments of at least 100 bp.
   2. Add the per-gene fold-change count and the breakdown of removed reads, and keep the claim if they support it.
12. **Four smaller substance points the text can absorb.** (Minor) Kraken2 at default confidence and with no blanks reported cannot yet give levels of microbial RNA (Referee 3); the Reggiardo erythrocyte signal may reflect oligo-dT priming rather than haemolysis (Referee 3); the paper does not say why depletion workflows such as Larson et al. 2021 (https://doi.org/10.1038/s41467-021-22444-1) are absent while recommending depletion (Referee 3); and TPM inflates short abundant RNAs in the biotype fractions, which NG80 computes from counts (Referee 3). (FP-10, FP-11, FP-13, FP-16) Add the Kraken2 confidence and blank limitation, name priming bias as an alternative for Reggiardo, state that depletion and affinity-capture workflows are outside the benchmark and why, and show count-based biotype fractions beside the TPM ones.

### Then the writing

13. **The Abstract says 'we demonstrate ... jeopardizing' where the Results say 'could'.** (Minor) The Results word the consequence of confounding as a possibility, which is what the data show; the Abstract upgrades it. Raised by Referee 2 (minor concern). (SK-10) Write 'we find that pre-analytical factors are often confounded with phenotype, which can bias biomarker discovery'.
14. **The methods say two different things about unclassified reads.** (Minor) One referee read the cross-mapping test as keeping Kraken2-unclassified reads; the Methods say fl-KrakenBAM extracts human-classified reads, but the Results say 'removing every read classified as non-human', which reads the other way. The concern rests on a misreading the wording invites. (SK-12) Say in the Results which reads were kept: those Kraken2 classified as human, with unclassified reads removed.
15. **The dataset search and the reference-set selection are not described.** (Minor) The Methods give no search sources, terms or date and no list of datasets found but left out, and do not say how the 100 ENCODE and 90 Wei libraries were chosen, though they are the comparators for the tissue and FSR claims. Raised by Referee 1 (minor concerns). 'Mathematically bounded' and 'R=-1' for NG80 against the Gini index need correcting too (Referee 1). (EV-13, EV-14, EV-18) Add the search and a table of candidate datasets with reasons for exclusion, the selection rule and accessions of the ENCODE and Wei libraries, and the type and unrounded value of the NG80-Gini correlation.

### Also found, belongs to other checks

- **Which libraries are plasma, and which counts include tissue and cfDNA, is unclear.** (Major) The phenotype counts (979 + 739 + 572 + 66 unknown = 2,356) include the cfDNA and tissue libraries, and the paper does not say which Ibarra batches (plasma, serum, buffy coat) enter the gDNA-free set, the deconvolution and the tissue comparison. Raised by Referee 1 and Referee 3. This belongs to the integrity check, which found the same from the authors' repository: the 979 healthy controls include the 100 ENCODE tissue samples and 8 preterm deliveries, and 87 serum and 28 buffy-coat libraries sit in the plasma set. (FP-5, EV-19) See the integrity check: recount the healthy and plasma subsets, add a sample-flow table, and state which batches each analysis uses. (manuscript-integrity-check takes it.)
- **Two priority sentences are not set against Verwilt et al. 2020.** (Minor) 'We show for the first time on a large scale' and 'ours is the first' limit priority to scale but do not say what the paper adds to Verwilt et al. 2020 (https://doi.org/10.1073/pnas.2001675117), which showed DNA contamination biases extracellular RNA-seq. Raised by Referee 2 (minor concern). The reference check handles priority claims. (SK-11) Drop 'for the first time' and say what this study adds: scale across 15 studies, uniform processing, FSR as a reportable proxy. (manuscript-reference-check takes it.)
- **The pipeline version in the Methods differs from the cited release.** (Minor) The Methods give nf-core/rnaseq 3.8.1 and reference 31 is v3.18.0; the deduplication and Salmon-input options are not stated. Raised by Referee 1 and Referee 3; the integrity check found the same. (EV-16, FP-18) Cite the release actually run and state the options that control deduplication and the Salmon input. (manuscript-integrity-check takes it.)
- **Code on a moving branch, tool versions and seeds not stated.** (Minor) The scripts are linked on the dev branch with no tag or archive, and STAR, Salmon, samtools, umi-tools, RSeQC, limma, scikit-learn and the deconvolution code have no versions, nor the t-SNE a seed. Raised by Referee 1 (minor concern); it waits until the code is final. (EV-15) Tag and archive a release with a DOI, and add a table of tool versions and seeds. (manuscript-reporting-check takes it.)

### Looked at and set aside

- Kraken2-unclassified reads stay in the filtered quantification (Referee 2).: The Methods say fl-KrakenBAM extracts human-classified reads, so unclassified reads are removed; the point survives only as the wording problem in PR-14.

### Not checked

- eLife's guidelines for reviewers: This benchmark run may not open elifesciences.org, so eLife's reviewer form was not read; the referees used the panel's scale. It leaves open: How eLife's own form would frame the recommendations (an assessment of significance and strength of evidence).
- Figures and supplementary material: Only figure captions exist; the figure images, Supplementary tables 1-3 and the Supplementary Figures PDF were not supplied. It leaves open: Whether the panels show what the text says; the referees judged figure-level statements from legends and text.
- Independent second model: All seats ran on one model (Claude Opus 5.5); no other model was chosen for this project. It leaves open: Blind spots the panel shares.

## What this review did not have

- The figure images, Supplementary tables 1 to 3 and the Supplementary Figures PDF were not supplied, so every
  figure-level statement was judged from its legend and the text.
- eLife's guidelines for reviewers were not read (this run may not open elifesciences.org); the recommendations use
  the panel's four-way scale, not eLife's assessment terms.
- The analysis code was not run. The integrity check read parts of the authors' repository at its current head
  (2 December 2026), which may differ from the code behind the posted results.
- The practitioner's literature search (Europe PMC, four topic queries, from 2022) returned mostly recent work
  outside cfRNA sequencing, so that referee worked largely from its own knowledge.
- All referees and the reader who checked their concerns ran on one model, Claude Opus 5.5, each in its own fresh
  session. A run with referees on another model family is possible, with the authors' consent to send the manuscript
  to that provider.
