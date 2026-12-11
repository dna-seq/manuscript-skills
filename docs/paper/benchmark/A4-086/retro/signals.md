# Where the run struggled: the signals (20261211T221604Z-b366b6b5)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| stage_time | 3 |
| dismissed | 2 |
| retried_workspace | 5 |
| helper_script | 1 |
| log_line | 1 |

## stage_time

- **G1** manuscript-argument-map: 6.8 minutes, status completed
- **G2** manuscript-integrity-check: 7.2 minutes, status partial
- **G5** manuscript-peer-review: 11.9 minutes, status completed

## dismissed

- **G3** manuscript-integrity-check: flag: The headline count differs from the total library count — dismissed: The Introduction distinguishes 2,166 study samples plus 90 DNA and 100 tissue controls, which sum to 2,356. The unresolved issue is the earlier exclusion flow.
- **G4** manuscript-integrity-check: flag: Material available only on request — dismissed: Methods explicitly name the European Genome-phenome Archive. Controlled access can be appropriate.

## retried_workspace

- **G6** manuscript-peer-review/adjudication.2.log: built again beside adjudication.log
- **G7** manuscript-peer-review/decisions.1.yaml: built again beside decisions.yaml
- **G8** manuscript-peer-review/final-check.2.json: built again beside final-check.json
- **G9** manuscript-peer-review/final-check.2.log: built again beside final-check.log
- **G10** manuscript-peer-review/final-check.2.md: built again beside final-check.md

## helper_script

- **G11** manuscript-peer-review/link-decisions.py: 25 lines in the run folder

## log_line

- **G12** run-log.md:31: number_check exit 1 for constants and counts, availability exit 1 for protected data requested through authors (false alarm, EGA specified). Early cat designs.txt raced its writer, read once complete. nl | head broken pipe and long display cutoffs, read missing passages in slices. Checked guidelines
