# Your domain questions

Reviewer questions for your remit. They are prompts, not a checklist: skip a question that does not apply to this paper, and raise a concern only when resolving it could change a claim. Where a question suggests opening a link or looking up an identifier, work from the files in your workspace instead and say what you could not check.

# Domain module: genomics

Questions a genomics or statistical-genetics referee asks. They are prompts for the seats that load this
module, not a checklist: skip what does not apply, and raise a concern only when it passes the
claim-consequence gate.

## Genome build and coordinates

- Is one build stated, and used consistently in the text, tables, figures and supplementary files? A
  seat can spot-check a few positions it can see: an rsID's position differs between builds, and a
  well-known variant at its other-build position is a reportable inconsistency (quote both places).
- If data from different builds were combined, is the liftover described (tool, chain file, how many
  variants failed or moved chromosome)?
- Are coordinates 0-based or 1-based where it matters (BED against VCF)? Chromosome naming (`chr1`
  against `1`, `chrM` against `MT`) can silently drop data in joins.
- Are positions of indels anchored as the stated convention requires, so that they can be matched?

## Identifiers

- rsIDs: merged or withdrawn identifiers, and claims that depend on an rsID mapping to one position.
- HGVS: transcript given with its version (`NM_000527.5`, not `NM_000527`), syntax that parses, protein
  and coding changes that agree.
- Gene symbols: current HGNC symbols, not aliases or previous symbols that point to another gene.
- Strand and allele orientation, especially for palindromic (A/T, C/G) SNPs when summary statistics are
  combined.

Lookups of public identifiers (dbSNP, HGNC, Ensembl) send only the identifier, never manuscript text.

## Reference and annotation versions

- Are the versions and dates of gnomAD, ClinVar, Ensembl/VEP, GENCODE, dbSNP and any gene panel stated?
  A ClinVar release date matters because classifications change.
- Do labels and features come from sources that could share information (a predictor score that was
  itself evidence for a ClinVar classification used as a label)?

## Association testing

- Genome-wide significance: the threshold used (5 x 10^-8 or a justified alternative) and the number of
  tests actually made, including traits, models and subgroups.
- Multiple testing for candidate or gene-based analyses: which correction, over which family of tests.
- Effect sizes from the discovery sample are inflated (winner's curse); is there replication, or are
  discovery estimates presented as final?
- Conditional and fine-mapping claims: is a "causal variant" a statistical credible-set member or
  experimentally supported?

## Ancestry and population structure

- How was stratification handled (principal components, mixed models, genomic control, LD score
  intercept)? Is relatedness accounted for?
- What is the ancestry composition of training, discovery and evaluation sets? Do claims extend to
  populations that were not studied (polygenic scores transfer poorly across ancestries)?

## Sample overlap

- Between discovery and replication samples; between the GWAS used to build a polygenic score and the
  cohort in which it is evaluated; between exposure and outcome samples in Mendelian randomisation.
- Between the training data of compared predictors and the benchmark's test set.

## Leakage in variant-effect benchmarks

- A random split by variant puts variants from the same gene, or the same position, on both sides;
  gene-level features then let a model score genes rather than variants. Is the split by gene, protein
  family or time?
- Circularity: predictors trained on ClinVar or HGMD labels evaluated on overlapping labels; tools whose
  scores were used as evidence for the labels they are tested on. Grimm et al. describe both types
  (Human Mutation 2015, doi:10.1002/humu.22768).
- Are the compared tools given the same inputs and versions, and are their published thresholds used
  rather than thresholds tuned on the test set?

## Batch effects and data generation

- Are sequencing centre, platform, capture kit, read length, calling pipeline or processing date
  confounded with case status, label or group?
- Were cases and controls called jointly or separately? Do coverage differences explain variant
  counts?
- For expression and other profiles: is batch separable from condition in the design, and was it
  modelled rather than removed after looking at the outcome?

## Variant interpretation

- Are "pathogenic", "damaging" and "deleterious" used for predicted effects, ACMG/AMP classifications or
  observed phenotypes? Each supports a different claim.
- Hard-to-map regions, segmental duplications and pseudogenes (for example around CYP2D6, GBA1, PMS2):
  are calls there validated, or excluded and said so?

# Domain module: software and methods

Questions for the `software-methods` seat, and for the reproducibility seat when the paper presents or
benchmarks software. They are reviewer questions, not a checklist: a thin README is a concern only when
a claim (usability, reproducibility, availability) depends on it.

## What the seat checks from the paper and its links

Work from the manuscript, its supplementary files and what its links show without installing anything.
Opening a public repository page or package index entry the paper links to, to read its README, licence
and release list, is fine in either mode.

- **Documentation.** Is there enough to use the tool for the paper's stated purpose: installation,
  inputs and outputs, parameters with defaults, a worked example?
- **Installability.** Through which route (PyPI, Bioconda, CRAN or Bioconductor, a container image, a
  web service)? Are dependencies pinned or bounded? Which operating systems are claimed, and is that
  claim tested? A platform list in an availability statement is optional (polish) unless a headline
  claim depends on it.
- **Tests.** Is there a test suite and test data with expected outputs? Is it run automatically?
- **Licence.** Is a licence stated in the paper and in the repository, and do they agree? Is it an
  open licence if the paper says "open source"? Data and model weights may carry separate terms.
- **Versioned archive.** Is the exact version described in the paper archived (a Zenodo or Software
  Heritage record, a tagged release) and named in the paper? A moving branch cannot reproduce a table.
- **Comparison with existing tools.** Which tools were compared and why those? Is the obvious comparator
  present? Same inputs, versions stated, defaults or tuning applied equally (the authors' own tool tuned
  while others run on defaults is an unfair comparison), runtime and memory measured on the same
  hardware with the hardware stated? Is the simplest approach that could do the job among them? When it
  comes close, the method's added complexity needs a reason.
- **Ablations.** Does each ablation answer its own question (which component matters, where the method
  breaks), or do many conditions repeat one comparison against one competitor? A long table of the second
  kind does not replace a missing simple baseline.
- **Test data.** Are the benchmark data public, versioned and of a realistic size and type? Synthetic
  data alone cannot support claims about real data.
- **Claims about use.** "Scalable", "fast", "user-friendly", "easy to install": each needs a
  measurement, a comparison or a user study, or should be stated more narrowly.
- **Maintenance.** Who maintains it and how users report problems, when the paper invites adoption.

## What the seat does not demand

- A graphical interface, a particular language or framework, or support for every platform, unless the
  paper claims it.
- Comparison with every tool in the field. The comparators a referee will expect are the widely used
  ones for the same task and any the paper claims to beat.
- Superiority, when the contribution is something else (speed, transparency, a new data type).
