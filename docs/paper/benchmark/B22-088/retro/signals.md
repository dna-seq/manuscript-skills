# Where the run struggled: the signals (20261212T192013Z-e3152309)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| stage_time | 6 |
| retried_workspace | 7 |
| dismissed | 4 |
| helper_script | 1 |
| log_line | 2 |

## stage_time

- **G1** manuscript-argument-map: 10.2 minutes, status completed
- **G2** manuscript-integrity-check: 29.4 minutes, status partial
- **G8** manuscript-peer-review: 24.2 minutes, status completed
- **G10** manuscript-policy-fit: 0.4 minutes, status partial
- **G12** manuscript-reference-check: 29.0 minutes, status partial
- **G17** manuscript-reporting-check: 28.8 minutes, status completed

## retried_workspace

- **G3** manuscript-integrity-check/findings.2.json: built again beside findings.json
- **G4** manuscript-integrity-check/stage-report.2.md: built again beside stage-report.md
- **G5** manuscript-integrity-check/stage-report.2.style: built again beside stage-report.style
- **G13** manuscript-reference-check/extra.2.json: built again beside extra.json
- **G14** manuscript-reference-check/extra.2.log: built again beside extra.log
- **G15** manuscript-reference-check/extra.2.md: built again beside extra.md
- **G16** manuscript-reference-check/extra.2.yaml: built again beside extra.yaml

## dismissed

- **G6** manuscript-integrity-check: flag: A discrepancy in allele frequencies — dismissed: Both ratios round correctly to six decimal places. Unequal site denominators alone do not prove an error.
- **G7** manuscript-integrity-check: flag: Style and generic declaration warnings — dismissed: Punctuation and stock phrases give no authorship evidence. The report presents no new software and no verified requirement for a code archive.
- **G9** manuscript-peer-review: flag: The Background already identifies the specific new allele but lacks a formal question (SK-12). — dismissed: It says one allele was previously unreported without identifying which one. Methods supplies the distinction later. The direct clinical comparison is addressed separately.
- **G11** manuscript-policy-fit: flag: A trial or device requirement — dismissed: The history describes treatment and the Methods describe analyses. The manuscript proposes no assigned intervention or clinical software product.

## helper_script

- **G18** manuscript-reference-check/attach-quotes.py: 13 lines in the run folder

## log_line

- **G19** run-log.md:6: - 2026-12-12T20:20:31,580340885+01:00 Read both companion skills. The grep of scan.py piped to head printed broken pipe when head finished, no missed check. Confirmed all 21 references carry DOIs. The venue catalogue lists a different Genomic Medicine journal only. Omitted live journal and general i
- **G20** run-log.md:156: - 2026-12-12T20:48:37,790300489+01:00 Adjudication succeeded using explicit uncertainty overrides. Reread the six automatically linked verdicts against RF-1 and RF-2 and recorded why two shared-sentence matches are about a different issue. Restored allele and Kuo specifics to four asks. For the fift
