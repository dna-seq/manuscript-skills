# Where the run struggled: the signals (20261210T172741Z-91b53887)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| failed_command | 7 |
| stage_time | 3 |
| retried_workspace | 3 |
| dismissed | 7 |
| helper_script | 1 |
| tool_error | 1 |
| log_line | 13 |

## failed_command

- **G1** manuscript-integrity-check command 1 (exit 1): uv run --script scripts/number_check.py docs/paper/benchmark/B1/paper.md --md docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-integrity-check/numbers.md --json docs/paper/benchmar → Installed 12 packages in 211ms
- **G2** manuscript-integrity-check command 2 (exit 3): uv run --script scripts/scan.py docs/paper/benchmark/B1/paper.md --venue wiley --online --md docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-integrity-check/scan.md --json docs/pa → Installed 19 packages in 154ms | 1 online lookup did not answer, so the run cannot be called clean (exit code 3): | - line 392: https://data.pobal.ie/portal/apps/experiencebuilder/experience/?id=3b0acba7eb694ffa85340a60f81d516c (unknown: no
- **G3** manuscript-integrity-check command 3 (exit 1): uv run --script ../manuscript-prose-edit/scripts/guard.py docs/paper/benchmark/B1/paper.md --summary → Installed 13 packages in 148ms
- **G4** manuscript-integrity-check command 6 (exit 3): uv run --script scripts/support.py docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-integrity-check/claim-support/claims.yaml --online --cache-dir docs/paper/benchmark/B1/reviews/2 → # Sources read for the claims | - **doi:10.3325/cmj.2019.60.141** (R1): no text. Europe PMC did not answer, so no open-access text was found. | - **doi:10.1136/bmj.310.6980.633** (R2): no text. Europe PMC did not answer, so no open-access t
- **G5** manuscript-integrity-check command 7 (exit 3): uv run --script scripts/support.py docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-integrity-check/claim-support/claims.yaml --online --cache-dir docs/paper/benchmark/B1/reviews/2 → nger --source-budget. Free pages: https://europepmc.org/article/PMC/PMC6509633. | - **pmcid:PMC2549010** (R2): no text. Reading this source took more than its 60 seconds, so it was left; run the fetch again (texts already read are kept) or 
- **G6** manuscript-integrity-check command 8 (exit 1): uv run --script scripts/support.py docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-integrity-check/claim-support/claims.yaml --cache-dir docs/paper/benchmark/B1/reviews/20261210T1 → wrote docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-integrity-check/claim-support/support.md
- **G15** manuscript-peer-review command 4 (exit 1): uv run --script scripts/check_findings.py docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-peer-review/findings.merged.json docs/paper/benchmark/B1/paper.md --criteria evidence-sta → Installed 18 packages in 221ms | SK-17: Bishop DVM. Test for Reception of Grammar, 2nd ed. Pearson, 2003 (no identifier): unverified, no identifier

## stage_time

- **G7** manuscript-integrity-check: 18.4 minutes, status completed
- **G16** manuscript-peer-review: 15.2 minutes, status completed
- **G17** manuscript-reporting-check: 12.7 minutes, status completed

## retried_workspace

- **G8** manuscript-integrity-check/findings.2.json: built again beside findings.json
- **G18** manuscript-reporting-check/findings.2.json: built again beside findings.json
- **G19** manuscript-reporting-check/stage-report.2.md: built again beside stage-report.md

## dismissed

- **G9** manuscript-integrity-check: flag: Section roles: census percentages in the Participants paragraph read as a result in Methods. — dismissed: They are the sampling targets the stratification aimed at, which belong in Methods.
- **G10** manuscript-integrity-check: flag: Mechanical scan: about 36 DOIs 'do not resolve'. — dismissed: In this copy each DOI is followed by its PubMed ID and PMCID with no separator ("10.3325/cmj.2019.60.141.31044585 PMC6509633"); the DOIs themselves resolve. Only Etchell et al.'s DOI is wrong (IC-16).
- **G11** manuscript-integrity-check: flag: Mechanical scan: citations [1951] ... [2024] missing from the list, and references 1-84 never cited. — dismissed: The paper cites by author and year with the year in brackets; the scan read the years as reference numbers.
- **G12** manuscript-integrity-check: flag: Mechanical scan: 'novel' and 'paradigm' as words that claim too much; stock phrases. — dismissed: 'Truth value judgement paradigm' is the field's term; 'novel' describes a new test and is left to the authors. The priority claim is IC-18.
- **G13** manuscript-integrity-check: flag: Numbers check: the one-week retest interval as a design constant with no reason. — dismissed: A retest interval is a design choice that needs no citation; whether one week allows practice effects is part of IC-4.
- **G14** manuscript-integrity-check: flag: Table 3: family means against their sentence-type means, and variance against SD squared. — dismissed: Recomputed and consistent: (90.4 + 87.7 + 82.4) / 3 = 86.8, (83.9 + 83.0 + 81.5 + 67.5) / 4 = 79.0, (82.6 + 78.2 + 71.8 + 70.6) / 4 = 75.8, all 11 types 80.0; every variance equals its SD squared within rounding. Table 1
- **G20** manuscript-reporting-check: flag: STARD 2015 and STARD-AI as candidate guidelines. — dismissed: The study estimates no diagnostic accuracy against a reference standard.

