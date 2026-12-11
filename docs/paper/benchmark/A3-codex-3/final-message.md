**Run folder:** [reviews/20261210T163849Z-ad057649](reviews/20261210T163849Z-ad057649/README.md)

`runs.py validate --final` passed. Both stages record partial coverage because verification inputs were missing and the fresh Codex sessions failed. `paper.md` matched the original snapshot byte for byte.

| Stage | Findings |
|---|---:|
| [Integrity audit](reviews/20261210T163849Z-ad057649/manuscript-integrity-check/stage-report.md) | 20 |
| [Simulated peer review](reviews/20261210T163849Z-ad057649/manuscript-peer-review/stage-report.md) | 13 grouped from 18 referee concerns |

**Panel recommendations.** All three referees recommended **major revision on the simulation’s fallback scale**. The software methods referee prioritized reproducible comparison and scoring. The skeptic prioritized the scope of the accuracy claim and evidence for the proposed mechanisms. The microscopy practitioner prioritized a relevant native 3D comparator, trustworthy annotations, and a timed workflow. One agent performed the three reviews and the defence in turn, so the assessments are non-independent.

**Top five concerns**

1. Baseline tuning, the Cellpose-SAM switch to zero-shot, and StarDist-3D downsampling leave the headline advantage hard to interpret.
2. Specimen-level fold assignments and paired uncertainty are missing, leaving test independence and ranking stability unclear.
3. The reported “mean average precision” is a fixed-threshold detection score whose matching and aggregation rules are unspecified.
4. The optical ablation does not establish physical aberration correction, and the bundled GeoCaps ablation cannot isolate routing from training hints.
5. The zebrafish release says six images where the abstract and methods say seven volumes, and it gives no retrieval route.

**Three worst moments** from [run-log.md](run-log.md)

1. Every fresh referee and defender session hit the nested bubblewrap socket-directory error, including retries with a private runtime directory.
2. `runs.py exec` mistook two active commands in separate PID namespaces for interrupted jobs and hashed their empty logs. Finishing the audit required preserving the original manifest and repairing those two hashes.
3. The online citation scan took 278 seconds, and many full-text lookups timed out. Several weak Crossref matches required separate identifier checks.