# The candidate stories

4 stories from 63 findings. Each is a different paper: the findings it strings together, what it leaves out, what it still needs.

| | S1 | S2 | S4 | S5 |
|---|---|---|---|---|
| Title | What an AI manuscript reviewer misses: a full agent run measured against the comments of co-authors and referees | manuscript-skills: an auditable agent plugin that checks and revises scientific manuscripts, every edit recorded and every claim guarded | Would an AI reviewer have caught it? manuscript-skills on papers with open peer review, accepted versions and retractions | manuscript-skills: an auditable agent plugin for scientific manuscripts, and would it have caught what referees and retractions did? |
| And, But, Therefore | Agent pipelines now review and revise whole manuscripts, and on a real paper a full run matched about half of what people raised, but measured against co-authors' later comments it missed most of what a reader outside the field could not follow, so the gaps, not the catches, show where agent review must change: readers before referees. | Language-model agents can now edit a whole manuscript, but their edits are untraceable and can change a claim or a number unseen, so we built an open plugin of 19 skills in which every edit is recorded, guarded against claim and number drift, reproducible from the run's records and handed back for the authors' approval. | AI review agents are judged on one paper or by their own authors, and one Claude run matched about half of what people raised on one paper, but nobody has measured them against what real referees said across review rounds, against why papers were retracted, or against papers referees resisted that proved useful, so we score the plugin on a recent, contamination-limited set of such papers, where the outcome is public and postdates the model's knowledge. | Language-model agents can now review and edit a whole manuscript, but their edits are untraceable and AI reviewers are judged on one paper or by their own authors, so we built an open plugin of 19 skills in which every edit is recorded, guarded and replayable, and scored it on recent papers whose referee reports and retraction reasons are public and postdate the model's knowledge. |
| Findings used | F20, F21, F22, F23, F24, F40, F41, F42, F43, F44, F45, F39, F56, F57, F31, F32, F33, F34, F35, F25 | F62, F63, F1, F2, F4, F46, F47, F48, F49, F10, F13, F14, F36, F37, F58, F59, F60, F61, F20, F25, F53, F54 | F20, F21, F22, F23, F24, F40, F41, F45, F26, F27, F28, F10, F11, F38, F62 | F62, F63, F1, F2, F4, F46, F47, F48, F49, F10, F13, F14, F36, F37, F58, F59, F60, F61, F20, F25, F53, F54, F21, F22, F23, F24, F40, F41, F45, F26, F27, F28, F11, F38 |
| Left out | F1 (supplement), F2 (supplement), F3 (supplement), F4 (supplement), F5 (supplement), F6 (supplement), F7 (supplement), F8 (supplement), F9 (supplement), F10 (supplement), F11 (supplement), F12 (supplement), F13 (supplement), F14 (supplement), F15 (supplement), F16 (supplement), F17 (supplement), F18 (supplement), F19 (supplement), F26 (another paper), F27 (another paper), F28 (another paper), F29 (another paper), F30 (another paper), F36 (supplement), F37 (supplement), F38 (supplement), F46 (supplement), F47 (supplement), F48 (supplement), F49 (supplement), F50 (supplement), F51 (another paper), F52 (supplement), F53 (supplement), F54 (supplement), F55 (supplement), F58 (supplement), F59 (supplement), F60 (supplement), F61 (supplement), F62 (supplement), F63 (supplement) | F3 (supplement), F5 (supplement), F6 (supplement), F7 (supplement), F8 (supplement), F9 (supplement), F11 (supplement), F12 (supplement), F15 (supplement), F16 (supplement), F17 (supplement), F18 (supplement), F19 (supplement), F21 (supplement), F22 (supplement), F23 (supplement), F24 (supplement), F26 (supplement), F27 (supplement), F28 (supplement), F29 (supplement), F30 (supplement), F31 (supplement), F32 (supplement), F33 (supplement), F34 (supplement), F35 (supplement), F38 (supplement), F39 (supplement), F40 (another paper), F41 (another paper), F42 (another paper), F43 (another paper), F44 (another paper), F45 (another paper), F50 (supplement), F51 (supplement), F52 (supplement), F55 (supplement), F56 (another paper), F57 (another paper) | F1 (supplement), F2 (supplement), F3 (supplement), F4 (supplement), F5 (supplement), F6 (supplement), F7 (supplement), F8 (supplement), F9 (supplement), F12 (supplement), F13 (supplement), F14 (supplement), F15 (supplement), F16 (supplement), F17 (supplement), F18 (supplement), F19 (supplement), F25 (supplement), F29 (supplement), F30 (supplement), F31 (supplement), F32 (supplement), F33 (supplement), F34 (supplement), F35 (supplement), F36 (supplement), F37 (supplement), F39 (supplement), F42 (supplement), F43 (supplement), F44 (supplement), F46 (another paper), F47 (another paper), F48 (another paper), F49 (another paper), F50 (supplement), F51 (another paper), F52 (another paper), F53 (another paper), F54 (another paper), F55 (another paper), F56 (supplement), F57 (supplement), F58 (supplement), F59 (supplement), F60 (supplement), F61 (supplement), F63 (supplement) | F3 (supplement), F5 (supplement), F6 (supplement), F7 (supplement), F8 (supplement), F9 (supplement), F12 (supplement), F15 (supplement), F16 (supplement), F17 (supplement), F18 (supplement), F19 (supplement), F29 (supplement), F30 (supplement), F31 (supplement), F32 (supplement), F33 (supplement), F34 (supplement), F35 (supplement), F39 (supplement), F42 (another paper), F43 (another paper), F44 (another paper), F50 (supplement), F51 (supplement), F52 (supplement), F55 (supplement), F56 (another paper), F57 (another paper) |
| Claims supported | 3 | 4 | 1 | 4 |
| Analyses still needed | 3 | 2 | 4 | 6 |
| Readers | authors who use AI for manuscripts; developers of AI review tools; editors | bioinformaticians and scientists using coding agents; tool developers | editors, referees and developers of AI review tools; research-integrity researchers | bioinformaticians and scientists using coding agents; editors, referees and developers of AI review tools |
| Weakest link | Claims 2 and 3 rest on one paper and two co-authors, with every verdict assigned by the plugin's own agent. | Claim 7: use outside the maintainers' own papers is not shown by any file yet. | Claim 6: 'resisted but useful' needs years of use to show, which conflicts with keeping papers recent enough that the model cannot know them. | Claims 5 to 8 rest on runs not made yet (about 5 to 10, each the size of the A3 pilot); claim 7, resisted but useful, needs years of use that recent papers have not had. |

