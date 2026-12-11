Where a run of manuscript-skills 0.86.0 (dbd164b) made its agent struggle: 8 defects, from `retro.py` (manuscript-retro). The 0.86.0 rerun of A3 in Codex: integrity check (with its reference and reporting substages), the default panel, the defender and the argument mapper all ran as fresh Codex sessions, and `runs.py validate --final` passed in 16 minutes. What hurt: the agent again wrote its own script to carry the grouped report items into decisions.yaml, and that script replaced every seat's own ask with its group's action, so a referee's request for the comparator's 3D mode never reached the report; the claim sampler found one cited sentence in a paper with about forty; and the argument map flagged procedure sentences as claims, 17 of its 54 findings dismissed at adjudication.

## skills/manuscript-argument-map/scripts/argmap.py

- **R3 (false-alarm, confusion).** Methods sentences that say what was done (the loss, the padding, the masking, the tiling, the crop sizes, a figure legend) were mapped as claims and flagged unsupported-intermediate, and design rationale ("permitting end-to-end GPU inference", "we avoided many of the discretization issues") was flagged causal-from-observation on an unrelated preprocessing sentence; the adjudication dismissed 14 for this reason, and the map's 251 nodes gave 54 findings. Fix: method.md: a sentence that reports what was done is evidence of the method or is left out, never a claim; argmap check raises no unsupported-intermediate on a Methods node that carries only other Methods nodes, and a causal claim supported only by Methods procedure is one minor "design choice not tested" flag per root, not a causal-from-observation finding each.
  - run-log.md:97: 2026-12-11T23:12:33+01:00 Map session 385.4 s. argmap check 251 nodes, 290 links, 18 roots, 74 flags. findings 54, stage_check pass. Style flags are node name versatile. Preserve generated record and prepend explicit reading guide. AM-48 parser false alarm, AM-49 unit equivalence unknown.
  - merges.json: “Describing a procedure or caption requires no independent causal contrast”
- **R4 (false-alarm, wrong result).** "between 0.1 and 0.9" and "0.1 - 0.9" were read as two values of one quantity (AM-48, major); RANGE reads "-", "to" and dashes, not "X and Y". Fix: RANGE also reads "between X and Y", "from X to Y" and "X and Y"; two ranges with the same ends agree, and a range agrees with a value inside it only when the quantity says so.
  - run-log.md:97: 2026-12-11T23:12:33+01:00 Map session 385.4 s. argmap check 251 nodes, 290 links, 18 roots, 74 flags. findings 54, stage_check pass. Style flags are node name versatile. Preserve generated record and prepend explicit reading guide. AM-48 parser false alarm, AM-49 unit equivalence unknown.
  - merges.json: “Both expressions specify the same overlap range from 0.1 to 0.9.”
- **R5 (false-alarm, confusion).** The 0.85.0 noise classes are still raised: a headline resting on its own Introduction restatement flagged single-support (AM-4), a future-work sentence ("Secondly, we could extend the concept of capsule networks") used as support and typed causal (AM-3, AM-29), and Introduction background left unlinked flagged (AM-50 to AM-52, dismissed as background). Fix: single-support also stays silent when the one node restates the root in another section (same quantity or most content words); check refuses a future-work sentence ("could", "will", "future work") as a supports source; unlinked flags skip Abstract and Introduction sentences.
  - merges.json: “Background need not provide direct evidence for the headline ranking.”
  - findings.json: “Secondly, we could extend the concept of capsule networks”

## skills/manuscript-integrity-check/scripts/scan.py

- **R6 (false-alarm, confusion).** The scan asked whether the journal wants a statement about the authors' use of an AI tool, quoting the sentence under the heading "Use of AI tools" that is that statement. Fix: A sentence under a declaration heading about AI use (AI tools, use of generative AI, LLM statement) is the disclosure: the scan names it as found and checks only what the venue asks it to contain.
  - manuscript-integrity-check: flag: Possible missing AI disclosure — dismissed: Use of AI tools describes both language and implementation assistance.
  - scan.md: “If the sentence describes the authors' own use of the tool, check whether the chosen journal asks for a statement about that use.”

