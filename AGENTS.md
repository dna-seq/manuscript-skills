# Working on manuscript-skills

Notes for agents (Codex, Claude Code) changing this repository: what the plugin already does, where the
shared machinery lives, and the conventions every change keeps. The user-facing description is
[README.md](README.md); each skill's contract is its `skills/<name>/SKILL.md`.

## The skills

| Skill | What it owns |
|---|---|
| manuscript-improve | The whole workflow, draft to submission: runs the others as stages and ends with the corrected version and the dashboard. |
| manuscript-integrity-check | Claims, numbers, unfinished content, submission files; also the shared plumbing (`scripts/project.py`, `scripts/runs.py`, `scripts/settings.py`, `references/project-workflow.md`, `references/author-priorities.md`). |
| manuscript-reference-check | Each reference's identity and whether it supports the claim. |
| manuscript-reporting-check | Reporting guidelines, data and code availability, statistics reporting. |
| manuscript-figures | Figures and tables as printed, and their content. |
| manuscript-peer-review | Simulated referees and a defender. |
| manuscript-argument-map | The paper's argument as a graph of quoted nodes, its structural flags as `AM` findings, and the dashboard's Argument map tab. |
| manuscript-policy-fit | Clinical scope, ethics, privacy, regulation. |
| manuscript-journal-select | Preprint and journal ladders. |
| manuscript-journal-adapt | A chosen venue's format, statements and AI-use disclosure. |
| manuscript-prose-edit | Language editing under the claim guard. |
| manuscript-deslop | Formulaic LLM phrasing. |
| manuscript-story | Simulated readers, and how the paper reads. |
| manuscript-reviewer-response | Real referees: the ledger, the response letter, verifying the revision. |
| manuscript-dashboard | The offline dashboard, the Word review and the changes workbook, collected from every stage's `findings.json`. |
| manuscript-revision-marks | `@rev` marks: who revised what, unreviewed AI edits, clean twins, PDF builds, and the changelog between rounds (`rev_marks.py changes`, with `--seen`). |
| manuscript-mark-people | Who counts as a person for the marks (`rev-marks.toml`). |
| manuscript-other-models | Panels' seats also run on other CLIs/models, on request. |
| manuscript-write | A paper from a repository's code and results: the inventory, findings traced to files, candidate stories with their analysis to-dos, the choice, the claim plan, the locked outline and the traced draft with its gaps marked. |
| manuscript-retro | Where a run of the plugin made its agent struggle: signals from the run folder, the transcript and the agent's log; defects with evidence, owner and fix; an issue to send. |
| manuscript-coauthors | Rounds with co-authors on Google Drive: the `coauthors` project settings, comments pulled from Google Doc exports into `vX.Y/comments.yaml`, how the next round answers each, what was accepted or edited in the Docs carried back into the masters (`rounds.py sync`), whether the run that produced the round had caught each (the gap report), the changelog Why from comments, releasing rounds to Drive. |

## Features to remember

- **Co-authors' comments and rounds on Drive (0.42.0).** `manuscript-coauthors/scripts/comments.py` reads a
  Google Doc exported as .docx (Google writes replies as comments on the same range, a multi-range comment as
  copies, suggestions as `w:ins`/`w:del`, and no resolved state) into a per-round ledger with project-wide
  stable ids (`C<n>`, `S<n>`, continuing past earlier rounds and the master's `@rev` ids). `status` maps each
  comment to the next round with rev_marks' alignment (changed / unchanged / moved / removed), `findings`
  writes `CA` findings plus the `coauthors` object the dashboard's "Co-authors' comments" tab shows,
  `changelog` fills Why from the ledger. `rounds.py` opens a round folder, pushes a release (rclone,
  a Drive-for-desktop folder, or by hand), records Doc links and circulation commits, and pulls comments back;
  pushes are dry runs without `--go` and never replace a Drive file without `--replace`. Settings: the
  `coauthors` block of `.manuscript-skills.yaml`, saved by `project.py configure --drive ...`.
- **Did the run catch the co-authors' comments (0.51.0).** Co-authors read the version a run handed over, so
  `comments.py gaps` matches each comment against that run's adjudicated inventory (its `findings.json`, or the
  `PAPER.dashboard.html` it rendered, which embeds the same records): a worksheet of candidates (the run's applied
  edits whose new text holds the comment's anchor, then problems, dismissed flags, unchecked items, referees'
  concerns and story tests by shared words and section), then `--merge GAPS.yaml` (checked first: never a dismissed
  flag or a `CA` finding, only applied edits, a reason and an owner for a miss) and `--check [--strict]`. The ledger
  keeps `gap_run`, `gap_matched_by` and a `gap` per item; `findings` carries them as `CoauthorGap`, and the
  Co-authors' comments tab opens with "Did the run that produced vX.Y catch them?" (caught, partly, missed,
  introduced; misses by reason and by owner skill, the reference review's scale). Links are checked only when
  `gap_run` is the inventory's run. First use: Paper 1 v0.7 ([docs/coauthor-gaps-2026-11.md](docs/coauthor-gaps-2026-11.md)).
  0.52.0 groups it by co-author: the worksheet's headings, `--check`'s `by_author`, and the summary's
  `coauthors.gap.by_author` (judged, a count per verdict, `by_owner`), drawn as a bar and a table row per co-author.
- **Setup notes, never a stop (0.52.0).** `rounds.py routes --connector|--no-connector --host claude|codex` reports
  the ways to the Google Docs (rclone remotes of type drive, the synced folder, the connector the agent found among
  its own tools; the script cannot see MCP tools) and, when none can pull, a `setup_note` naming how to connect
  Google Drive in that host or set up rclone. Any skill records such a note as `runs.py issue --kind setup`;
  `model.ts setupNotes` lists them on the view (`setup`), the pane shows them under "For a better run (nothing waits
  for this)", `announce` toasts each once, and `/manuscript-status` prints them. They never set `waiting`.
