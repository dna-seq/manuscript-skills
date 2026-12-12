Where a run of manuscript-skills 0.88.0 (1cdc2c3) made its agent struggle: 17 defects, from `retro.py` (manuscript-retro). The 0.88.0 rerun of A4 in Codex: integrity check (with its reference and reporting substages), the default panel (evidence-statistics, skeptic, practitioner), the defender, the mapper and the map's second reader as seven fresh Codex sessions, and `runs.py validate --final` passed in 37 minutes (15 for 0.86.0). The 0.86.0 defects it was built to fix held: the Part 2 items went in through `adjudicate --items`, `check_findings --adjudicated` passed 65 of 65, and the Chen centre point reached the ranked list. What hurt most: adjudication narrowed 42 partly answered concerns to the defender's open part as drafted, which dropped a sound referee point (the quality rule penalising the random-primed protocols the paper itself recommends) and the single oligo-dT study; the new asks check read neither an item's options nor cited authors as context, so the agent rewrote Part 2 three times with scripts of its own; the rendered report repeated each decision's action in its options; and the agent wrote ten helper scripts, for passages, publication dates, seat command audits, map cross-references and cross-stage merges.

## manuscript-argument-map

- **R15 (unclear-instruction, confusion).** Step 3 says to give the reading worksheet to a fresh agent to fill, but `models.py run` returns only the files a seat creates, and leaves a given file it changed in the copy. The agent saw this beforehand and had the reader write completed.yaml, then carried it back by hand. Fix: The step gives the command: the worksheet goes in as reading.yaml, the reader writes completed.yaml (`--expect completed.yaml`), and `argmap.py findings --reading` takes it from the reader's workspace; or `models.py run --return FILE` copies back a named given file the seat changed.
  - run-log.md: “Will give the worksheet as a separate input and request a new completed filename because models.py retains only newly created outputs.”
  - models.py: “and changed is reported and left as it was”

## manuscript-peer-review

- **R1 (misleading-instruction, wrong result).** 42 of 65 concerns came back partly answered, and `adjudicate --draft-decisions` offered each defender's open part as the narrowed concern; the agent kept them as drafted, as the text says. Where the defender's answering quote was the other side of the tension the concern named, the narrowing dropped the point itself: two referees said the whole-library NG80 rule penalises random-primed libraries (EV-12, FP-8), and the defender answered with the paper's own recommendation of those protocols for exploratory work, so both concerns were cut to a depth-matched coding comparison and the referee's point (R1.4b, judged sound) reached no report or finding. EV-3 and SK-1 lost "oligo-dT has one study" the same way. Nothing listed what a narrowing removed: `asks_left_out` reads asks only. Fix: The text says a narrowed concern keeps every point the answering text does not answer, and that a passage stating the claim the concern finds contradicted (a recommendation the rule works against, a limitation the Abstract ignores, a threshold the Methods apply differently) answers nothing; the defender's brief says the same. `adjudicate` lists `narrowed_away`: each specific of a member's `original_concern` (as `named_terms` reads asks, plus its subject nouns) that neither the narrowed concern nor the defence quote holds, for the adjudicator to restore or to say why it was answered. Test it with concerns from several fields where the answering quote is the conflicting statement.
  - The instruction it followed, skills/manuscript-peer-review/references/adjudication.md: "Narrow it to the part the defence left open"
  - findings.adjudicated.json: “Whole-library NG80 penalizes random-primed libraries for capturing abundant noncoding molecules that EB excludes by design.”
  - findings.adjudicated.json: “The quality rule rewards removing abundant noncoding transcripts even if exactly the same coding fragments are recovered.”
  - defence.json: “For such purposes, whole-transcriptome random-primed (WRR) protocols are more suitable.”
  - findings.adjudicated.json: “and oligo-dT has one study”
