Where a run of manuscript-skills 0.88.0 (1cdc2c3) made its agent struggle: 10 defects, from `retro.py` (manuscript-retro). The 0.88.0 rerun of B22 in Codex: integrity check (with its reference and reporting substages), policy fit, the default panel (evidence-statistics, skeptic, practitioner), the defender, the source skeptic, the mapper and the map's second reader as seven fresh Codex sessions, and `runs.py validate --final` passed in 31 minutes (15 for 0.86.0, which ran no reference or reporting substage). The 0.86.0 defects it was built to fix held: support.py took the sampler's claims, the map no longer called ataxia absent, and collect folded all three map findings into the stages that held their passages. What hurt: `adjudicate --items` refused the severity `unknown` that the report's own table gives an uncertain item; the full-text fetch took nearly eight minutes for three full texts out of 21; the catalogue had no entry for the target journal and `venues.py show` answered its name with two hundred keys; and the known defects of the A3-088 and A4-088 runs recurred (stage times overwritten by a second finish, a doubled stop after a quote, an ask check reading the pronoun "I" as a specific, support.py's number and ellipsis false alarms).

## manuscript-integrity-check

- **R10 (unclear-instruction, time).** The end-of-stage checklist says to add each finding with `stage_findings.py add`; the stage-findings reference says items files written whole work too. The agent wrote each stage's items file whole, as the reference allows, then read the checklist's sentence as a requirement and ran `add` once per finding for all six stages (checked-entries.yaml beside each items file), a second check of findings the write had already checked. Fix: The checklist says what stage-findings.md says: build the items file with `add` (each finding checked as it goes in) or write it whole; the write checks every record either way, so a whole file needs no second check.
  - run-log.md: “I noticed the shared checklist also calls for stage_findings.py add on individual entries.”
  - project-workflow.md: “Add each finding”
  - stage-findings.md: “Several items files written whole”

## skills/manuscript-dashboard/scripts/stage_findings.py

- **R9 (other, confusion).** Every rendered report puts a second stop after a quote that ends its own sentence; the agent kept it so the findings' evidence would still match the report. Fix: As A4-088 R5.
  - run-log.md: “stage_findings inserts a second period after quotes ending with punctuation”
  - stage-report.md: ““Informed consent was obtained from the proband's parents.”.”

## skills/manuscript-integrity-check/scripts/runs.py

- **R8 (other, confusion).** After `stage_findings.py answer` recorded the panel's hand-offs, the agent finished the integrity, reference and reporting stages again; `runs.py finish` overwrote each finished_at, so they read 29.4, 29.0 and 28.8 minutes instead of 12, 11 and 3. The agent noted the overwrite in its log. Fix: As A3-088 R9.
  - manuscript-integrity-check: 29.4 minutes, status partial
  - manuscript-reference-check: 29.0 minutes, status partial
  - manuscript-reporting-check: 28.8 minutes, status completed
  - run-log.md: “Registering new versions that differ only by answers and refreshing the three stage finishes.”

## skills/manuscript-journal-adapt/scripts/venues.py