- **Edits made in the Docs come back into the masters (0.53.0).** Authors accept suggestions and edit the Docs
  after a release; an export shows no mark of that, and the next release, built from the masters, undid it.
  `rounds.py sync PREV --into NEXT [--export DIR] [--out DIR] [--check]` compares each Doc's text (`comments.py
  doc_paragraphs`: pending insertions out, pending deletions in) with its master at the round's last circulated
  commit (`released_text`), word by word after `master_token` sets Markdown aside (emphasis, escapes, superscripts,
  link and image syntax but not an image's caption, comments, raw HTML outside code, list markers at a line's start,
  pandoc's dashes). `doc_edits` groups the differences by released paragraph into `{before, after}` for `runs.py
  apply`; `retoken` keeps the master's markup on a changed word (Livia^1^ to Livia^4^); `suggestions_in` names the
  ledger's suggestions an edit carries (not those still pending). A paragraph the target master changed since is a
  conflict, one it already reads as the Doc does is carried. `--out` records `rounds.<round>.synced` (`project.py`
  validates it). `push --go` runs the comparison for the previous round first (`unsynced`) and refuses while
  anything is left (without rclone it needs a recorded sync into the round; `--unsynced-ok` overrides); `open`
  prints the hint. On Paper 1 v0.7 it found exactly the nine edits made in the Doc and nothing in the three
  supplementary Docs. Tests: `tests/test_coauthors.py` (sync, check, release refusal).
- **Google Docs through the connectors (0.57.0, from dna-seq/manuscript-skills#2).** What Claude's Google Docs
  connector, Claude's Drive connector and Codex's Google Drive app can read and write in a Doc, tested from both
  sides, is `manuscript-coauthors/references/google-docs-connectors.md`. On it: `comments.py import-gdoc READ.json`
  (a `read_doc` answer with `commentsIncluded`: exact ranges, `resolved`/`resolved_by`/`resolved_on`, open
  suggestions, `gdoc_id`), `rounds.py port` (a round's comments to the run's dashboard in one command, replaying the
  run's collect and render), commenters as people (`people.py`, `aliases` in `rev-marks.toml`, `by:` on items,
  `[ai:NAME]` for an agent's), `comments.py signoffs` (a resolved thread or a taken suggestion signs the segment),
  and `manuscript-revision-marks/scripts/gdoc_shade.py` (amber for unreviewed, blue for changed since a revision).
  Joined with 0.52/0.53: `routes --docs-connector|--no-docs-connector` (`can_write`, `without`; in Claude without
  the Docs connector the `setup_note` says what it would add), `sync --gdoc READ.json` (`gdoc_reads` matches the Doc
  by id in the recorded link, else title; `gdoc_paragraphs` reads as `doc_paragraphs` does; pending suggestions by
  `gdoc_id` too), and `person_names` so the gap report and the dashboard count one person under every name.
- **The review in the authors' own Google Doc (0.58.0).** `manuscript-dashboard/scripts/export_gdoc.py plan INVENTORY
  READ.json --revision DIR` writes a run's review into a Doc that holds the reviewed text, through Claude's Google Docs
  connector: every revise.py piece as a suggested edit (`insertText` at the end of the old words, then
  `deleteContentRange`, in one `SUGGEST` batch, last place first) and `todo_items` as `[ai:NAME]` comments ending
  `(ID)` (a direct batch, sent first). One batch per plan, guarded by `requiredRevisionId`; plan again after each, and
  it adds only what the Doc lacks (`thread_for` finds a posted comment by its ID, `Reading.ours` a posted suggestion
  by its words at its place; a co-author's pending suggestion there is left alone). Places come from aligning
  `comments.shown_tokens` of the reviewed and corrected texts with the Doc's words (`doc_tokens`), so a recurring
  sentence is placed by its neighbours. `status` reads back pending/accepted/rejected/edited per suggestion and
  each thread's replies; `--marks STEM.todo.json` adds approved/redundant for proposals and edits that asked (never
  over a mark from the tab), `--mark ID=...` for decisions and problems the agent read, `--undo` the rejected plain
  applied edits for `runs.py apply`. `RUN/manuscript-dashboard/gdoc-review.json` records what was posted, which
  tells rejected from never posted. Tests: `tests/test_export_gdoc.py` (a model Doc that applies the batches).
- **The changelog between rounds** lives in manuscript-revision-marks: one changelog per round from the
  round's base, extended on every iteration, `--seen` marking rows new or changed since the draft the
  co-authors last saw. Why comes only from the record (commits, findings, ledgers, the co-authors' ledger).
- **The reference review** (dashboard): a human review of the same version, matched against the run's
  frozen findings (`collect.py --reference`).
- **A decision asked in a session of its own (0.43.0).** In the progress mod's Decisions pane
  (`hooks/progress`) each decision row is one Button; opened, **Ask me in a new session** submits, as the
  person, `sessionRequest()` (`model.ts`): a request that Claude start a session (the desktop app's
  `start_session`) titled `<label> · <id>: <summary>`, with a self-contained brief. A mod cannot start a
  session itself. The answer is recorded as `choice: 'session'`.
- **Papers are named by their own name.** `runLabel(data, title)` takes the short name before the title's
  colon (`paperName()`, at most four words), else the file's name; never the kind of paper, since one author
  may have two software papers.
- **The To-do tab and the authors' marks (0.48.0).** `dashboard.todo_items` is the one list of what a run leaves
  for the authors (decisions, applied edits that ask, proposals, open blocker/major problems nothing answers);
  the Word review's comments and the workbook's "For you" sheet are the same items. The tab marks each approved
  or redundant and saves `STEM.todo.json` beside the manuscript (`MarksFile`/`Mark`; the File System Access API
  where the browser has it, else a download; localStorage meanwhile). `collect.py` carries the file into the
  inventory's `todo` and lists word-for-word repeats (`restates`); `todo.py edits` turns marked edits into the
  list `runs.py apply` takes.
- **How the marks reach a run (0.55.0).** The tab says it in three steps above its counts (mark, save, then ask
  Claude Code or Codex for a run), naming the folder from the page's own address when it was handed over beside
  the manuscript (`STEM.dashboard.html` under the marks file's stem, opened from the disk; no path is written into
  the page), else the folder that holds the manuscript. manuscript-improve's summary and the dashboard's reply say
  the same, and "apply my to-do marks" is an improve run of its to-do stage only. `rounds.py open` reports the marks
  file it copies (`todo_marks`); marks saved in the old round afterwards come in at the new round's first run with
  `todo.py merge INTO --from PREVIOUS` (the later mark wins, as the tab's Load; writes only when something is newer;
  lists `only_here`, since the file keeps no record of a mark taken back).
- **The Decisions pane shares the marks file (0.50.0).** Once the dashboard's inventory exists, the pane lists
  the decisions as `todo_items` does (`summarizeFindings`: the adjudication's `decisions`, D1 and on, then each
  `decision: true` finding none links and not dismissed), so its IDs are the To-do tab's. It reads
  `STEM.todo.json` (`marksPath()`, the same place as `collect.py marks_path`) on every refresh: a decision marked
  there for this run counts as answered and shows its mark and reason. **Go ahead** and **Leave as is** (from 0.60.0
  an option's own button and **Leave the text as it is**) on a
  decision also write `approved`/`redundant` there with `$.fs.write` (`setAnswer`, `todoMark()` = the tab's
  `markOf`), reading the file afresh and keeping every other mark; Undo puts back the mark it replaced, unless
  the tab changed it since; a file that does not parse is never written over. The corrected version's questions
  show a mark but write none (leave as is means "keep the edit" there, "drop it" for a proposal). Before the
  dashboard, the pane neither reads nor writes the file.
- **A decision's options are its buttons (0.60.0).** One **Go ahead** did not say which option it took when the
  action offered three. `decisionOptions()` (`model.ts`) reads the alternatives from the first sentence of the
  action that lists some ("Choose: a, b, or c", "Choose between", "Either a, or b", "a, or b", "a; or, narrower,
  b", "x: a, or b"; commas inside brackets and quotes kept; "Choose a licence", "Decide whether" and a plain "a or
  b" are one suggestion), else of the summary, else the action alone, into `ManuscriptDecision.options`. Each is a
  button (`option-N-<key>`, its words on it); then **Leave the text as it is**, **Write my own answer**, **Ask me
  in a new session**. The answer is `choice: 'option'` with `option` and `optionText`; the mark is approved with
  `Chose: <words>` in front of the tab's reason (`optionReason`, `ownReason`), which `todo.py` hands the stages as
  the authors' note; the message to Claude says "Chosen (option 2 of 3): ...". `go-ahead` answers of older panes
  still read.
- **Options in findings.json, and a count that drops (0.61.0).** A `decision: true` finding, and an adjudicated
  decision in `merges.json`, may list `options`: two to six alternatives, each a sentence that says the whole change
  (`stage-findings.md`, Rules). `stage_check.option_problems` refuses one option, more than six, a repeat, or options
  on a finding that is no decision; `dashboard.Finding`/`Decision` validate the same (`checked_options`); collect
  carries them and keeps the first a merge has; `todo_items` gives a decision's item its own options or a linked
  finding's; the To-do tab, the problem's detail and its comment list them numbered (`optionList`), and the Word
  review and the Google Doc comments say "Options: (1) ...; (2) ..." (`options_text`). The pane takes them before
  parsing the action (`summarizeFindings` `options`). Tests: `tests/test_decision_options.py`. The pane's answers
  were addressed by run, stage and ID; once the dashboard's inventory lists the decisions every stage reads
  "Dashboard", so every earlier answer was lost and "decisions wait for you" went back up. `decisionKeys` is now
  run, kind and ID; `carryAnswers` moves an answer the list no longer addresses to the decision with its ID or the
  adjudicated one that links it (ST-7 in D3), on each refresh. The status line is said again after every answer
  (`showStatus`), not at the next 15-second refresh, and `/manuscript-status` and the "waits" notification count the
  open decisions, not all of them.
- **Options readable whole, and answered ones struck through (0.67.0).** On the desktop a Button's label is one
  native line, cut where the pane ends, and a plain Button reads as text, so options drawn as buttons were cut off
  and did not look pressable. Each option is now a row (`option-row-N-<key>`): a short Button, its number (`Do
  this` for a lone suggestion; `variant: 'primary'` once chosen), beside a `Text wrap="wrap"` with the option's
  words. The other answers sit under **Or:**. Dim alone read almost as black, so an answered or marked decision's
  summary is `strikethrough` and dim on its row, an option not taken is struck through (another chosen, left as
  it is, or marked redundant in the To-do tab), and an unfolded decision repeats a summary over 60 characters
  wrapped, since the row's Button cuts it too.
- **An answer given in conversation is marked (0.66.0).** A decision answered in a chat stayed open in the Decisions
  pane and the To-do tab, which read only `STEM.todo.json`: MitoAge 2 v0.3's D1 was asked through **Ask me in a new
  session**, answered and recorded in the project's own decisions file, and still waited. `todo.py mark RUN ID --mark
  approved|redundant [--reason ...] [--kind ...]` writes the mark (the item looked up in the adjudicated inventory with
  `todo_items`, the newest revision's questions included; every other mark kept; an unreadable file never written
  over; `marked_at` as the pane's `toISOString()`). `markInstruction()` (`model.ts`) puts the command, with the run
  folder and ID, at the end of `sessionRequest()`'s brief and at the start of `answerDraft()`, and manuscript-dashboard's
  SKILL.md says to mark any decision settled in conversation. Tests: `tests/test_dashboard_todo.py` (`mark`),
  `hooks/progress/run.test.tsx` (the brief and the draft).
- **How much each recommended journal changes the manuscript (0.54.0).** `manuscript-journal-select/scripts/effort.py`
  measures the manuscript as an editor counts it (reusing manuscript-story's `reader_metrics.parse`: body without
  captions, tables or back matter; abstract; main-text figures, tables and boxes; main sections) and sizes each
  change against the catalogue: `limits` (with `body_words_excludes: [methods]` for Cell Reports Methods' STAR
  Methods, and `display_items` in `none_stated`), `figure_rules.display_items` by article type, `abstract_headings`,
  `required_sections` and the record's unmet `conditions`; prose-only structure (Cell Press) comes from `changes` on
  the `top3.json` entry. Rows are none/small/medium/large/unknown, the estimate no change/light/moderate/major.
  `--format json` writes `RUN/manuscript-journal-select/adaptation.json`; `collect.py` attaches it to the journal's
  rung as `adaptation` and the Journals tab shows it per card, in a comparison table and in the ladder table.
  0.56.0: lengths and counts carry `numbers` ("211 / 150 · cut 61": the manuscript / the limit · what to do; under
  the limit "can add 37", never a bare minus, which read as "cut 37" (0.56.1))
  and a short `note` ("advised"), which the cards and the table show instead of a sentence.
- **A referee's notes on LLM-assisted papers (0.59.0).** From an experienced referee's notes on the autumn 2026 ICLR
  and AISTATS review cycle, and from Clark, Martin & Mahowald (arXiv:2610.29162). The deslop catalogue
  (`llm-smells.md`) gains I11, a result followed by a list of what it does not show. `smell-patterns.yaml`
  counts I11 without counting null results such as "did not show weight loss". It also gains D10, a solution
  with no problem; D11, one paragraph with many ideas; and C17, packed syntax: noun stacks, objects that act,
  dropped small words. E8 and E9 now ask for the simplest baseline and flag ablations that repeat one
  comparison. K2 warns that shortening packs syntax. Other skills carry the same points: the story tests
  (*The stake* when there is no stake, *One idea per paragraph*, the I11 habit under *Caveats in their place*),
  the claims-novelty and evidence-statistics seats, the software-and-methods module, and prose-edit's contract
  and section guide. `style_profile.py` now counts two patterns of one smell over the same words once.
- **The structure the venues share, and what a word limit counts (0.62.0).** From the MitoAge 2 restructure, where
  `common` said only "Body sections differ" and gave eLife's length as "5000 (recommended)" without "excluding the
  Materials and methods, References, and Figure legends", so two passes disagreed. Venue facts take `section_order:
  fixed | flexible` with `section_order_quote`; `venues.py shared_structure` (spellings of one heading merged by
  `SECTION_SPELLINGS`, one part named two ways by `SECTION_PARTS` a conflict) gives the sections every venue with a
  recorded structure needs and an order each accepts (a flexible venue any order, a fixed or unrecorded one only its
  own; no recorded structure stays unknown), and lists a section only some need with its place. `limits.
  body_words_counts` / `abstract_words_counts` (the page's words, or `not_stated`, quoted in `limit_quotes`) are
  printed beside each number by `common` and `show` (`limit_scope`). eLife and MBE carry both in the catalogue.
  Tests: `tests/test_venue_structure.py`.
- **Cover letters and presubmission inquiries (0.63.0).** `manuscript-journal-adapt/scripts/letter.py needs VENUE`
  lists what the venue's facts put in its cover letter: a declaration per kind (`ai_use` when `disclosure_places`
  names the cover letter; competing interests, preprint, data availability, funding, reviewers from a
  `submission_rules`, `other_desk_rules`, `fit_note` or `editorial_profile` text that names it), the other points,
  the journal's own words (`scope`: `quote`, `article_types`, `presubmission`, journal-specific in `_resolve`) and
  whether it answers inquiries. `write LETTER.yaml --paper PAPER --run RUN` writes `cover-letter.VENUE.md` or
  `presubmission-inquiry.VENUE.md` with `.claims.md` and `.json` beside the stage report. Each sentence about the paper
  names its passages (`from`, located word for word) or is matched to its closest Abstract or Results sentence; the
  claim guard's protected claim kinds, a raised quantifier (`QUANTIFIERS`: most → all), a number the sources lack, an
  Introduction source (G6) or an author note fail it. Declarations rest on passages (no added name or number) or on
  `given_by`; one that fails is left as a `[TO FILL: ...]` gap, as is each asked-for one nobody gave. A related paper
  needs `verified` (and, with `--verify-related`, Crossref's journal and a year within three). The letter smells
  (G5, now in `smell-patterns.yaml`, G1, A1, A3–A5) fail at their first use, short paragraphs included, quotes aside.
  Procedure and fields: `references/letters.md`. Tests: `tests/test_letters.py` on `tests/fixtures/letters/paper.md`.
- **How fast a journal answers, in four measures (0.64.0).** From the MitoAge 2 selection, where the maintainer
  asked how fast each journal gives a first editor response and a first reviewer response and the skill had only
  submission-to-acceptance from PubMed. `manuscript-journal-select/scripts/speed.py`: `editor` records the editor's
  first decision from the journal's own statistic with the population it states, or `status: not published`;
  `reviewed` measures the first decision after peer review from dated review records (`--records embo-rpf`: the
  Review Timeline of Life Science Alliance's Review Process Files, direct submissions only, Review Commons,
  transfers, withheld letters and broken timelines counted apart; `plos`: published peer review histories; `elife`:
  docmaps, from sent-for-review to the public reviews), or `status: not measurable from public records` with
  `--records none`; `histories` gives submission to acceptance and acceptance to publication from PubMed
  (`--exclude-issue`, `--placed-only` for NAR's regular articles); `table` prints the four columns for the stage
  report. Records carry `n`, `iqr`, `counts`, `sample`; `--facts` replaces only the same measure and seeds a venue
  from the catalogue. `venues.speed_kind` tells the measures apart and `ladder` ranks the editor's first decision
  alone. Tests: `tests/test_journal_speed.py` (saved RPFs, a PLOS history, eLife docmaps, PubMed XML).
- **Three faults from the MitoAge 2 run (0.65.0).** `figures.py` matches a figure's number whole: an eLife-style
  "Figure 3—figure supplement 1" (caption, alt text or citation) is an item of its own (`caption_number` gives
  "3—figure supplement 1", slug `figure-3-supplement-1`, part supplement, `SUPPLEMENT_CITE`), never Figure 3, and
  "Figure 3—source data 1" captions no display item; `workspace` never writes two items into one PNG. Before, the
  supplement's image took `figure-3.png` under Figure 3's legend and every seat judged the wrong image. `rounds.py
  sync` no longer reads a Doc conversion as an edit: `master_token` sets aside a piece of code that is markup only
  (the ">" of `` `> AUTHOR:` ``), as the Doc side already did, and `shown_tokens` holds an underscore that opens or
  closes no emphasis ("NC_ accession") as itself (`literal_underscores`). A supplement is named by its file name or by
  its path as the project lists it (`supplementary/x.md`) in `stage_check`, `runs.py change/apply --document`, collect
  and `revise.py --supplement-document` (`stage_check.input_named`); the run keeps the file name. Tests:
  `tests/test_figures.py`, `tests/test_peer_review_workspaces.py`, `tests/test_coauthors.py`,
  `tests/test_supplement_path_0_65.py`.
- **The progress pane says which paper and where (0.68.0).** The pane opens in whatever session works on a run
  (a `runs.py` call, `show_run`, `/manuscript-status PATH`), often one in another folder than the paper's, and was
  titled "Manuscript Skills · run" for every paper. `paneTitle()` (`model.ts`) titles both panes with the run's
  label ("Manuscript Skills · run: MitoAge 2 v0.3"); the view carries `folder` (the project's root, else the
  file's own folder; null for a bare file name), and the pane's header and `/manuscript-status` give the
  manuscript's file, its folder and the run folder whole, as wrapped text, to open by hand where no button can
  (a session on a server). Tests: `hooks/progress/run.test.tsx`.
- **A scientist from outside the field reads sentence by sentence (0.69.0, RM1).** On Paper 1 v0.7 a co-author
  outside the sub-field left 27 comments on text they could not follow, three on passages the run wrote for its
  own referees, and no stage had caught one: the panel reads for the story, the prose stage only what it edits,
  the re-check for accuracy. `manuscript-story/scripts/comprehension.py`: `scan` (list-only, the whole body:
  abbreviations used before they are spelled out or never, the Abstract apart; `reader_metrics.dense` sentences;
  numbers that set a rule, `RULE`, with no reason, citation or explaining next sentence), `passages ORIGINAL
  CORRECTED` (paragraphs with two or more new sentences), `prepare` (a fresh reader's folder: the Methods- and
  Results-like sections or `--section N`, the passages with `--original`, `--passages-only`; `brief.md`,
  `manifest.json` with the paper's digest) and `check` (refuses a skipped section or passage, a quote not in the
  paper, a problem outside `PROBLEMS`, a changed paper; drafts each stop as a `Comprehension` finding, minor, no
  decision, owned by manuscript-prose-edit, a major one for five in a section, and lists the stops on the run's
  passages). The reader panel's fourth seat is now this reader (`outside-expert`), in every story stage, and
  manuscript-improve's step 7 reads the corrected version's new passages with it once, fixing each stop as a
  recorded routine edit. Tests: `tests/test_comprehension.py`.
- **A run on Windows, end to end (0.70.0).** From a run on Windows (plugin 0.69.1, a project under OneDrive in
  "Brief Communication final revisions"), where the progress pane never opened and the agent wrote shims around
  five scripts. The pane cut the runs.py command at spaces: `runPathCandidates()` (`model.ts`) gives, for each run
  ID, every absolute path that could end there on its line (never across a quote, a relative one joined to the
  session's folder last), and `namedRun` keeps the first holding a run.json; the hook also watches the PowerShell
  tool, `~` falls back to USERPROFILE, and project-workflow.md says to call `show_run` after `start`.
  `record_change` and the run READMEs write `newline=''` (text mode wrote CRLF on Windows);
  `dashboard.verify_evidence` reads quotes with CRLF as LF (hashing the bytes) and keys `evidence_sha256` with "/";
  `runs.py dashboard_shows` reads an older summary's "\\". `stage_check.current_file` follows run.json's `versions`
  (chains too), so under versions: immutable `stage_check` and `collect.py` read the new version, not the authors'
  original. `revise.py` undoes a deletion of text an earlier applied edit wrote from that edit's after-text. scan.py
  reads a bold `**References**` label, one DOI repeated as a Markdown link's text as one entry, `doi.org:10.x`
  links as their DOI (one minor finding for all of them) and never crashes on an unparseable URL; guard.py and scan.py
  read superscript citations (`<sup>2,3</sup>`, `^4^`, never an exponent such as R<sup>2</sup>), so
  `sample_claims.py` counts them. Tests: `tests/test_windows_run_0_70.py`, `hooks/progress/run.test.tsx`,
  `tests/test_reference_check.py`, `tests/test_claim_sample.py`, `tests/test_improve_revise.py`.
- **The cover letter in the run and on the dashboard (0.71.0, RM2).** `letter.py` drafted a letter only when asked,
  and nothing showed it. manuscript-improve's journal stage now writes the chosen journal's cover letter once its
  declarations are drafted (reading the author guide into the catalogue's `scope` first when it has none). `letter.py
  write` adds `findings` to its record, `gap_findings`: one draft per `[TO FILL: ...]` gap (`JA-L-VENUE-N`, Submission
  package, `major`, `info` for an optional gap, evidence the gap's marker in the letter), which the stage copies into
  its findings.json, so the gaps reach the To-do list, the Word review and the workbook through the existing finding
  path, with no new to-do kind. `collect.py letters` reads each `cover-letter.*.json` / `presubmission-inquiry.*.json`
  with its letter into the inventory's `letters` (`dashboard.Letter`), and the Journals tab (shown also when there is
  no ladder) gives each letter with its gaps, its problems and the text folded. Tests: `tests/test_letters.py`; the
  tab's script is compiled, not viewed (no browser on the server).
- **Replies to co-authors in their own Doc threads (0.72.0, RM3).** `comments.py replies LEDGER --read READ.json
  --answered-in NEXT [--agent claude] [--record]` (`reply_plan`, `reply_text`): for each comment the ledger answers
  (addressed, partly, declined, not on point) with a `why` and whose thread the Doc holds, one `addCommentReply`
  "[ai:claude] Answered in vNEXT: <why> (ID)", in one batch with `requiredRevisionId`; a reply already in the thread
  (an agent's, ending with the ID) is not planned again, a resolved thread gets none (a reply reopens it), a thread
  is never resolved, and each item says why it got none. After the batch and a fresh read, `--record` notes each
  reply found as `replied: {round, on}`. Tests: `tests/test_coauthors.py` (a model Doc that applies the batch). Tried
  on a real Doc on 2026-11-22 (desk #70; a private test Doc, one comment): pull, plan, `update_doc`, read again,
  `--record`, and a second plan posted nothing. The connector posts as the account's owner, so the `[ai:claude]`
  opening is what tells the reply from theirs.
- **The smaller misses on Paper 1 v0.7, one per skill (0.73.0, RM4).** The rest of the gap note's order
  ([docs/coauthor-gaps-2026-11.md](docs/coauthor-gaps-2026-11.md)). `comprehension.py scan` reads a note before the
  Abstract (a front-matter paragraph of prose: `front_note`, at least 15 words ending a sentence, not an author line
  or affiliation) as the body is read, its abbreviations counted on their own (`FRONT_NOTE`); `--before ORIGINAL`
  marks `in_original`, `--check` exits 1 while an abbreviation is listed. manuscript-improve runs it on the
  corrected version and spells each out as a routine edit, and splits a held move that carries a definition (the
  definition applied, the move held). manuscript-prose-edit reads what it does not edit, the note included, list
  only. manuscript-policy-fit lists who the paper says its users are against the scope it claims (a decision with
  two options when they disagree). manuscript-integrity-check asks each stated limit's cost and raises a claim it
  could not check as a problem, not only a line under what could not be checked. The reproducibility referee asks
  why each constant has its value and how complete each curated resource is; manuscript-journal-adapt reads each
  contribution against authorship criteria; manuscript-figures reads each caption sentence against the image and
  asks for vector export of drawn figures. Tests: `tests/test_comprehension.py`; the rest is the stages' text,
  measured by `comments.py gaps` on the next co-authors' reading.
- **A pull reads rev-marks.toml and never writes it unasked (0.74.0, desk #64, dna-seq/manuscript-skills#6).** Since
  0.57.0 `comments.py import`/`import-gdoc` wrote every commenter into the paper's `rev-marks.toml`; a reviser seat
  reverted a run over four names written there unasked. `commenters(found, start, record)` now maps each name to a
  handle and writes `by:` as before, but writes the file only with `--record-people` (also on `rounds.py port`);
  otherwise the pull's output lists `unrecorded` (the names the file lacks, matched by no alias or handle) with
  `record_with`. `--no-people` still maps nobody. Tests: `tests/test_coauthors.py`.
- **Numbers in their place in the Results (0.75.0).** From the entropy-age paper, whose Results paragraph grew to
  1,000 words and about 60 numbers and passed the story stage (Anton: "we have wonderful supplementaries and figures to
  keep all the data and we focus on meaningful discoveries in the results"). `reader_metrics.py` gives
  `numbers_per_100` a direction (harder when it rises, except in the Methods and the whole body) and adds
  `crowded_sentence_share` (more than three numbers, or more than one interval: `INTERVAL`); `dense_paragraphs` lists
  the Results paragraphs above four numbers per 100 words, with three or more sentences carrying their own numbers, or
  with a crowded sentence, worst first, and `--check` exits 1 on one with three numbered claims (story test 18,
  *Numbers in their place*). The story contract's "Numbers in the Results" quotes Anton and says what a preprint
  changes (bioRxiv/medRxiv supplements are separate files, arXiv's an appendix in the PDF). `guard.py`: with
  `--moved-to` or `--relocated` a pointer ("Supplementary Table S4", "Figure 2b") to an item the original text or a
  moved-to file names or holds is no new number (`token_status` "pointer", `pointers_added`; `POINTER`, `pointer_keys`
  joining "Supplementary Table 4" and "Table S4"); a pointer to nothing, or one changed to another item, still fails.
  A number that went only to a moved-to file now reads `in_other_file` with the file, not as moved within its
  paragraph (paragraphs of other files no longer count as the sentence's). Tests: `tests/test_results_numbers_0_75.py`.
- **A paper from code and results: the story first (0.76.0, RM5 part one).** manuscript-write starts where no draft
  exists (Anton, 2026-12-02: "when you write a paper you have to decide on a story"). `inventory.py REPO` lists results
  tables (columns, rows), data, figures, notes, the code that names each output (preferring code that names its
  folder too) and each file's last commit; it runs nothing. `stories.py check FINDINGS STORIES --root REPO` traces
  every finding's number to its file (as written, or rounded at the written precision; a percentage to its
  fraction), and checks two to four stories: an And-But-Therefore sentence, a title, every finding used or left out
  with where it goes, a claims-evidence matrix (supported / partly / needs analysis, each with findings), a to-do
  entry with `for_claim`, `why` and `if_negative` for each needs-analysis row, a weakest link, and `selected_on` a
  held-out result flagged as post-hoc. `show` writes them side by side; `choose --by authors|automatic --why` writes
  `CLAIMS.md`. Design and sources: [docs/rm5-manuscript-write.md](docs/rm5-manuscript-write.md). It writes no
  findings (`NO_FINDINGS`). Tests: `tests/test_write.py`.
- **The outline and the draft (0.77.0, RM5 part two).** `draft.py outline FINDINGS STORIES OUTLINE --root REPO` checks
  `outline.yaml` (the four sections, one sentence per paragraph, each Results paragraph carrying matrix rows and every
  row carried; a Results paragraph with no figure and each paragraph carrying a "needs analysis" claim are listed) and
  writes `outline.lock.json` (its digest). `draft.py trace DRAFT FINDINGS --root REPO --outline OUTLINE --stories
  STORIES --numbers NUMBERS.json` fails a body number no finding names and no finding's file holds (years, pointers,
  citations, reference lists, numbers inside words left out; Methods numbers listed to check by hand), a "needs
  analysis" paragraph whose draft paragraph has no `[Analysis needed: ...]` marker (no digits inside, so scan.py's
  `COLON_INSTRUCTION` reads it as a placeholder), an outline paragraph missing from the draft, and an outline changed
  since its lock. Method: `skills/manuscript-write/references/drafting.md`.
- **Two faults from the entropy-age run (0.77.1).** `revise.py`'s `Document.undo` placed an applied edit only where its
  after-text occurred once, so two short edits ("Table S4", a repeated phrase) were left unplaced; with the original
  passed in, `_by_context` picks the occurrence whose surrounding words best match those of the before-text in the
  original, and leaves it unplaced only on a tie. `reader_metrics.parse`: a subsection named like a result or a
  method keeps its section's kind between Results and Methods ("Matched comparison" under Methods is methods), so
  `--check` no longer fails on Methods text. Tests: `tests/test_improve_revise.py`, `tests/test_results_numbers_0_75.py`.
- **The faults of the first benchmark run (0.78.0).** A blind run of the integrity check and the referee panel on
  an eLife reviewed preprint (`docs/paper/benchmark/A3/`, its `run-log.md`). `runs.py exec` takes the run's lock
  only to number an attempt and to record its result (`writer_lock`), never while the command runs, and leaves a
  command another exec still runs on this machine alone (`pid`, `host`; `_alive_here`); it held the lock through a
  9-minute online scan and every other command gave up. `scan.py` reads a DOI with brackets whole (`DOI_BODY`:
  10.1016/s0031-8914(34)80259-5) and no bracketed list of values as citations (`_value_list`: a repeated number,
  brackets inside brackets, after ":" or "="). `support.py` reads "3D" as no number. `number_check.py`'s
  constants find training settings (learning rate, momentum, batch size, iterations, "set to"). `check_findings.py`
  takes one journal under two spellings as one venue and asks no verdict of a dropped finding. `workspaces.py
  defender` writes the defender's brief from `adjudication.md` ("The defender brief"), and `workspaces.py merge`
  merges the seats' findings. `check_availability.py` makes a data statement that names nothing a current finding
  when the Abstract already offers the data (`_abstract_releases`). `runs.py` has a `brief` role; `models.py run`
  ends with `Seat finished: STATUS (WORKSPACE)`. Tests: `tests/test_pilot_0_78.py`, `tests/test_project_runs.py`.
- **Where a run struggled (manuscript-retro, RM6).** Anton, 2026-12-08: "does manuscript skills have self optimize
  skill to analyze its own logs and find where it had issues to fix them?" `retro.py collect RUN [--transcript
  SESSION.jsonl] [--log LOG]` lists signals (G1, ...): failed or interrupted commands, run issues, checks written more
  than once, workspaces built again, scripts in the run or written in the session, flags a stage dismissed, each
  stage's time, tool errors and "Run is busy" refusals from a Claude Code transcript, a log's struggle lines; machine
  paths replaced. The agent writes `retro.yaml` (defects with kind, cost, owner: a skill or a script under skills/,
  what, evidence, fix; `not_defects` with why), `check` refuses a defect with no evidence or owner, a quote its file
  lacks, a signal accounted for nowhere; `issue` writes one issue grouped by owner, with the run's plugin version. It
  writes no findings (`NO_FINDINGS`). Worked example: `docs/paper/benchmark/A3/retro/` (14 defects: 8 fixed in 0.78.0, 2 in part; the
  rest open). Tests: `tests/test_retro.py`; eval: `evals/manuscript-retro.yaml`.
- **The pilot's last six defects (0.79.0, RM7).** What the A3 pilot's agent did by hand or with scripts of its own.
  `manuscript-dashboard/scripts/stage_findings.py ITEMS.yaml --run RUN --skill SKILL --paper PAPER [--head] [--tail]
  [--heading]` writes a stage's list of findings in its report (by stage; another check's points, `owner`, apart;
  set aside; not checked) and its `findings.json` from one items file, each record's evidence the report's line,
  `merges` appended to `detail`, and refuses a quote the manuscript lacks before writing; a written attempt is never
  overwritten (R7, R13; project-workflow's end-of-stage checklist and peer review's step 7 name it).
  `workspaces.py adjudicate WORK [--decisions YAML] [--replace]` puts each defence answer on its finding through
  `defence-ids*.json` (`defence_outcome`, `defence_quote`, a drafted `verdict_evidence`), marks the findings dropped
  before the defence, applies `groups` and per-finding fields (a new `concern` keeps `original_concern` and, on a
  partly answered finding, sets `narrowed`), and lists `to_judge`, `to_narrow`, `ungrouped` (R9). `check_findings.py`
  names the words it read as a prior-work claim and offers `external_claim: false` (R10). `support.py --fetch-only`
  reads each source into the cache and says which file holds its text, before any passage is copied (R14). guard.py's
  `--summary` shows a raised claim beside a body sentence only when one is about the same thing, else says none
  does (`body_sentence: null`; the dashboard's ladder tooltip too) (R6). Tests: `tests/test_rm7.py`.
- **What the benchmark runs taught (0.80.0, RM8).** Blind runs on eLife reviewed preprints, scored against the
  real referees (`docs/paper/benchmark/*/score.md`, misses sorted into taste, field knowledge and gaps in
  `misses.md`, each run's `retro/`). The default panel is now the main seat, the skeptic and the **practitioner**, a
  scientist of the paper's own field (prefix FP); the champion moved to the five-seat panel (D10). Seats have no
  network, so `workspaces.py literature` searches Europe PMC on the paper's topic first (leaving out the paper and any
  text about it) and `seats --literature practitioner=FILE` puts it in that seat's workspace only. The seats ask
  general questions drawn from the misses (the setup of each compared method, an untested difference between groups,
  an unreplicated follow-up, an explanation tested on every case of its cause, confounding in every analysis, what a
  new metric adds, a material of the experiment as a confound, one name for two things). Scripts: `stage_findings.py`
  checks before writing and `add` appends one finding at a time (several items files allowed); `support.py` falls
  back to NCBI's PMC service, fetches concurrently within a per-source budget and unescapes entities;
  `sample_claims.py --all`; `workspaces.py adjudicate` refuses bad values, `--draft-decisions`, `--reference`
  (reference-check findings on a concern's sentence); `check_findings.py --resolve-prior`; `scan.py --online`
  concurrent with `--retry-unanswered`, uniform reference styles said once, DataCite records out of the retraction
  check; `models.py` shows a child CLI's error and gives a Codex seat its own `CODEX_HOME`, so seats start inside
  Codex's sandbox; `merge` strips `.2`/`@codex`; smaller false alarms in `number_check.py`, `section_roles.py`,
  `check_availability.py`, `style_profile.py`, `guard.py --summary`. Skill texts carry no history (D8); retro fixes
  cover the class of mistake (D9). Tests: `tests/test_benchmark_runs.py` and the scripts' own test files.
- **Independent referees in Codex, and the A5 run's fixes (0.81.0, RM8).** `models.py run --expect FILE` fails a
  seat that answers but writes none of its files; inside a Codex session (`CODEX_THREAD_ID`) a Codex seat starts
  with no sandbox of its own (Codex cannot nest its bubblewrap sandbox; the outer one confines writes, and
  `seat-run.json` says so in `write_isolation`); a usage or rate limit is status `limited` (exit 4) with the CLI's
  reset time. `runs.py exec` records its PID namespace and counts a command from another namespace as running.
  `workspaces.py`: a finding dropped before the defence stays dropped; refusals list allowed values (cost: text,
  reanalysis, new-data, unknown). `manuscript-reference-check/scripts/skeptic.py build|apply` (the reference
  skeptic's workspace and brief), outcome counts in `support.py`, value lists no citations in `sample_claims.py`.
  `check_availability.py` `own-data-unlocated`; `scan.py` lists uncited reference entries and citations the list
  lacks; `guard.py --summary` `no_result` (a summary claim only descriptions support). Seats ask whether a
  resource's own product is archived apart from its web service and what every score means and which way is better.
  Codex install: `codex plugin marketplace add <repo>` then `codex plugin add manuscript-skills@manuscript-skills`.
- **The first retraction case's fixes (0.82.0, RM8).** From B1, a paper retracted for statistical errors whose six
  reasons the run caught blind (`docs/paper/benchmark/B1/`). `number_check.py` reads F with df split by a space or
  semicolon, recomputes r's p from the n of its sentence, paragraph or table, and lists a named sample given two sizes
  (`named-sample`). `scan.py --md` opens with "What needs action" and moves per-entry lists to `STEM.references.md`.
  `support.py`'s per-source budget counts only its own requests. `workspaces.py defender` replaces other findings' ids
  in the defender's copy (`replaced_ids`). `stage_findings.py answer` answers a hand-off to a finished stage.
  `guard.py --summary` `missed_threshold`. `check_availability.py` own-data-unlocated covers norms and reference
  datasets offered for use. `check_findings.py` reads "these prior studies" as no novelty claim. The evidence seat asks
  about claims resting on tests that missed their threshold and repeated measures counted as independent. The
  benchmark's `pmc_to_md.py` reads PubMed Central with every mark of a retraction left out.
- **Codex runs read-only, and the retraction cases' last defects (0.83.0, RM9).** A cross-skill script path is written
  from the skill's own folder (`../manuscript-X/scripts/...`); one joined to `scripts/` names no file, and uv then
  falls back to the plugin's pyproject and tries to change its read-only `.venv`. `runs.py exec` refuses a `--script`
  file that does not exist (`missing_script`) and names the path meant; a test checks every documented `uv run` in
  skills/**/*.md. `scan.py` counts a structured Abstract's every part; `guard.py --summary` leaves out lines that
  only spell out abbreviations; `check_findings.py --resolve-prior` keeps a status only when a lookup skill set it.
