# manuscript-integrity-check

Status: **partial**. Full audit of the text, report only. Not covered: Tables 1 and 2 and all four figures (images not supplied), recomputation of P values (no test statistics in the text), eLife's live author rules (journal pages out of bounds for this blind benchmark run), and the upload check on final files. Claim support for the cited sources is the reference check's stage of this run.

- check: [commands/0002.stdout.txt](commands/0002.stdout.txt)
- check: [commands/0002.stderr.txt](commands/0002.stderr.txt)
- check: [commands/0003.stdout.txt](commands/0003.stdout.txt)
- check: [commands/0003.stderr.txt](commands/0003.stderr.txt)
- check: [commands/0004.stdout.txt](commands/0004.stdout.txt)
- check: [commands/0004.stderr.txt](commands/0004.stderr.txt)
- check: [commands/0005.stdout.txt](commands/0005.stdout.txt)
- check: [commands/0005.stderr.txt](commands/0005.stderr.txt)
- check: [commands/0001.stdout.txt](commands/0001.stdout.txt)
- check: [commands/0001.stderr.txt](commands/0001.stderr.txt)
- check: [commands/0006.stdout.txt](commands/0006.stdout.txt)
- check: [commands/0006.stderr.txt](commands/0006.stderr.txt)
- check: [commands/0007.stdout.txt](commands/0007.stdout.txt)
- check: [commands/0007.stderr.txt](commands/0007.stderr.txt)
- report: [stage-report.2.md](stage-report.2.md)
- other: [findings.2.json](findings.2.json)
- other: [stage-report.md](stage-report.md)
- other: [findings.json](findings.json)
- check: [scan.md](scan.md)
- check: [scan.json](scan.json)
- check: [numbers.md](numbers.md)
- check: [numbers.json](numbers.json)
- check: [section-roles.md](section-roles.md)
- check: [hygiene.md](hygiene.md)
- check: [hygiene.json](hygiene.json)
- check: [availability.md](availability.md)
- check: [availability.json](availability.json)
- check: [guard-summary.txt](guard-summary.txt)
- other: [items-1.yaml](items-1.yaml)
- other: [items-2.yaml](items-2.yaml)
- other: [head.md](head.md)
- other: [tail.md](tail.md)

- **failed-check**: stage-report.md and findings.json are the first attempt, which failed the report smell check (three 'X, not Y' constructions under one heading); stage-report.2.md and findings.2.json replace them, with the same 21 findings.

- **contradiction**: The plugin changed while this run was going: it started on 0.79.0 (6bee9d4) and this stage finished on 0.79.0 (fc28580), at ~/sources/manuscript-skills. Stages before and after may have followed different rules or scripts; run a whole run from one installed or tagged copy, and change the plugin in another checkout.

- Command 1: finished, exit 0; [0001.stdout.txt](commands/0001.stdout.txt), [0001.stderr.txt](commands/0001.stderr.txt)

- Command 2: finished, exit 0; [0002.stdout.txt](commands/0002.stdout.txt), [0002.stderr.txt](commands/0002.stderr.txt)

- Command 3: finished, exit 0; [0003.stdout.txt](commands/0003.stdout.txt), [0003.stderr.txt](commands/0003.stderr.txt)

- Command 4: finished, exit 0; [0004.stdout.txt](commands/0004.stdout.txt), [0004.stderr.txt](commands/0004.stderr.txt)

- Command 5: finished, exit 0; [0005.stdout.txt](commands/0005.stdout.txt), [0005.stderr.txt](commands/0005.stderr.txt)

- Command 6: finished, exit 0; [0006.stdout.txt](commands/0006.stdout.txt), [0006.stderr.txt](commands/0006.stderr.txt)

- Command 7: finished, exit 0; [0007.stdout.txt](commands/0007.stdout.txt), [0007.stderr.txt](commands/0007.stderr.txt)
