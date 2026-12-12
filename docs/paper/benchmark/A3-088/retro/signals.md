# Where the run struggled: the signals (20261212T180402Z-e42955dd)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| stage_time | 5 |
| dismissed | 2 |
| retried_workspace | 2 |
| helper_script | 13 |
| busy | 1 |
| tool_error | 1 |
| log_line | 2 |

## stage_time

- **G1** manuscript-argument-map: 19.7 minutes, status completed
- **G2** manuscript-integrity-check: 34.8 minutes, status partial
- **G5** manuscript-peer-review: 33.3 minutes, status completed
- **G8** manuscript-reference-check: 34.0 minutes, status partial
- **G9** manuscript-reporting-check: 6.9 minutes, status partial

## dismissed

- **G3** manuscript-integrity-check: flag: The reported 38% and 38.1% could appear inconsistent — dismissed: The latter rounds to the former. On Parhyale both leading means are reported as 0.443, which supports a tie to three decimals. The 0.324 Cellpose score is lower. The four named datasets agree with the dataset count.
- **G4** manuscript-integrity-check: flag: The automatic scan interpreted some citation numbers as current quantities — dismissed: The bracketed values in Design choices and Core Architecture identify sources. They do not measure a changing resource.

## retried_workspace

- **G6** manuscript-peer-review/inventory.2.json: built again beside inventory.json
- **G7** manuscript-peer-review/merges.2.json: built again beside merges.json

## helper_script

- **G10** manuscript-integrity-check/code-audit.py: 14 lines in the run folder
- **G11** manuscript-peer-review/blind/sitecustomize.py: 19 lines in the run folder
- **G12** manuscript-peer-review/technical-examples.py: 25 lines in the run folder
- **G13** manuscript-peer-review/verdict-record.py: 54 lines in the run folder
- **G14** manuscript-reference-check/blind/sitecustomize.py: 19 lines in the run folder
- **G15** manuscript-reference-check/doi-text.py: 29 lines in the run folder
- **G16** manuscript-reference-check/read-claims.py: 18 lines in the run folder
- **G17** A3-088-events.jsonl: shell: the agent wrote sitecustomize.py
- **G18** A3-088-events.jsonl: shell: the agent wrote doi-text.py
- **G19** A3-088-events.jsonl: shell: the agent wrote read-claims.py
- **G20** A3-088-events.jsonl: shell: the agent wrote code-audit.py
- **G21** A3-088-events.jsonl: shell: the agent wrote sitecustomize.py
- **G22** A3-088-events.jsonl: shell: the agent wrote technical-examples.py

## busy

- **G23** A3-088-events.jsonl: command: S=~/.codex/plugins/cache/manuscript-skills/manuscript-skills/0.88.0/skills; I=$S/manuscript-integrity-check; R=$I/references; P=$S/manuscript-peer-re → 195:            typer.echo(f"Run is busy: {self.run}. Another writer held it for {LOCK_WAIT} s; retry once it finishes. "

## tool_error

- **G24** A3-088-events.jsonl: command (exit 1): … PYdate; tail -c 230 "'$a/reader/seat-run.stdout.txt; recordstep "Mapper item_5 Python import yaml failed inside a multi-part command that exited 0 (PyYAML mis → PYdate; tail -c 230 $a/reader/seat-run.stdout.txt; recordstep "Mapper item_5 Python import yaml failed inside a multi-part command that exited 0 (PyYAML missing to child). Mapper validated by standard-library code. Item_26 failed for undefi

## log_line

- **G25** run-log.md:57: - 2026-12-12T19:08:35+01:00 — support.py exit 1 for A22 polarity (not only ... but also), inspected as possible false alarm. Four other passages located. 38 unavailable or too little text. No external full text. No policy_watch live call allowed. Terminal output clipping addressed with shorter reads
- **G26** run-log.md:220: - 2026-12-12T19:39:43+01:00 — Collect succeeded but missed AM-11 despite sharing the Parhyale priority passage. collect.py fold_argument_map excludes any destination that already includes the map among its skills. PR-22 had already absorbed AM-19. Explicitly merge AM-11 as well, keep prior files, co
