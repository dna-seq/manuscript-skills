Where a run of manuscript-skills 0.88.0 (1cdc2c3) made its agent struggle: 12 defects, from `retro.py` (manuscript-retro). The 0.88.0 rerun of A3 in Codex: integrity check (with its reference and reporting substages), the default panel with the software-and-methods main seat, the defender, the mapper and the map's second reader all ran as fresh Codex sessions, and `runs.py validate --final` passed in 37 minutes. The 0.86.0 defects it was built to fix held: the grouped items went in through `adjudicate --items` with no script of the agent's, the seats' own asks reached the report, the claim sampler read all 43 cited sentences, and the map's findings fell from 54 to 16. What hurt: the online scan had one route for arXiv DOIs and exited 3 twice; the venue catalogue's eLife entry lacks the Tools and Resources open-source rule its own dated notes record, so the panel was briefed without it; check_findings regrouped distinct report items by shared quotes; collect left a map finding unfolded and the agent collected twice; and the integrity skill's code-claims step had the agent write 174 not-settled ledger entries for code the run could not read.

## manuscript-integrity-check

- **R2 (missed, wrong result).** `venues.py show elife` printed "Open science and open source: not researched", while the catalogue's own dated re-check notes (journal-policies/open.md) quote eLife's Tools and Resources rule that relevant code must conform to the Open Source Definition, and suggest the entry be changed; the suggestion was never carried into venues.yaml. The panel was briefed from the catalogue; the agent found the rule only after the seats had started and added a desk note, against a paper whose code is under a non-commercial licence. Fix: Carry each re-check's "Differences and additions" into its catalogue entry or mark it declined with a reason; a test fails while a dated note's addition for a venue is neither in venues.yaml nor declined. `venues.py show` names an article type's own rules (software, resource, tools articles) and, for a venue with pending notes, prints them rather than "not researched".
  - venue.log: “**Open science and open source:** not researched.”
  - open.md: “relevant code must conform to the Open Source Definition and be deposited in an appropriate public repository”
  - desk-addendum.md: “The catalogue output supplied to the panel omits a category-specific rule”
- **R8 (misleading-instruction, time).** The run had no code (code_roots null; the repository was outside the benchmark's scope), but the paper names a GitHub repository, so the agent followed the step as written: it wrote code-audit.py to list 174 sentences as a code-claims ledger, every one `not-settled` with the same reason, ran `code_claims.py deps .` on a folder with no manifest and `code_claims.py check --code .`, which passed. The ledger carries no information the one line "no code was supplied" does not. Fix: The step applies when the run can read the code (a code root, a checkout, a deposited archive); when the paper names a repository the run cannot read, it is one "Not checked" line naming the repository and the claims that would need it, and no ledger. `code_claims.py check` given a code folder with no source files says so and refuses a ledger of only not-settled entries.
  - The instruction it followed, skills/manuscript-integrity-check/SKILL.md: "When the paper has a repository, every"
  - manuscript-integrity-check/code-audit.py: 14 lines in the run folder
  - A3-088-events.jsonl: shell: the agent wrote code-audit.py
  - run-log.md: “All 174 broadly inventoried software and benchmark sentences remain not-settled”
  - .manuscript-skills.yaml: “code_roots: null”

## skills/manuscript-argument-map/scripts/argmap.py

- **R6 (manual-work, confusion).** `argmap.py findings --reading` writes a grouped flag (four not-shown measurements under one root) under the first node's quote, "We replicated this failure on multiple machines", while the second reader's claim and change are about another node of the group (the in-house VisionLSTM comparison). The finding reads as a request about one passage that asks for another; the agent wrote a plain reading guide of all 16 items by hand. Fix: For a grouped flag, quote the node the reading's claim matches (or the reading's claim itself), and name the other nodes as "also"; when the reading picks one node of a group, the finding is that node's alone.
  - run-log.md: “Group AM-25 quotes replication on multiple machines but reader's change is about VisionLSTM”
  - stage-report.md: “4 measurements under one headline claim are reported but never shown”