- **R4 (misleading-instruction, time).** The table tells a decision's `action` to name both ways forward, and `stage_findings.py` prints the action and then each option as a numbered line, followed by "This choice is yours." The agent built each action as "option 1. Alternatively, option 2" (refine.py), and Part 2 repeated every alternative twice; it then shortened 16 actions by script (condense.py), which set off R2. Fix: With `options`, the action is one short sentence naming the choice ("Narrow the claim or repeat the analysis in plasma"), and the options carry each way whole; output-format.md says so, and `stage_findings.py check` warns on an action that holds an option word for word.
  - The instruction it followed, skills/manuscript-peer-review/references/output-format.md: "`decision: true`; `action` names both, the narrower claim first"
  - manuscript-peer-review/condense.py: 47 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote condense.py
  - run-log.md: “The generated report repeats decision actions verbatim in numbered options and appends a stock sentence.”
  - refine.py: “f['action']=x+' Alternatively, '+y[0].lower()+y[1:]”

## skills/manuscript-argument-map/scripts/argmap.py

- **R16 (missed, wrong result).** The second reader filled both `answered` and `change` on the six blood cell types said to dominate "across all studies" (the deconvolution covered only the datasets classed free of DNA), and `findings --reading` held it back as answered in the paper. The panel raised the point (PR-16), so only the map's corroboration was lost. Fix: As A3-088 R7.
  - reading.yaml: “Specify that the six hematopoietic cell types together accounted for an estimated 69.28% of cfRNA”
  - argument-map.json: “answered in the paper”
