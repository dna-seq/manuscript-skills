Where a run of manuscript-skills 0.102.0 made its agent struggle: 21 defects, from `retro.py` (manuscript-retro). The blind 0.102.0 run on A7 in Codex: five stages and eight sessions in 40 minutes, validated with no problem. What hurt most: the first mapper could not open its files (fixed on main since), the number check read no count written in words, the length check ignored what the journal's limit counts, and the agent answered false alarms of the ask check, the style check and the direction check by hand. The other run of the pair (A8) hit most of the same; where both did, both are quoted.

## manuscript-argument-map

- **R2 (unclear-instruction, confusion).** Step 4 of the skill said an item becomes a finding only when the reading finds no answer, while the script and the worksheet keep an item whose reader wrote a change beside an answer. Both coordinators noticed, kept the script's verdict and wrote the mismatch down; followed literally, the text would have dropped all four findings of one map. Fix: Done on main in af76c8a: the text says what the script does.
  - run-log.md: “Step 4 prose says no answer. Kept the script’s four without filtering, documenting the mismatch.”
  - run-log.md: “Mechanical reading gate in argmap.py treats an answer plus change as a partial answer, per worksheet.”

## skills/manuscript-argument-map/scripts/argmap.py

- **R1 (blocked, blocks the run).** In both runs the first mapper session read nothing and wrote no map: its brief said to run no command, and Codex opens a text file only through a shell command. It tried an image reader, an invalid patch and a missing file server, then ended (3.0 and 2.6 minutes). Each coordinator rebuilt the folder and pasted the method and the paper into the brief by hand, for the second reader too. Fix: Done on main in af76c8a: both briefs allow reading and writing through the shell and ask for no check of the agent's own. Left to do: hold every generated brief to it with a test (no brief forbids all commands while its inputs are files).
  - A7-mtdna-telomere-events.jsonl: command (exit 1): a tool call that failed
  - brief.md: “Run no command and write no other file”
  - brief.md: “Run no command and write no other file”
  - run-log.md: “Its generated brief prohibits all commands and the session could not read local text files.”
  - run-log.md: “Original 'Run no command' brief conflicts with local Markdown access in Codex.”

## skills/manuscript-dashboard/scripts/stage_findings.py

- **R10 (manual-work, time).** Nothing checks the quotations in the parts of a report an agent writes by hand: the referees' reports before the list (--head), venue.md, the reading of a checklist. The finding list's quotes are checked only once it is rendered or checked with the run. Both agents wrote scripts that look up every quoted phrase of Part 1 in the paper, and that each concern sits in exactly one item before adjudicate is run; they found capitals and stops moved inside the quotation marks. Fix: A command that lists each quotation of any Markdown file that the paper, the venue facts or the literature list lacks, with the nearest passage (stage_check.py quotes FILE --run RUN), run by stage_findings.py on --head and --tail; quotations of suggested wording are listed, never refused. adjudicate --items --dry-run gives the coverage of the items before any verdict is written.
  - manuscript-peer-review/proof.py: 19 lines in the run folder
  - manuscript-reporting-check/audit.py: 20 lines in the run folder
  - A7-mtdna-telomere-events.jsonl: shell: the agent wrote audit.py
  - proof.py: “Check quote or suggested wording”
  - refine-format.py: “Review quotations missing”
  - run-log.md: “Adjusted capital letters in three short quotes”
  - run-log.md: “Moved adjacent punctuation outside quotes”

## skills/manuscript-deslop/scripts/style_profile.py

- **R7 (false-alarm, time).** The style check refused both integrity reports for chains of short sentences (C16; 21 and 27 hits), and both agents rewrote the report. Two causes, each reproduced on main. The check counts only words made of letters, so a sentence that gives a calculation is short however long it is; with each number counted as a word both first reports pass. And stage_findings.py itself adds the sentence 'This choice is yours.' to every decision; without it the A8 report passes (27 hits to 18, exit 1 to 0). Fix: Count a number, a statistic and a citation as words when a sentence's length is measured; leave out, with --report, the sentences the report writer adds and the bold title of an item; and have stage_findings.py say a decision once at the top of the list or in the item's label instead of in a sentence each time. Test on a report of calculations, which passes, and on a run of slogans, which does not.
  - A7-mtdna-telomere-events.jsonl: command (exit 1): a tool call that failed
  - run-log.md: “Integrity style check failed on chains of short sentences (C16), mostly numerical.”
  - run-log.md: “Integrity report style_profile exit 1 for repeated short declaratives (C16, seven in scientific group).”
  - stage_findings.py: “text += " This choice is yours."”
  - style_profile.py: “lengths = [len(WORD.findall(x)) for x in sents]”

