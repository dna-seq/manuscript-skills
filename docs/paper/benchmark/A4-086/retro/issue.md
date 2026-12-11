Where a run of manuscript-skills 0.86.0 (dbd164b) made its agent struggle: 6 defects, from `retro.py` (manuscript-retro). The 0.86.0 rerun of A4 in Codex: integrity check, the default panel, the defender and the argument mapper as fresh Codex sessions, validated in 15 minutes. What hurt: the agent again wrote a script to join the grouped report items to decisions.yaml; the adjudicated contract check exited 0 while one finding failed it, on the word "incremental" read as a prior-work claim, so the check ran twice more; the prior-work resolver mistook a consortium's paper for another work; and the data check again flagged a controlled-access archive as an offer on request.

## skills/manuscript-argument-map/scripts/argmap.py

- **R6 (false-alarm, confusion).** Discussion background was mapped as roots and flagged major unsupported (AM-4 on "Implementing such standardization in clinical practice, however, remains a primary challenge", AM-5), a hedged "can confound" was flagged causal-from-observation (AM-6), and a descriptive title flagged single-support (AM-1); the adjudication dismissed AM-1, AM-3, AM-6 and AM-22. Fix: check reads a modal in the node's own quote ("can", "could", "may", "might") as hedged whatever its strength field says, at a root too; a root in the Discussion with no result under it and no number or comparison in it is asked to be marked background (a warning in check), not raised as a major finding.
  - merges.json: “The paper describes possible confounding, a legitimate caution.”
  - merges.json: “The descriptive title connects through a synthesis with multiple results.”

## skills/manuscript-peer-review/scripts/check_findings.py

- **R2 (failed, wrong result).** check_findings --adjudicated wrote "1 failed the check" and exited 0, so the failure was found only by reading the report; the agent fixed it and ran the check and the adjudication again. Fix: Exit 1 whenever a finding fails the contract (as the stage checks do), with the failing ids on stderr; exit 0 only when every finding passed or was dropped with a reason.
  - manuscript-peer-review/adjudication.2.log: built again beside adjudication.log
  - manuscript-peer-review/final-check.2.json: built again beside final-check.json
  - manuscript-peer-review/final-check.2.log: built again beside final-check.log
  - manuscript-peer-review/final-check.2.md: built again beside final-check.md
  - run-log.md: “check_findings --adjudicated exited 0 but only 40/41 passed”
- **R3 (false-alarm, time).** A concern about the paper's own comparison of two treatments ("the incremental benefit" of a second digestion) was read as a claim about prior work and refused until the agent set external_claim false. Fix: Read a novelty word as a prior-work claim only when the sentence names other work, a field, "previous" or "existing" studies, or a citation; a comparison between two arms the paper itself measured is internal ("incremental", "added", "additional", "marginal" benefit of one arm over another).
  - final-check.md: “(read from "incremental")”
- **R4 (false-alarm, confusion).** --resolve-prior said a consortium-authored work (exRNAQC Consortium 2025) "resolved in Crossref to another work than the citation names", although the title Crossref returned is the work's own. Fix: Match on the identifier and the title first; a group author (consortium, collaboration, network, project) or an abbreviated first author matches when the title does, and only a title that differs makes "another work".
  - final-check.md: “resolved in Crossref to another work than the citation names”
  - run-log.md: “Prior-work matching misidentified two abbreviated citations even though the resolved titles matched the bibliography.”

## skills/manuscript-peer-review/scripts/workspaces.py

- **R1 (manual-work, wrong result).** The agent wrote link-decisions.py (25 lines) to carry each Part 2 item's severity, triage, route, cost and evidence onto its member findings in decisions.yaml, and like A3-086's script it set every member's change_my_mind to the group's action. Fix: As A3-086 R1: `adjudicate --items ITEMS.yaml` applies group-level fields to the members without replacing their own concern or change_my_mind, and check_findings --adjudicated lists what a member asks that its report item drops.
  - manuscript-peer-review/decisions.1.yaml: built again beside decisions.yaml
  - manuscript-peer-review/link-decisions.py: 25 lines in the run folder
  - link-decisions.py: “f['change_my_mind']=item['action']”

## skills/manuscript-reporting-check/scripts/check_availability.py

- **R5 (false-alarm, confusion).** "Access to protected datasets ... was granted upon request ...; the corresponding FASTQ files were downloaded from the European Genome-phenome Archive" was flagged major as material offered only on request; the archive is named in words and the sentence gives no accession, which the earlier fix needed. Fix: An archive named in the same sentence or the next (by name or abbreviation: EGA, dbGaP, JGA, a data access committee) makes a request route controlled access, never an offer on request; a missing accession is a separate minor item.
  - manuscript-integrity-check: flag: Material available only on request — dismissed: Methods explicitly name the European Genome-phenome Archive. Controlled access can be appropriate.
  - run-log.md:31: number_check exit 1 for constants and counts, availability exit 1 for protected data requested through authors (false alarm, EGA specified). Early cat designs.txt raced its writer, read once complete. nl | head broken pipe and long display cutoffs, read missing passages in slices. Checked guidelines
