# Where the run struggled: the signals (20261210T125427Z-d1a5a5a7)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| interrupted | 1 |
| failed_command | 3 |
| run_issue | 9 |
| stage_time | 2 |
| dismissed | 3 |
| retried_workspace | 6 |
| helper_script | 2 |

## interrupted

- **G1** manuscript-integrity-check command 1: nice -n 15 uv run --script ~/.codex/plugins/cache/manuscript-skills/manuscript-skills/0.79.0/skills/manuscript-integrity-check/scripts/scan.py paper.md --venue elife --online --md reviews/20261210T125

## failed_command

- **G2** manuscript-integrity-check command 2 (exit 1): nice -n 15 uv run --script reviews/20261210T125427Z-d1a5a5a7/manuscript-integrity-check/blind-reference.py ~/.codex/plugins/cache/manuscript-skills/manuscript-skills/0.79.0/skills/manuscript-integrity → Installed 19 packages in 220ms | File "reviews/20261210T125427Z-d1a5a5a7/manuscript-integrity-check/blind-reference.py", line 6 | """Run an installed reference checker under a metadata and cited-source host allowlist."""
- **G3** manuscript-integrity-check command 3 (exit 3): nice -n 15 uv run --script reviews/20261210T125427Z-d1a5a5a7/manuscript-integrity-check/blind-reference.py ~/.codex/plugins/cache/manuscript-skills/manuscript-skills/0.79.0/skills/manuscript-integrity → 5 online lookups did not answer, so the run cannot be called clean (exit code 3).
- **G4** manuscript-integrity-check command 4 (exit 3): nice -n 15 uv run --script reviews/20261210T125427Z-d1a5a5a7/manuscript-integrity-check/blind-reference.py ~/.codex/plugins/cache/manuscript-skills/manuscript-skills/0.79.0/skills/manuscript-reference → Blind scope omitted request to www.biorxiv.org

## run_issue

- **G5** manuscript-integrity-check: interrupted_attempt: Prior command attempt 1 has no completion record; its original exit status is unknown.
- **G6** manuscript-integrity-check: interrupted_attempt: Recovered an unregistered command log: manuscript-integrity-check/commands/0001.stderr.txt; original exit status is unknown.
- **G7** manuscript-integrity-check: interrupted_attempt: Recovered an unregistered command log: manuscript-integrity-check/commands/0001.stdout.txt; original exit status is unknown.
- **G8** manuscript-integrity-check: setup: The benchmark archive, supplements and image/table bodies were unavailable locally. Live venue and link checks were outside the blind scope, and registry or full-text access did not settle every cited source.
- **G13** manuscript-peer-review: not_independent: software-methods: read by one agent in turn, not independent; its agreement with other seats is not corroboration.
- **G14** manuscript-peer-review: not_independent: skeptic: read by one agent in turn, not independent; its agreement with other seats is not corroboration.
- **G15** manuscript-peer-review: not_independent: practitioner: read by one agent in turn, not independent; its agreement with other seats is not corroboration.
- **G16** manuscript-peer-review: not_independent: defender: read by one agent in turn, not independent; its agreement with other seats is not corroboration.
- **G17** manuscript-peer-review: setup: Fresh Codex referee and defender sessions failed on startup because the CLI needs writable runtime state. One agent used the generated briefs in order. Separate sessions require a host on which the plugin-launched CLI can initialize.

## stage_time

- **G9** manuscript-integrity-check: 16.2 minutes, status partial
- **G18** manuscript-peer-review: 9.9 minutes, status partial

## dismissed

- **G10** manuscript-integrity-check: flag: Detector vocabulary counts — dismissed: Corpus-frequency signals do not establish authorship or a scientific problem. Specific overstated sentences were examined on their merits.
- **G11** manuscript-integrity-check: flag: Core Architecture current-number warning — dismissed: The flagged paragraph describes a literature impression and a divisibility constraint, not a time-sensitive statistic.
- **G12** manuscript-integrity-check: flag: Competing-interests declaration as a present blocker — dismissed: The scan supplies a generic rule. The current venue-specific requirement and complete upload package were outside this audit.

## retried_workspace

- **G19** manuscript-peer-review/briefs/defender.2.md: built again beside defender.md
- **G20** manuscript-peer-review/briefs/practitioner.2.md: built again beside practitioner.md
- **G21** manuscript-peer-review/briefs/skeptic.2.md: built again beside skeptic.md
- **G22** manuscript-peer-review/briefs/software-methods.2.md: built again beside software-methods.md
- **G23** manuscript-peer-review/defence-ids.2.json: built again beside defence-ids.json
- **G24** manuscript-peer-review/defender.2: built again beside defender

## helper_script

- **G25** manuscript-integrity-check/blind-reference.py: 31 lines in the run folder
- **G26** manuscript-integrity-check/registry-crosscheck.py: 50 lines in the run folder