## skills/manuscript-integrity-check/references/venues.yaml

- **R20 (other, confusion).** The catalogue has no record of what eLife asks its referees, and the reporting guide has no items for eLife's checklist (it gives one empty row with a link), so an offline run with this target fell back to the panel's own scale and marked its reporting stage partial. The journal publishes assessment terms and public reviews and asks for no accept or reject recommendation, which the scale gives. Fix: Read and record the reviewer_form (or a note that none is public) for each venue used as a target, starting with those with neither; guidelines.py select says when a venue checklist has no items and names the general one it extends, to audit in its place.
  - run-log.md: “Plugin catalogue has no eLife reviewer form”
  - run-log.md: “No reviewer form in catalogue.”
  - run-log.md: “eLife checklist has no bundled items.”
  - elife-mdar-checklist-template.md: “No items are bundled”

## skills/manuscript-integrity-check/scripts/number_check.py

- **R4 (missed, wrong result).** The number check reads a count only as n = X. A group said to be seven in the Results and the Discussion and eight in a figure legend, both in words, passed as nothing to check, and so did a total whose two parts, given in the next sentence, add up to one less, and a set of 33 split into 25 and 5. The agents found all of them by reading (the argument map's arithmetic flag also found the last). Reproduced on main with invented sentences: 'seven donors' against 'eight donors' and '116 plots, 40 improved and 75 did not' give nothing, while the same groups written n = 7 and n = 8 are flagged. Fix: Read counts in words and digits with the noun they count ('seven donors', 'eight selected donors', '9 strains'), key them by noun as the ledger does, and list one noun given two sizes in Results, legends, Methods and Discussion; and list a stated total whose parts in the same or the next sentence ('of these', 'of those') do not add up. Both are candidates to read, a named subset ('selected', 'remaining') said as such. Tests from several fields: patients, plots, cell lines, samples.
  - run-log.md:29: a line of the agent's log
  - run-log.md: “Numbers missed seven/eight and could not test the printed p.”
  - run-log.md: “number_check missed the main inconsistencies”
  - numbers.md: “| A named sample given two sizes | 0 | 0 | 0 | 0 | 0 |”
  - stage-report.md: “The two assignments account for 115 of 116 reported clones.”
- **R5 (missed, wrong result).** A p-value is recomputed only beside a t, F, r, z or chi-square written in that notation; every other one is counted as standing alone. One paper printed R-squared with p, the other the carriers in each of three groups with p, so both could be recomputed, and in both the printed p did not fit the test the text implies (a label error with another n; two groups pooled). The agents wrote five calculators for it, one of them wrong by one degree of freedom until a referee's result exposed it. Reproduced on main: R² and R-squared with a p are not read, r = with n is. Fix: Read R², r² and R-squared with a p (|r| is its square root, n from the sentence, the legend it cites, or the count of the strains, sites or patients named), and, when the printed p fits the value read as r or another n, say so as a possibility. Read 'x of n' given for two or more groups in the sentence of a p, and give the Pearson and Fisher values for the groups as printed and for each pooling of neighbours. Offer the calculators as commands (number_check.py p-r, p-table), so none is written by hand.
  - manuscript-integrity-check/arithmetic.py: 20 lines in the run folder
  - manuscript-peer-review/carriers.py: 26 lines in the run folder
  - A7-mtdna-telomere-events.jsonl: shell: the agent wrote arithmetic.py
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
  - scan.md: “No 'Code or software availability' statement was found in the manuscript.”
  - scan.md: “No 'Code or software availability' statement was found in the manuscript.”
  - run-log.md: “Generic code requirement inapplicable.”
  - availability.md: “Read together, they ask for an open-source licence.”
- **R13 (false-alarm, confusion).** A DOI that opens its suffix with a bracket, or holds angle brackets (Wiley's older SICI form), is not read, so a complete entry is reported as carrying no DOI, its match as a candidate to confirm, and its retraction status as unchecked. Reproduced on main: the pattern finds nothing in one such DOI and stops at the first angle bracket in another. Fix: In a doi.org link or after 'doi:', read the suffix to the first space (closing Markdown bracket aside), brackets and angle brackets included, and check it as written; keep the narrow pattern for a DOI in running prose. Tests with SICI DOIs of several publishers.
  - run-log.md:85: a line of the agent's log
  - run-log.md: “Crossref record matched the full angle-bracket DOI in entry 59 that the parser missed.”
  - scan.references.md: “The entry carries no DOI, PubMed ID or arXiv id.”
- **R18 (slow, time).** The online scan took about 11 minutes in each run (61 and 65 references). It is not reproduced: the same scan of A8's paper on main took 1 minute 50 seconds, and both scans started together took 2 minutes 3 seconds and 2 minutes 28 seconds, so neither the code nor two scans at once explains it. A guess: a registry was slow or asked for waits at that hour. The report says nothing of where its time went, so nobody can tell. Fix: Find out before fixing: record per service the requests, the seconds waited (its own pacing, a 429's Retry-After, a timeout) and the total, and print the slowest when a scan passes a few minutes. A cap on the total wait, with what is left listed for --retry-unanswered, only if the record shows waits.
  - run-log.md: “scan.py returned 0 after 11m40s including startup.”
  - run-log.md: “Shared scan command returned 3.”
  - run-log.md: “Shared scan online, on cited DOIs only”
- **R19 (unclear-instruction, confusion).** --online looks up more than references: it opens every link in the text (the authors' viewer, data accessions, tools). One agent masked two links in a copy of the paper to prevent it, the other expected DOIs only and found out afterwards. A link in an unpublished draft can be private, so authors meet this too. Fix: A switch for it (--no-links: identifiers of the reference list only), named in the skill's step beside --no-search-unidentified, and one line at the start of an online scan that says what will be asked of whom.
  - run-log.md: “were masked on an otherwise identical working copy (scope.diff)”
  - run-log.md: “This was broader than my expectation of DOI-only checks.”

## skills/manuscript-integrity-check/scripts/section_roles.py

- **R16 (missed, confusion).** A result first reported in the Discussion, with a pointer to a supplementary figure the Results never cite, was not listed: the check for a result stated only late compares precise numbers, and this one has none. Reproduced on main with an invented sentence of the same shape. Fix: List a sentence of the Discussion or Conclusions that points to a figure or table (supplementary included) which the Results never cite, citations to other work aside, as a result first shown late.
  - run-log.md: “Section roles missed FCCP result”

## skills/manuscript-peer-review/scripts/workspaces.py

- **R8 (false-alarm, time).** The check for asks an item dropped listed 9 and 13 asks. Most named the paper's own everyday abbreviations (TL, used 83 times in one paper; RNAi, 64 times in the other; WT) or authors a referee cited as context, not a specific that was lost; a plural (TRFs beside TRF) kept one listed after the item was fixed. The agents pasted the words into the items and ran adjudicate two or three times. A few listed ones were real (a figure panel, a matched control, a contrast), which the false ones hid. Reproduced on main with invented asks (an abbreviation, two surnames without 'et al.', a plural). Fix: Give the check the paper: a term the text uses often (its own abbreviations, organisms and assays) is vocabulary, not a specific, and a surname in the reference list is context; compare singular and plural as one; and list the display items, tools and contrasts first, apart from the rest. Test with asks from several fields against papers that use the term once and often.
  - adjudicate-revised.log: “its own ask names TRFs, which the item does not.”
  - adjudicate-first.log: “its own ask names Ivanova, Ross, MitoAging, which the item does not.”
  - 0008.stdout.txt: “its own ask names RNAi, which the item does not.”
  - run-log.md: “workspaces.py listed 13 asks_left_out (some abbreviations and named comparisons).”
- **R17 (failed, time).** An item's quote of two words with a number passed adjudicate --items and the finding check, which accept a quote of 12 characters, and was refused only when the report was rendered, after three rounds of adjudication (the stage's records need three words). Fix: adjudicate --items applies the report's own item checks (three words, found in the paper once) and lists the problems with the rest, so the items are right before the last round; or it widens a short quote to its sentence by itself.
  - A7-mtdna-telomere-events.jsonl: command (exit 1): a tool call that failed
  - render-first.log: “its quote has fewer than three words; quote enough to find the passage once”
  - run-log.md: “stage_findings.py rejected the two-word quote”

## skills/manuscript-prose-edit/scripts/guard.py

- **R15 (false-alarm, confusion).** The summary check judged a sentence of the Abstract that gives background (another group's animal result, cited in the Introduction) as a claim stronger than the body, because the Introduction is left out of the comparison; and it asked for the scope 'in vivo' from a body sentence about another setting. Reproduced on main for the first with an invented Abstract sentence that the Introduction repeats with its citation. Fix: Look an Abstract sentence up in the Introduction before judging it: one that a cited sentence there states is background and is listed as such, never as stronger than the body. Take a missing scope only from a body sentence about the same measurement.
  - manuscript-integrity-check: guard.py: a flag the stage dismissed
  - manuscript-integrity-check: guard.py: a flag the stage dismissed
  - run-log.md: “guard.py --summary and number_check.py exit 1 listed candidates.”

## skills/manuscript-reference-check/scripts/sample_claims.py

- **R9 (manual-work, time).** sample_claims.py writes each cited sentence with its reference numbers and no identifier, though the reference list it reads past holds a DOI for every one, and support.py needs a source. Both agents wrote scripts that parse the reference list and put the DOI into the claims file, one of them twice (for the priority claims and for the sample). Reproduced on main: the claims file for A8's paper has 'reference' and no source. Fix: Write, for each marker, the entry's identifier (sources: {'27': doi:...}), taken from scan.json when the run has one and from the reference list otherwise, and fill source when the sentence cites one work; support.py and passages.py take a marker to choose among several.
  - manuscript-reference-check/priority-set.py: 16 lines in the run folder
  - manuscript-reference-check/rate.py: 18 lines in the run folder
  - link-claims.py: “Annotate the plugin's sentence inventory with the reviewer's passage choices.”
  - priority-set.py: “refs={int(a.split('.')[0]):a.split('doi.org/')[1]”
  - rate.py: “row['source']=f'doi:{refs[n]}'”

## skills/manuscript-reference-check/scripts/support.py

- **R12 (false-alarm, time).** All four direction warnings of the two runs were wrong: a claim that opens on similar outcomes and speaks of the effect being the same, a quote about how disputed an association is, one that describes a study design, and one whose second half reports a contrast the claim does not make. In A8 the summary also hid why the gate exited 1: a claim that is flagged for direction and for a missing number is counted once, so numbers_missing read 0 and the agent first took the exit for the direction warnings. Fix: Count every flag of a claim in the summary, and print the flags that set the exit code. Compare directions only when claim and passage name the same subject and outcome, never on 'similar', 'controversial' or a sentence with both directions; else leave it out. Test with pairs from several fields.
  - manuscript-reference-check: support.py: a flag the stage dismissed
  - run-log.md: “Two direction heuristics discarded.”
  - run-log.md: “The top-level count for numbers_missing shows zero because the same item was classed as a polarity mismatch.”
  - support-final.json: “"numbers_missing": 0”

## skills/manuscript-reporting-check/scripts/check_availability.py

- **R14 (false-alarm, confusion).** Values the paper offers others to use were reported, as a major problem, as having no location, on the ground that no table or availability statement gives them, while the same report's next item quotes the availability statement that names the supplementary table holding them. Reproduced on main with an invented paper whose statement names Table S1 for its reference curves. Fix: Read the availability statement's supplementary table or file as a location when its sentence names the offered values (shared nouns or the same figure); then ask only whether the table gives the values to apply, not only the data behind them.
  - manuscript-reporting-check: check_availability.py: a flag the stage dismissed
  - availability.md: “but neither a table of the paper nor an availability statement gives them”

## skills/manuscript-retro/scripts/retro.py

- **R21 (missed, confusion).** retro.py's signals leave out the worst moment of both runs: a seat session that failed. The first mapper's seat-run.json says failed in each run folder, but retro.py reads no seat-run.json, and the command itself ran behind a wrapper that hid its exit code. It also took a log the agent renamed (render.1.log) for a workspace built again. Reproduced: neither signals file names the mapper. Fix: Read every seat-run.json and make a seat_failed signal of each status other than answered (with the seat, the time and the files it lacked), and count a workspace as built again only when the numbered name is a folder. runs.py times already reads the same records.
  - manuscript-peer-review/render.1.log: built again beside render.log, nothing recorded between
  - seat-run.json: “"status": "failed"”
  - seat-run.json: “"status": "failed"”

## skills/manuscript-story/scripts/reader_metrics.py

- **R6 (failed, wrong result).** The heading classifier takes any heading holding the word reference, availability, declaration or contribution for back matter. A Results subsection on establishing reference curves was read as back matter, so section_roles.py never looked at it and runs.py words left its 220 words out of the body (4,890 instead of 5,110). Reproduced on main with two invented Results headings ('Establishment of reference curves for growth', 'Data availability of old maps drives use'); every script that shares the classifier inherits it. Fix: A back-matter word makes a heading back matter only when the heading is that section's name (the word alone, or in a known title such as Data availability, Author contributions, Supplementary information) or it stands at the top level after the Discussion; a subsection under Introduction, Results, Discussion or Methods otherwise keeps its parent's kind. Test with subsection headings from several fields.
  - run-log.md: “classed first Results subsection as back matter”
  - section-roles.md: “Flow-FISH (back)”
  - words.log: “body: 4,890 words”
