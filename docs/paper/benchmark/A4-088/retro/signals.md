# Where the run struggled: the signals (20261212T184211Z-da0bb424)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| stage_time | 5 |
| retried_workspace | 12 |
| dismissed | 2 |
| helper_script | 19 |
| log_line | 1 |

## stage_time

- **G1** manuscript-argument-map: 19.8 minutes, status completed
- **G2** manuscript-integrity-check: 26.1 minutes, status partial
- **G8** manuscript-peer-review: 33.6 minutes, status completed
- **G12** manuscript-reference-check: 25.8 minutes, status partial
- **G16** manuscript-reporting-check: 4.5 minutes, status partial

## retried_workspace

- **G3** manuscript-integrity-check/findings.2.json: built again beside findings.json
- **G4** manuscript-integrity-check/stage-report.2.md: built again beside stage-report.md
- **G5** manuscript-integrity-check/style.2.txt: built again beside style.txt
- **G9** manuscript-peer-review/findings.2.json: built again beside findings.json
- **G10** manuscript-peer-review/stage-report.2.md: built again beside stage-report.md
- **G11** manuscript-peer-review/style.2.txt: built again beside style.txt
- **G13** manuscript-reference-check/findings.2.json: built again beside findings.json
- **G14** manuscript-reference-check/stage-report.2.md: built again beside stage-report.md
- **G15** manuscript-reference-check/style.2.txt: built again beside style.txt
- **G17** manuscript-reporting-check/findings.2.json: built again beside findings.json
- **G18** manuscript-reporting-check/stage-report.2.md: built again beside stage-report.md
- **G19** manuscript-reporting-check/style.2.txt: built again beside style.txt

## dismissed

- **G6** manuscript-integrity-check: flag: The apparent overall total mismatch — dismissed: The opening counts include separate DNA and tissue controls. The unresolved issue is the flow into that total.
- **G7** manuscript-integrity-check: flag: The software screen found repeated stock phrases — dismissed: Counts of phrases cannot establish authorship or invalidate the findings.

## helper_script

- **G20** manuscript-dashboard/join.py: 34 lines in the run folder
- **G21** manuscript-peer-review/condense.py: 47 lines in the run folder
- **G22** manuscript-peer-review/group-records.py: 24 lines in the run folder
- **G23** manuscript-peer-review/judgments.py: 44 lines in the run folder
- **G24** manuscript-peer-review/refine.py: 44 lines in the run folder
- **G25** manuscript-peer-review/weighting.py: 38 lines in the run folder
- **G26** manuscript-reference-check/cited-abstracts.py: 16 lines in the run folder
- **G27** manuscript-reference-check/copy-passages.py: 24 lines in the run folder
- **G28** manuscript-reference-check/read-cited.py: 17 lines in the run folder
- **G29** seat-commands.py: 13 lines in the run folder
- **G30** A4-088-events.jsonl: shell: the agent wrote read-cited.py
- **G31** A4-088-events.jsonl: shell: the agent wrote copy-passages.py
- **G32** A4-088-events.jsonl: shell: the agent wrote cited-abstracts.py
- **G33** A4-088-events.jsonl: shell: the agent wrote seat-commands.py
- **G34** A4-088-events.jsonl: shell: the agent wrote judgments.py
- **G35** A4-088-events.jsonl: shell: the agent wrote weighting.py
- **G36** A4-088-events.jsonl: shell: the agent wrote refine.py
- **G37** A4-088-events.jsonl: shell: the agent wrote condense.py
- **G38** A4-088-events.jsonl: shell: the agent wrote join.py

## log_line

- **G39** run-log.md:171: - 2026-12-12T20:03:05+01:00 Both offline support gates returned 1 for mismatches. Ellipses joined passages too far apart in A11 and A6r20. Recheck adjacent sentences for A11 and the paired-specimen caption for A6r20. A2 polarity is a word-list false alarm about comparable accuracy. A6 uses a count a
