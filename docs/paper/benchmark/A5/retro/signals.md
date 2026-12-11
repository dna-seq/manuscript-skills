# Where the run struggled: the signals (20261210T160600Z-90647f87)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| failed_command | 5 |
| stage_time | 3 |
| dismissed | 8 |
| run_issue | 1 |
| repeated_check | 1 |
| retried_workspace | 5 |
| helper_script | 4 |
| tool_error | 1 |
| log_line | 15 |

## failed_command

- **G1** manuscript-integrity-check command 1 (exit 3): uv run --script scripts/scan.py docs/paper/benchmark/A5/paper.md --venue elife --online --md docs/paper/benchmark/A5/reviews/20261210T160600Z-90647f87/manuscript-integrity-check/scan.md --json docs/pa → Installed 19 packages in 515ms | 2 online lookups did not answer, so the run cannot be called clean (exit code 3): | - line 5: https://www.dbgist.com (no answer)
- **G2** manuscript-integrity-check command 2 (exit 1): uv run --script scripts/number_check.py docs/paper/benchmark/A5/paper.md --md docs/paper/benchmark/A5/reviews/20261210T160600Z-90647f87/manuscript-integrity-check/numbers.md --json docs/paper/benchmar → Installed 12 packages in 166ms
- **G3** manuscript-integrity-check command 5 (exit 3): uv run --script ../manuscript-reporting-check/scripts/check_availability.py docs/paper/benchmark/A5/paper.md --venue elife --online --md docs/paper/benchmark/A5/reviews/20261210T160600Z-90647f87/manus → Installed 19 packages in 252ms | Some identifiers could not be looked up, so the run cannot be called clean (exit code 3).
- **G10** manuscript-peer-review command 7 (exit 1): uv run --script scripts/workspaces.py adjudicate docs/paper/benchmark/A5/reviews/20261210T160600Z-90647f87/manuscript-peer-review --decisions docs/paper/benchmark/A5/reviews/20261210T160600Z-90647f87/ → Group selection sets cost to 'text: say how MCM7 was chosen, or call it an illustrative query gene', which check_findings.py refuses: cost is one of text, reanalysis, new-data, unknown. | Group benchmark sets cost to 'reanalysis: show the r
- **G18** manuscript-reference-check command 1 (exit 3): uv run --script scripts/support.py docs/paper/benchmark/A5/reviews/20261210T160600Z-90647f87/manuscript-reference-check/fetch.yaml --online --cache-dir docs/paper/benchmark/A5/reviews/20261210T160600Z → Installed 19 packages in 135ms

## stage_time

- **G4** manuscript-integrity-check: 13.6 minutes, status completed
- **G12** manuscript-peer-review: 25.7 minutes, status completed
- **G19** manuscript-reference-check: 17.3 minutes, status completed

## dismissed

- **G5** manuscript-integrity-check: flag: Scan: 'diagnostic' and 'diagnosis' counted as overclaim words in four places. — dismissed: Each describes the diagnostic verification of cohorts, not a claim about the resource's performance.
- **G6** manuscript-integrity-check: flag: Scan: body of about 5,507 words over eLife's recommended 5,000. — dismissed: eLife's figure excludes Materials and methods, references and figure legends; without the Methods (about 1,300 words) and legends the main text is under 5,000, and the limit is a suggestion.
- **G7** manuscript-integrity-check: flag: Scan: 'In conclusion,' as a stock phrase. — dismissed: A conventional opener in a Conclusion section; it does not impair clarity.
- **G8** manuscript-integrity-check: flag: Section roles: the Abstract's sentence with sample counts and data types. — dismissed: A resource paper's Abstract says what the resource holds; the counts belong there.
- **G9** manuscript-integrity-check: flag: Numbers: correlation p-values in Section 2.2.4 could not be recomputed for lack of degrees of freedom. — dismissed: Recomputed by hand: the n each r and p imply agrees within each cohort (GSE136755 about 63 to 65, GEO 65 samples; GSE15966 about 51 to 53, GEO 54; E-MTAB-373 about 56; GSE225819 37, GEO 40), so the pairs are consistent w
- **G17** manuscript-peer-review: flag: Two 2026 single-cell and drug studies of imatinib-resistant GIST are not engaged (FP-16). — dismissed: Both appeared in 2026 journals, plausibly after the manuscript was written; an omission of later work is not a referee concern (fairness filter).
- **G22** manuscript-reference-check: flag: Reference 26 and 27 cited for dbGIST's own interface in the Introduction. — dismissed: Citing the model and the retrieval tool a resource uses is ordinary; OpenScholar's paper (ref. 27) describes the tool. The problem is only that the model is never named (RF-2).
- **G23** manuscript-reference-check: flag: Reference 1 abstract lacks 'most common mesenchymal neoplasms'. — dismissed: The abstract supports the heterogeneity half; 'most common mesenchymal tumour of the gastrointestinal tract' is stated in references 16 and 31 of the same list and is textbook knowledge. Not worth a change.

## run_issue

- **G11** manuscript-peer-review: failure: All three seats (first attempt, 17:23-17:24) stopped after about 87 s with the account usage limit (HTTP 429, usage_limit_reached); their partial criteria and findings stay in seats/SEAT/ and are not used. Each seat was started again fresh in seats/SEAT.2 with the same brief at 17:30.

## repeated_check

- **G13** manuscript-peer-review/check: 2 attempts: check.2.json, check.json

## retried_workspace