- **R17 (manual-work, confusion).** Two grouped findings (AM-4 under the Abstract's reproducibility claim, AM-7 under the benchmark claim) quote their headline node while the second reader's claim and change are about one node of the group (the DNase attribution; the biotypes dictated by priming, with one oligo-dT study); the agent read every node of both by hand before merging them. Fix: As A3-088 R6.
  - findings.json: “4 causal claims under one headline claim rest on observation only”
  - run-log.md: “Read all map points including the multiple nodes in AM-4 and AM-7.”

## skills/manuscript-dashboard/scripts/collect.py

- **R6 (manual-work, time).** `collect.py` folds a map finding into another stage's finding on its passage, but proposes nothing for findings of two other stages on one passage or one hand-off (IC-3 with PR-3, IC-7 with PR-7, RF-3 and RP-7 with PR-22, the hand-offs `stage_findings.py answer` had just recorded). The agent wrote join.py to list 20 merges. Fix: `collect.py` writes `merge_candidates`: findings of different stages that quote one sentence, or that a recorded hand-off answer links (`--record`), with the one to keep; `--merge-candidates` takes them, and the agent edits only the exceptions.
  - manuscript-dashboard/join.py: 34 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote join.py
  - join.py: “merge('PR-3','IC-3')”

## skills/manuscript-dashboard/scripts/stage_findings.py

- **R5 (other, confusion).** The rendered report doubles the stop after a quote that ends a sentence ("... original study.”.", four times in the final reports) and leaves the item's `section` out of the line, so the agent added a location guide to the reporting report by hand and, in the peer review, pasted each section into the detail by script (refine.py, then condense.py into brackets). Fix: `_where` drops the closing stop when the quote ends in one (. ? !), and the line names the section after the quote ("(Results, Library composition)"); a test renders a quote ending in a stop and an item with a section.
  - manuscript-reporting-check/findings.2.json: built again beside findings.json
  - manuscript-reporting-check/stage-report.2.md: built again beside stage-report.md
  - run-log.md: “Its Markdown omits the section field, appends This choice is yours even to factual questions, and doubles punctuation after full quotes.”
  - stage-report.2.md: “original study.”.”
  - refine.py: “f['detail']=f['section']+'. '+f['detail']”

## skills/manuscript-integrity-check/scripts/scan.py

- **R13 (manual-work, time).** The paper's eligibility rule ("published prior to February 2024") needed the cited studies' online dates, and scan.py keeps years only; the agent wrote cited-abstracts.py to ask Crossref for each record's online and print dates (and abstracts, which Crossref did not have for the two that lacked them). Fix: Keep each record's full online and print dates in scan.json beside the years, and list them when the paper states an eligibility window or a search date, so a date rule is checked from the scan.
  - manuscript-reference-check/cited-abstracts.py: 16 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote cited-abstracts.py
  - cited-abstracts.py: “'published-online','published-print','abstract'”
  - scan.py: “The record's print and online years beside `resolved_year`”

## skills/manuscript-other-models/scripts/models.py

- **R14 (manual-work, confusion).** To report whether the seven fresh sessions ran cleanly, the agent wrote seat-commands.py to read each seat-run.stdout.txt and count shell commands that exited non-zero; `models.py run` records the session's status but not its failed commands. Fix: `models.py run` reads the CLI's event stream (Codex `exec --json`, Claude's stream-json) and writes `commands: {run, failed: [command, exit code, last output line]}` into seat-run.json, said in the "Seat finished" line.
  - seat-commands.py: 13 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote seat-commands.py
  - seat-commands.py: “if i.get('exit_code')!=0”
  - run-log.md: “Audited command exit records across the seven fresh workspaces.”

## skills/manuscript-peer-review/scripts/workspaces.py

- **R2 (failed, time).** `asks_left_out` looks for a member's specifics in an item's summary, detail, action and quote, never in its options. After the agent shortened each decision's action and kept the details in the options, six asks were listed as dropped although their words were in the options; the agent moved the words back into the short actions and details with a script (condense.py) and ran adjudicate again. Fix: Read an item's `options` (and `owner` hand-off text) with its summary, detail and action; a test item whose specific sits only in option 2 passes.
  - manuscript-peer-review/findings.2.json: built again beside findings.json
  - manuscript-peer-review/stage-report.2.md: built again beside stage-report.md
  - manuscript-peer-review/condense.py: 47 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote condense.py
  - run-log.md: “workspaces.py checks action but ignores options even when the words are there.”
  - condense.py: “# The panel asks checker looks only in detail and action.”
  - workspaces.py: “("summary", "detail", "action", "quote")”
- **R3 (false-alarm, time).** The first `--items` pass listed 15 asks as left out. Several named only the cited works a seat gave as context for its ask (Verwilt, Li; Wood, Lu, Langmead; Larson, Vorperian, Nesselbush; a DOI), others compounds again (long-RNA, DNA-specific, 35-mer). The agent wrote refine.py to paste the names into the items' options and details, which then needed the condensing of R2. Fix: Author surnames (a run of capitalised names before "and colleagues", "et al.", a year or a citation, or names in the paper's reference list) and DOIs or URLs are context, listed apart as "named for context" and never as a dropped ask; with A3-088 R4's compound rule. Test on asks from several fields that cite their sources.
  - manuscript-peer-review/refine.py: 44 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote refine.py
  - grouped.txt: “its own ask names Verwilt, Li, which the item does not”
  - grouped.txt: “its own ask names 1038/s41467-025-58157-y, Moufarrej”
  - run-log.md: “The first items pass flagged 15 missing named specifics, including source names used for context”
- **R7 (manual-work, time).** `adjudicate --reference` puts a reference-check finding on each concern quoting its sentence, but nothing does the same for the argument map, whose findings the skill says are read at adjudication. The agent wrote weighting.py to add the map's node quotes to 30 concerns' verdict_evidence by a hand-made table of nodes. Fix: `adjudicate --map argument-map.json` lists, per concern, the map findings and graph-only flags whose nodes quote its sentence (`map_evidence`), as `--reference` does, for the adjudicator to cite or set aside.
  - manuscript-peer-review/weighting.py: 38 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote weighting.py
  - weighting.py: “The argument reading supports this point”

## skills/manuscript-reference-check/scripts/support.py

- **R8 (manual-work, time).** With the sources in the cache, the agent wrote read-cited.py to search each source's sentences by pattern and copy-passages.py to write the chosen sentences, joined by " ... ", into claims.yaml for all 35 claims and an additional set; the ellipsis joins then met R11. Fix: `support.py passages CLAIMS --terms` lists, per claim, the cached source's sentences ranked by the claim's words and numbers with their index, and `support.py quote CLAIMS ID=N[,M]` writes the chosen sentences into the claim (adjacent ones joined whole, distant ones refused with their distance).
  - manuscript-reference-check/copy-passages.py: 24 lines in the run folder
  - manuscript-reference-check/read-cited.py: 17 lines in the run folder
  - A4-088-events.jsonl: shell: the agent wrote read-cited.py
  - A4-088-events.jsonl: shell: the agent wrote copy-passages.py
  - copy-passages.py: “c['quote']=' ... '.join(parts)”
  - run-log.md: “Manually chose passages for all 35 sentences”
- **R9 (slow, time).** The first fetch, with a 25-second budget per source, took about 16 minutes: a source waiting on a busy host is not charged for the wait, so one stopped after 168 s. Sources it kept as abstracts gave full text at an 80-second budget (reference 1: an abstract of 1,687 characters, then 94,562 characters), and the agent ran two more fetches into separate cache folders to recover three full texts. Whether the budget ended the full-text request of reference 1 is not shown: only two sources say their budget ran out. Fix: Give the fetch a wall-clock limit as a whole (waits included) beside the per-source budget, and say in the report when a source is kept as an abstract because its full-text request ran out of time, so the next run asks again for the full text into the same cache; find out first whether reference 1's abstract came from a cut request.
  - fetch.txt: “it stopped after 168 s, 143 s of them waiting for a busy host”
  - fetch.txt: “abstract, 1687 characters”
  - focused2.txt: “full text, 94562 characters”
  - run-log.md: “The 25-second source budget excluded time waiting on a busy host, so one timeout took 168 seconds.”
- **R10 (false-alarm, time).** Four claims were flagged for numbers the source need not hold: the paper's own count of its studies ("15 published studies"), a software version ("version 2.1.2", read as 2.1), a resource's release ("Tabula Sapiens 1.0") and the paper's own reanalysis results (31% and 87%) cited for a sentence about processing. The agent checked each by hand. Fix: Read a version string whole and never ask it of a paper (version, v, release, a number after a tool's name); ask a number only when it sits in the clause the citation supports, not in the paper's own counts or results ("we", "our", "here", "this study", a count of the paper's own datasets); a test on sentences from several fields.
  - run-log.md:171: - 2026-12-12T20:03:05+01:00 Both offline support gates returned 1 for mismatches. Ellipses joined passages too far apart in A11 and A6r20. Recheck adjacent sentences for A11 and the paired-specimen caption for A6r20. A2 polarity is a word-list false alarm about comparable accuracy. A6 uses a count a
  - support-final.md: “The claim gives 15, which the passage does not contain.”
  - support-final.md: “The claim gives 2.1, which the passage does not contain.”
