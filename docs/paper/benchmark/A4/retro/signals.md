# Where the run struggled: the signals (20261210T122826Z-adaddcee)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| run_issue | 6 |
| stage_time | 3 |
| retried_workspace | 8 |
| dismissed | 10 |
| failed_command | 2 |
| repeated_check | 1 |
| interrupted | 1 |
| helper_script | 3 |
| log_line | 14 |

## run_issue

- **G1** manuscript-integrity-check: contradiction: The plugin changed while this run was going: it started on 0.79.0 (149b400) and this stage finished on 0.79.0 (8b944bd), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the 
- **G14** manuscript-peer-review: contradiction: The plugin changed while this run was going: it started on 0.79.0 (149b400) and this stage finished on 0.79.0 (6bee9d4), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the 
- **G22** manuscript-reference-check: interrupted_attempt: Prior command attempt 1 has no completion record; its original exit status is unknown.
- **G23** manuscript-reference-check: interrupted_attempt: Recovered an unregistered command log: manuscript-reference-check/commands/0001.stderr.txt; original exit status is unknown.
- **G24** manuscript-reference-check: interrupted_attempt: Recovered an unregistered command log: manuscript-reference-check/commands/0001.stdout.txt; original exit status is unknown.
- **G25** manuscript-reference-check: contradiction: The plugin changed while this run was going: it started on 0.79.0 (149b400) and this stage finished on 0.79.0 (6bee9d4), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the 

## stage_time

- **G2** manuscript-integrity-check: 11.6 minutes, status completed
- **G15** manuscript-peer-review: 17.3 minutes, status completed
- **G26** manuscript-reference-check: 22.7 minutes, status completed

## retried_workspace

- **G3** manuscript-integrity-check/findings.2.json: built again beside findings.json
- **G4** manuscript-integrity-check/findings.3.json: built again beside findings.json
- **G5** manuscript-integrity-check/stage-report.2.md: built again beside stage-report.md
- **G6** manuscript-integrity-check/stage-report.3.md: built again beside stage-report.md
- **G17** manuscript-peer-review/findings.2.json: built again beside findings.json
- **G18** manuscript-peer-review/stage-report.2.md: built again beside stage-report.md
- **G27** manuscript-reference-check/findings.2.json: built again beside findings.json
- **G28** manuscript-reference-check/stage-report.2.md: built again beside stage-report.md

## dismissed

- **G7** manuscript-integrity-check: flag: number_check: 'samples' stated with fifteen different values. — dismissed: The values are different populations (exclusion counts per dataset, the phenotype-missing subset, the gDNA-free subset); the real inconsistency is the sample flow, raised as its own finding.
- **G8** manuscript-integrity-check: flag: check_availability: 'Version 2.1.2 of Flomics/fl-kraken2 does not exist'. — dismissed: 2.1.2 is the version of Kraken2, not of the fl-kraken2 pipeline; the sentence names both.
- **G9** manuscript-integrity-check: flag: check_availability: the Decruyenaere data offered only on request. — dismissed: These are another group's data in the European Genome-phenome Archive under controlled access; access by request is the archive's route, not the authors' choice.
- **G10** manuscript-integrity-check: flag: section_roles: the 0.999 canonical-correlation sentence as a result in Methods. — dismissed: It states the rule; it reports no outcome.
- **G11** manuscript-integrity-check: flag: scan: stock phrases and hype words ('serves as a', 'novel', 'diagnostic'). — dismissed: Style only; the two 'first' claims are taken up by the reference check as priority claims.
- **G12** manuscript-integrity-check: flag: scan: retraction status of the nf-core/rnaseq Zenodo record not checked. — dismissed: A software archive record; retraction registries do not cover DataCite and nothing argues from it.
- **G19** manuscript-peer-review: flag: Kraken2-unclassified reads stay in the filtered quantification (Referee 2). — dismissed: The Methods say fl-KrakenBAM extracts human-classified reads, so unclassified reads are removed; the point survives only as the wording problem in PR-14.
- **G29** manuscript-reference-check: flag: support.py: polarity mismatch on the Ngo et al. gestational-age sentence. — dismissed: Read in context, the passage says cfRNA predicted gestational age as the sentence does; the lexicon flagged 'preterm'.
- **G30** manuscript-reference-check: flag: support.py: numbers missing for the curation, Roskams-Hieter and Tabula Sapiens sentences. — dismissed: The numbers are the paper's own counts (15 studies, 31% and 87%) or a version label (1.0), not borrowed from the source.
- **G31** manuscript-reference-check: flag: support.py: quote not found for RARE-seq in Nesselbush et al. — dismissed: The saved text writes '&amp;' for '&'; the passage is there.

