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