- **R11 (false-alarm, confusion).** "predicted gestational age with comparable accuracy to ultrasound" was read as stating no association against a claim of prediction, and the gate exited 1 on every pass; the agent set it aside as a word-list false alarm. Fix: As A3-088 R12: "comparable", "similar to", "as accurate as" said of a method's performance against a reference are no null finding; a polarity flag alone never sets the exit code.
  - run-log.md:171: - 2026-12-12T20:03:05+01:00 Both offline support gates returned 1 for mismatches. Ellipses joined passages too far apart in A11 and A6r20. Recheck adjacent sentences for A11 and the paired-specimen caption for A6r20. A2 polarity is a word-list false alarm about comparable accuracy. A6 uses a count a
  - support-final.md: “The passage states no difference or association, but the claim states an association.”
- **R12 (false-alarm, time).** A quote of three accurate sentences joined by " ... " was reported "not found" with "the quote may be misquoted", because its last part lay further from the others than the joining allows; the report did not say the parts were found. The agent shortened the excerpts (A11, A6r20) and ran the gate again. Fix: When every part of a joined quote occurs in order but too far apart, say "each part found, N words apart: quote the parts as separate passages" instead of "not found".
  - run-log.md:171: - 2026-12-12T20:03:05+01:00 Both offline support gates returned 1 for mismatches. Ellipses joined passages too far apart in A11 and A6r20. Recheck adjacent sentences for A11 and the paired-specimen caption for A6r20. A2 polarity is a word-list false alarm about comparable accuracy. A6 uses a count a
  - support.md: “was not found in the source text.”
  - run-log.md: “Passage checking treated distant parts of two accurate excerpts as missing”