## failed_command

- **G13** manuscript-peer-review command 5 (exit 1): uv run --script scripts/check_findings.py ~/sources/manuscript-skills/docs/paper/benchmark/A4/reviews/20261210T122826Z-adaddcee/manuscript-peer-review/findings.adjudicated.json ~ → 
- **G21** manuscript-reference-check command 2 (exit 1): uv run --script scripts/support.py ~/sources/manuscript-skills/docs/paper/benchmark/A4/reviews/20261210T122826Z-adaddcee/manuscript-reference-check/claims.yaml --cache-dir ~/sour → wrote ~/sources/manuscript-skills/docs/paper/benchmark/A4/reviews/20261210T122826Z-adaddcee/manuscript-reference-check/support.md

## repeated_check

- **G16** manuscript-peer-review/check.adjudicated: 3 attempts: check.adjudicated.2.json, check.adjudicated.3.json, check.adjudicated.json

## interrupted

- **G20** manuscript-reference-check command 1: uv run --script scripts/support.py ~/sources/manuscript-skills/docs/paper/benchmark/A4/reviews/20261210T122826Z-adaddcee/manuscript-reference-check/claims-fetch.yaml --online --cache-dir /h

## helper_script

- **G32** manuscript-integrity-check/code/fl-cfRNAmeta/src/correlation_analysis.R: 411 lines in the run folder
- **G33** manuscript-integrity-check/code/fl-cfRNAmeta/src/ng80.R: 37 lines in the run folder
- **G34** manuscript-integrity-check/code/fl-cfRNAmeta/src/variance_partition.R: 456 lines in the run folder

## log_line

- **G35** run-log.md:29: NG80>1000/FSR>20%, MCT 10%-in-10%, EFL 100 bp, RMS 0.999). The constant detector missed all of them: they sit in
- **G36** run-log.md:69: - venue.md written by hand from the catalogue. eLife has no `reviewer_form` in the catalogue and the skill says to
- **G37** run-log.md:89: WORKAROUND / MISTAKE: I edited the items with a one-off `python3 -` string replace, i.e. the system Python 3.9
- **G38** run-log.md:91: passed, stage_check refused IC-17 ("quote has fewer than three words": "–outFilterType BySJout" counts as two).
- **G39** run-log.md:116: sentence is to be checked. The skill's tooling has no "list all cited sentences" mode; WORKAROUND: ran
- **G40** run-log.md:125: it by hand too). WORKAROUND: fetched the PMC XML from NCBI efetch (db=pmc, id=13215214) with curl, stripped tags
- **G41** run-log.md:131: - Adjudication: WORKAROUND, wrote a helper (scratchpad/mkdecisions.py) that builds decisions.yaml from 23 hand-made
- **G42** run-log.md:133: concerns by hand in YAML would have been long; the helper copies the defender's open part verbatim as the
- **G43** run-log.md:138: "minor" without complaint, only check_findings refused it. Fixed to "optional", reran.
- **G44** run-log.md:142: Crossref by hand; set status verified through the decisions file (sed over checked_by lines). Third check passed:
- **G45** run-log.md:144: - Part 1 written by hand in head.md (three reports), Part 2 as items-1..3.yaml (19 PR records), tail.md.
- **G46** run-log.md:151: - 13:53 stopped the support.py --fetch-only job (TaskStop) after 18 min with 12 of 27 texts fetched. WORKAROUND:
- **G47** run-log.md:156: - Claims file written by hand: 40 claim-source pairs (35 cited sentences + 2 priority sentences, some split by
- **G48** run-log.md:162: - stage_findings attempt 1: stage_check refused because peer review had handed PR-17 (priority claims) to this
