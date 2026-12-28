# Where the run struggled: the signals (20261228T092430Z-4a4a3a13)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| stage_time | 5 |
| attempts_by_design | 3 |
| dismissed | 4 |
| retried_workspace | 1 |
| helper_script | 20 |
| tool_error | 3 |
| log_line | 2 |

## stage_time

- **stage-time-2b3fe7** manuscript-argument-map: 20.1 minutes, status completed
- **stage-time-d58b49** manuscript-integrity-check: 15.1 minutes, status partial
- **stage-time-b16b83** manuscript-peer-review: 34.4 minutes, status completed
- **stage-time-5170d9** manuscript-reference-check: 13.4 minutes, status partial
- **stage-time-1f3b3f** manuscript-reporting-check: 8.4 minutes, status partial

## attempts_by_design

- **attempts-by-design-3e11d5** manuscript-integrity-check: 5 numbered attempts with an edit, answer or command recorded since the one before: findings.2.json, stage-check.2.log, stage-check.3.log, stage-report.2.md, style.2.log
- **attempts-by-design-5f9314** manuscript-peer-review: 4 numbered attempts with an edit, answer or command recorded since the one before: findings.2.json, stage-check.2.log, stage-report.2.md, style.2.log
- **attempts-by-design-5c10e0** manuscript-reporting-check: 2 numbered attempts with an edit, answer or command recorded since the one before: finish.2.log, stage-check.2.log

## dismissed

- **dismissed-a8be1e** manuscript-integrity-check: guard.py: The abstract’s inverse correlation allegedly omits the setting — dismissed: The sentence explicitly distinguishes donor blood and the resulting cybrids. The inference in Results needs qualification.
- **dismissed-0d02e8** manuscript-integrity-check: guard.py: The body allegedly lacks the mouse result — dismissed: The Introduction cites the mouse experiment. Its stage and scope are addressed in the reference review.
- **dismissed-1c3026** manuscript-reference-check: support.py: Two automated direction warnings — dismissed: Similar outcomes in mice refer to impaired elongation. Controversy about endurance associations says nothing about the direction of oxygen radical production. Neither warning establishes an opposite result.
- **dismissed-42a08b** manuscript-reporting-check: check_availability.py: The automatic check suggested there was no source for the curves — dismissed: Table S1 is named for the input values. The actual table and any fitted values were unavailable.

## retried_workspace

- **retried-workspace-2a098b** manuscript-peer-review/render.1.log: built again beside render.log, nothing recorded between

## helper_script

- **helper-script-9a89f0** manuscript-integrity-check/arithmetic.py: 20 lines in the run folder
- **helper-script-dff2a8** manuscript-peer-review/adjudication/merge-plan.py: 14 lines in the run folder
- **helper-script-2951a7** manuscript-peer-review/apply-decisions.py: 42 lines in the run folder
- **helper-script-2cc092** manuscript-peer-review/carriers.py: 26 lines in the run folder
- **helper-script-2fdec5** manuscript-peer-review/proof.py: 19 lines in the run folder
- **helper-script-f7cc5c** manuscript-peer-review/ready.py: 18 lines in the run folder
- **helper-script-b25d2b** manuscript-peer-review/topic-records.py: 21 lines in the run folder
- **helper-script-fe7dba** manuscript-reference-check/doi-metadata.py: 20 lines in the run folder
- **helper-script-e7b293** manuscript-reference-check/other-dois.py: 20 lines in the run folder
- **helper-script-2da326** manuscript-reference-check/priority-set.py: 16 lines in the run folder
- **helper-script-8d8833** manuscript-reference-check/rate.py: 18 lines in the run folder
- **helper-script-8ce907** manuscript-reporting-check/audit.py: 20 lines in the run folder
- **helper-script-c3368c** A7-mtdna-telomere-events.jsonl: shell: the agent wrote doi-metadata.py
- **helper-script-d25d41** A7-mtdna-telomere-events.jsonl: shell: the agent wrote other-dois.py
- **helper-script-4e9a09** A7-mtdna-telomere-events.jsonl: shell: the agent wrote arithmetic.py
- **helper-script-d973d5** A7-mtdna-telomere-events.jsonl: shell: the agent wrote audit.py
- **helper-script-9a790d** A7-mtdna-telomere-events.jsonl: shell: the agent wrote topic-records.py
- **helper-script-a5474b** A7-mtdna-telomere-events.jsonl: shell: the agent wrote ready.py
- **helper-script-82e563** A7-mtdna-telomere-events.jsonl: shell: the agent wrote apply-decisions.py
- **helper-script-e0cee3** A7-mtdna-telomere-events.jsonl: shell: the agent wrote merge-plan.py

## tool_error

- **tool-error-ce3cee** A7-mtdna-telomere-events.jsonl: command (exit 1): … renderStage "$ic" && checkStage "$ic" "" → | Sentences | 122 | | | Average sentence length, in words | 14.2 | | findings.json meets the stage-findings contract.
- **tool-error-08fc07** A7-mtdna-telomere-events.jsonl: command (exit 1): … date; tail -22 run-log.md; ls "$M"; head -20 "$M/map-check.log" → mapper-build.log | mapper.log | head: cannot open '<data>/manuscript-bench/A7-mtdna-telomere/reviews/20261228T092430Z-4a4a3a13/manuscript-argument-map/map-check.log' for reading: No such file or directory
- **tool-error-0ddec3** A7-mtdna-telomere-events.jsonl: command (exit 1): … reviewDecide final --decisions \""'$W/decisions.yaml" --items "$W/items.yaml" --replace && checkPanel findings.adjudicated checked --adjudicated && renderStag → ] | check_findings: passed: 58 of 58 findings pass. Written: checked.md, checked.json. | finding PR-13: its quote has fewer than three words; quote enough to find the passage once

## log_line

- **log-line-b4baa0** run-log.md:29: 10:26:15 guard.py --summary and number_check.py exit 1 listed candidates. Numbers missed seven/eight and could not test the printed p. Section roles missed FCCP result and classed first Results subsection as back matter. head claims-all.yaml read too early while sample_claims.py was running, retried
- **log-line-39d339** run-log.md:85: 10:37:23 scan.py returned 0 after 11m40s including startup. Read scan.json and scan.references.md. 60/61 auto-resolved. Crossref record matched the full angle-bracket DOI in entry 59 that the parser missed. Used runs.py words count over scanner estimate. No body limit violation. Generic code require