- **The B22 runs' defects (0.84.0, RM10).** `workspaces.py literature --until` (default: the latest date the paper
  states near its top, else its newest cited year), so the practitioner gets no work the paper could not cite.
  `scan.py --online` reads initials of non-inverted later authors right ("Fuchs, S. A., I. F. Schene, G. Kok") and never
  offers a registry's full list for a shortened entry. `support.py` counts a JATS answer as full text only with a body
  over 200 words. `check_findings.py` reads the paper's own "previously shown", quoted or reported, as no prior-work
  claim of the referee's.
- **The argument map (manuscript-argument-map, D13).** A fresh agent maps the paper's argument (`argument.yaml`:
  claims, evidence, citations, assumptions and the paper's own caveats, each quoted; `supports` with an optional
  `design` per link, `attacks` with `answered_by`, `qualifies`) by `references/method.md`; `argmap.py check` refuses a
  quote the paper lacks and reads the structure only: unsupported and unsupported-intermediate claims, citation-only
  and discussion-only support, single-support, one unanswered-attack flag per claim, conflicting quantities compared
  as numbers with units (`measure`, `agree`: "fourfold" agrees with 408 %, "twofold" not with 153 %),
  causal-from-observation, one-sided comparisons (`same_group`: case, plurals, word order, one name inside the
  other), general-from-one-system, not-shown (`shown_in: none`), novelty without a citation, circles, unlinked nodes,
  shallow and uneven maps. `argmap.py findings MAP --paper PAPER --run RUN` writes them as `AM` findings through
  `stage_findings.py` (quotes given back in the paper's words by `verbatim`; major for an unsupported root, a causal
  root from observation and a conflicting quantity, info for unlinked) and `argument-map.json`, which `collect.py
  argument_map` reads into the inventory's `argument_map` (`dashboard.ArgumentMap`; flags relinked to merged findings)
  and the dashboard's Argument map tab draws as an SVG laid out by levels with the page's own code (shapes by kind,
  roots thick, flagged nodes ringed, attacks red, qualifiers dashed; a level over twelve nodes folds evidence under its
  claim; a node opens its quote, links and flags, each flag links to its finding and back, `#argmap/ID`). It is an optional stage of manuscript-peer-review (step 4b) and manuscript-improve; its findings
  are read at adjudication and never reach a seat or the defender. Measured on A1, A3, A4 and A5:
  [docs/argument-map-experiment.md](docs/argument-map-experiment.md). Tests: `tests/test_argmap.py`; eval:
  `evals/manuscript-argument-map.yaml`; the tab's script is compiled and run against a stand-in page with
  `uv run --with quickjs pytest tests/test_argmap.py` (skipped without quickjs).
