Where a run of manuscript-skills 0.77.1 (1a5703c) made its agent struggle: 14 defects, from `retro.py` (manuscript-retro). The blind A3 pilot (integrity check and referee panel on 0.77.1) finished, but its agent lost minutes to a lock, dismissed four false alarms from our scripts, and wrote four scripts of its own to do what ours left to it. Defects marked fixed_in were fixed in 0.78.0; the rest are open.

## manuscript-integrity-check

- **R7 (manual-work, time).** The stage asks for every finding twice, in the report's prose and in findings.json with quotes verbatim from that prose; the agent wrote a 249-line generator to keep the two in step. Fix: A script that writes findings.json and the report's finding list from one list, as the agent's ic_build.py did.
  - agent-helpers/ic_build.py: 249 lines in the run folder
  - run-log.md:78: - STRUGGLE: writing 26 findings twice (report prose + findings.json, whose evidence quotes must be verbatim
  - run-log.md:79: sentences of the report). I wrote a generator, scratchpad/ic_build.py, that builds both from one list and asserts

## manuscript-peer-review

- **R9 (manual-work, time).** Adjudicating 46 findings (verdict, its evidence, the defence's outcome, triage, route, stage, severity, narrowed concerns) was all by hand; the agent wrote a 100-line script for it. The defender also had no brief. Fix: A script that fills each finding's defence outcome from defence.json through the id map and leaves only the verdicts to write; the defender's brief (done in 0.78.0).
  - agent-helpers/pr_adjudicate.py: 100 lines in the run folder
  - run-log.md:131: - STRUGGLE: adjudicating 46 findings by hand. adjudication.md asks per finding for verdict, verdict_evidence,
- **R13 (manual-work, time).** The three referee reports (Part 1) and the ranked list with findings.json (Part 2) were written by hand and with a 214-line script of the agent's. Fix: A script that writes Part 2 and findings.json from findings.adjudicated.json, as pr_build.py did.
  - agent-helpers/pr_build.py: 214 lines in the run folder
  - run-log.md:141: - Report: wrote Part 1 by hand (three referee reports) and Part 2 + findings.json with scratchpad/pr_build.py (20

## skills/manuscript-integrity-check/scripts/number_check.py

- **R4 (missed, wrong result).** The constants check found none in a paper full of unexplained training settings (learning rate, momentum, iterations, a background value). Fix: Read training constants (learning rate, momentum, batch size, iterations, "set to").
  - run-log.md:43: 0". MISS: the paper sets many constants without a reason (heatmap range -2.0..+20.0 and background -5.0, Zernike
  - run-log.md:45: step half a cube, upsampling 7 and 5). The constants detector found none; I read them by hand as the SKILL says.
  - run-log.md:75: - Step 5: claims calibrated by hand from claim-evidence.md; constants listed by hand (number_check found 0).

## skills/manuscript-integrity-check/scripts/runs.py

- **R1 (blocked, time).** runs.py exec held the run's lock for the whole of a nine-minute online scan, so three other recorded commands gave up after 60 s each. Fix: Hold the lock only while the attempt is numbered and while its result is recorded.
  - run-log.md:36: - 10:42 STRUGGLE: tried to run number_check.py, section_roles.py and guard.py through `runs.py exec` while the scan
  - run-log.md:37: ran. All three refused after 60 s each: "Run is busy ... Another writer held it for 60 s". `runs.py exec` holds
  - run-log.md:40: for another's write", which reads as if writes were short). Lost ~4 min. Workaround: ran the three offline
- **R12 (unclear-instruction, confusion).** The workflow says to register the briefs, and runs.py had no brief role. Fix: A brief role.
  - run-log.md:139: - `runs.py add --role brief` refused: there is no "brief" role although the workflow says "register the briefs";

## skills/manuscript-integrity-check/scripts/scan.py

- **R2 (false-alarm, wrong result).** The scan cut a correct DOI at its bracket (10.1016/s0031-8914(34)80259-5) and reported it as unresolvable, its only Serious item and its exit 1. Fix: Read a balanced pair of brackets inside a DOI.
  - manuscript-integrity-check command 1 (exit 1): uv run --script scripts/scan.py docs/paper/benchmark/A3/paper.md --venue elife --online --md docs/paper/benchmark/A3/reviews/20261208T094205Z-a189b73b/manuscript-integrity-check/scan.md --json docs/pa → wrote docs/paper/benchmark/A3/reviews/20261208T094205Z-a189b73b/manuscript-integrity-check/scan.md
  - manuscript-integrity-check: flag: The scan's 'Serious' finding that the DOI of reference 39 does not resolve — dismissed: The scan cut the DOI at its parenthesis (10.1016/s0031-8914(34); the full DOI 10.1016/s0031-8914(34)80259-5 resolves to Zernike's 1934 paper, which Crossref matched with 100% of the title. The real fault, the author give
- **R3 (false-alarm, wrong result).** Crop sizes written in brackets ("[128, 128, 128]") were read as a citation of reference 128. Fix: Skip a bracketed list with a repeated number, inside another bracket, or after ":" or "=".
  - manuscript-integrity-check: flag: The scan's finding that the text cites reference [128], beyond the 49 entries — dismissed: '[128]' is a crop size written in citation brackets ('[[7], [1], [1]]: [128, 128, 128]'), not a citation; the formatting itself is IC-23.

## skills/manuscript-peer-review/scripts/check_findings.py

- **R10 (failed, time).** The contract check failed five times; among the causes, a verdict demanded of a dropped finding (the agent wrote a fudge to pass it) and a concern's wording read as a prior-work claim twice. Fix: No verdict for a dropped finding (done in 0.78.0); say in the message which words read as a prior-work claim, so the seat can reword or set external_claim.
  - manuscript-peer-review command 2 (exit 1): uv run --script scripts/check_findings.py docs/paper/benchmark/A3/reviews/20261208T094205Z-a189b73b/manuscript-peer-review/findings.merged.json docs/paper/benchmark/A3/paper.md --criteria evidence-sta → 
  - manuscript-peer-review/check: 2 attempts: check.2.json, check.json
  - manuscript-peer-review/check.adjudicated: 3 attempts: check.adjudicated.2.json, check.adjudicated.3.json, check.adjudicated.json
  - run-log.md:124: with its own quote as defence_quote, which is a fudge to satisfy the checker.
- **R11 (failed, confusion).** One referee wrote the journal as "elife", the others "eLife"; the check then said each had skipped the other's recommendation. Fix: Compare venue names without case.
  - run-log.md:138: and adjudicated files. Case-sensitive venue matching is a trap.

## skills/manuscript-peer-review/scripts/workspaces.py

- **R8 (manual-work, time).** No script merged the seats' findings files; the agent wrote one. Fix: workspaces.py merge.
  - agent-helpers/pr_merge.py: 28 lines in the run folder

## skills/manuscript-prose-edit/scripts/guard.py

- **R6 (false-alarm, confusion).** guard.py's summary paired the Abstract's "state-of-the-art" with an unrelated Methods sentence as the body that should carry it; the flag was right, the pairing noise. Fix: Pair an Abstract claim only with a body sentence that shares its subject words, or show none.
  - manuscript-integrity-check: flag: guard.py's pairing of the Abstract's 'state-of-the-art' with a Methods sentence about Scherr et al. — dismissed: The flag on 'state-of-the-art' is right (IC-4); the body sentence it was compared with is unrelated.

## skills/manuscript-reference-check/scripts/support.py

- **R5 (false-alarm, wrong result).** support.py read the "3" of "3D" as a number the cited passage must hold. Fix: A number followed by "D" or "d" and no other letter is a dimension.
  - run-log.md:66: - support.py false positive: R3 "The claim gives 3, which the passage does not contain" -- the "3" is from "3D".
- **R14 (unclear-instruction, time).** support.py wants each claim's quote copied from the source "after reading it", but it fetches the source itself; the agent ran it once empty to fill the cache, read the texts, then wrote the claims. Fix: A fetch-only command that fills the cache and says where each text is, before the claims are written.
  - run-log.md:61: folder (claim-support/), on 5 load-bearing citations, with no random sample. Workaround: support.py wants the quote
