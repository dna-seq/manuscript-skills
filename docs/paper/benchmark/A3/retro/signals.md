# Where the run struggled: the signals (20261208T094205Z-a189b73b)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| failed_command | 2 |
| stage_time | 2 |
| dismissed | 7 |
| repeated_check | 2 |
| helper_script | 4 |
| log_line | 15 |

## failed_command

- **G1** manuscript-integrity-check command 1 (exit 1): uv run --script scripts/scan.py docs/paper/benchmark/A3/paper.md --venue elife --online --md docs/paper/benchmark/A3/reviews/20261208T094205Z-a189b73b/manuscript-integrity-check/scan.md --json docs/pa → wrote docs/paper/benchmark/A3/reviews/20261208T094205Z-a189b73b/manuscript-integrity-check/scan.md
- **G9** manuscript-peer-review command 2 (exit 1): uv run --script scripts/check_findings.py docs/paper/benchmark/A3/reviews/20261208T094205Z-a189b73b/manuscript-peer-review/findings.merged.json docs/paper/benchmark/A3/paper.md --criteria evidence-sta → 

## stage_time

- **G2** manuscript-integrity-check: 17.0 minutes, status partial
- **G10** manuscript-peer-review: 12.7 minutes, status completed

## dismissed

- **G3** manuscript-integrity-check: flag: The scan's 'Serious' finding that the DOI of reference 39 does not resolve — dismissed: The scan cut the DOI at its parenthesis (10.1016/s0031-8914(34); the full DOI 10.1016/s0031-8914(34)80259-5 resolves to Zernike's 1934 paper, which Crossref matched with 100% of the title. The real fault, the author give
- **G4** manuscript-integrity-check: flag: The scan's finding that the text cites reference [128], beyond the 49 entries — dismissed: '[128]' is a crop size written in citation brackets ('[[7], [1], [1]]: [128, 128, 128]'), not a citation; the formatting itself is IC-23.
- **G5** manuscript-integrity-check: flag: Three references flagged as unverified with no close Crossref match (Xiao 2021, Canterakis 1999, Sabour 2017) — dismissed: Known conference papers (NeurIPS 2021, SCIA 1999, NeurIPS 2017) that Crossref does not index; the missing identifiers are folded into IC-24 as minor.
- **G6** manuscript-integrity-check: flag: guard.py's pairing of the Abstract's 'state-of-the-art' with a Methods sentence about Scherr et al. — dismissed: The flag on 'state-of-the-art' is right (IC-4); the body sentence it was compared with is unrelated.
- **G7** manuscript-integrity-check: flag: Stock phrases ('not only ... but also') and style-word density — dismissed: Two uses in 5,000 words do not impair clarity; not reported.
- **G8** manuscript-integrity-check: flag: Claim that EmbedSeg benchmarked an earlier Cellpose on Platynereis without the failure — dismissed: Supported: EmbedSeg's table gives Cellpose (Platynereis-Nuclei-CBG) 0.971 at the lowest threshold; used as evidence in IC-3.
- **G13** manuscript-peer-review: flag: The tables and figures could not be checked against the text (EV-21) — dismissed: Only this review's reading copy lacked the table bodies and figure images; not a property of the paper.

## repeated_check

- **G11** manuscript-peer-review/check: 2 attempts: check.2.json, check.json
- **G12** manuscript-peer-review/check.adjudicated: 3 attempts: check.adjudicated.2.json, check.adjudicated.3.json, check.adjudicated.json

## helper_script

- **G14** agent-helpers/ic_build.py: 249 lines in the run folder
- **G15** agent-helpers/pr_adjudicate.py: 100 lines in the run folder
- **G16** agent-helpers/pr_build.py: 214 lines in the run folder
- **G17** agent-helpers/pr_merge.py: 28 lines in the run folder

## log_line

- **G18** run-log.md:36: - 10:42 STRUGGLE: tried to run number_check.py, section_roles.py and guard.py through `runs.py exec` while the scan
- **G19** run-log.md:37: ran. All three refused after 60 s each: "Run is busy ... Another writer held it for 60 s". `runs.py exec` holds
- **G20** run-log.md:40: for another's write", which reads as if writes were short). Lost ~4 min. Workaround: ran the three offline
- **G21** run-log.md:43: 0". MISS: the paper sets many constants without a reason (heatmap range -2.0..+20.0 and background -5.0, Zernike
- **G22** run-log.md:45: step half a cube, upsampling 7 and 5). The constants detector found none; I read them by hand as the SKILL says.
- **G23** run-log.md:61: folder (claim-support/), on 5 load-bearing citations, with no random sample. Workaround: support.py wants the quote
- **G24** run-log.md:66: - support.py false positive: R3 "The claim gives 3, which the passage does not contain" -- the "3" is from "3D".
- **G25** run-log.md:75: - Step 5: claims calibrated by hand from claim-evidence.md; constants listed by hand (number_check found 0).
- **G26** run-log.md:78: - STRUGGLE: writing 26 findings twice (report prose + findings.json, whose evidence quotes must be verbatim
- **G27** run-log.md:79: sentences of the report). I wrote a generator, scratchpad/ic_build.py, that builds both from one list and asserts
- **G28** run-log.md:124: with its own quote as defence_quote, which is a fudge to satisfy the checker.
- **G29** run-log.md:131: - STRUGGLE: adjudicating 46 findings by hand. adjudication.md asks per finding for verdict, verdict_evidence,
- **G30** run-log.md:138: and adjudicated files. Case-sensitive venue matching is a trap.
- **G31** run-log.md:139: - `runs.py add --role brief` refused: there is no "brief" role although the workflow says "register the briefs";
- **G32** run-log.md:141: - Report: wrote Part 1 by hand (three referee reports) and Part 2 + findings.json with scratchpad/pr_build.py (20