## helper_script

- **G21** manuscript-integrity-check/recompute.py: 69 lines in the run folder

## tool_error

- **G22** a0c3304698bc56604.output: Read: ~/sources/manuscript-skills/.worktrees/bench-B1/docs/paper/benchmark/B1/reviews/20261210T172741Z-91b53887/manuscript-integrity-check/scan.md → File content (35992 tokens) exceeds maximum allowed tokens (25000). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file. Even with allow_large, this is more

## log_line

- **G23** run-log.md:10: - 18:30 Step 3 number_check.py: exit 1, but it could not parse any of the 9 test statistics: the paper writes F(2 1728) with a space and no comma, and r with p but no df. It also did not catch that the test-retest n is 122 in Methods/Table 1 and 129 in Results (13+14+14+15+48+25), nor TROG n 131 vs 
- **G24** run-log.md:11: - ~18:31 guard.py --summary: lists only "the first study" and generic "In this study" scope omissions; missed the real overclaim (Abstract/Conclusion state the SES gap closes at 7 years from an age x SES interaction with p=0.066). Found that by reading.
- **G25** run-log.md:16: - ~18:31 reporting-check begun (runs.py begin). guidelines.py select --design observational-human -> STROBE applies; STARD a candidate (does not apply: no diagnostic accuracy). The catalogue has no psychometric/test-development guideline (COSMIN, GRRAS), which is what this paper's reliability/validi
- **G26** run-log.md:17: - ~18:31 guidelines.py items strobe: wrote an empty 34-row table to fill by hand.
- **G27** run-log.md:18: - ~18:31 check_availability.py --online --venue wiley: exit 0; only "no availability statement" filed as end-stage. It does not see that a paper offering "a reference dataset" for clinicians (Conclusion) publishes no norms or data: I raise that by hand as a current point. It did not look at the elev
- **G28** run-log.md:19: - ~18:31 peer review begun. venue.md written by hand (journal facts unavailable, 403). Did NOT write facts into venues.yaml (venues.py where points at the plugin's shipped catalogue under skills/, and the brief says to work only in the benchmark folder): skipped, logged.
- **G29** run-log.md:24: - 18:28-18:32:43 scan.py --online ran 4 min 43 s, exit 3 (a lookup unanswered: the Pobal URL). scan.md is 122 KB; the Read tool refused it (36k tokens) and sed of the first 62 lines was itself persisted as "output too large": read it in cut -c1-300 slices.
- **G30** run-log.md:30: - 18:36 support.py fetch: Europe PMC "did not answer" for 4 sources at default budget, then "took more than its 60 seconds" on retry with pmcid ids, although plain curl through the proxy fetched PMC6509633 full text in <20 s (and Europe PMC returned 500 for PMC2549010 full text). Workaround: fetched
- **G31** run-log.md:31: - 18:37 workspaces.py merge: 56 findings, no prefix problems. check_findings.py --resolve-prior: 55 pass, SK-19 refused (read "prior studies" as a novelty claim); set external_claim:false on it with jq as the message suggested. All 21 criteria led to a finding.
- **G32** run-log.md:35: - 18:41 reporting: filled the STROBE table by hand (strobe-audit.filled.md, 34 rows). Items file of 10 findings. First write refused RP-8: its quote (a broken URL, "https://youtu.be/yd4iw http://5beHCc") counts as two words, under the three-word minimum; switched to a sentence quote. Then I noticed 
- **G33** run-log.md:37: - 18:43 workspaces.py adjudicate --draft-decisions: 303-line decisions.yaml with blank verdict/triage for all 56 findings (defence: 41 not answered, 15 partly answered, 0 answered, 0 premise not supported). Filled it with an awk pass (all confirmed; partly answered ones keep the defender's open part
- **G34** run-log.md:38: - 18:44 Part 1 (opening + three referee reports) written by hand from the seats' reports and findings; Part 2 via stage_findings.py from two items files (18 PR items, 12 decisions with two options each): written on the first try. Smell check: 3 negative parallelisms, left.
- **G35** run-log.md:39: - 18:45 stage_check --handoffs: PR-8 handed to manuscript-integrity-check (already finished) was "not answered". Had to add an `answers` list by hand with jq as integrity findings.2.json (stage_findings.py has no way to write `answers`), then re-run finish on the integrity stage. Then every hand-off