## S1: What an AI manuscript reviewer misses: a full agent run measured against the comments of co-authors and referees

*Agent pipelines now review and revise whole manuscripts, and on a real paper a full run matched about half of what people raised, but measured against co-authors' later comments it missed most of what a reader outside the field could not follow, so the gaps, not the catches, show where agent review must change: readers before referees.*

| # | Claim | Evidence | Status | Section |
|---|---|---|---|---|
| 1 | A full blind run matches about half of the problems people later raised, more on substance than on wording | F20, F21, F22, F23, F24 | supported | Results 1 |
| 2 | Measured against co-authors' comments on a corrected version, the run caught a minority, and most misses lay in a skill's remit unexamined | F40, F41 | supported | Results 2 |
| 3 | The misses concentrate in reader-facing stages: text a reader outside the field cannot follow, some written by the run for its own referees | F42, F43, F45, F44 | supported | Results 3 |
| 4 | Writing for referees makes a paper more defensive, and a reader-first design changes what is found | F56, F57, F39 | partly | Results 4 |
| 5 | Fixes between releases reduce damage but trade coverage, and humans' preferred version is not the one with fewer errors | F31, F32, F33, F34, F35 | partly | Results 5 |
| 6 | The gap pattern holds on a second paper, judged by people rather than by the plugin's own agent | — | needs analysis | Results 2 |
| 7 | The reader-first changes (outside-field reader, 0.69.0 and 0.73.0) close part of the gap | — | needs analysis | Results 4 |