- **R4 (failed, confusion).** The target journal (Molecular Genetics & Genomic Medicine, a Wiley journal) has no entry in the catalogue. `venues.py show` given its name exited 2 with every one of about two hundred keys, among them a different genomics journal and the publisher's own entry (`wiley`); the agent read the list, found no entry and briefed the seats with no rules. Under the benchmark's blindness it could not read the journal's pages, so the skill's step for a journal not in the catalogue could not run; what the script could have said (no such journal, the publisher's entry, the nearest names) it left to the agent. Fix: `show` (and `stale`) take a journal's name as well as its key, matched against each entry's name and aliases; for a name with no entry they print the nearest few names, the publisher's entry when one matches a word of the name or the user names the publisher, and the peer-review step to follow for a journal not in the catalogue, never the whole list of keys.
  - run-log.md:6: - 2026-12-12T20:20:31,580340885+01:00 Read both companion skills. The grep of scan.py piped to head printed broken pipe when head finished, no missed check. Confirmed all 21 references carry DOIs. The venue catalogue lists a different Genomic Medicine journal only. Omitted live journal and general i
  - catalogue.log: “unknown venue 'Molecular Genetics & Genomic Medicine'”
  - run-log.md: “venues.py show with the full journal name exited 2, no such key.”

## skills/manuscript-peer-review/scripts/check_findings.py

- **R3 (false-alarm, confusion).** After `adjudicate --items` had put the 49 surviving concerns in 19 report items, `check_findings.py --adjudicated` still sorted them by shared text into 15 groups and told the agent to merge groups that share a root cause; the agent set the clustering aside and kept its 19 items. Fix: As A3-088 R3.
  - run-log.md: “Script similarity clustering gives 15 groups, but the explicit adjudication distinguishes 19 actionable root causes”
  - check-adjudicated.md: “fall into 15 groups that share text”

## skills/manuscript-peer-review/scripts/workspaces.py

- **R1 (failed, time).** The agent wrote its Part 2 items with the severity the report uses for an uncertain point (`unknown`, as the table in output-format.md maps it), and `adjudicate --items` passed it through to the groups unchanged, then refused all five (PR-9, PR-10, PR-11, PR-12, PR-18) because check_findings.py knows only `uncertain`. The agent wrote the same five groups again by hand with `uncertain` and kept `unknown` in the items. Fix: `ITEM_SEVERITY` translates every severity stage_findings.py accepts (`unknown` to `uncertain` among them), and a test feeds each value stage_findings.py accepts through `item_groups` and `check_findings`, so the two vocabularies cannot drift apart again.
  - run-log.md:156: - 2026-12-12T20:48:37,790300489+01:00 Adjudication succeeded using explicit uncertainty overrides. Reread the six automatically linked verdicts against RF-1 and RF-2 and recorded why two shared-sentence matches are about a different issue. Restored allele and Kuo specifics to four asks. For the fift
  - judge.log: “Group PR-9 sets severity to 'unknown', which check_findings.py refuses”
  - run-log.md: “The output-format.md table says unknown for uncertain.”
  - output-format.md: “| severity `blocker`, `major`, `optional`, `uncertain` | `blocker`, `major`, `info`, `unknown` |”
- **R2 (false-alarm, time).** `asks_left_out` listed five asks; four were real (the allele names p.Arg341His and p.Arg370Trp, the author Kuo) and the agent restored them. The fifth (FP-8) named "I", the pronoun in the seat's own ask, as a specific the item lacked; the agent rewrote the item in the first person to clear it. Fix: As A3-088 R4: a specific is a word with a digit, or a capitalised word that is not a sentence's first, a pronoun ("I") or a word of the paper's parts; the class fix is a stop list of capitalised function words, tested on asks written in the first person.
  - run-log.md:156: - 2026-12-12T20:48:37,790300489+01:00 Adjudication succeeded using explicit uncertainty overrides. Reread the six automatically linked verdicts against RF-1 and RF-2 and recorded why two shared-sentence matches are about a different issue. Restored allele and Kuo specifics to four asks. For the fift
  - judge-2.log: “its own ask names I, which the item does not”
  - run-log.md: “For the fifth the checker treated the pronoun I as a missed scientific term.”

## skills/manuscript-reference-check/scripts/support.py

- **R5 (false-alarm, time).** support.py exited 1 on every pass for four numbers. Two (the 37 synthetases, read against abstracts only) are a fair prompt to read the full text. The other two are numbers no source needs to hold: the gene's catalogue identifier written in the paper ("MIM: 123859") and the paper's own spotting volumes and dilutions in a method sentence citing the selection principle (10 uL, 1:10, 1:100, 0.1 %). Fix: As A4-088 R10: numbers inside an identifier (MIM, OMIM, accession, catalogue, version and release numbers) and the paper's own quantities in a method sentence whose citation is for a principle are not compared with the source; the gate fails only on a borrowed number.
  - support-final.md: “The claim gives 123859, which the passage does not contain.”
  - support-final.md: “The claim gives 10, 1, 10, 1, 100 and 0.1, which the passage does not contain.”
  - run-log.md: “support.py final still exits 1 on the documented number flags.”
- **R6 (false-alarm, time).** A quote of three accurate passages of Botta et al. joined by " ... " was reported "not found" with "The quote may be misquoted", although each part is in the source; the agent split it by patient into extra.2.yaml and ran support.py again. Fix: As A4-088 R12.
  - manuscript-reference-check/extra.2.json: built again beside extra.json
  - manuscript-reference-check/extra.2.log: built again beside extra.log
  - manuscript-reference-check/extra.2.md: built again beside extra.md
  - manuscript-reference-check/extra.2.yaml: built again beside extra.yaml
  - extra.md: “was not found in the source text.”
  - run-log.md: “all text visible but spans too far apart for matching together”
- **R7 (slow, time).** `support.py --fetch-only --source-budget 25` took 7 minutes 44 seconds for 21 DOIs and kept 18 of them as abstracts, several of which the report itself says are full texts in PubMed Central that neither Europe PMC nor NCBI returned in time; 35 of 49 comparisons stayed unsettled and the stage was left partial. Fix: As A4-088 R9; and a source PubMed Central lists as full text and that came back as an abstract is fetched again at the end with a longer budget before the report calls it abstract-only.
  - run-log.md: “The 21 DOI text fetches took 7m44s. Three full texts and 18 abstracts.”
  - support-final.md: “but neither Europe PMC's API nor NCBI's returned it”
