# Where the run struggled: the signals (20261210T130038Z-74c4da2c)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| run_issue | 5 |
| stage_time | 3 |
| retried_workspace | 5 |
| dismissed | 7 |
| failed_command | 4 |
| repeated_check | 2 |
| log_line | 12 |

## run_issue

- **G1** manuscript-integrity-check: failed-check: stage-report.md and findings.json are the first attempt, which failed the report smell check (three 'X, not Y' constructions under one heading); stage-report.2.md and findings.2.json replace them, with the same 21 findings.
- **G2** manuscript-integrity-check: contradiction: The plugin changed while this run was going: it started on 0.79.0 (6bee9d4) and this stage finished on 0.79.0 (fc28580), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the 
- **G14** manuscript-peer-review: contradiction: The plugin changed while this run was going: it started on 0.79.0 (6bee9d4) and this stage finished on 0.79.0 (fc28580), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the 
- **G15** manuscript-peer-review: contradiction: The panel downgraded the palmitic acid barrier concern (EV-15) to optional because both genotypes had the barrier. The reference check, finished afterwards, found that the source cited for the barrier reports an increase in worm size with palmitic acid and warns of confounding growth and metabolism 
- **G22** manuscript-reference-check: contradiction: The plugin changed while this run was going: it started on 0.79.0 (6bee9d4) and this stage finished on 0.79.0 (fc28580), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the 

## stage_time

- **G3** manuscript-integrity-check: 18.7 minutes, status partial
- **G16** manuscript-peer-review: 28.2 minutes, status completed
- **G23** manuscript-reference-check: 25.4 minutes, status partial

## retried_workspace

- **G4** manuscript-integrity-check/findings.2.json: built again beside findings.json
- **G5** manuscript-integrity-check/stage-report.2.md: built again beside stage-report.md
- **G19** manuscript-peer-review/findings.2.json: built again beside findings.json
- **G20** manuscript-peer-review/stage-report.2.md: built again beside stage-report.md
- **G24** manuscript-reference-check/claims.0.yaml: built again beside claims.yaml

## dismissed

- **G6** manuscript-integrity-check: flag: The scan listed 18 reference entries whose author lists are shorter than the registry's. — dismissed: Every entry in the supplied text gives at most three surnames, a year, a title and a DOI, the same shortened form throughout, so this is how the source was converted and not an error in 18 entries. All 29 DOIs resolved t
- **G7** manuscript-integrity-check: flag: Wild-type male lifespan differs between Figure 1 (median 18, mean 19.4 days) and Figure 4 (median 19, mean 19.2 days). — dismissed: These are separate experiments, and the text gives each with its own figure; the values do not contradict each other.
- **G8** manuscript-integrity-check: flag: Counts of em dashes, stock phrases and words that rose after chat assistants appeared. — dismissed: The rates are low (1.4 per 1,000 words) and say nothing about how the text was written. The strong words that do matter are raised as claims above.
- **G9** manuscript-integrity-check: flag: The R Core Team entry has no identifier and its retraction status could not be looked up. — dismissed: It is a software manual; no registry of retractions covers it, and no claim rests on it.
- **G10** manuscript-integrity-check: flag: Every percentage in the two lifespan paragraphs was recomputed from the two values beside it. — dismissed: All thirteen agree with their inputs to the printed precision (for example 73.5/18 = 408.3%, 69.9/19.4 = 360.3%, 22.5/14.7 = 153.1%, 16/19 = 84.2%, 17.9/18.9 = 94.7%).
- **G25** manuscript-reference-check: flag: Eighteen entries list fewer authors than the registry record. — dismissed: The supplied text shortens every entry to at most three surnames; it is the conversion, not eighteen errors. All 29 DOIs resolve to the titles and first authors given.
- **G26** manuscript-reference-check: flag: The mechanical gate flagged numbers missing from the passages for the Fiji and the maximum-lifespan citations, and a direction mismatch for Hsin and Kenyon. — dismissed: The numbers are the authors' own settings (a plug-in version; the 75th and 90th percentiles), not values borrowed from the sources, and the Hsin and Kenyon sentence could not be settled from the abstract in any case (lis

## failed_command

- **G11** manuscript-peer-review command 7 (exit 1): uv run --script scripts/check_findings.py ~/sources/manuscript-skills/docs/paper/benchmark/A1-fable/reviews/20261210T130038Z-74c4da2c/manuscript-peer-review/findings.merged.json ~ → 
- **G12** manuscript-peer-review command 9 (exit 1): uv run --script scripts/check_findings.py ~/sources/manuscript-skills/docs/paper/benchmark/A1-fable/reviews/20261210T130038Z-74c4da2c/manuscript-peer-review/findings.merged.json ~ → 
- **G13** manuscript-peer-review command 14 (exit 1): uv run --script scripts/check_findings.py ~/sources/manuscript-skills/docs/paper/benchmark/A1-fable/reviews/20261210T130038Z-74c4da2c/manuscript-peer-review/findings.adjudicated.json /home/ → 
- **G21** manuscript-reference-check command 2 (exit 1): uv run --script scripts/support.py ~/sources/manuscript-skills/docs/paper/benchmark/A1-fable/reviews/20261210T130038Z-74c4da2c/manuscript-reference-check/claims.yaml --online --cache-dir /h → wrote ~/sources/manuscript-skills/docs/paper/benchmark/A1-fable/reviews/20261210T130038Z-74c4da2c/manuscript-reference-check/support.md

## repeated_check

- **G17** manuscript-peer-review/check: 3 attempts: check.2.json, check.3.json, check.json
- **G18** manuscript-peer-review/check.adjudicated: 2 attempts: check.adjudicated.2.json, check.adjudicated.json

## log_line

- **G27** run-log.md:22: - The scan counted "18 author lists differ from the registry" as repairs "ready to apply". False alarm for this
- **G28** run-log.md:23: input: the benchmark's paper.md gives every reference as three surnames, year, title, DOI. I dismissed it by hand;
- **G29** run-log.md:27: lifespan percentages by hand (all agree). `guard.py --summary` could compare only 1 of 8 Abstract sentences with a
- **G30** run-log.md:28: body sentence (the Abstract shares almost no words with the Results); the seven others were read by hand.
- **G31** run-log.md:41: repeat each quote inside `detail` by hand.
- **G32** run-log.md:80: - Prior work: `scan.py --references-only --online` on a 6-entry `prior-work.bib` I wrote by hand (1 min). All six
- **G33** run-log.md:90: - Adjudication: `decisions.yaml` by hand (17 groups, 48 per-finding verdicts, 14 narrowed concerns), then
- **G34** run-log.md:97: - Report: Part 1 written by hand (`part1.md`), Part 2 from `items-1.yaml` + `items-2.yaml` through
- **G35** run-log.md:127: instructions in claim-support.md by hand, and ran it with `models.py run claude --model claude-fable-5-2`
- **G36** run-log.md:142: ## Where the plugin made me struggle, worst first
- **G37** run-log.md:149: citations to a referee concern on the same sentence. I had to write a second report attempt by hand and leave
- **G38** run-log.md:154: 4. Smaller: two severity scales in the peer-review stage (`minor` refused by `check_findings.py`); `"none given"`
