# Where the run struggled: the signals (20261211T215944Z-e562b76d)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| stage_time | 5 |
| retried_workspace | 3 |
| dismissed | 2 |
| helper_script | 3 |
| log_line | 2 |

## stage_time

- **G1** manuscript-argument-map: 7.3 minutes, status completed
- **G2** manuscript-integrity-check: 7.2 minutes, status partial
- **G6** manuscript-peer-review: 12.8 minutes, status completed
- **G7** manuscript-reference-check: 3.1 minutes, status partial
- **G9** manuscript-reporting-check: 4.0 minutes, status partial

## retried_workspace

- **G3** manuscript-integrity-check/findings.2.json: built again beside findings.json
- **G8** manuscript-reference-check/findings.2.json: built again beside findings.json
- **G10** manuscript-reporting-check/findings.2.json: built again beside findings.json

## dismissed

- **G4** manuscript-integrity-check: flag: The peak gain rounds consistently — dismissed: 38.1% rounds to 38%. The Abstract and Results agree at that precision.
- **G5** manuscript-integrity-check: flag: Possible missing AI disclosure — dismissed: Use of AI tools describes both language and implementation assistance.

## helper_script

- **G11** manuscript-peer-review/decide.py: 34 lines in the run folder
- **G12** manuscript-peer-review/filter/sitecustomize.py: 12 lines in the run folder
- **G13** manuscript-reference-check/filter/sitecustomize.py: 7 lines in the run folder

## log_line

- **G14** run-log.md:27: 2026-12-11T23:00:58+01:00 models check gpt-6 failed: generic family name unsupported on ChatGPT. Use configured CLI default for the actual host model. Guard and numbers exit 1 for superlative and constants, availability 1 missing dataset route. sample_claims saw only [0, 1] intensity range, missed d
- **G15** run-log.md:97: 2026-12-11T23:12:33+01:00 Map session 385.4 s. argmap check 251 nodes, 290 links, 18 roots, 74 flags. findings 54, stage_check pass. Style flags are node name versatile. Preserve generated record and prepend explicit reading guide. AM-48 parser false alarm, AM-49 unit equivalence unknown.
