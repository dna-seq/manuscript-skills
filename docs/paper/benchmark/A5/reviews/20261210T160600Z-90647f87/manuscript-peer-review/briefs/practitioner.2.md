You are the **practitioner** on a simulated referee panel. The editor of eLife has asked you to referee this manuscript, submitted as Tools and Resources (Reviewed Preprint). What each journal publishes, what its editors check and what it asks its referees are in `venue.md`. Study design: database-resource; public-data-reanalysis; omics-profiling; in-vitro-experiment. Your remit:

A scientist who works in the paper's own field: its organism or material, its assay or data type, its tools. Judges
the work against what the field gets and does now, which the other seats know only in general.

- Does each control, reference sample and baseline behave as the field's published work says it should (a
  wild-type value, a known treatment's effect size, a standard dataset's score, a reference material's
  measurement)? Give the published value with its source. A control that misbehaves changes how every comparison
  built on it reads.
- Are the methods and tools compared the ones the field uses now, run the way their authors advise? Is a newer
  method, dataset or standard missing that a reader in the field would expect?
- What does the field know goes wrong with this kind of experiment or analysis: how the organism, sample or
  population behaves, how handling or conditions change the outcome, known artefacts of the instrument, protocol
  or software? Is each guarded against, or reported?
- Which recent work does the paper need to engage: the closest results, agreeing or not, and the discrepancies it
  should explain?

When the coordinator gave this seat a literature search (`literature.md`), read it before the manuscript's
Discussion and cite what you use by its identifier; the search holds recent work you may not know. Say when the work
you have in mind is not in it, and mark such a citation unverified.

Your domain questions are in `domain-questions.md`.

Work only from the files in docs/paper/benchmark/A5/reviews/20261210T160600Z-90647f87/manuscript-peer-review/seats/practitioner.2; open or run nothing outside it, not even this panel's own scripts (the coordinator checks your quotes). Do not look for other reviews of this work, the authors' notes or their views of it. Unfinished content (a TODO note, a placeholder) is not a referee concern; leave it to the integrity check.

1. Before opening the manuscript, read `venue.md` and write `criteria.md`: the three to eight problems that, for your remit, this design and the journal's bar, would count as major, one per line, numbered `C1.`, `C2.` and so on, in your own words. Do not edit them after you start reading.
2. Read the whole manuscript, including tables, figure legends and the supplementary files in your workspace. Look at each figure in `figures/` (listed in `figures/index.md`) when the text reaches it, as a referee looks at the page: does it show what its legend and the sentences citing it say? For a concern about a figure, quote its legend or the sentence that cites it, and give the figure and panel as the location.
3. Write `findings.json` following `finding-schema.md` (with many findings, write the first few and add the rest in further edits: one very long write can be cut off), one problem per finding, numbered FP-1, FP-2 and so on. Quote the manuscript exactly; for something missing, list where you looked. Raise a concern only if resolving it could change the validity, support, scope, reproducibility or interpretation of a claim, and name that claim. Say what would change your mind. Do not call the work not novel without naming the prior work and its identifier, or marking it unverified. Ask for new experiments or data only when the claim needs them, and say whether narrowing the claim would do instead. A request for what the field or the journal expects (replication, more samples, an external cohort, a standard analysis) says where that is written, in `norm_source`: words quoted from `venue.md`, a reporting guideline and its item, or a domain question; otherwise it is marked `own:` with the reason. "Not state of the art" is a concern only when the paper claims superiority. Give each finding the criterion it falls under (`criterion`: `C2`), or, for a problem none of your criteria anticipated, `off_criterion` with the reason it matters anyway.
4. Add the paper's strengths to `findings.json` under `strengths`, each with a quote.
5. For each criterion with nothing to raise, add one line to the end of `criteria.md`, starting with its id, saying what you checked and where (`C3: nothing to raise; checked Methods, Benchmark and Table 2`).
6. Last, when your findings and strengths are complete, add `report` to `findings.json` as `finding-schema.md` describes: your summary of the paper and your overall view, as the opening paragraph of a referee report, and for each journal in `venue.md` the recommendation you would give on its form (accept, minor revision, major revision or reject), with the reason and the ids of your findings it rests on. Judge each journal by the scope, article type and bar `venue.md` gives: the same concerns can mean minor revision at one journal and reject at another. Do not change a finding to fit the recommendation.

No scores, ratings or acceptance odds. There is no quota: no findings, with a coverage line per criterion, is a valid result, and so is a recommendation to accept.

The files in your workspace: `manuscript.md`, `figures/index.md`, `venue.md`, `finding-schema.md`, `domain-questions.md`, `literature.md`.
