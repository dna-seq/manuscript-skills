Where a run of manuscript-skills 0.85.0 (de160b6) made its agent struggle: 16 defects, from `retro.py` (manuscript-retro). Eight blind argument maps on the benchmark (manuscript-argument-map 0.85.0, fresh agents, a frozen worktree). Every map passed its check, so the runs left no failed commands; what they struggled with is in each builder's log.md (what the method left unclear and how they decided) and in the scoring (score.md: 42 of 158 findings noise; overlap.md: 76 repeats of other stages; graph-review.md: the graphs unreadable whole). The map runs were made outside runs.py, so `retro.py collect` has no run.json to read; signals.json here is empty and every defect cites the logs and the analysis documents by quote. Process notes that are no defect of the plugin: the builders appended to argument.yaml with shell heredocs instead of Edit calls (A1, A4, A5, B1), one used the system python3 for a text replacement (B21), and three runs paused for the account's usage limit (A1, A3, A4).

## manuscript-argument-map

- **R9 (false-alarm, wrong result).** The method did not say that two statistics (median, mean) or two experiments of one measure are two quantities, so A1 drew two spurious major conflicts, one of which the integrity check had dismissed for that reason. Fix: method.md names a quantity per statistic, cohort, experiment and denominator.
  - log.md: “The method does not say whether two statistics of one”
  - log.md: “so a major conflicting-quantity finding; it is two experiments”
  - overlap.md: “The integrity check listed the same difference and dismissed it”
- **R13 (unclear-instruction, wrong result).** The method did not say how a case report's clinical prose is shown (two weak not-shown flags on B22) or that a maintenance or future-work sentence does not attack a claim (A5). Fix: method.md gives case prose `shown_in: text` and makes future-work and upkeep sentences `qualifies`.
  - log.md: “two `not-shown` flags are weak.”
  - log.md: “as well be a `qualifies`. I kept `attacks`”