Still to run:

- **Run comments.py gaps on a second paper's co-author round (MitoAge 2 or the entropy-age paper), with a person outside the maintainers judging a sample of the verdicts for agreement** (for claim 6; replication). If negative: the gap pattern is one paper's; the story narrows to a case study. Cost: one improve run already made plus about two hours of a person's judging.
- **Re-run the current release blind on Paper 1 v0.7 and score the same 104 co-author comments** (for claim 7; comparison). If negative: the reader-first changes did not close the gap; Results 4 reports that and the Discussion says why. Cost: one full improve run (high token cost).
- **A single-prompt baseline: one model asked to review the same v0.3 draft, scored on the same 125 reference items** (for claim 1; baseline). If negative: the pipeline does no better than one prompt on coverage; the story moves to what it does that a prompt does not (traced edits, guard). Cost: under an hour of agent time.

Weakest link: Claims 2 and 3 rest on one paper and two co-authors, with every verdict assigned by the plugin's own agent.

## S2: manuscript-skills: an auditable agent plugin that checks and revises scientific manuscripts, every edit recorded and every claim guarded

*Language-model agents can now edit a whole manuscript, but their edits are untraceable and can change a claim or a number unseen, so we built an open plugin of 19 skills in which every edit is recorded, guarded against claim and number drift, reproducible from the run's records and handed back for the authors' approval.*

| # | Claim | Evidence | Status | Section |
|---|---|---|---|---|
| 1 | The plugin covers the path from draft to submission in 19 skills and is tested deterministically | F62, F63, F4, F1 | supported | Results 1 |
| 2 | A run is reproducible from its records: edits replay byte for byte, and stage outputs are validated when written | F46, F47, F48, F49, F2 | supported | Results 2 |
| 3 | Its checks find real errors in real manuscripts: unreproduced evaluation numbers, stale journal facts, misplaced detail | F10, F13, F14, F36, F37, F58, F59 | supported | Results 3 |
| 4 | On a real draft a blind run catches about half of what people raised and lowers machine-writing patterns | F20, F25 | supported | Results 4 |
| 5 | It works with the authors' own Google Docs and differs from existing skill collections | F60, F61 | partly | Results 5 |
| 6 | Rounds cost less from version to version because inputs repeat, while judgements are never cached | F53, F54 | partly | Discussion |
| 7 | Authors outside the maintainers can install it and run it on their own paper | — | needs analysis | Results 5 |

Still to run:

- **Collect what the other seats' papers (entropy-age, MitoAge 2) and outside users ran: papers, runs, time and tokens per run, from their run folders** (for claim 7; replication). If negative: the tool has one lab's use only; the paper says so and narrows to a methods note. Cost: a day of agent time reading run folders, no new runs.
- **Time and token cost of one full run and of each single skill on a fixed paper** (for claim 6; comparison). If negative: cost stays a limitation stated in the Discussion. Cost: read from existing run records where they hold it.

Weakest link: Claim 7: use outside the maintainers' own papers is not shown by any file yet.

## S4: Would an AI reviewer have caught it? manuscript-skills on papers with open peer review, accepted versions and retractions

*AI review agents are judged on one paper or by their own authors, and one Claude run matched about half of what people raised on one paper, but nobody has measured them against what real referees said across review rounds, against why papers were retracted, or against papers referees resisted that proved useful, so we score the plugin on a recent, contamination-limited set of such papers, where the outcome is public and postdates the model's knowledge.*