- **The argument map on the whole benchmark (RM11).** Eight blind maps (`docs/paper/benchmark/maps-085/`: `score.md`,
  `overlap.md`, `retro/`, `graph-review.md` with its images) caught no referee point in full that the panels missed
  and two in part; 27 % of their findings were noise, 65 % repeated another stage. `argmap.py`: `background: true`
  claims ask nothing, a root on citations alone is citation-only (minor), three or more flags of one kind under one
  root are one finding (`grouped`), number words, qualifiers and ranges are read, an answer at a looser threshold is no
  answer (`LOOSER`), `absent-from-results` (a title or Abstract list item the Results never name), the design nearest
  the claim decides a route, negated groups differ, a cited side is measured, hedged causal guesses and a headline on
  its own Results finding are no flags, `arithmetic` (`parts` that miss their total); `graph --html` draws one Mermaid
  diagram per root. `collect.py fold_argument_map` folds an AM finding quoting another stage's passage into that
  finding (`folded`). The tab opens a large map on one root's part (a bar shows another or the whole), places each
  node under the lowest node it links to, orders levels by crossing sweeps, centres the view, keeps labels in their
  boxes, rings only a flag's own node and highlights an open node's links; a force layout drew more crossings and
  was not kept. Tests: `tests/test_argmap.py`.
