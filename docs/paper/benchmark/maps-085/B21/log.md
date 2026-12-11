# B21 argument map: log

- Model: Claude Opus 5.5 (claude-opus-5-5), as a subagent of Claude Code; plugin checkout at release 0.85.0.
- Started: 2026-12-11 04:18:47 CET (`date`).
- Read: skills/manuscript-argument-map/SKILL.md, references/method.md (whole), then paper.md only.

- Finished: 2026-12-11 04:23:39 CET (`date`); about 5 minutes wall clock by `date`.
- Result: 90 nodes, 96 links, 14 roots (median depth 1, deepest 4); check exit 0 on the second run; 23 findings
  (1 major, 21 minor, 1 info); graph.md and graph.html written.

## Unclear in the method, and how I decided

- **Abstract numbers as roots resting straight on Results evidence.** This is a descriptive cohort paper: the
  Abstract restates Results counts (10.7%, 62.2%, 97%, 22.0%, 0.9%) with no Results claim in between. The method
  says roots are reached through Results claims "unless the paper itself goes straight there"; here it does, so I
  linked these roots to their evidence directly. Where the Results do state a claim (the AMAB/AFAB GnRHa difference),
  I split it into claim R4 over its chi-square E4. The first check gave a `shallow` flag (8 of 14 roots straight on
  evidence); after the R4 split it fell under the threshold. The shallowness is the paper's, not a shortcut.
- **Number words above twelve.** `quantity` on A7 with value "Eighteen" (as the Abstract writes it) against E18's
  "18" produced a `conflicting-quantity` flag: `measure` knows no "eighteen" and the check still reported a
  difference. Not a real conflict, so I removed the quantity from A7 (the map, not the script). Worth fixing in
  `argmap.py` (NUMBER_WORDS, or no flag when one side does not parse).
- **Ranges.** The Discussion's "95%–97%" continuation would be read as 95 and flag against the Abstract's 97%; the
  paper explains both values (95.1% at the NCGI, 97.0% with two treated outside OUS), so I gave the range no
  quantity and named 95.1% a separate quantity ("continuation at NCGI").
- **Same number, different denominator.** The Discussion's "one in five of the referred" versus 264/1198 (22.0%) of
  attenders, and GAHT 62.2% of the cohort versus 66.9% of those over 16: different quantities, named apart or left
  without a quantity. The method has no way to say "same measure, different denominator"; a reader may still want
  that "of the referred" wording checked.
- **"At the NCGI" counts that include treatment started elsewhere** (9 of 135 GnRHa, 103 of 783 GAHT). I typed
  these scope statements as caveats qualifying A2 and A4, not as attacks; no flag results.
- **Results vs Discussion wording of the GnRHa trend** ("fluctuating change" in the Results, "a reduction" in the
  Discussion): both mapped (R7, D5) over the same evidence; the check has no flag for this kind of shift.
- **Comparisons with cited Dutch figures** (D1, D3, D4b): the other side is a citation, so the check flags them as
  one-sided. I kept them as the paper offers them; whether a cited comparator counts as "measured" is a judgement
  for the adjudicator.
- **Discussion explanations offered without support** (D9, earlier puberty in AFAB): the paper presents the AFAB
  difference as what is explained, not as evidence; I still linked R3 -> D9 as support, since it is the only
  basis given, and it draws a causal-from-observation flag.
- **Unlinked citation X36** (Finnish mortality 0.5%): the paper gives it as context and ties it to no claim; left
  unlinked, one info finding.
- I used the system python3 once for a plain text replacement in argument.yaml (no packages); everything else ran
  through `uv run --script`.

