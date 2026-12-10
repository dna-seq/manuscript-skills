# manuscript-integrity-check

Status: **partial**. Completed manuscript-level audit. Captions-only display evidence, absent supplement/code, blind-source restrictions and incomplete reference full texts limited verification.

- check: [commands/0001.stdout.txt](commands/0001.stdout.txt)
- check: [commands/0001.stderr.txt](commands/0001.stderr.txt)
- check: [commands/0002.stdout.txt](commands/0002.stdout.txt)
- check: [commands/0002.stderr.txt](commands/0002.stderr.txt)
- check: [commands/0003.stdout.txt](commands/0003.stdout.txt)
- check: [commands/0003.stderr.txt](commands/0003.stderr.txt)
- check: [commands/0004.stdout.txt](commands/0004.stdout.txt)
- check: [commands/0004.stderr.txt](commands/0004.stderr.txt)
- check: [commands/0005.stdout.txt](commands/0005.stdout.txt)
- check: [commands/0005.stderr.txt](commands/0005.stderr.txt)
- check: [commands/0006.stdout.txt](commands/0006.stdout.txt)
- check: [commands/0006.stderr.txt](commands/0006.stderr.txt)
- check: [commands/0007.stderr.txt](commands/0007.stderr.txt)
- check: [commands/0007.stdout.txt](commands/0007.stdout.txt)
- check: [commands/0008.stdout.txt](commands/0008.stdout.txt)
- check: [commands/0008.stderr.txt](commands/0008.stderr.txt)
- check: [commands/0009.stdout.txt](commands/0009.stdout.txt)
- check: [commands/0009.stderr.txt](commands/0009.stderr.txt)
- check: [commands/0010.stderr.txt](commands/0010.stderr.txt)
- check: [commands/0010.stdout.txt](commands/0010.stdout.txt)
- check: [commands/0011.stdout.txt](commands/0011.stdout.txt)
- check: [commands/0011.stderr.txt](commands/0011.stderr.txt)
- check: [commands/0012.stdout.txt](commands/0012.stdout.txt)
- check: [commands/0012.stderr.txt](commands/0012.stderr.txt)
- check: [commands/0013.stdout.txt](commands/0013.stdout.txt)
- check: [commands/0013.stderr.txt](commands/0013.stderr.txt)
- check: [scan.json](scan.json)
- check: [numbers.json](numbers.json)
- check: [section-roles.md](section-roles.md)
- check: [availability.json](availability.json)
- check: [hygiene.json](hygiene.json)
- check: [dome-audit.md](dome-audit.md)
- check: [reference-candidates-check.json](reference-candidates-check.json)
- check: [support.json](support.json)
- check: [smell-check.log](smell-check.log)
- report: [stage-report.md](stage-report.md)

- **command_failure**: Command attempt 1 exited 1; inspect its saved stdout/stderr.

- **command_failure**: Command attempt 3 exited 1; inspect its saved stdout/stderr.

- **command_failure**: Command attempt 4 exited 1; inspect its saved stdout/stderr.

- **interrupted_attempt**: Prior command attempt 7 has no completion record; its original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-integrity-check/commands/0007.stderr.txt; original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-integrity-check/commands/0007.stdout.txt; original exit status is unknown.

- **interrupted_attempt**: Prior command attempt 10 has no completion record; its original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-integrity-check/commands/0010.stderr.txt; original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-integrity-check/commands/0010.stdout.txt; original exit status is unknown.

- **command_failure**: Command attempt 12 exited 1; inspect its saved stdout/stderr.

- **setup**: Concurrent runs.py exec calls in separate PID namespaces prematurely registered two live stdout logs. Original manifest and actual output bytes retained. The final manifest hashes match the completed stdout files.

- Command 1: finished, exit 1; [0001.stdout.txt](commands/0001.stdout.txt), [0001.stderr.txt](commands/0001.stderr.txt)

- Command 2: finished, exit 0; [0002.stdout.txt](commands/0002.stdout.txt), [0002.stderr.txt](commands/0002.stderr.txt)

- Command 3: finished, exit 1; [0003.stdout.txt](commands/0003.stdout.txt), [0003.stderr.txt](commands/0003.stderr.txt)

- Command 4: finished, exit 1; [0004.stdout.txt](commands/0004.stdout.txt), [0004.stderr.txt](commands/0004.stderr.txt)

- Command 5: finished, exit 0; [0005.stdout.txt](commands/0005.stdout.txt), [0005.stderr.txt](commands/0005.stderr.txt)

- Command 6: finished, exit 0; [0006.stdout.txt](commands/0006.stdout.txt), [0006.stderr.txt](commands/0006.stderr.txt)

- Command 7: interrupted, exit None; [0007.stdout.txt](commands/0007.stdout.txt), [0007.stderr.txt](commands/0007.stderr.txt)

- Command 8: finished, exit 0; [0008.stdout.txt](commands/0008.stdout.txt), [0008.stderr.txt](commands/0008.stderr.txt)

- Command 9: finished, exit 0; [0009.stdout.txt](commands/0009.stdout.txt), [0009.stderr.txt](commands/0009.stderr.txt)

- Command 10: interrupted, exit None; [0010.stdout.txt](commands/0010.stdout.txt), [0010.stderr.txt](commands/0010.stderr.txt)

- Command 11: finished, exit 0; [0011.stdout.txt](commands/0011.stdout.txt), [0011.stderr.txt](commands/0011.stderr.txt)

- Command 12: finished, exit 1; [0012.stdout.txt](commands/0012.stdout.txt), [0012.stderr.txt](commands/0012.stderr.txt)

- Command 13: finished, exit 0; [0013.stdout.txt](commands/0013.stdout.txt), [0013.stderr.txt](commands/0013.stderr.txt)