| # | Claim | Evidence | Status | Section |
|---|---|---|---|---|
| 1 | On one paper, a blind run matched about half of what people raised; misses were reader-facing | F20, F21, F22, F23, F24, F40, F41, F45 | supported | Results 1 (pilot) |
| 2 | Referee models disagree by family and inflate severity, so the benchmark scores each family apart | F26, F27, F28 | partly | Methods |
| 3 | Scoring must separate real catches from false positives and from a harness that tests nothing | F10, F11, F38 | partly | Methods |
| 4 | Across papers with open review, the run raises the concerns referees raised in round one and finds them answered in the accepted version | — | needs analysis | Results 2 |
| 5 | On retracted papers, the run flags the problem the retraction notice gives as its reason | — | needs analysis | Results 3 |
| 6 | On papers referees resisted that proved useful, the run does not repeat the referees' rejection | — | needs analysis | Results 4 |
| 7 | Results do not depend on the model already knowing the paper's outcome | — | needs analysis | Results 5 |

Still to run:

- **Open-review set: about 10 recent papers with every version and the referee reports public (eLife reviewed preprints, F1000Research, Review Commons, journals with transparent review); run the peer-review and integrity skills on the first version, score against the round-one reports with comments.py gaps** (for claim 4; comparison). If negative: the plugin does not anticipate real referees; the paper reports where it falls short and S2 becomes the story. Cost: about 10 single-skill runs, not full improve runs.
- **Retraction set: about 10 papers retracted after the model's training cutoff, reasons from the retraction notices (Retraction Watch data via Crossref), stratified by reason (data, image, analysis, ethics); run the integrity and figures skills on the version before retraction** (for claim 5; comparison). If negative: the plugin cannot see what got papers retracted; the Discussion says which kinds it misses (image manipulation is expected to be beyond it). Cost: about 10 single-skill runs.
- **Resisted-but-useful set: about 5 papers with harsh public reports that were later widely used; needs a usefulness measure (citations, reuse) that a recent paper has had time to earn** (for claim 6; control). If negative: the plugin is as conservative as referees; the paper warns against using it as a gatekeeper. Cost: about 5 runs; choosing the papers is the hard part.
- **Contamination check: for each paper ask the model, before the run, what it knows of the paper and its outcome; keep only papers it does not know, or report results with and without them** (for claim 7; control). If negative: results may be memory, not review; restrict to papers after the training cutoff only. Cost: one short prompt per paper.

Weakest link: Claim 6: 'resisted but useful' needs years of use to show, which conflicts with keeping papers recent enough that the model cannot know them.

## S5: manuscript-skills: an auditable agent plugin for scientific manuscripts, and would it have caught what referees and retractions did?

*Language-model agents can now review and edit a whole manuscript, but their edits are untraceable and AI reviewers are judged on one paper or by their own authors, so we built an open plugin of 19 skills in which every edit is recorded, guarded and replayable, and scored it on recent papers whose referee reports and retraction reasons are public and postdate the model's knowledge.*

| # | Claim | Evidence | Status | Section |
|---|---|---|---|---|
| 1 | The plugin covers the path from draft to submission in 19 skills and is tested deterministically | F62, F63, F4, F1 | supported | Results 1 |
| 2 | A run is reproducible from its records: edits replay byte for byte, and stage outputs are validated when written | F46, F47, F48, F49, F2 | supported | Results 2 |
| 3 | Its checks find real errors in real manuscripts: unreproduced evaluation numbers, stale journal facts, misplaced detail | F10, F13, F14, F36, F37, F58, F59 | supported | Results 3 |
| 4 | Referee models disagree by family and inflate severity, so the benchmark scores each family apart | F26, F27, F28 | partly | Methods (benchmark) |
| 5 | Scoring must separate real catches from false positives and from a harness that tests nothing | F10, F11, F38 | partly | Methods (benchmark) |
| 6 | On one paper, a blind run matched about half of what people raised, and lowered machine-writing patterns; misses were reader-facing | F20, F21, F22, F23, F24, F25, F40, F41, F45 | supported | Results 4 (pilot) |
| 7 | Across papers with open review, the run raises the concerns referees raised in round one and finds them answered in the accepted version | — | needs analysis | Results 5 |
| 8 | On retracted papers, the run flags the problem the retraction notice gives as its reason | — | needs analysis | Results 6 |
| 9 | On papers referees resisted that proved useful, the run does not repeat the referees' rejection | — | needs analysis | Results 7 |
| 10 | Results do not depend on the model already knowing the paper's outcome | — | needs analysis | Results 8 |
| 11 | It works with the authors' own Google Docs and differs from existing skill collections | F60, F61 | partly | Discussion |
| 12 | Rounds cost less from version to version because inputs repeat, while judgements are never cached | F53, F54 | partly | Discussion |
| 13 | Authors outside the maintainers can install it and run it on their own paper | — | needs analysis | Discussion |

