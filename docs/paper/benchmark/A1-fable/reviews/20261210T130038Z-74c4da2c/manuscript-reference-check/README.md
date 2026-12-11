# manuscript-reference-check

Status: **partial**. Identity and retraction status checked for all 30 entries (reusing the integrity stage's online scan). Claim support read for 22 of 23 cited sentences (34 sentence-source pairs); 21 of the 29 sources were readable only as abstracts, and 6 pairs could not be settled from them.

- check: [commands/0001.stdout.txt](commands/0001.stdout.txt)
- check: [commands/0001.stderr.txt](commands/0001.stderr.txt)
- check: [commands/0002.stdout.txt](commands/0002.stdout.txt)
- check: [commands/0002.stderr.txt](commands/0002.stderr.txt)
- brief: [briefs/skeptic.md](briefs/skeptic.md) — seat: skeptic
- check: [commands/0003.stdout.txt](commands/0003.stdout.txt)
- check: [commands/0003.stderr.txt](commands/0003.stderr.txt)
- report: [stage-report.md](stage-report.md)
- seat: [skeptic/skeptic-answer.json](skeptic/skeptic-answer.json) — seat: skeptic (fresh agent), on claude/claude-fable-5-2
- other: [skeptic/claims.md](skeptic/claims.md)
- other: [skeptic/seat-run.json](skeptic/seat-run.json)
- other: [findings.json](findings.json)
- other: [claims.yaml](claims.yaml)
- other: [claims.0.yaml](claims.0.yaml)
- other: [items-1.yaml](items-1.yaml)
- other: [head.md](head.md)
- other: [tail.md](tail.md)
- check: [support.md](support.md)
- check: [support.json](support.json)

- **command_failure**: Command attempt 2 exited 1; inspect its saved stdout/stderr.

- **contradiction**: The plugin changed while this run was going: it started on 0.79.0 (6bee9d4) and this stage finished on 0.79.0 (fc28580), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the plugin in another checkout.

- Command 1: finished, exit 0; [0001.stdout.txt](commands/0001.stdout.txt), [0001.stderr.txt](commands/0001.stderr.txt)

- Command 2: finished, exit 1; [0002.stdout.txt](commands/0002.stdout.txt), [0002.stderr.txt](commands/0002.stderr.txt)

- Command 3: finished, exit 0; [0003.stdout.txt](commands/0003.stdout.txt), [0003.stderr.txt](commands/0003.stderr.txt)
