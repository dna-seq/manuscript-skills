# manuscript-integrity-check

Status: **partial**. Manuscript audit and artifact checks passed their contracts. Evidence coverage is partial because the figure/table bodies, supplement, local code, complete citation support and retraction coverage, and live policy were unavailable or outside the blind scope.

- check: [commands/0001.stderr.txt](commands/0001.stderr.txt)
- check: [commands/0001.stdout.txt](commands/0001.stdout.txt)
- check: [commands/0002.stdout.txt](commands/0002.stdout.txt)
- check: [commands/0002.stderr.txt](commands/0002.stderr.txt)
- check: [commands/0004.stdout.txt](commands/0004.stdout.txt)
- check: [commands/0004.stderr.txt](commands/0004.stderr.txt)
- check: [commands/0003.stdout.txt](commands/0003.stdout.txt)
- check: [commands/0003.stderr.txt](commands/0003.stderr.txt)
- check: [scan.json](scan.json)
- check: [scan.md](scan.md)
- check: [scan-offline.json](scan-offline.json)
- check: [numbers.json](numbers.json)
- check: [numbers.md](numbers.md)
- check: [guard.log](guard.log)
- check: [section-roles.md](section-roles.md)
- check: [hygiene.json](hygiene.json)
- check: [hygiene.md](hygiene.md)
- check: [availability.json](availability.json)
- check: [availability.md](availability.md)
- check: [guidelines.log](guidelines.log)
- check: [venue-catalogue.txt](venue-catalogue.txt)
- check: [statistics-audit.md](statistics-audit.md)
- check: [registry-crosscheck.json](registry-crosscheck.json)
- check: [registry-retry.json](registry-retry.json)
- check: [arxiv-citation-repairs.json](arxiv-citation-repairs.json)
- check: [source-claims.yaml](source-claims.yaml)
- check: [source-claims-sample.yaml](source-claims-sample.yaml)
- check: [source-readings.yaml](source-readings.yaml)
- check: [source-sample-fetch.log](source-sample-fetch.log)
- check: [support-expanded.json](support-expanded.json)
- check: [support-expanded.md](support-expanded.md)
- check: [style-check-final.md](style-check-final.md)
- other: [blind-reference.py](blind-reference.py)
- other: [registry-crosscheck.py](registry-crosscheck.py)
- failure: [host-model-check.log](host-model-check.log)
- failure: [host-diagnostic/seat-run.json](host-diagnostic/seat-run.json)
- failure: [host-diagnostic/seat-run.stderr.txt](host-diagnostic/seat-run.stderr.txt)
- report: [stage-report.md](stage-report.md)
- check: [findings.json](findings.json)

- **interrupted_attempt**: Prior command attempt 1 has no completion record; its original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-integrity-check/commands/0001.stderr.txt; original exit status is unknown.

- **interrupted_attempt**: Recovered an unregistered command log: manuscript-integrity-check/commands/0001.stdout.txt; original exit status is unknown.

- **command_failure**: Command attempt 2 exited 1; inspect its saved stdout/stderr.

- **command_failure**: Command attempt 4 exited 3; inspect its saved stdout/stderr.

- **command_failure**: Command attempt 3 exited 3; inspect its saved stdout/stderr.

- **setup**: The benchmark archive, supplements and image/table bodies were unavailable locally. Live venue and link checks were outside the blind scope, and registry or full-text access did not settle every cited source.

- Command 1: interrupted, exit None; [0001.stdout.txt](commands/0001.stdout.txt), [0001.stderr.txt](commands/0001.stderr.txt)

- Command 2: finished, exit 1; [0002.stdout.txt](commands/0002.stdout.txt), [0002.stderr.txt](commands/0002.stderr.txt)

- Command 3: finished, exit 3; [0003.stdout.txt](commands/0003.stdout.txt), [0003.stderr.txt](commands/0003.stderr.txt)

- Command 4: finished, exit 3; [0004.stdout.txt](commands/0004.stdout.txt), [0004.stderr.txt](commands/0004.stderr.txt)
