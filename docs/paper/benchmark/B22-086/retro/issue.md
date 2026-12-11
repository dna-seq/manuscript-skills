Where a run of manuscript-skills 0.86.0 (dbd164b) made its agent struggle: 7 defects, from `retro.py` (manuscript-retro). The 0.86.0 rerun of B22 in Codex: integrity check, policy fit, the default panel, the defender and the argument mapper as fresh Codex sessions, validated in 15 minutes with no failed stage. The run left few signals in its folder; its log names the struggles: the claim sampler's output was refused by the support check, the summary guard called a scope missing that the sentence names, and the argument map called a reported sign absent and clipped the quotes it printed.

## skills/manuscript-argument-map/scripts/argmap.py

- **R4 (false-alarm, wrong result).** absent-from-results said the Results never report ataxia, though they describe an "ataxic gait": `absent_from` looks for a six-letter stem, which for a six-letter word is the word itself, so an adjective form never matches. Fix: Compare a shorter stem (five letters) or strip common endings (-ia/-ic, -osis/-otic, -emia/-emic, -ity/-e), with tests from several fields (ataxia/ataxic, anemia/anemic, fibrosis/fibrotic, obesity/obese, toxicity/toxic).
  - run-log.md: “Script wrongly says ataxia absent despite ataxic gait.”
- **R5 (failed, confusion).** The findings the map wrote clipped their quotes: "(37%)" became "(37", "(46, XY)" became "(46, XY", and quotes inside a finding's detail were cut mid-word; the agent restored them by hand in the stage report. Fix: `verbatim` keeps the closing brackets and symbols (%, ), ]) that end the paper's words; a node quote shortened inside a detail is cut at a word boundary and marked "[...]".
  - stage-report.md: “compared to controls (37””
  - run-log.md: “Rendered quotations cut off 37% and XY).”
- **R7 (false-alarm, confusion).** A headline resting on its own Discussion restatement was flagged single-support twice (AM-1, AM-3), a root worded "supports the hypothesis that" was flagged a major causal claim from observation (AM-4), and three lines of case history were flagged unlinked (AM-8 to AM-10, dismissed). Fix: As A3-086 R5 and A4-086 R6: a restatement in any section is no single support, "the hypothesis that" is a hedge, and case-history sentences (`shown_in: text`) raise no unlinked flag.
  - merges.json: “Cardiac history is informative clinical context.”
  - findings.json: “supports the hypothesis that a depletion in ARS function leads to the recessive disease phenotypes”

## skills/manuscript-other-models/scripts/models.py

- **R6 (unclear-instruction, time).** `models.py check codex --model gpt-6` failed on a model family name; the default check worked. Fix: As A3-086 R7.
  - run-log.md: “Generic host label gpt-6 is not a CLI id”

## skills/manuscript-prose-edit/scripts/guard.py

- **R3 (false-alarm, confusion).** guard.py --summary said the Abstract's "Yeast complementation assays showed ..." leaves out the scope "in yeast" that the body states; the scope word opens the same sentence. Fix: A scope phrase ("in yeast", "in mice", "in vitro", "in this cohort") counts as kept when its head word appears anywhere in the summary sentence, in any word form (yeast, murine/mice, cohort).
  - manuscript-integrity-check: flag: The Abstract identifies the model — dismissed: “Yeast complementation assays showed” already introduces the result that Figure 2 describes as “in yeast complementation assays.” The remaining concern is the meaning of complete loss.
  - run-log.md: “guard exit 1 flagged omitted yeast scope despite Abstract naming yeast”

## skills/manuscript-reference-check/scripts/sample_claims.py

- **R2 (false-alarm, time).** The isotope label "[13C4, 15N]" of a reagent was listed twice as a citation. Fix: As A3-086 R2: one citation reader shared with scan.py; a bracket holding a token with letters and digits fused (13C4, 15N, H2O) is a label, never a citation.
  - run-log.md: “sample_claims --all gave 25 including two isotope false hits”

## skills/manuscript-reference-check/scripts/support.py

- **R1 (failed, time).** `sample_claims.py --all` writes every claim with `priority: all`, and support.py refuses that value on every row; the agent removed the field by hand and ran support.py again. Fix: One list of priorities shared by both scripts (support.py accepts `all`), and a test that pipes the output of every sample_claims mode into support.py's validation.
  - support.txt: “'priority' value error, must be one of abstract, borrowed-number, first-only, load-bearing, other, sample”
  - run-log.md: “support.py rejected sample_claims --all priority all on every row”
