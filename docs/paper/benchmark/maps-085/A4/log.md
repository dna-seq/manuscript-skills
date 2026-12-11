# A4 argument map: log

- Model: Claude Opus 5.5 (claude-opus-5-5), as a subagent in Claude Code, plugin checkout at 0.85.0.
- Time: started 04:11 CET (`date`), a usage-limit stop in the middle (nothing had been written), resumed 04:15,
  findings and graph written 04:18. About 8 minutes of working time, the pause aside.
- Read: SKILL.md and references/method.md whole, then only `paper.md` under docs/paper/.
- Result: 142 nodes, 164 links, 8 roots; median depth 3, deepest 5. `check` exit 0 on the first run (no refusals);
  one link added afterwards (E10 to C38). 32 flags, 32 findings (1 major, 31 minor).
- Writing: the first part with Write, the later parts appended with shell heredocs rather than Edit calls (each
  under 130 lines).

## What was unclear and how I decided

- **Abstract sentences that are method, not findings.** "Every claim of the Abstract is a root": I made the
  "uniform pipeline ... controlled comparison" sentence a root (R8) and left out the background sentences ("There
  is a need ..."), which claim nothing the paper shows.
- **Which Discussion paragraph is the conclusion.** The last paragraph ("Implementing such standardization ...")
  gives R7; the penultimate's "only reliable path" (D12) is a non-root claim under R7.
- **Typing by wording gives many causal claims.** "driver", "determinant", "dictated by", "led to", "attributable
  to" are causal by the method's list, and every piece of evidence in a cross-study reanalysis is observation, so
  25 of 32 flags are causal-from-observation. I typed by the words as told rather than thinning them; only R2 is
  major (a root). The one intervention is the in-silico removal of non-human reads (E42).
- **Evidence and claim in one sentence.** Where a sentence holds both (the Moufarrej centrifugation sentence, the
  ENCODE tissue comparison), I split it into a claim clause and an evidence clause, each quoted.
- **Quantities.** The paper gives 2,166 cfRNA-Seq samples (Abstract, Introduction) and 2,356 samples or libraries
  (Results, Discussion, VPA); 2,166 + 90 + 100 = 2,356, so they are different quantities and I named them so (only
  the 2,166 is tagged). Two inconsistencies the method cannot express, since a quantity's value must be written as
  the paper writes it: PC1 + PC2 are given as 42.89 % + 22.46 % (= 65.35 %) but "68.35% of the total variation";
  the phenotype counts 979 + 739 + 572 = 2,290 match neither 2,166 nor 2,356. Also two "primary driver" claims (library
  diversity, C23; protocol category, C31) disagree in words, which a structural check does not see. Not in the map.
- **Citations that undercut a novelty claim.** "While other studies have highlighted ..." limits D3's "first"; I
  linked it as `qualifies`, not `supports`, so the novel-without-search flag stands. Likewise the citation that gDNA
  "can skew ... gene quantification" sits under C24, not under D5's "for the first time".
- **One-sided comparisons.** For C9 (DNase vs none) the Results text gives numbers only for the no-DNase side, but
  no flag came: the loose name match reads "DNase treatment" as inside "no DNase treatment", so E15 counts for both
  sides (a blind spot of the matcher with negated group names); for C37 (double DNase) no Results sentence names a
  double-DNase dataset (only the Flomics Methods do, not as support), so the flag stands.