- **R7 (missed, wrong result).** The second reader filled both `answered` and `change` on two items (the Abstract's end-to-end GPU inference, which Methods limits to an auxiliary variant; the Abstract's four wins, which mix in a zero-shot comparator), and `findings --reading` held both back as "answered in the paper". In each the answer sits in Methods or a caption while the Abstract still misleads, which is the reader's own change; the panel raised both points (PR-20, PR-5), so here only the map's corroboration was lost. Fix: The worksheet says an answer counts only where a reader of the flagged passage meets it (a Methods qualification does not answer an Abstract claim); `findings --reading` refuses an item with both `answered` and `change` filled, or keeps it as a minor finding naming the answer and where the claim still stands unqualified.
  - reading.yaml: “Clarify in the abstract that the full GPU pipeline uses simple thresholding in place of h-dome seed detection.”
  - reading.yaml: “Specify in the abstract that the reported Platy-CBG comparison uses zero-shot Cellpose-SAM.”
  - stage-report.md: “The Abstract leaves the GPU variant easy to confuse with the main pipeline.”

## skills/manuscript-dashboard/scripts/collect.py

- **R5 (failed, time).** `fold_argument_map` folds a map finding only into findings that do not yet carry the map's skill. An explicit merge had put AM-19 into PR-22, so AM-11, on the same Parhyale priority passage, found no destination and stayed apart; the agent wrote a second merges file and collected again (inventory.2.json, merges.2.json). Fix: Leave out of the destinations only the map's own records (skills exactly the map); a finding that already absorbed a map finding stays a destination for others on its passage. A test folds two map findings on one passage, one of them merged explicitly.
  - manuscript-peer-review/inventory.2.json: built again beside inventory.json
  - manuscript-peer-review/merges.2.json: built again beside merges.json
  - run-log.md:220: - 2026-12-12T19:39:43+01:00 — Collect succeeded but missed AM-11 despite sharing the Parhyale priority passage. collect.py fold_argument_map excludes any destination that already includes the map among its skills. PR-22 had already absorbed AM-19. Explicitly merge AM-11 as well, keep prior files, co
  - collect.py: “others = [f for f in inventory["findings"] if MAP_SKILL not in f["skills"]]”

## skills/manuscript-integrity-check/scripts/runs.py

- **R9 (other, confusion).** After `stage_findings.py answer` recorded the panel's hand-offs on the integrity and reference stages, the agent finished those stages again so that run.json would read the new findings attempt; `runs.py finish` overwrote each stage's finished_at, so the stages read 34.8 and 34.0 minutes instead of about 11 and 6, in the run record and in this retro's stage times. Fix: `stage_findings.py answer` updates the stage's counts itself; a second `finish` of a stage whose report has not changed keeps the first finished_at and records `answered_at`; stage times read the first finish.
  - manuscript-integrity-check: 34.8 minutes, status partial
  - manuscript-reference-check: 34.0 minutes, status partial
  - run-log.md: “Those acknowledgements updated the manifest finish times”

## skills/manuscript-integrity-check/scripts/scan.py

- **R1 (failed, time).** scan.py looks up an arXiv DOI (10.48550/...) only through arXiv's export API. When that host did not answer (here the benchmark's blindness filter refused it), six cited references stayed unanswered, the scan exited 3, and `--retry-unanswered` asked the same host again and exited 3 again. The DOI's own registrar (DataCite) answered all six at once when the agent queried it with a script of its own (doi-text.py). Fix: Give every identifier class a second route: an arXiv DOI that arXiv does not answer is resolved through DataCite (api.datacite.org, or doi.org content negotiation), as any DOI whose first service fails is tried at its registrar; `--retry-unanswered` tries the next route rather than the same one, and the report says which route answered. A test serves a refusing first host and expects the second to answer.
  - manuscript-reference-check/doi-text.py: 29 lines in the run folder
  - A3-088-events.jsonl: shell: the agent wrote doi-text.py
  - scan2.log: “doi:10.48550/arxiv.2205.09904 (arXiv did not answer.)”
  - run-log.md: “scan2 exit 3 again, same six intentionally blocked endpoints”