## skills/manuscript-other-models/scripts/models.py

- **R7 (unclear-instruction, time).** `models.py check codex --model gpt-6` (a model family, not an id) answered that the CLI may be too old and should be updated; `check` without --model then reported the CLI ready with its default, gpt-6.3-astra. Fix: When a model is refused, say first that the name may not be a model id, run the default check and name the CLI's default model; advise an update only when the default also fails or the name is a known id.
  - run-log.md:27: 2026-12-11T23:00:58+01:00 models check gpt-6 failed: generic family name unsupported on ChatGPT. Use configured CLI default for the actual host model. Guard and numbers exit 1 for superlative and constants, availability 1 missing dataset route. sample_claims saw only [0, 1] intensity range, missed d
  - modelcheck.out: “Before choosing an older one, update Codex CLI”

## skills/manuscript-peer-review/scripts/workspaces.py

- **R1 (manual-work, wrong result).** The agent wrote decide.py (34 lines) to copy the verdict, triage and evidence of each Part 2 item (items.yaml) onto its member findings in decisions.yaml, because `workspaces.py adjudicate` takes decisions per finding and the grouping lives only in the items file. The script set each member's change_my_mind to the group's action, so the practitioner's own ask ("Cellpose 3D mode", in findings.merged.json) is in neither decisions.yaml nor the report. Fix: `adjudicate --items ITEMS.yaml` applies each item's group-level fields (triage, route, stage, severity, cost, placement, hand_to) to every finding it merges and never replaces a member's own concern or change_my_mind; check_findings --adjudicated lists each named thing (a method, setting, dataset, cohort, mode) that a member's concern or change_my_mind carries and the report item it merged into does not, for the adjudicator to keep or dismiss with a reason.
  - manuscript-peer-review/decide.py: 34 lines in the run folder
  - decide.py: “dec['change_my_mind']=item['action']”
  - findings.merged.json: “Cellpose 3D mode”

## skills/manuscript-reference-check/scripts/sample_claims.py

- **R2 (failed, wrong result).** `sample_claims.py --all` listed one cited sentence: it did not read citations written as nested brackets ("[[6], [7]]", about forty sentences) and read the value range "[0, 1]" as two citations. scan.py reads the same citations, so the two scripts parse citations differently; the agent rebuilt the list by hand. Fix: One citation reader for scan.py, sample_claims.py and guard.py (nested and plain brackets, ranges, superscripts, author-year), with scan.py's value-list rule (a bracket after "range", "to the", "=", or holding a decimal or a zero is values); a test feeds the same fixtures to all three and asks for the same citations.
  - run-log.md:27: 2026-12-11T23:00:58+01:00 models check gpt-6 failed: generic family name unsupported on ChatGPT. Use configured CLI default for the actual host model. Guard and numbers exit 1 for superlative and constants, availability 1 missing dataset route. sample_claims saw only [0, 1] intensity range, missed d
  - sample.out: “"cited_sentences": 1”
  - claims-all.yaml: “reference: '[0]; [1]'”

## skills/manuscript-retro/scripts/retro.py

- **R8 (false-alarm, confusion).** `retro.py collect` reported three findings.2.json files as workspaces built again; each is the attempt `stage_findings.py answer` writes by design (the findings unchanged, an `answers` list added). Fix: collect reads a new attempt's content: one that only adds `answers` (or `changes`) to the previous attempt is a hand-off answer and no signal.
  - manuscript-integrity-check/findings.2.json: built again beside findings.json
  - manuscript-reference-check/findings.2.json: built again beside findings.json
  - manuscript-reporting-check/findings.2.json: built again beside findings.json
