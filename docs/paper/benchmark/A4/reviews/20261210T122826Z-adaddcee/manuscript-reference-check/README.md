# manuscript-reference-check

Status: **completed**. 

- check: [commands/0001.stderr.txt](commands/0001.stderr.txt)
- check: [commands/0001.stdout.txt](commands/0001.stdout.txt)
- check: [commands/0002.stdout.txt](commands/0002.stdout.txt)
- check: [commands/0002.stderr.txt](commands/0002.stderr.txt)
- report: [stage-report.2.md](stage-report.2.md)
- seat: [skeptic/answer.json](skeptic/answer.json) — seat: skeptic (fresh agent)
- brief: [skeptic-brief.md](skeptic-brief.md) — seat: skeptic
- check: [claims.yaml](claims.yaml)
- check: [support.md](support.md)

- **interrupted_attempt**: Prior command attempt 1 has no completion record; its original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-reference-check/commands/0001.stderr.txt; original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-reference-check/commands/0001.stdout.txt; original exit status is unknown.

- **command_failure**: Command attempt 2 exited 1; inspect its saved stdout/stderr.

- **contradiction**: The plugin changed while this run was going: it started on 0.79.0 (149b400) and this stage finished on 0.79.0 (6bee9d4), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the plugin in another checkout.

- Command 1: interrupted, exit None; [0001.stdout.txt](commands/0001.stdout.txt), [0001.stderr.txt](commands/0001.stderr.txt)

- Command 2: finished, exit 1; [0002.stdout.txt](commands/0002.stdout.txt), [0002.stderr.txt](commands/0002.stderr.txt)