- **R11 (false-alarm, confusion).** Two sentences that say "currently" and "has so far received" with a bracketed citation ("[[28]]") and no number were flagged as "a figure said to be current" whose count changes; the agent dismissed both as citation numbers read as quantities. The undated "so far" is a fair list-only point, but the flag names a figure that is a citation. Fix: Read citations (bracketed, superscript, author-year) out of the sentence before looking for a figure; with no figure left, say "a statement said to be current carries no date" and keep it list-only.
  - manuscript-integrity-check: flag: The automatic scan interpreted some citation numbers as current quantities — dismissed: The bracketed values in Design choices and Core Architecture identify sources. They do not measure a changing resource.
  - scan.md: “A figure said to be current carries no date”

## skills/manuscript-peer-review/scripts/check_findings.py

- **R3 (false-alarm, confusion).** After `adjudicate --items` had put the 62 findings in 23 report items, `check_findings.py --adjudicated` still grouped them by shared text into 20 groups, joining items with different root causes because their findings quote the same sentence: the zebrafish annotation rules with the training-speed claim (both quote the Abstract's dataset sentence), averaging with the choice of Cellpose-SAM mode, and partition timing with the phase-ablation controls. The agent kept the 23 items in the report against the check's grouping. Fix: Once findings carry a report item (`report_item` from `adjudicate --items`) or a group label, group by it alone; findings of different items that share a quote are listed as "same passage, different point" for the adjudicator to merge or keep, never merged by the check.
  - adjudicated-check.md: “fall into 20 groups that share text, a group label or a near-identical concern”
  - adjudicated-check.md: “It comes from findings SW-10, FP-11, SW-25 and SK-22”
  - run-log.md: “It joins annotation and training speed, averaging and mode selection, and partition timing and phase controls.”

## skills/manuscript-peer-review/scripts/workspaces.py

- **R4 (false-alarm, time).** The new `asks_left_out` list named five asks as dropped because their compound words were absent from the item, although the item named the head word: "Zernike-parameterized" against an item naming a Zernike filter, "GPU-based" against one naming GPU inference, "high-IoU" against "strict-overlap". The agent rewrote the items to the seats' spellings and ran adjudicate again with --replace. Fix: A hyphenated or compound specific counts as named when its content part is named (Zernike, GPU, IoU), and a modifier part (-based, -parameterized, -wise, high-, low-) is no specific of its own; test with compounds from several fields (gene-level, dose-dependent, ICU-based).
  - adjudicate.log: “its own ask names Zernike-parameterized, which the item does not”
  - adjudicate.log: “its own ask names GPU-based, which the item does not”
  - run-log.md: “because the summary used synonyms or omitted Fourier”

## skills/manuscript-reference-check/scripts/support.py

- **R12 (false-alarm, time).** support.py read "using not only the outputs but also the intermediate representations" as pointing the other way from the claim it supports (the "not" of "not only ... but also"), and exited 1 on both passes; the agent inspected it by hand as a false alarm. Fix: The polarity lexicon reads correlative and contrastive frames as no negation ("not only ... but also", "not just", "no less than", "nothing but"), tested on sentences from several fields; a polarity flag alone never sets the exit code.
  - run-log.md:57: - 2026-12-12T19:08:35+01:00 — support.py exit 1 for A22 polarity (not only ... but also), inspected as possible false alarm. Four other passages located. 38 unavailable or too little text. No external full text. No policy_watch live call allowed. Terminal output clipping addressed with shorter reads
  - support2.md: “The passage points in a different direction from the claim (claim A22)”

## skills/manuscript-retro/scripts/retro.py

- **R10 (false-alarm, confusion).** `retro.py collect --transcript` counted a "Run is busy" refusal where the agent had printed runs.py's source (a line-numbered grep showing the message's own code); no command was refused. Fix: Count a busy refusal only for a runs.py (or stage script) invocation whose output begins with the refusal, not a line of source text that contains it (line-numbered or inside quotes).
  - A3-088-events.jsonl: command: S=~/.codex/plugins/cache/manuscript-skills/manuscript-skills/0.88.0/skills; I=$S/manuscript-integrity-check; R=$I/references; P=$S/manuscript-peer-re → 195:            typer.echo(f"Run is busy: {self.run}. Another writer held it for {LOCK_WAIT} s; retry once it finishes. "