- **R16 (missed, wrong result).** Tensions a structural check cannot see: clustering on genes the clusters define, a 268-sample training set said to be 3:2 of 403, two "primary driver" claims naming different drivers, a Results "fluctuating change" that becomes a Discussion "reduction". The panels caught the first two. Fix: Not fixed: they need the meaning of the words, which the referee panel and the integrity check read; the `parts` check can now hold a stated split when the builder records it.
  - log.md: “A training set of 268 samples is said to be a 3:2 split”
  - log.md: “Also two "primary driver" claims (library”
  - log.md: “the check has no flag for this kind of shift”

## skills/manuscript-argument-map/scripts/argmap.py

- **R1 (false-alarm, wrong result).** "Every claim of the Abstract is a root" made background sentences (what is known, what others found) roots, and a root on citations alone was flagged major unsupported: 8 of the 42 noise findings (A1 3, A3, B1, B21, B22). Fix: A claim may be `background: true` (no root, asks nothing; refused on a root); a root resting only on citations is citation-only, minor, not unsupported; method.md says which Abstract sentences are background.
  - log.md: “These three are an effect of the rule, not a fault of the paper”
  - log.md: “That flag comes from the rule, and it is the weakest flag in the set.”
  - log.md: “That flag is an effect of the rule more than a fault of the paper.”
- **R2 (false-alarm, confusion).** One finding per flag flooded the authors: A4 had 25 causal-from-observation findings saying one thing. Fix: Three or more flags of one kind under one root claim are one finding listing every claim (`grouped`, `GROUPED`); A4's 32 findings are 13.
  - log.md: “25 of 32 flags are causal-from-observation”
- **R3 (false-alarm, wrong result).** Number words above twelve were not read ("Eighteen" against 18 drew a conflicting quantity, so the builder took the quantity out), nor "nearly fourfold" or a range ("95%–97%"), and a value that read as no number still raised a conflict; "doubled" with unit fold printed "doubled fold". Fix: `number_word` reads thirteen to ninety and compounds, `QUALIFIERS` and `RANGE` are read, one side that is no number raises no conflict, `written` prints a ratio word without its unit.
  - log.md: “`measure` knows no "eighteen"”
  - log.md: “"nearly fourfold" does not parse”
  - log.md: “the flag text then prints "doubled fold"”
  - log.md: “would be read as 95 and flag against the Abstract's 97%”
- **R4 (missed, wrong result).** A caveat answered only by reading the result again at a looser threshold (not significant at 95 %, "significant at a 90% confidence level") counted as answered, so the map lost one of B1's retraction reasons. Fix: An answer whose every node reads a looser threshold (LOOSER) leaves the attack unanswered, and the flag says why.
  - log.md: “The structure cannot show that the answer lowers the paper's own threshold”
- **R5 (missed, wrong result).** A title or Abstract claim listing phenotypes the Results never report (B22's microcephaly and hypotonia, which both panels raised) could not be flagged: one list is one node. Fix: `check` reads the paper's Results section (a structured Abstract's Results skipped) and flags each list item of a title or Abstract root it never names (absent-from-results, major).
  - log.md: “the map cannot show a missing item of a list”
- **R6 (missed, wrong result).** "An intervention on any route counts" let yeast experiments on the variant hide that nothing manipulated the step from lost function to the patient's disease, and pushed A1's builder to rewire links to get the right design. Fix: Each route from the claim down is judged by the design written nearest the claim; `design` may sit on a claim-to-claim link (method.md).
  - log.md: “the check counts "an intervention on any route"”
  - log.md: “Had R2 been placed under D12, the default intervention design”
- **R7 (missed, wrong result).** The loose group match read "DNase treatment" inside "no DNase treatment", so a one-sided comparison was missed. Fix: Two names that differ by a negation word (`NEGATIONS`) are never one group.
  - log.md: “the loose name match reads "DNase treatment" as inside "no DNase treatment"”
- **R8 (missed, wrong result).** Arithmetic the map could not hold: PC1 + PC2 = 65.35 % stated as 68.35 %, and phenotype counts that add to neither total (the integrity check caught the first). Fix: A quantity may name its `parts`; the check adds them up and flags a total they miss (arithmetic, major).
  - log.md: “Two inconsistencies the method cannot express”
- **R10 (false-alarm, wrong result).** A comparison with a cohort another paper measured was flagged one-sided (B21's Dutch figures, 3 noise findings). Fix: A citation's `about` under the claim counts as measured; method.md says to give it.
  - log.md: “whether a cited comparator counts as "measured" is a judgement”
- **R11 (false-alarm, wrong result).** Hedged guesses in the Discussion ("could be", "may reflect", "we posit") were flagged as causal claims from observation (9 noise findings), and variance-decomposition wording ("the primary driver") was typed causal (5). Fix: A hedged causal claim below the roots is not flagged; method.md types "the main driver of the variation" read off a decomposition as descriptive.
  - log.md: “"driver", "determinant", "dictated by", "led to", "attributable”
  - score.md: “flagged as causal claims from”
- **R12 (false-alarm, wrong result).** A headline resting on its own Results finding was flagged single-support (5 noise findings). Fix: single-support fires only when the one node is not a Results claim.
  - score.md: “a headline resting on its own Results finding”

## skills/manuscript-dashboard/scripts/collect.py

- **R14 (other, confusion).** The map repeated other stages: 76 of 158 findings make a point another stage of the same run made, so the authors would read one point two or three times. Fix: collect.py folds an AM finding that quotes another stage's passage into that finding (51 of 158 on the benchmark); the argument-map and peer-review SKILL.md send reworded repeats to the adjudication's merges.
  - overlap.md: “On the dashboard every one of these is a separate problem”

## skills/manuscript-dashboard/scripts/dashboard.py

- **R15 (other, confusion).** The graphs could not be read: the tab opened on the left edge of a graph up to 6,560 pixels wide with the root claims out of view and labels running out of their boxes; argmap.py's Mermaid page drew 9,206 to 21,333 pixels. Fix: One root's part at a time, links down the page, crossings cut by sweeps, the view centred, labels kept in their boxes, rings only where a flag is, an open node's links highlighted; one Mermaid diagram per root (the tab lives in manuscript-dashboard's assets/dashboard.html, which dashboard.py renders).
  - graph-review.md: “the pane is 706 pixels wide and opened on the left edge”
  - graph-review.md: “one strip 9,206 pixels wide”