Still to run:

- **Open-review set: about 10 recent papers with every version and the referee reports public (eLife reviewed preprints, F1000Research, Review Commons, journals with transparent review); run the peer-review and integrity skills on the first version, score against the round-one reports with comments.py gaps** (for claim 7; comparison). If negative: the plugin does not anticipate real referees; the paper reports where it falls short and S2 becomes the story. Cost: about 10 single-skill runs, not full improve runs.
- **Retraction set: about 10 papers retracted after the model's training cutoff, reasons from the retraction notices (Retraction Watch data via Crossref), stratified by reason (data, image, analysis, ethics); run the integrity and figures skills on the version before retraction** (for claim 8; comparison). If negative: the plugin cannot see what got papers retracted; the Discussion says which kinds it misses (image manipulation is expected to be beyond it). Cost: about 10 single-skill runs.
- **Resisted-but-useful set: about 5 papers with harsh public reports that were later widely used; needs a usefulness measure (citations, reuse) that a recent paper has had time to earn** (for claim 9; control). If negative: the plugin is as conservative as referees; the paper warns against using it as a gatekeeper. Cost: about 5 runs; choosing the papers is the hard part.
- **Contamination check: for each paper ask the model, before the run, what it knows of the paper and its outcome; keep only papers it does not know, or report results with and without them** (for claim 10; control). If negative: results may be memory, not review; restrict to papers after the training cutoff only. Cost: one short prompt per paper.
- **Collect what the other seats' papers (entropy-age, MitoAge 2) and outside users ran: papers, runs, time and tokens per run, from their run folders** (for claim 13; replication). If negative: the tool has one lab's use only; the paper says so and narrows to a methods note. Cost: a day of agent time reading run folders, no new runs.
- **Time and token cost of one full run and of each single skill on a fixed paper** (for claim 12; comparison). If negative: cost stays a limitation stated in the Discussion. Cost: read from existing run records where they hold it.

Weakest link: Claims 5 to 8 rest on runs not made yet (about 5 to 10, each the size of the A3 pilot); claim 7, resisted but useful, needs years of use that recent papers have not had.

## The findings

