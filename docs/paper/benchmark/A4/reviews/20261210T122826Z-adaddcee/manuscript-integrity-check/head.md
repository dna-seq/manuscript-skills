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