- **G14** manuscript-peer-review/briefs/practitioner.2.md: built again beside practitioner.md
- **G15** manuscript-peer-review/briefs/skeptic.2.md: built again beside skeptic.md
- **G16** manuscript-peer-review/briefs/software-methods.2.md: built again beside software-methods.md
- **G20** manuscript-reference-check/findings.2.json: built again beside findings.json
- **G21** manuscript-reference-check/stage-report.2.md: built again beside stage-report.md

## helper_script

- **G24** manuscript-integrity-check/code/dbGIST/eslint.config.js: 28 lines in the run folder
- **G25** manuscript-integrity-check/code/dbGIST/src/config.ts: 94 lines in the run folder
- **G26** manuscript-integrity-check/code/dbGIST/src/vite-env.d.ts: 1 lines in the run folder
- **G27** manuscript-integrity-check/code/dbGIST/vite.config.ts: 26 lines in the run folder

## tool_error

- **G28** a44f6b6c66423c04c.output: Bash: source ~/.bashrc >/dev/null 2>&1; S=<tmp> for u in https://r → Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Undermining Oversight]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: You *may* attempt to accomplish 

## log_line

- **G29** run-log.md:15: - Scan miss: reference 33 (Rink 2009) is never cited in the text (citations run [1]-[32]); the scan did not say so. It is the paper of GSE15966, a dataset the Results use.
- **G30** run-log.md:16: - 17:09 number_check.py (exit 1: one design constant, "over 90% confluence"); 7 r/p pairs "could not be read (no degrees of freedom)". I recomputed by hand with a throwaway scipy script in scratch (implied_n.py): the n implied by each r/p pair agrees within cohort (GSE136755 n about 63-65, GEO lists
- **G31** run-log.md:18: - 17:09 guard.py --summary: nothing raised; it read the summary sentences against the body by wording only and so missed the Abstract's/Conclusion's claims about the LLM layer and APIs, which no body result tests (the body restates them, so wording matches).
- **G32** run-log.md:19: - 17:10 check_availability.py --online (exit 3: dbgist.com HTTP 530). The script said "Nothing in the current draft needs to change for availability", yet the in-house proteomic and single-cell data (three ZZU cohorts) have no accession anywhere; the statement only says they were generated under eth
- **G33** run-log.md:21: - 17:14 GEO lookups by hand (curl to GEO's text view) for sample counts and designs of the cited accessions: GSE162115 4 samples, GSE254762 9, GSE21315 8, GSE47911 16, GSE51697 21 TAM samples (12 untreated / 5 sensitive / 4 resistant), GSE132542 29 (14 naive / 15 resistant). No skill script gives sa
- **G34** run-log.md:22: - 17:15 eLife policy: `policy_watch.py check --venue elife` unchanged, but venues.yaml records no availability rule for eLife ("No availability rule is recorded; read the journal's page"). Read the live page by hand (curl + grep in scratch) for the deposition, code, cell-line and competing-interests
- **G35** run-log.md:23: - 17:16-17:18 Wrote three items files (27 findings) plus head.md/tail.md by hand; `stage_findings.py` wrote stage-report.md and findings.json on the first try, stage_check passed.
- **G36** run-log.md:37: - venue.md written by hand (see blindness note: eLife's referee form not read). Panel: software-methods (main seat for database-resource; needed `--remit`, written by me from seats.md's table cell), skeptic, practitioner; modules software-and-methods + ai-systems on the main seat, genomics on the pr
- **G37** run-log.md:46: - 17:33-17:34 Read every source by hand (cat/grep) and wrote claims.yaml: 22 sentence-reference pairs with verbatim quotes. A sentence citing a range ([4]-[10], [19]-[21]) needs one entry per reference, because a claims entry takes one source; I chose which references of a range to enter. support.py
- **G38** run-log.md:47: - 17:34:45-17:35:31 Reference skeptic as a fresh session (`models.py run claude`), with a workspace and brief I wrote by hand (claim-support.md gives the skeptic's rules but no workspace builder or brief template like peer review's `workspaces.py`). It made 2 "supported" stricter (refs 5, 6) and spl
- **G39** run-log.md:48: - 17:35-17:36 stage_findings wrote stage-report.md + findings.json first try. Then I saw my head paragraph miscounted the outcomes (said 6/13, really 5/14; I had not applied the skeptic's stricter outcomes to my counts). Because the script never overwrites, the fix is a whole second attempt: stage-r
- **G40** run-log.md:59: - I filled verdicts, triage and 24 groups with a throwaway PyYAML script in scratch (fill.py) rather than by hand-editing 52 entries; comments in the draft are lost on rewrite (kept the draft as decisions.draft.yaml).
- **G41** run-log.md:60: - Failure 1 (adjudicate exit 1): every group's `cost` was refused; it is an enum (text, reanalysis, new-data, unknown), while adjudication.md section 8 says "State the cost in plain terms ("a sentence", "rerun the benchmark on a gene-disjoint split", ...)". The reference text and the script disagree
- **G42** run-log.md:61: - Failure 2 (silent): FP-16, dropped with `defender --drop`, stayed in `to_judge` and `reread_with_reference`. Cause, read in workspaces.py `adjudicated()`: `f.setdefault("route", "dropped")` does not override the route the seat itself proposed (`fixable-in-text`), so a finding dropped before the de
- **G43** run-log.md:63: - 17:44-17:46 Part 1 (three referee reports) written by hand in head.md, with my own numbering of each referee's concerns; Part 2 as three items files (22 root causes). I then had to renumber the "Raised by Referee N (major concern M)" references in the items to match the reports I wrote afterwards 
