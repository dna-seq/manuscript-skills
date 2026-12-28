Where a run of manuscript-skills 0.102.0 made its agent struggle: 19 defects, from `retro.py` (manuscript-retro). The blind 0.102.0 run on A8 in Codex: five stages and eight sessions in 47 minutes, validated with no problem. What hurt most: the first mapper could not open its files (fixed on main since), the number check missed parts that do not add up and a p-value beside R-squared, the length check reported a paper within the limit as nearly twice over it, and a map finding came back as a duplicate after a merge. The other run of the pair (A7) hit most of the same; where both did, both are quoted.

## manuscript-argument-map

- **R2 (unclear-instruction, confusion).** Step 4 of the skill said an item becomes a finding only when the reading finds no answer, while the script and the worksheet keep an item whose reader wrote a change beside an answer. Both coordinators noticed, kept the script's verdict and wrote the mismatch down; followed literally, the text would have dropped all four findings of one map. Fix: Done on main in af76c8a: the text says what the script does.
  - run-log.md: “Step 4 prose says no answer. Kept the script’s four without filtering, documenting the mismatch.”
  - run-log.md: “Mechanical reading gate in argmap.py treats an answer plus change as a partial answer, per worksheet.”

## manuscript-reference-check

- **R13 (unclear-instruction, time).** scan.json gives each of the 65 references title_check: not_compared, so the agent compared every title with its record by hand, though the scan had compared them all (title_similarity 1.0, and the report's table says how closely each title matches). The field is about BibTeX title fields only, which one table row in the reference says. Reproduced on main: every entry of a plain reference list reads not_compared. Fix: Set title_check from the comparison made: same or differs from title_similarity for a plain entry, not_compared only when no record or no title was found. No reader should need the table to learn that the check ran.
  - run-log.md: “All 65 DOIs resolved but title_check was not_compared for all, so compared titles to actual Crossref records manually.”
  - identity-checks.md: “`same`, `differs` (passes the fuzzy match, not the strict one), `no_title`, `not_compared`”

## skills/manuscript-argument-map/scripts/argmap.py

- **R1 (blocked, blocks the run).** In both runs the first mapper session read nothing and wrote no map: its brief said to run no command, and Codex opens a text file only through a shell command. It tried an image reader, an invalid patch and a missing file server, then ended (3.0 and 2.6 minutes). Each coordinator rebuilt the folder and pasted the method and the paper into the brief by hand, for the second reader too. Fix: Done on main in af76c8a: both briefs allow reading and writing through the shell and ask for no check of the agent's own. Left to do: hold every generated brief to it with a test (no brief forbids all commands while its inputs are files).
  - run-log.md:305: a line of the agent's log
  - brief.md: “Run no command and write no other file”
  - brief.md: “Run no command and write no other file”
  - run-log.md: “Its generated brief prohibits all commands and the session could not read local text files.”
  - run-log.md: “Original 'Run no command' brief conflicts with local Markdown access in Codex.”
- **R15 (failed, time).** argmap.py check refused a map of 144 nodes because one citation carried background: true, which only a claim may carry. The mapper followed the method: it says to give background: true to a sentence that states what others found, which is also what a citation is. The coordinator removed the field and ran the check again. Reproduced from the file as the mapper returned it. Fix: Accept background on a citation, where it says nothing new, and drop it with a note; refuse it only on a root or on evidence, where it changes the reading. The method says it is for claims, in the sentence that introduces it.
  - manuscript-argument-map command 3 (exit 2): a command that failed (argmap.py)
  - A8-longevity-expression-events.jsonl: command (exit 2): a tool call that failed
  - method.md: “give it `background: true`, link its citations to it”
  - run-log.md: “Citation carried background: true, allowed only on non-root claims.”

## skills/manuscript-dashboard/scripts/collect.py

- **R6 (failed, wrong result).** collect.py folds a map finding into the finding that quotes its passage, but looks only at the quotes of the findings kept after the merges. When the explicit merges put that finding into another one with a different quote, its passage is lost, and the map finding comes back as a record of its own with no warning. The agent saw it only by counting, and added the merge by hand in a second merge file. Reproduced on main by collecting the run again with its first merge file: the draft folds AM-8 into PR-17, the merged inventory folds it nowhere. Fix: A merge keeps every quote it absorbed on the kept record (absorbed_quotes, with the ids), and the fold, merge_candidates and the re-check match against all of them; a fold the draft inventory made that the merged one does not is a warning. Test: B folds into A, A is merged into C with another quote, B still lands in C.
  - run-log.md: “AM-8 no longer folded automatically because its destination PR-17 was already merged into IC-10.”
  - 0015.stdout.txt: “"finding": "AM-8", "into": "PR-17"”

## skills/manuscript-dashboard/scripts/stage_findings.py

- **R10 (manual-work, time).** Nothing checks the quotations in the parts of a report an agent writes by hand: the referees' reports before the list (--head), venue.md, the reading of a checklist. The finding list's quotes are checked only once it is rendered or checked with the run. Both agents wrote scripts that look up every quoted phrase of Part 1 in the paper, and that each concern sits in exactly one item before adjudicate is run; they found capitals and stops moved inside the quotation marks. Fix: A command that lists each quotation of any Markdown file that the paper, the venue facts or the literature list lacks, with the nearest passage (stage_check.py quotes FILE --run RUN), run by stage_findings.py on --head and --tail; quotations of suggested wording are listed, never refused. adjudicate --items --dry-run gives the coverage of the items before any verdict is written.
  - manuscript-peer-review/check-drafts.py: 12 lines in the run folder
  - A8-longevity-expression-events.jsonl: shell: the agent wrote check-drafts.py
  - manuscript-peer-review/refine-format.py: 14 lines in the run folder
  - A8-longevity-expression-events.jsonl: shell: the agent wrote refine-format.py
  - proof.py: “Check quote or suggested wording”
  - refine-format.py: “Review quotations missing”
  - run-log.md: “Adjusted capital letters in three short quotes”
  - run-log.md: “Moved adjacent punctuation outside quotes”

## skills/manuscript-deslop/scripts/style_profile.py

- **R7 (false-alarm, time).** The style check refused both integrity reports for chains of short sentences (C16; 21 and 27 hits), and both agents rewrote the report. Two causes, each reproduced on main. The check counts only words made of letters, so a sentence that gives a calculation is short however long it is; with each number counted as a word both first reports pass. And stage_findings.py itself adds the sentence 'This choice is yours.' to every decision; without it the A8 report passes (27 hits to 18, exit 1 to 0). Fix: Count a number, a statistic and a citation as words when a sentence's length is measured; leave out, with --report, the sentences the report writer adds and the bold title of an item; and have stage_findings.py say a decision once at the top of the list or in the item's label instead of in a sentence each time. Test on a report of calculations, which passes, and on a run of slogans, which does not.
  - manuscript-integrity-check command 11 (exit 1): a command that failed (style_profile.py)
  - A8-longevity-expression-events.jsonl: command (exit 1): a tool call that failed
  - run-log.md: “Integrity style check failed on chains of short sentences (C16), mostly numerical.”
  - run-log.md: “Integrity report style_profile exit 1 for repeated short declaratives (C16, seven in scientific group).”
  - stage_findings.py: “text += " This choice is yours."”
  - style_profile.py: “lengths = [len(WORD.findall(x)) for x in sents]”

## skills/manuscript-integrity-check/references/venues.yaml

- **R18 (other, confusion).** The catalogue has no record of what eLife asks its referees, and the reporting guide has no items for eLife's checklist (it gives one empty row with a link), so an offline run with this target fell back to the panel's own scale and marked its reporting stage partial. The journal publishes assessment terms and public reviews and asks for no accept or reject recommendation, which the scale gives. Fix: Read and record the reviewer_form (or a note that none is public) for each venue used as a target, starting with those with neither; guidelines.py select says when a venue checklist has no items and names the general one it extends, to audit in its place.
  - run-log.md: “Plugin catalogue has no eLife reviewer form”
  - run-log.md: “No reviewer form in catalogue.”
  - run-log.md: “eLife checklist has no bundled items.”
  - elife-mdar-checklist-template.md: “No items are bundled”

## skills/manuscript-integrity-check/scripts/number_check.py

- **R4 (missed, wrong result).** The number check reads a count only as n = X. A group said to be seven in the Results and the Discussion and eight in a figure legend, both in words, passed as nothing to check, and so did a total whose two parts, given in the next sentence, add up to one less, and a set of 33 split into 25 and 5. The agents found all of them by reading (the argument map's arithmetic flag also found the last). Reproduced on main with invented sentences: 'seven donors' against 'eight donors' and '116 plots, 40 improved and 75 did not' give nothing, while the same groups written n = 7 and n = 8 are flagged. Fix: Read counts in words and digits with the noun they count ('seven donors', 'eight selected donors', '9 strains'), key them by noun as the ledger does, and list one noun given two sizes in Results, legends, Methods and Discussion; and list a stated total whose parts in the same or the next sentence ('of these', 'of those') do not add up. Both are candidates to read, a named subset ('selected', 'remaining') said as such. Tests from several fields: patients, plots, cell lines, samples.
  - run-log.md: “Numbers missed seven/eight and could not test the printed p.”
  - run-log.md: “number_check missed the main inconsistencies”
  - numbers.md: “| A named sample given two sizes | 0 | 0 | 0 | 0 | 0 |”
  - stage-report.md: “The two assignments account for 115 of 116 reported clones.”
- **R5 (missed, wrong result).** A p-value is recomputed only beside a t, F, r, z or chi-square written in that notation; every other one is counted as standing alone. One paper printed R-squared with p, the other the carriers in each of three groups with p, so both could be recomputed, and in both the printed p did not fit the test the text implies (a label error with another n; two groups pooled). The agents wrote five calculators for it, one of them wrong by one degree of freedom until a referee's result exposed it. Reproduced on main: R² and R-squared with a p are not read, r = with n is. Fix: Read R², r² and R-squared with a p (|r| is its square root, n from the sentence, the legend it cites, or the count of the strains, sites or patients named), and, when the printed p fits the value read as r or another n, say so as a possibility. Read 'x of n' given for two or more groups in the sentence of a p, and give the Pearson and Fisher values for the groups as printed and for each pooling of neighbours. Offer the calculators as commands (number_check.py p-r, p-table), so none is written by hand.
  - manuscript-integrity-check/printed-arithmetic.2.py: 26 lines in the run folder
  - manuscript-integrity-check/printed-arithmetic.py: 26 lines in the run folder
  - manuscript-integrity-check/test-pearson.py: 17 lines in the run folder
  - A8-longevity-expression-events.jsonl: shell: the agent wrote printed-arithmetic.py
  - A8-longevity-expression-events.jsonl: shell: the agent wrote printed-arithmetic.2.py
  - A8-longevity-expression-events.jsonl: shell: the agent wrote test-pearson.py
  - run-log.md:133: a line of the agent's log
  - numbers.md: “33 p-values stand without a test statistic beside them, so they cannot be recomputed.”
  - numbers.md: “1 p-value stands without a test statistic beside it, so it cannot be recomputed.”
  - run-log.md: “Original registered arithmetic off by one observation retained as failed attempt.”
  - run-log.md: “Found the reported p=0.153 matches the pooled upper tail vs lower two groups, not the three displayed bins.”

## skills/manuscript-integrity-check/scripts/scan.py

- **R3 (false-alarm, wrong result).** The scan reports the body as over the journal's recommended length, though the catalogue entry it reads says the limit leaves out Methods, references and legends (body_words_excludes, body_words_counts). It counts everything from the title to the reference list: 5,981 and 9,683 words against 5,000, where the text the limit counts has fewer than 5,000 in one paper and 4,985 by the agent's own count in the other. runs.py words gives no count without Methods either, so one agent cut the file at the Conclusions by hand to get the number. Reproduced on main with A8's paper; effort.py already honours the field. Fix: One counter in one place: runs.py words gains --venue KEY, which leaves out the sections the entry's body_words_excludes names (and captions), and scan.py takes its count and its verdict from it, naming the rule. Test with a venue that excludes Methods, one that counts everything and one with no recorded rule.
  - scan.md: “The body has about 5981 words, over the length of about 5000 words eLife recommends.”
  - scan.md: “The body has about 9683 words, over the length of about 5000 words eLife recommends.”
  - run-log.md: “Recounted on a lines 1–126 excerpt ending after Conclusions to apply eLife exclusions (4,985 body, 297 abstract).”
  - run-log.md: “Used runs.py words count over scanner estimate.”
  - venues.yaml: “body_words_excludes: [methods]”
- **R11 (false-alarm, confusion).** A rule for one kind of article or paper is asked of every paper. The scan calls a missing code availability statement important with the reason that most journals require one, for two experimental papers with no code of their own, and the availability report closes with the journal's open-source rule although its text names Tools and Resources articles and both papers are Research Articles. Each agent set it aside by reading. The scan part is in both reports; the availability part is reproduced on main. Fix: Ask for a code statement only when the paper offers or describes code of its own (a repository, a script, a package, 'custom code') or the venue's record requires one of every article; otherwise list it as a question. Read the article type (project settings, or --article-type) and show a venue rule that names other types as not applying.
  - manuscript-reporting-check: check_availability.py: a flag the stage dismissed
  - scan.md: “No 'Code or software availability' statement was found in the manuscript.”
  - scan.md: “No 'Code or software availability' statement was found in the manuscript.”
  - run-log.md: “Generic code requirement inapplicable.”
  - availability.md: “Read together, they ask for an open-source licence.”
- **R16 (slow, time).** The online scan took about 11 minutes in each run (61 and 65 references). It is not reproduced: the same scan of A8's paper on main took 1 minute 50 seconds, and both scans started together took 2 minutes 3 seconds and 2 minutes 28 seconds, so neither the code nor two scans at once explains it. A guess: a registry was slow or asked for waits at that hour. The report says nothing of where its time went, so nobody can tell. Fix: Find out before fixing: record per service the requests, the seconds waited (its own pacing, a 429's Retry-After, a timeout) and the total, and print the slowest when a scan passes a few minutes. A cap on the total wait, with what is left listed for --retry-unanswered, only if the record shows waits.
  - run-log.md: “scan.py returned 0 after 11m40s including startup.”
  - run-log.md: “Shared scan command returned 3.”
  - run-log.md: “Shared scan online, on cited DOIs only”
- **R17 (unclear-instruction, confusion).** --online looks up more than references: it opens every link in the text (the authors' viewer, data accessions, tools). One agent masked two links in a copy of the paper to prevent it, the other expected DOIs only and found out afterwards. A link in an unpublished draft can be private, so authors meet this too. Fix: A switch for it (--no-links: identifiers of the reference list only), named in the skill's step beside --no-search-unidentified, and one line at the start of an online scan that says what will be asked of whom.
  - run-log.md: “were masked on an otherwise identical working copy (scope.diff)”
  - run-log.md: “This was broader than my expectation of DOI-only checks.”

## skills/manuscript-peer-review/scripts/workspaces.py

- **R8 (false-alarm, time).** The check for asks an item dropped listed 9 and 13 asks. Most named the paper's own everyday abbreviations (TL, used 83 times in one paper; RNAi, 64 times in the other; WT) or authors a referee cited as context, not a specific that was lost; a plural (TRFs beside TRF) kept one listed after the item was fixed. The agents pasted the words into the items and ran adjudicate two or three times. A few listed ones were real (a figure panel, a matched control, a contrast), which the false ones hid. Reproduced on main with invented asks (an abbreviation, two surnames without 'et al.', a plural). Fix: Give the check the paper: a term the text uses often (its own abbreviations, organisms and assays) is vocabulary, not a specific, and a surname in the reference list is context; compare singular and plural as one; and list the display items, tools and contrasts first, apart from the rest. Test with asks from several fields against papers that use the term once and often.
  - adjudicate-revised.log: “its own ask names TRFs, which the item does not.”
  - adjudicate-first.log: “its own ask names Ivanova, Ross, MitoAging, which the item does not.”
  - 0008.stdout.txt: “its own ask names RNAi, which the item does not.”
  - run-log.md: “workspaces.py listed 13 asks_left_out (some abbreviations and named comparisons).”

## skills/manuscript-reference-check/scripts/sample_claims.py

- **R9 (manual-work, time).** sample_claims.py writes each cited sentence with its reference numbers and no identifier, though the reference list it reads past holds a DOI for every one, and support.py needs a source. Both agents wrote scripts that parse the reference list and put the DOI into the claims file, one of them twice (for the priority claims and for the sample). Reproduced on main: the claims file for A8's paper has 'reference' and no source. Fix: Write, for each marker, the entry's identifier (sources: {'27': doi:...}), taken from scan.json when the run has one and from the reference list otherwise, and fill source when the sentence cites one work; support.py and passages.py take a marker to choose among several.
  - manuscript-reference-check/link-claims.py: 39 lines in the run folder
  - A8-longevity-expression-events.jsonl: shell: the agent wrote link-claims.py
  - link-claims.py: “Annotate the plugin's sentence inventory with the reviewer's passage choices.”
  - priority-set.py: “refs={int(a.split('.')[0]):a.split('doi.org/')[1]”
  - rate.py: “row['source']=f'doi:{refs[n]}'”
- **R14 (false-alarm, confusion).** The second half of a range of figure links is read as a citation: in '[Figures S1](#figs1)-[9](#figs9)' the 9 became reference 9, so two sentences with no citation were listed among the claims to check. Reproduced on main with A8's paper. Fix: A bracket whose link target is an anchor in the document (#...) is no citation unless the anchor is a reference's; fix it in the shared citation reading, so scan.py and guard.py agree. Test with figure, table and section ranges.
  - run-log.md: “sample_claims --all gives 41 entries, two are internal figure links.”

## skills/manuscript-reference-check/scripts/support.py

- **R12 (false-alarm, time).** All four direction warnings of the two runs were wrong: a claim that opens on similar outcomes and speaks of the effect being the same, a quote about how disputed an association is, one that describes a study design, and one whose second half reports a contrast the claim does not make. In A8 the summary also hid why the gate exited 1: a claim that is flagged for direction and for a missing number is counted once, so numbers_missing read 0 and the agent first took the exit for the direction warnings. Fix: Count every flag of a claim in the summary, and print the flags that set the exit code. Compare directions only when claim and passage name the same subject and outcome, never on 'similar', 'controversial' or a sentence with both directions; else leave it out. Test with pairs from several fields.
  - manuscript-reference-check: support.py A22: a flag the stage dismissed
  - manuscript-reference-check: support.py A10: a flag the stage dismissed
  - run-log.md: “Two direction heuristics discarded.”
  - run-log.md: “The top-level count for numbers_missing shows zero because the same item was classed as a polarity mismatch.”
  - support-final.json: “"numbers_missing": 0”

## skills/manuscript-retro/scripts/retro.py

- **R19 (missed, confusion).** retro.py's signals leave out the worst moment of both runs: a seat session that failed. The first mapper's seat-run.json says failed in each run folder, but retro.py reads no seat-run.json, and the command itself ran behind a wrapper that hid its exit code. It also took a log the agent renamed (render.1.log) for a workspace built again. Reproduced: neither signals file names the mapper. Fix: Read every seat-run.json and make a seat_failed signal of each status other than answered (with the seat, the time and the files it lacked), and count a workspace as built again only when the numbered name is a folder. runs.py times already reads the same records.
  - seat-run.json: “"status": "failed"”
  - seat-run.json: “"status": "failed"”
