**Run folder:** [reviews/20261211T221604Z-b366b6b5](reviews/20261211T221604Z-b366b6b5/README.md)

[Contamination check](contamination.md) · [Run log](run-log.md) · [Validation](reviews/20261211T221604Z-b366b6b5/validation.json)

| Stage | Findings | Wall time |
|---|---:|---:|
| [Integrity check](reviews/20261211T221604Z-b366b6b5/manuscript-integrity-check/stage-report.md) | 17 | 7m 44s |
| [Peer review](reviews/20261211T221604Z-b366b6b5/manuscript-peer-review/stage-report.md) | 20 | 11m 59s |
| [Argument map](reviews/20261211T221604Z-b366b6b5/manuscript-argument-map/stage-report.md) | 23 | 6m 52s |

Stages overlapped. All five fresh Codex sessions succeeded. No fallback was needed.

**Validation passed**, with integrity marked partial because blind restrictions prevented full-text citation verification, live policy checks and repository inspection. `paper.md` remains unchanged.

### Panel recommendations

All three simulated referees recommended **major revision** on the panel’s scale. The defender found 29 concerns partly answered and 12 unanswered.

### Top five concerns

1. The full-cohort variance model requires platelet estimates and phenotype information unavailable for some samples.
2. Protocol, laboratory and specimen differences undermine the interpretation of pooled phenotype effects.
3. Expression-derived predictors can absorb biological variation and inflate apparent technical effects.
4. The reported PCA components sum to 65.35%, contradicting the stated 68.35%.
5. DNA contamination proxies and workflow comparisons cannot establish individual library purity or the incremental benefit of double digestion.

### Three worst moments from the log

- The online scanner unexpectedly checked HTTP status on inline software links. I did not read repository contents or publication reception.
- The adjudication checker exited successfully despite rejecting one finding over the word “incremental”. I corrected the classification and verified all 41 findings passed.
- Prior-work matching incorrectly flagged two abbreviated citations despite matching resolved titles. I documented both discrepancies.