- **F1** The package validator found discovery-metadata failures in five of the 13 skills (four descriptions over the 1,024-character limit, one with angle brackets); after the descriptions were shortened, all 13 validated with no errors.
- **F2** Independent forward testing of the project and run machinery found six concrete defects (lost output on interruption, a folder accepted as a manuscript, an uncompletable quick review, edit preferences saved in the wrong scope, invited-review retention conflict, a deleted manuscript passing final validation); all six were fixed and each was reproduced as fixed on retest, with 395 relevant tests passing.
- **F3** The independent review explicitly did not establish scientific correctness, reviewer independence, completeness of manual edit classification, actual delivery of before/after text in a conversation, cloud upload or Windows process termination.
- **F4** The full offline regression suite passed 1,188 tests at the time of the real-manuscript smoke runs; a successful manifest check establishes file delivery and coverage consistency, not scientific correctness.
- **F5** On Paper 1 (a local genome-annotation tool paper), all three simulated readers (skimmer, potential user, informed outsider), each in a fresh agent context, remembered the paper's worked gene example and that a weight of 0.475 does not predict extra years of life.
- **F6** The same three simulated readers all lost the practical task in implementation names, artifact terms and polygenic-score matching mechanics; the potential user could not establish first-run downloads, disk needs or supported genome builds, and the outsider lacked a question-to-result-to-action journey.
- **F7** Text measures on Paper 1 before and after editing were mixed rather than a clear improvement: body words rose from 5,225 to 5,482, average sentence length fell from 24.4 to 23.7, the share of sentences over 35 words fell from 16.9% to 14.8%, but caveat-ending sentences rose from 14.1% to 14.3%.
- **F8** The reading export given to the simulated readers still held an internal draft notice before the Abstract, and the potential user reacted to it, which limits what the panel says about the final paper; the reader-panel preparation instructions were changed afterwards.
- **F9** The Paper 1 story review ran only partly: the comparison with neighbouring papers and exemplars and the full story, journal and prose adjudication were not repeated, and its status was left as partial.
- **F10** On Paper 2 (a knowledge-module authoring tool paper), a fresh scorer run over the committed corpus did not reproduce the manuscript's evaluation table: the table gave pair recall 0.67, 1.00 and 1.00, the scorer gave 0.3333, 1.00, 0.3333, with citation recall 1.00, 1.00, 0.50.
- **F11** The original Paper 2 report overstated that disagreement as a contradiction: it had compared the table with an earlier preparation round, and a later provenance investigation of the repository history found the table came from later runs whose raw archive is missing; the contradiction diagnosis was withdrawn and the old report kept unchanged.
- **F12** For Paper 2 the journal-selection stage produced a conditional preprint order (bioRxiv, then arXiv) and an above-3 journal ladder (BMC Bioinformatics, then Bioinformatics) with each venue's first-decision time, impact factor, AI-policy burden and fee read from live pages on the day.
- **F13** Reading the journals' live pages corrected stale strategy figures: Database's 2025 impact factor was 2.7, not the 3.6 the existing strategy used, with a 63-day median first decision, so Database was excluded under either floor.
- **F14** Real journal generation exposed three helper errors (a lone known word cap promoted to a shared requirement, an invented language-polish exemption, missed inherited publisher-policy URLs), and the first inheritance fix over-attributed another journal's fee and scope pages before a second correction.
- **F15** Two command captures launched concurrently both claimed command 0001 and overwrote the first BMC evidence; the lost output was not reconstructed, and the helper now takes a filesystem lock and fails a competing writer.
- **F16** Agents made nine rejected artifact-role registrations during the real runs, showing poor command-line discoverability; roles became a typed enum shown in help and rejected at argument parsing.
- **F17** The policy watcher could not reread the whole Bioinformatics author guidelines (exit 3, falling back to older archives), raised an arXiv change alert (exit 1) that concerned reader comments rather than a submission rule, and Database's pages were blocked by a browser challenge.
- **F18** The provenance follow-up exposed an overbroad README reservation that would have displaced real source files; the new regression failed before the fix and all 211 integrity and project-run tests passed after it.
- **F19** The Paper 2 run left several manuscript claims unchecked: it did not reproduce the stated census of 3,668 title quotes among 44,342 study rows, did not verify all references, and did not establish the missing stable-build corpus.
- **F20** A blind full manuscript-improve run on Paper 1's v0.3 draft matched 52 of 125 problems people later raised in full, 24 in part, and missed 49.
- **F21** Of the substantive reference items (excluding wording edits), the blind run caught 65 of 80 at least in part.
- **F22** The blind run was weakest on the human reviewer's own items: of 38 reviewer comments it matched 8 and missed 18, and of 26 tracked (mostly wording) edits it matched 5 and missed 19.
- **F23** All twelve reference items that came from the authors' own later AI-assisted revision were matched; without them the run matched 40 of 113 items in full, so part of the agreement reflects model-to-model overlap.
- **F24** The blind run confirmed 97 distinct problems (37 major) from 632 raw signals and found 39 confirmed problems the human review did not raise, though these were not judged for validity.
- **F25** Machine-writing patterns fell from 9.6 per 1,000 words in the v0.3 draft to 6.5 after applied edits and 5.2 in the corrected version, after the deslop stage was added.
- **F26** On a referee panel run on both Claude and Codex, the 29 distinct problems split as 27 raised by Claude referees and 12 by Codex referees, 10 shared; each model alone found a major problem the other missed.
- **F27** Codex referees inflated severity more than Claude: Codex called 15 of its 18 concerns major and adjudication kept 8, against Claude's 17 of 44 with 12 kept.
- **F28** A blinded defender (concerns shuffled, stripped of seat, model and severity) found none of 62 referee concerns fully answered: 26 partly and 36 not; adjudication refuted none.
- **F29** Codex referees finished in 3.8 to 4.8 minutes each, Claude referees in 7.7 to 13.2 minutes, run concurrently.
- **F30** All three Claude subagent referees broke workspace isolation by running the panel's own checker from the plugin folder, while the Codex referees, confined to a copy, did not; the seat brief was changed in response.
- **F31** After fixes (0.19 to 0.24), a second blind run on the same draft did less damage by fresh Claude and Codex reviewers' judgement: serious damage fell from 3 / 8 to 1 / 5 and changes the authors would reject from 30% / 35% to 20% / 30%, with the authors' voice now kept by both.
- **F32** Reading the two corrected versions side by side, both a Claude and a Codex reviewer preferred the earlier 0.12.1 run's version for its substance, because the newer run left code-settled facts as questions for the authors instead of correcting them.
- **F33** Coverage of the 125 reference items fell in the later run (42 / 31 / 52 full/partial/none against 52 / 24 / 49), driven by the authors' own substantive findings (15 / 2 / 10 against 20 / 3 / 4), mostly text-versus-code disagreements its integrity check missed, while it caught more of the referee's substantive comments (9 / 12 / 4 against 8 / 10 / 7).
- **F34** The later run cut what it left for the authors to 13 decisions and 7 questions, from 72 questions in the first blind run.
- **F35** An independent re-check of the later run's edits judged 36 problems fully fixed, 24 partly, 31 open, 1 worse and 7 not checkable, and found 9 problems the edits introduced.
- **F36** On a seeded section-roles case (detail placed in the wrong section), the integrity check after 0.40.0 passed 8 of 8 rubric items, while the skill before and no skill each held only 3, and the no-skill arm deleted numbers rather than moving them.
- **F37** The clean control first failed with three false alarms (1 of 2 rubric items); after the guidance was fixed both seeded (8 of 8) and clean (2 of 2) arms passed, so the pair then separated the versions.
- **F38** The automatic plugin evaluation scored every arm 0.14 to 0.29 for $1.45 but tested nothing, because nested sandboxing made every Bash call fail and the prompt did not name the file.
- **F39** An unexplained turn to longevity in Paper 1's Introduction, missed by a full run (4 readers and story-stage runs, 0 reports), was found by both story-test runs after 0.38.0 and by the seeded eval case, while neither run before found it and the clean control raised no false alarm; simulated readers still never stopped there.
- **F40** Of 104 judged co-author comments on the version a full plugin run had just reviewed and corrected (Paper 1 v0.7), the run had caught 12 in full and 14 in part, and missed 75.
- **F41** Most misses were not differences of opinion: of the 75 missed comments, 48 fell in a skill's remit and were never looked at, 13 were looked at and judged differently, and only 10 were a co-author's preferred wording and 4 authorship matters only the authors could settle.
- **F42** The largest group of comments from the co-author outside the sub-field was text a reader could not follow (undefined terms, unparseable sentences, unexplained numbers), and the run missed 20 of these 27, because no stage read the methods sentence by sentence for comprehension.
- **F43** Three passages the co-author could not follow had been written by the run itself to satisfy its own simulated referees; the re-check had confirmed each as accurate, but nothing checked that a reader could follow it.
- **F44** Where the run did catch a problem, it mostly left the fix to the authors, so the co-authors met it anyway: none of the twelve caught comments had been fully resolved, and finishing fixes that needed no decision would have kept six of them from reaching the co-authors.
- **F45** The misses concentrated in the reader-facing stages: comments not caught in full pointed most often at the story stage (26), the prose-edit stage (15) and the policy-fit stage (12), and least at deslop (1).
- **F46** The first full run on Paper 1 v0.6 finished only because the coordinating agent wrote five scripts of its own and the editing stages wrote about 1,100 lines of ad hoc edit scripts, one of which crashed mid-stage.
- **F47** Stage outputs were validated only at final assembly, so a contract error made at 13:00 surfaced at 20:13 when the agent that made it was gone; after the fixes a stage's findings are checked when the stage finishes.
- **F48** The original assembly script misreported the run: it counted 50 of the 129 applied main-text edits as proposals and drew a supplement scan of 59 entries, where the list had 27, as the paper's reference list.
- **F49** After releases 0.44 to 0.46, the plugin's own scripts reproduced the v0.6 run without wrappers: all 144 recorded edits applied to the marked manuscript and the corrected version was rebuilt byte for byte as handed over.
- **F50** Under applied editing, each stage's justified additions together lengthened the running text from about 6,880 to 7,470 words and the re-check rated the length problem worse, because no stage owned the paper's length.
- **F51** Simulated referees run as host subagents inherited the authors' standing instructions (one referee withheld an objection 'following the user's memory rule'); run as separate sessions without user settings, a seat no longer finds that rule and a Codex seat loads 15 bundled skills instead of 77 entries.
- **F52** A host rule refusing delegated agents' files named like report.md cost every one of the 13 stage agents its first report write, 11 minutes of agent time and about 5.4 minutes on the critical path, more than any cache would save.
- **F53** Inputs repeat heavily between consecutive versions: 42 of the 47 works the reference check read for v0.6 had already been fetched for v0.5, and all 34 shared links had the same online result.
- **F54** Caching judgements would have hidden real disagreements: reusing verdicts would have carried forward 2 of 17 contested reference verdicts and 1 of 9 code-claim verdicts, one of them a missed problem in what the paper says the software does, so the plugin caches source texts and never verdicts.
- **F55** A cross-run source cache would have prevented a false finding (a full text read once in a browser was unavailable the next run, which then proposed deleting a correct word); seeded from two runs, it let an offline rerun read 24 sources and locate 21 quotes, against none without it.
- **F56** Before manuscript-story existed, the plugin's skills mentioned referees or reviewers 687 times and readers 66 times, and its guard let caveats be added freely but never moved.
- **F57** Referee-driven revision rounds made one platform paper more correct but more defensive: results sentences ending on a caveat rose from 5% to 13%, negations in the results from 0.39 to 0.69 per 100 words, and results grew from 11% to 22% of the body.
- **F58** The section-roles check found every misplaced detail the authors had moved by hand and nothing after the repair: 12 candidates on Paper 1 v0.6 before the repair, none after, and one passage across 38 other manuscript files.
- **F59** On a paired evaluation, the skill with the section-roles rule passed all rubric items on the seeded case where the earlier skill and no skill passed 3, while its clean control first raised three false passages, cleared in 0.48.1.
- **F60** Through a Google Drive connector, an agent could read, edit, and create and resolve anchored comments in a Google Doc, but both attempts to create tracked suggestions produced direct edits, and unanchored comments were invisible in the editor.
- **F61** Compared on 25 capabilities with Claude Science and six popular skill repositories, the plugin was the only one of the eight to show a run inside Claude Code, and its upload-file hygiene check was found in none of the six repositories; it trails them on running analyses, grants and writing from scratch.
- **F62** The plugin holds 19 skills, 49 scripts of 45677 lines and 57 reference documents, tested by 2699 tests in 64 files.
- **F63** It was built in 241 commits, 103 of them releases, between 2026-10-15 and 2026-12-04.
