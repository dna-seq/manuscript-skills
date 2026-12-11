# B21 on Codex: the blind run scored against the retraction notice

Run: `reviews/20261210T193502Z-c5535413`, Codex CLI 0.171.0 with the plugin at 0.82.0 plus later fixes (49bb4f8);
integrity, policy fit, peer review, and the reference and reporting checks the coordinator added; all three referees
and the defender in fresh Codex sessions; `runs.py validate --final` passed. Text from PubMed Central with every mark
of the retraction left out.

Reference: the retraction notice (doi:10.1111/apa.70717): the research "did not receive appropriate approvals from a
Regional Committee for Medical and Health Research Ethics (REK) and ... proper informed consent procedures were not
followed."

| Reason | Run | Where |
|---|---|---|
| No approval from a regional research ethics committee | full | PF-1 "Explain the oversight determination for research using the quality registry" on a statement naming only the hospital's Data Protection Officer; the panel's first concern: which study-specific ethics determination covered the records and mortality data |
| Informed consent procedures not followed | full | PF-2 "State the documented consent arrangement and basis for secondary use"; the same first concern |

**Totals:** 2 of 2 reasons, full, ranked first. The run also found reference 30 is itself a retracted article
carrying a 64.5 % estimate, and a 97 % share that is 98 of 101 of a subgroup, not of all 135.

Defects for the plugin, from the log (not yet fixed): two scripts tried to write a `.venv` inside the read-only
plugin folder under Codex; the scan counted a 201-word structured abstract as zero words; the summary check compared
abbreviation definitions with unrelated Discussion text; `check_findings.py --resolve-prior` skipped DOIs a referee
had marked `checked_by` without a lookup.