- **Instructions that mislead, and referees' asks kept (0.87.0).** From the 0.86.0 reruns of A3, A4 and B22
  (`docs/paper/benchmark/rerun-086.md`): the two costliest defects were agents following a skill's text as written.
  manuscript-retro has a `misleading-instruction` kind whose `instruction: {file, quote}` the check finds in the
  skill's text, and asks of every defect which written instruction the agent followed. The argument map's method says
  what a map leaves out (how the work was done, unless a step is offered as a reason to believe a claim). Merging
  referees' concerns keeps each one's specific ask under the group's action; `workspaces.py adjudicate` keeps a
  replaced ask as `original_change_my_mind` and lists it under `replaced_asks`. Tests: `tests/test_retro.py`,
  `tests/test_benchmark_runs.py`.
- **The reruns' last defects, a second reader for the map, sound referee points (0.88.0, RM12).** `workspaces.py
  adjudicate --items ITEMS.yaml` makes each Part 2 item the group of the concerns it merges (its severity, stage,
  route, `owner` as hand-off; a group already written for the same concerns keeps its name), sets `report_item`,
  never touches a member's `concern` or `change_my_mind`, and lists `asks_left_out`: a member whose own ask names a
  specific (a word with a digit, or capitalised after a sentence's first word; a paper's parts aside) its item never
  names. `retro.py collect --transcript` also reads Codex's `exec --json` events (failed and unfinished commands,
  busy refusals, scripts written by a shell redirect or a patch; `/data/<account>` masked). `argmap.py reading` writes
  a worksheet a fresh agent fills from the paper alone (claim, undermined_by, answered, change), and `findings
  --reading` keeps only the items it holds; the rest stay on the graph as `graph_only` (`dashboard.MapFlag`). Measured
  on eleven maps by two blind readers (`docs/paper/benchmark/second-reading.md`). Every benchmark referee point of
  A1, A3, A4, A5 is judged sound, opinion or mistaken (`docs/paper/benchmark/points/`), and `sound_points.py` counts
  each score on sound points (`sound-points.md`). Earlier on main: the map's procedure noise, one citation reading
  in scan.py, guard.py and sample_claims.py, and smaller false alarms (rerun-086.md defects 1 to 16). Tests:
  `tests/test_benchmark_runs.py`, `tests/test_retro.py`, `tests/test_argmap.py`.
- **What the 0.88.0 reruns taught (0.89.0, RM13).** The reruns of A3, A4 and B22 on 0.88.0
  (`docs/paper/benchmark/rerun-088.md`): A3 rose to 10 / 7 / 4, the map's noise fell from 47 % to 3 %. `argmap.py
  findings --reading` keeps an item whose reader wrote a change beside an answer (a partial answer, named in the
  finding); adjudication.md and `workspaces.py adjudicate --draft-decisions` test the defence's answer before a
  concern is narrowed (a passage stating the position the concern disputes answers nothing); `--items` takes severity
  `unknown`; `asks_left_out` reads a compound by its named part and skips citations, DOIs and a lone capital, and counts
  an item's options; `runs.py finish` of a finished stage with the same status keeps its finish time;
  `stage_findings.py` names a finding's section and never doubles a quote's stop; `retro.py` counts a busy refusal
  only as runs.py prints it; three instructions rewritten (code claims only when the code can be read, an action with
  options names the choice, an items file may be written whole). Tests: `tests/test_argmap.py`,
  `tests/test_benchmark_runs.py`, `tests/test_project_runs.py`, `tests/test_retro.py`.
- **More of the 0.88.0 reruns' defects (0.90.0, RM13).** `check_findings.py --adjudicated` joins findings that both
  carry a report item or group only when it agrees (a shared passage no longer merges different points); a kept map
  finding quotes the claim its second reading is about; `venues.py show` answers an unknown venue with its nearest
  keys (`unknown_venue`); eLife's entry carries its Tools and Resources code rule; `scan.py` resolves an arXiv id arXiv
  does not answer through its DOI's DataCite record. Tests: `tests/test_benchmark_runs.py`, `tests/test_argmap.py`,
  `tests/test_venue_structure.py`, `tests/test_reference_check.py`.
- **A whole improve run's defects (0.91.0, RM14).** From a full manuscript-improve run on a co-authored paper and its
  retro. `stage_findings.py`: evidence citing `stage-report.md` is the report the same call writes; quotes are checked
  in every text input (`--supplement`). `runs.py add` refuses a `--name` that is no file name or lands on the stage's
  own `findings.json`/`stage-report.md`; `rev_marks.py`/`runs.py apply` drop a segment an edit empties
  (`segments_removed`); `skeptic.py apply` writes `claims.2.yaml` once the claims file is registered; `models.py`
  counts a seat that wrote every `--expect` file before a limit as answered and fails unparsable JSON; a finding's
  `quoted_in` names the file it quotes (the outside reader on the corrected version); `comments.py set` fills ledger
  fields from a differences file, `status --strict` needs `--new`, and improve checks the ledger after the last edit.
  Tests: `tests/test_stage_agent_reports.py`.
- **The rest of the reruns' and the improve run's defects (0.92.0, RM13, RM14).** False alarms gone: guard.py
  `--summary` reads a proof word under a need or a future ("remains necessary to establish") as open and drops the
  body's "in this paper"; `check_availability.py` reads "PyPI has no such release" as absence; `number_check.py`
  takes a value an earlier version stored, or one a sensitivity table varies, as explained; `comprehension.py scan`
  leaves names out (cited or versioned tools, formats, gene and build symbols) and reads `--known-file`;
  `figures.py` has a Box kind, a supplement's plain "Figure 4" is the main text's when it captions its own "Figure
  S1", a header's ", s" is a unit, group-heading rows add no empty cells; `scan.py` skips table dashes, denied or
  named overclaim words, reads a bold run-in AI-use label, a stated leave-one-out limit, a citation after a tool's
  name, a family name's particle, an identifier in a pages field, a link-only entry as a web source (no Crossref
  search), and a citation number as no current figure, and keeps each record's dates (`resolved_dates`).
  `support.py`: correlatives and performance matches are no polarity, which alone no longer sets the exit code;
  versions, identifiers and the paper's own clauses are not asked of the source; distant quote parts are named;
  `--total-budget` limits the whole fetch. New `passages.py list|pick` chooses a claim's passage from the cached
  source. `models.py` records a Codex seat's shell commands and failures (`commands`); `collect.py` writes
  `merge-candidates.json` and folds a map finding into one that absorbed another; `workspaces.py adjudicate --map`
  puts the map's flags on each concern's sentence. Tests: the scripts' own test files.
- **A second whole improve run's defects (0.93.0, RM15, RM14).** From the retro of a full manuscript-improve run on
  a 29,000-word paper. Wrong results and stops: a figures limit without a count reads as no limit (`dashboard.py`);
  every question recorded on an applied edit reaches the Word review (`revise.py`); `support.py` reads PDF and
  spreadsheet sources, and `--fetch-only` needs no location. Scripts the agent wrote for itself, now the plugin's:
  `figures.py` reads a draft's figure files kept beside it or in its `figures/` folder by their number
  (`figure-3.png`, `FigS1.png`), or in folders given with `--figures-dir` (also `workspaces.py seats` and
  `defender`); `workspaces.py again WORK SEAT` builds one referee's or the defender's workspace again from
  `WORK/builds.json` after a usage limit, and `models.py`'s limit message prints it; `models.py run --check
  COMMAND` checks a seat's files (`{workspace}` its copy) and asks the seat once to fix them; `runs.py apply`
  places a before-text that occurs once across the file's line breaks (`across_line_breaks`); `runs.py brief RUN
  --skill SKILL --paper --stage --readable` writes a stage brief with every other field filled from the run;
  manuscript-story's `readers.py prepare PAPER --into DIR` writes the reader panel's reading copy (draft notes out,
  listed in `reading-copy.json`), each seat's folder per model and its brief; `revise.py` drafts
  `requested-claims.draft.yaml`; a hand-off to a stage reused from an earlier run is answered in this run, and its
  `finish` takes the source in place of a report. Records: a registered file written on afterwards is said at the
  stage's next `add` or `finish`; `check_findings.py` always prints one result line and never writes over an earlier
  report; `collect.py` says when its version or title differs from the last collection; dismissed flags name what
  raised them, and a check that passed is no dismissed flag; the run's length line and the claim guard name their
  counting rule; `retro.py` keeps other mounts of people's folders and the account's name out of the issue. False
  alarms gone: `scan.py` reads a reference list written as a Markdown table, a preprint cited by an earlier
  version's title, and the paper's own interim results as no undated figures; `section_roles.py --before` reads a
  small edit to a candidate the original had as changed; `guard.py` reads a term renamed to the paragraph's own name
  as a renaming to confirm; `figures.py` reads a figure of a cited paper as no missing figure and units written in
  the cells; `number_check.py` needs a bare total label and reads schedule points as no design constants.
- **The rest of the second improve run's defects (0.94.0, RM15).** `support.py --online` downloads a source given
  as a direct link to a PDF, spreadsheet, CSV, TSV or text file into the shared cache's `downloads/` folder (never
  the run's), refusing one over `--max-download` MB; every `runs.py` write keeps `RUN/.gitignore` listing the run's
  files over 50 MB. `passages.py find CLAIMS ID TERM...` shows every sentence of a claim's source holding a term,
  with its index for `pick`; the scan's per-reference table says how closely each title matches its record.
  `references/panel-phases.md` gives peer review's three phases and the story stage's two, and `runs.py brief
  --phase N` briefs one. manuscript-improve's `sections.py join FILE... --out PAPER.md` runs a paper kept as several
  files as one (a boundary line before each part), and `split` writes each part back. `recheck.py check --inventory`
  puts each introduced problem down to the stage whose change wrote it (`introduced_by_stage`), and `runs.py times
  RUN` totals a run's time by stage and by step. Tests: `tests/test_reference_check.py`, `tests/test_project_runs.py`,
  `tests/test_sections.py`, `tests/test_recheck.py`.
- **Argument maps in words, and the figures to submit (0.95.0, RM14).** `argmap.py check` refuses a node id that is
  a code of letters and a number (`CODE_ID`: C12, E_3) and asks for words joined by hyphens
  (`male-lifespan-fourfold`); every reader-facing text names a node by its kind, section and quoted words
  (`named()`), and the dashboard's Argument map tab and the Mermaid graph show words, never ids (Anton: readers do
  not remember tens of letter-and-number names). `figures.py`: a main-text pointer to a supplementary section cites
  the items in it; `inventory --run RUN` reads the run's other Markdown and LaTeX inputs as supplements and lists the
  rest (spreadsheets, PDFs) under "Supplementary files not read" (reference lists left out); `export PAPER --into DIR`
  writes one folder per figure and table to submit (`main/`, `supplement/`): the figure's files unchanged, a TIFF at
  its printed width (a raster never enlarged), `caption.md`, `drawn_by` with `--code`, a redrawn draft beside it with
  `--proposed`; a table as CSV; `README.md` opens with what to fix before sending. The figures skill's step 5 says how
  a figure is remade by the code that names it. Tests: `tests/test_argmap.py`, `tests/test_figures.py`.
- **The manuscript card and one word counter (0.96.0).** `runs.py handover` writes `<stem>.card.json` beside the
  manuscript (schema_version 1: the manuscript, title, the latest co-author round's `google_doc`, the run, the plugin
  version, the handed-over dashboard and corrected version, `counts` and each open problem), which fancy-desk's page
  of every project's manuscripts reads without the run folder being committed; `rounds.py record` and `push` refresh
  its Doc link (`project.py doc_in_rounds`). Fields: `manuscript-dashboard/references/data-contract.md`, "The
  manuscript card". `runs.py words PAPER` gives every length of a manuscript with its rule (the file as `wc -w`, the
  running text as the run's length line, the body, abstract, captions and tables as a journal's limit counts them);
  project-workflow.md says reports quote it and name the rule. Tests: `tests/test_project_runs.py`,
  `tests/test_coauthors.py`.
- **What the plugin paper's own improve run taught (0.97.0, RM16).** The first whole improve run on
  `docs/paper/draft.md` (D14; its run folders stay out of git, since they hold the machine's paths). `dashboard.py`'s
  `Recheck` reads `introduced_by` and `introduced_by_stage`; `recheck.py` puts a recorded edit (`story.C3`,
  `improve.C12`) down to the stage named in its id. `models.py run` returns a worksheet the seat was given and must
  fill (`--expect`); one left as given counts as not written, and any other file it changed is kept in
  `seat-changed/`. `stage_check.holds` and the dashboard's evidence check read a line break in a quote as a space.
  `runs.py`: `words` carries httpx, `brief` briefs the dashboard (no findings), the dashboard's rendered page is its
  stage report, `finish` reads `complete` as completed, `times` lists each seat session from its `seat-run.json`.
  `stage_findings.py answer` takes a proposal as a record. `comments.py` names the ledger's master relative to the
  ledger. `guard.py` reads a number a summary part (a new Abstract) restates from the body as `restated_in_summary`,
  a warning. Tests: the scripts' own test files. 0.97.1: `rev_marks.apply_edits` refuses an edit that changes words
  beside a segment while keeping most of the segment's own words (`_survives`), where it used to drop the segment
  with its marks; such an edit is split at the segment. Tests: `tests/test_stage_agent_reports.py`.
- **The just-dna-lite paper's improve run (0.98.0, RM17).** The rest of its writer's defects. `comprehension.py
  check --owner none` leaves the outside reader's stops with the stage that read them: in an improve run the story
  stage reads after the prose stage, so a hand-off to it was never answered; story and improve now fix the stops
  themselves. The stage brief's rule 12 and project-workflow.md name the two uv forms that sync the authors' project
  (`--script -` on text with no inline block, a script path that names no file). `workspaces.py merge` gives an id an
  earlier seat used (the same seat on another model) its prefix's next free number (`renumbered`, `original_id`,
  the seat's own references rewritten). `runs.py brief --step revise|assemble|corrected|recheck|handover` briefs
  a coordinator's own step from the stage template, its task that step's part of manuscript-improve's text. When a
  confirmed finding says the paper is already too long, an addition a confirmed finding asks for comes with a cut of
  its size in the same section. Tests: `tests/test_comprehension.py`, `tests/test_pilot_0_78.py`,
  `tests/test_project_runs.py`.
- **The rest of the plugin paper's improve run (0.99.0, RM16).** `runs.py exec` prints its output's tail;
  `runs.py proposals` gathers the stages' proposals for the revise step; `stage_findings.py --object` writes the
  `figures` and `story` objects; applied edits name the findings they answer (`finding_ids`, `--finding`); venue facts
  a stage may not write into the plugin go to `venues.py save --user`; `effort.py` honours `section_order: flexible`;
  `hygiene.py --exclude`; the reference scan counts `[citation needed]` markers, the readers' copy leaves them out, and
  only a source the stage read replaces one. `argmap.py workspace mapper|reader` builds the mapper's and the second
  reader's folders and briefs (no command asked of either; the reader never gets the map; `--paper` names the run's
  paper in the dashboard's record). With no reference list, `scan.py` names the works the text cites by author and
  year, and `--prose-works FILE` writes them with the text's identifiers and links as a list to complete and scan; an
  entry that opens with its identifier, or holds only the record's authors and an identifier, is read as untitled.
  Tests: `tests/test_argmap.py`, `tests/test_reference_check.py` and the scripts' own test files.
- **manuscript-write draws the figures (0.99.1).** Anton, of a paper that cited five figures nobody drew: "figures
  are often big part of the paper and whole story often goes behind it". The outline plans each figure or table a
  paragraph names under `figures:` (`shows`, `from` results files, `script`, `file`); `draft.py outline` fails a
  missing plan or a source that is no file; a step between the outline and the draft draws them from their `from`
  files (and suggests a field's published comparison figure redrawn with the paper's result on it); `draft.py figures`
  exits 1 while one has no script or no file and names one older than its results; `trace` fails a draft that cites
  a figure the outline plans not or that is not drawn. First use: the plugin paper's own figures
  (`docs/paper/figures/draw.py`). Tests: `tests/test_write.py`.
- **The figures reviewed as printed, in rounds (0.100.0).** Anton: manuscript-write draws the figures and
  manuscript-figures reviews them, so loop the two. `manuscript-write/scripts/figure_rounds.py start OUTLINE --root
  REPO --into DIR` opens `DIR/round-N/`: `sheet.md` lays out the planned figures and tables (a plan's `width: page`
  goes to `sheet-page.md`, measured at the page width), `figures.py inventory` renders and measures them (a PDF or
  SVG beside a raster image is measured in its place, since only vector text has a size), `review.yaml` holds the
  measured problems and, from round 2, the earlier open ones under `earlier:`, and `brief.md` briefs a fresh reviewer
  who never drew them. `check` refuses an unfinished worksheet (verdict keep or change; severity blocker, major, minor,
  or none with a why for a measured note; a fix for blocker and major; a status for each earlier one), names a figure
  asked to change whose file is unchanged, gives ids to problems written without one, writes `rounds.json`, and exits
  0 done, 1 draw again, 2 stop after `--max-rounds` (default 3). Citation notes are left out (the sheet cites nothing).
  `draft.py trace` now gives an outline paragraph its heading's subsection, else its paragraph and the neighbours up to
  the next outline sentence's, when it looks for a gap marker (`outline_gaps`). First use: the plugin paper's figures
  (`docs/paper/figure-rounds/`). Tests: `tests/test_write.py`.
  The same release carries the writers' first retrospectives (RM18): an evidence node's `system` may be a list and its
  `spans` says how many systems one dataset covers, so `general-from-one-system` fires only on one named system;
  `guard.py --summary` lists `numbers_unstated` (an Abstract or Conclusions number the rest of the text never gives);
  `comments.py changelog --run RUN` fills Why from the run edit that wrote a row; `rounds.py push` says when this host
  lacks rclone or its remote (`route_problem`, `--go` refused) and `--via connector` lists each file and title for the
  Drive connector with the `record --doc` line; collect keeps an edit to a registered input it does not replay (a
  `.bib`); a round's default Doc build passes `--citeproc` with a LaTeX master's bibliography, then `rounds.py
  widen-tables` (each table at the page width, columns to pandoc's 9,360 twips; Google Docs cut them), and the plan
  names TikZ pictures pandoc leaves out (`tikz_left_out`); `export_docx.latex_markdown` renders a LaTeX manuscript's
  Word review as text, not source; `rounds.py adopt ROOT --manuscript FILE` writes the project file for rounds kept by
  hand and records each round's first commit; `manuscript-dashboard/scripts/lagging.py add PAPER --quote --why` lists in
  `STEM.lagging.yaml` a number the authors know lags the analysis, and collect names the problems that quote it (its
  output's `lagging`, for the adjudication to dismiss with the authors' reason) and shows it as a limitation; a passage
  the text no longer holds is warned about. Tests: `tests/test_argmap.py`, `tests/test_guard_only_summary.py`,
  `tests/test_coauthors.py`, `tests/test_run_assembly_0_44.py`, `tests/test_export_docx.py`, `tests/test_lagging_numbers.py`.
- **A long improve run's defects, first part (0.101.0, RM19).** From kron-fm/writer's retrospective of an eleven-hour
  run on 0.99.0. Stops: `workspaces.py merge` keeps a second model's seat as `SEAT@CLI` and gives its ids the CLI's
  letter (`SK-1` becomes `SKX-1`; `seat_and_model`, `model_ids`); the renderer counts a re-check verdict under the
  record that merged it, the worse verdict kept (`fold_recheck`), and reads the newest `requested-claims*.yaml`;
  `validate --final` lists unseen edits under `not_shown` when the dashboard or improve stage was finished partial,
  blocked or not run with its reason. Wrong results: reader_metrics strips a list marker only before a space, and
  `comprehension.py prepare` refuses a copy whose signed numbers differ (`numbers_changed`); guard.py reads Markdown
  with LaTeX maths as Markdown (`_is_latex`, `--format`, "Read as ..." first line); collect names the merge
  candidates after their inventory (`candidates_path`), refuses an existing one and counts groups new since the
  merge file; `retro.py issue` prints what raised a signal, never its text (`public_line`, `{signal, say}`), and
  counts shell-written scripts in Claude Code transcripts with their length; the second re-check leaves out problems
  the first never judged (`--include-unjudged`, `sources`) and marks the first's carried problems (`found_by`,
  `quote_stands`); the card counts open problems after the re-check (`open_rule`) and takes the manuscript's title.
  False alarms and records: number_check's settings need a sentence that sets them, columns of correlations are not
  summed; scan.py ends a reference list at a rule or at lines that are no references, and notes after it are read
  as neither; readers' quotes match across dashes, spaces and escapes; `exec` records a listing check's exit as
  `listed` (`LISTING_EXIT`, `--listed`); models.py keeps no empty stream file. Tests: `tests/test_rm19.py` and the
  scripts' own test files.
- **A long improve run's defects, second part (0.102.0, RM19).** The rest of kron-fm/writer's 46 defects. Order of the
  run: the outside reading, its fixes and the collection come before the first re-check, and `comprehension.py check
  --findings` writes its `IM` findings where collect reads them; stops the story stage leaves have an owner; the editing
  stages run the re-check's number and placement comparison on their own edits; panel-phases.md gives phases to the
  reference skeptic and the prose and deslop critics; a stage begins when its agent starts; a stage a model's safeguards
  stop runs again on another model. Lists checked whole before anything is written: `runs.py apply --dry-run` (and an
  edit's passage by `lines`), `stage_findings.py check`, `revise.py --check`, `collect.py`'s `merge_problems` (with
  `keep_apart`), `runs.py handover --dry-run`. Records: `runs.py amend` corrects a change's reason or question, `runs.py
  wrote` records a file written outside the run, `models.py --idle` (1800 s) stops a hung seat and starts it once more,
  and `seat-run.json` says `running` from the start. `runs.py renumber RUN --kind table|figure|equation|section`
  (manuscript-figures' `numbering.py`) renumbers in one operation, last in the revise step; `runs.py proposals` finds
  overlapping passages, holds only questions and follows `needs`; `sections.py carry RUN FILE...` takes a run's edits on
  an assembled manuscript back into the section files; `policy_watch.py fetch` saves any page as served and as text.
  `venues.py` reads a catalogue saved under another `~/.config*` folder and says so, and an empty rule list with no page
  behind it fits nothing. False alarms gone: `guard.py` compares numbers by value and reads a claim word with its
  grammar, and `requested-claims.yaml` takes `reviewed: not a claim change`; `recheck.py numbers` matches candidates by
  content, with `check --dismiss`; `reader_metrics.py --check` on versions fails only when more words stand in dense
  Results paragraphs; `style_profile.py`, `figures.py` (another work's items, units in brackets or the caption, a stray
  cell), `check_availability.py` (derived data, a host's own identifier forms) and `workspaces.py`'s left-out asks.
  A reader of the passages alone gets the terms the paper defines, and a reader's quote is written in the paper's words.
  `retro.py`: signal ids that stay put (`dismissed-3f2a1c`), attempts by design, `--items`, `not_classified`, any plugin
  file as owner, and `issue` refuses eight of the manuscript's words in a row. Tests: `tests/test_rm19.py` and the
  scripts' own test files.
- **What two more blind benchmark runs taught (0.103.0, RM20).** From the retrospectives of two runs on eLife reviewed
  preprints (`docs/paper/benchmark/A7/`, `A8/`). Wrong results: length is counted by the venue's own rule everywhere
  (`effort.counted_body`, used by `scan.py`; `runs.py words --venue KEY`); `reader_metrics.section_kind` keeps a Results
  heading that holds "reference" or "availability" in the Results; a merge keeps the quotes it replaced
  (`absorbed_quotes`), so a map finding folds into it; `number_check.py` lists a group counted two ways (words and
  "of these" included; `group-size`), parts that miss their total (`parts`), an R² whose p fits r, a p that fits the
  pooled groups only, and calculates `p-r` and `p-table`. Time lost: `style_profile.py` counts numbers as words;
  `stage_findings.py` says "your choice" in a decision's label; `asks_left_out` leaves out the paper's own abbreviations
  and its references' authors; `sample_claims.py` writes each citation's identifier (`source`, or `sources` by marker,
  of which `source: "[27]"` names one); `stage_check.py quotes FILE --run RUN` lists a report's quotations that no input
  or fetched source holds, with the nearest passage, and `stage_findings.py` runs it on `--head` and `--tail`; `support.py`
  counts every flag, names those behind exit 1, and flags no direction on "similar outcomes" or a disputed question;
  `scan.py` compares a plain entry's title (`same`, `close`, `differs`), reads SICI DOIs, records `service_times`, says
  what it will ask of whom, and `--no-links` keeps the lookups to the reference list; a missing code statement is
  `info` for a paper with no code; `section_roles.py` lists a Discussion result whose figure the Results never cite;
  `guard.py --summary` sets cited background apart (`background`); `retro.py` has `seat_failed`. eLife has its referee
  questions and the MDAR items. The evidence seat asks about groupings the paper's own mechanism crosses and hits in the
  direction not followed. Tests: `tests/test_rm20.py`.
- **A 25-hour improve run's defects (0.104.0, RM21).** From just-dna-lite/writer's retrospective of a run on a shared
  login node with ten hours of usage-limit waits. `models.py`: a Claude seat runs with `--output-format stream-json
  --verbose`, since the plain JSON form prints nothing until the end and a session waiting on the limit looked hung;
  `held_by_limit` reads a refused `rate_limit_event` or a 429 retry with no answer after it, so such a seat ends
  `limited` and is not started twice; `service_lines` keeps the paper's own words out of that reading; a stalled
  session's files are kept in `seat-partial/`, and every seat that did not answer is told its `workspaces.py again`
  command. `workspaces.py again WORK defender --keep-answers` keeps each complete answer of a stopped defence (a cut-off
  file too, `complete_answers`) in `defence-kept.N.json`, gives the new attempt the concerns still open, and
  `adjudicate` reads both. `runs.py` makes a registered file read-only (not on Windows), so an agent given up on cannot
  write over it hours later; manuscript-improve says to stop such an agent before starting a fresh one. `runs.py brief`
  refuses a manuscript with revision marks that has no clean copy, naming the command. `guard.py` reports a `reviewed`
  entry that matches nothing (it crashed). A round takes `folder` (`rounds.py record --folder`), and `--doc` sets the
  release day; the Journals tab also reads letters in `letters/`. Tests: `tests/test_rm21.py`.
- **Rounds moved with git mv, a seat per journal, Antigravity (0.105.0, RM21).** `rounds.py open NAME --restore-previous
  COMMIT` takes a round whose files went on with `git mv` as the new one and puts the old folder back as COMMIT has it
  (`take_out` into a temporary folder through an index of its own, then `restore`, which writes only a missing file or
  a plain one the new round took; everything else is kept and listed), which becomes the base. A seat may name its
  journal, `skeptic:nar` (`base_seat`): its own remit, prefix and default additions; `merge` reads which seat a folder is
  from `builds.json`; the dashboard says "Skeptic for Nucleic Acids Research". `models.py` runs Antigravity's `agy`:
  it reads and writes anywhere by itself, so `agy_settings` denies the shell and every folder beside the copy (`beside`;
  a denied folder covers what is under it, a denial wins over an allowance; `read_isolation: deny-rules`). A command
  refused by a rule lets its session go on, one refused for want of an approval ends it without an answer. Its web
  search cannot be denied: `AGY_NOTE` forbids it and `web_searches` counts it. Tried with real seats on an invented
  text (agy 1.6.5). Tests: `tests/test_rm21_left.py`.
- **An estimate outside its own interval (0.105.0).** `number_check.py`'s `interval` check lists "OR 1.20 (95% CI 0.78 to
  0.88)" in a sentence, one table cell or two neighbouring columns, allowing for rounding, a percentage beside a ratio
  and a sign the words carry. Tests: `tests/test_interval.py`.
- **Every version of a passage, whole, beside the option that gives it (0.106.0).** From dna-seq/manuscript-skills#9:
  a story decision offered "Restore privacy as the lead" and quoted one line, so the author chose blind. `options` on a
  finding, an adjudicated decision or a story direction now come with `option_texts` (`option`, `section`, and `before`
  and `after`, `before` with `unchanged`, or `now` and `instead` for a figure, a move or new work).
  `stage_check.option_text_problems` refuses an option without one, a `before` or `anchor` the run's inputs lack, a cut
  or stand-in `after`, and an `action` that offers alternatives with no `options`; collect's `merge_problems` asks the
  same of options the adjudication words; finished stages of older runs still collect. Shown under each option in the
  To-do tab, the problem's detail, the Story tab, the Word review, the workbook, the Google Doc comments
  (`options_text`) and the Decisions pane (`optionTextParts`), whose drafts carry them too. `todo.py mark` takes the
  stages' own decisions before the dashboard stage (`stage_decisions`); `dashboard.own_mark` and the pane's
  `earlierMark` give that mark to the adjudicated decision that links or merged the finding, unless two disagree, and
  the pane reads the marks file from the start. Tests: `tests/test_decision_options.py`,
  `tests/test_dashboard_todo.py`, `hooks/progress/run.test.tsx`.
- **The paper about the plugin, and its benchmark.** `docs/paper/`: manuscript-write's first real case (inventory,
  63 traced findings, stories S1 to S4), and `docs/paper/benchmark/`: candidate papers with public reviews or
  retractions after the model's cutoff (`candidates.yaml`), `epp_to_md.py` (an eLife reviewed preprint's text from
  eLife's API, the reviews kept apart), and each run with its score against the real reviews.
- Open work is in [docs/roadmap.md](docs/roadmap.md).

## Shared machinery

- **Project settings**: `.manuscript-skills.yaml`, read and written only through
  `manuscript-integrity-check/scripts/project.py` (`resolve`, `configure`). A new lasting choice is a
  top-level key validated in `read()` and saved by `configure` (see `other_models`, `coauthors`); enum
  preferences shared with the global file are in `settings.py` and are pinned by tests.
- **Runs**: `runs.py` (`start`, `add`, `change`, `finish`, `validate`). Each finding-producing skill writes
  `RUN/<skill>/stage-report.md` and `findings.json` ([stage findings](skills/manuscript-dashboard/references/stage-findings.md)).
- **Finding prefixes** (IC RF RP PR PF JS JA PE DS ST FG IM RR RM MP CA AM) are listed in six places that must
  agree: `stage-findings.md`, `collect.py` `PREFIX`, `export_docx.py` `PREFIX`/`NAME`,
  `manuscript-peer-review/scripts/check_findings.py` `STAGE_PREFIXES`, `finding-schema.md`, and the
  dashboard's `SKILL` icon map. `tests/test_panels_0_19.py` checks them.
- **Skills that write no findings** are listed in `runs.py` `NO_FINDINGS`, `hooks/progress/register.tsx`
  and `stage-findings.md`.
- **The dashboard** reads stage objects beside the findings (`story`, `figures`, `coauthors`, `argument_map`): a new section
  is a pydantic model on `Inventory` (`dashboard.py`), a reader in `collect.py`, a tab in
  `assets/dashboard.html`, and a section in `references/data-contract.md`.

## Conventions

- Scripts are `uv run --script` with inline dependencies; every text read and write is UTF-8, every script
  with `__main__` reconfigures stdout/stderr, POSIX-only calls need a Windows branch, no `/home/<user>/` path
  is committed (`tests/test_portability.py`).
- A `SKILL.md` description is at most 1024 characters, its `name` is its folder, and it routes to its
  siblings with "Use manuscript-X for …" (`tests/test_scripts.py`).
- Writing for authors: plain words, quote rather than point, no per-item approvals by default
  ([author priorities](skills/manuscript-integrity-check/references/author-priorities.md)).
- A new skill also gets `agents/openai.yaml`, a row in the README's task table (and its skill counts), and
  usually an `evals/<skill>.yaml` case.

## Seats

The repository runs standing agent roles (seats) through the seats kit, agent-seat-blueprints: the table is
`.blueprints.toml`, each seat's priming is under [docs/seats/](docs/seats/README.md), and the decisions about
how the repository is worked are in [docs/DECISIONS.md](docs/DECISIONS.md). They are not part of the plugin.
A session that holds no seat works from this file as before.

## Releasing

- Run `uv run pytest` (the whole suite).
- Bump `"version"` in both `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`, and `version` and
  `date-released` in `CITATION.cff` with the version in the README's BibTeX (`tests/test_citation.py` checks
  they agree); `pyproject.toml` stays at 0.1.0. There is no CHANGELOG file: the release notes are the commit message,
  `Release X.Y.Z: <what changed, in plain words>`, then prose paragraphs.
- Pushing the release to `main` ships it to the IBIMA organization catalog: `.github/workflows/pin-ibima.yml`
  starts the pin workflow of `longevity-genie/ibima-marketplace`, which moves the catalog's pin to the new
  release commit. It needs the `IBIMA_PIN_TOKEN` secret (a fine-grained token for that repository with Actions
  read and write); without it the run warns and the catalog's daily pin run ships the release instead.
- Mention a new feature here and in the README, so the next session knows it exists.
