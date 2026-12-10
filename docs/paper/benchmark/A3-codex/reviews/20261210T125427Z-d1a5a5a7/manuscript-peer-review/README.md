# manuscript-peer-review

Status: **partial**. All three reports and the defence passed validation under the documented sequential fallback. Fresh sessions failed, figures/tables and supplement were unavailable, and the live reviewer form was outside the blind scope.

Review mode: full.

- check: [commands/0001.stdout.txt](commands/0001.stdout.txt)
- check: [commands/0001.stderr.txt](commands/0001.stderr.txt)
- check: [commands/0002.stdout.txt](commands/0002.stdout.txt)
- check: [commands/0002.stderr.txt](commands/0002.stderr.txt)
- check: [commands/0003.stdout.txt](commands/0003.stdout.txt)
- check: [commands/0003.stderr.txt](commands/0003.stderr.txt)
- referee: [seats/software-methods.2/findings.json](seats/software-methods.2/findings.json) — seat: software-methods (one agent in turn, not independent)
- check: [seats/software-methods.2/criteria.md](seats/software-methods.2/criteria.md)
- brief: [briefs/software-methods.2.md](briefs/software-methods.2.md) — seat: software-methods
- brief: [briefs/software-methods.md](briefs/software-methods.md) — seat: software-methods
- failure: [seats/software-methods/seat-run.json](seats/software-methods/seat-run.json)
- failure: [seats/software-methods/seat-run.stderr.txt](seats/software-methods/seat-run.stderr.txt)
- failure: [seats/software-methods.2/seat-run.json](seats/software-methods.2/seat-run.json)
- failure: [seats/software-methods.2/seat-run.stderr.txt](seats/software-methods.2/seat-run.stderr.txt)
- referee: [seats/skeptic.2/findings.json](seats/skeptic.2/findings.json) — seat: skeptic (one agent in turn, not independent)
- check: [seats/skeptic.2/criteria.md](seats/skeptic.2/criteria.md)
- brief: [briefs/skeptic.2.md](briefs/skeptic.2.md) — seat: skeptic
- brief: [briefs/skeptic.md](briefs/skeptic.md) — seat: skeptic
- failure: [seats/skeptic/seat-run.json](seats/skeptic/seat-run.json)
- failure: [seats/skeptic/seat-run.stderr.txt](seats/skeptic/seat-run.stderr.txt)
- failure: [seats/skeptic.2/seat-run.json](seats/skeptic.2/seat-run.json)
- failure: [seats/skeptic.2/seat-run.stderr.txt](seats/skeptic.2/seat-run.stderr.txt)
- referee: [seats/practitioner.2/findings.json](seats/practitioner.2/findings.json) — seat: practitioner (one agent in turn, not independent)
- check: [seats/practitioner.2/criteria.md](seats/practitioner.2/criteria.md)
- brief: [briefs/practitioner.2.md](briefs/practitioner.2.md) — seat: practitioner
- brief: [briefs/practitioner.md](briefs/practitioner.md) — seat: practitioner
- failure: [seats/practitioner/seat-run.json](seats/practitioner/seat-run.json)
- failure: [seats/practitioner/seat-run.stderr.txt](seats/practitioner/seat-run.stderr.txt)
- failure: [seats/practitioner.2/seat-run.json](seats/practitioner.2/seat-run.json)
- failure: [seats/practitioner.2/seat-run.stderr.txt](seats/practitioner.2/seat-run.stderr.txt)
- defence: [defender.2/defence.json](defender.2/defence.json) — seat: defender (one agent in turn, not independent)
- brief: [briefs/defender.md](briefs/defender.md) — seat: defender
- failure: [defender/seat-run.json](defender/seat-run.json)
- failure: [defender/seat-run.stderr.txt](defender/seat-run.stderr.txt)
- brief: [briefs/defender.2.md](briefs/defender.2.md) — seat: defender
- failure: [defender.2/seat-run.json](defender.2/seat-run.json)
- failure: [defender.2/seat-run.stderr.txt](defender.2/seat-run.stderr.txt)
- adjudication: [findings.adjudicated.json](findings.adjudicated.json)
- check: [venue.md](venue.md)
- check: [literature.md](literature.md)
- check: [literature.log](literature.log)
- check: [decisions.json](decisions.json)
- check: [defence-ids.2.json](defence-ids.2.json)
- check: [findings.merged.json](findings.merged.json)
- check: [check-merged-verified.json](check-merged-verified.json)
- check: [check-adjudicated-verified.json](check-adjudicated-verified.json)
- check: [check.retry-labels.json](check.retry-labels.json)
- check: [check-adjudicated.retry-labels.json](check-adjudicated.retry-labels.json)
- check: [prior-work-verification.json](prior-work-verification.json)
- check: [style-check.md](style-check.md)
- check: [claim-map.md](claim-map.md)
- report: [stage-report.md](stage-report.md)
- check: [findings.json](findings.json)

- **not_independent**: software-methods: read by one agent in turn, not independent; its agreement with other seats is not corroboration.

- **not_independent**: skeptic: read by one agent in turn, not independent; its agreement with other seats is not corroboration.

- **not_independent**: practitioner: read by one agent in turn, not independent; its agreement with other seats is not corroboration.

- **not_independent**: defender: read by one agent in turn, not independent; its agreement with other seats is not corroboration.

- **setup**: Fresh Codex referee and defender sessions failed on startup because the CLI needs writable runtime state. One agent used the generated briefs in order. Separate sessions require a host on which the plugin-launched CLI can initialize.

- Command 1: finished, exit 0; [0001.stdout.txt](commands/0001.stdout.txt), [0001.stderr.txt](commands/0001.stderr.txt)

- Command 2: finished, exit 0; [0002.stdout.txt](commands/0002.stdout.txt), [0002.stderr.txt](commands/0002.stderr.txt)

- Command 3: finished, exit 0; [0003.stdout.txt](commands/0003.stdout.txt), [0003.stderr.txt](commands/0003.stderr.txt)
