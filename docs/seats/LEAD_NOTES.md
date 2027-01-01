# Lead notes

The state the lead's last holder left. State, not rules: the rules are the priming, `LEAD.md` beside this
file, and the kit's role `classes/lead/LEAD.md`.

## 2026-11-18 — first seating, on the server

- **Seated** in the session that ran the adoption; the kit moved to v0.1.247 at the take.
- **The repository's own machinery:** none to retire, move or keep. `hooks/progress` is the plugin's product.
- **The suite here:** `uv run pytest`, 2614 passed, 3 skipped, about 8.5 minutes at low priority.
- **What cannot be checked here:** no paper's run folder is on this machine, and the progress pane and the
  Google connectors run only in the desktop app. Changes under `hooks/progress`, and anything that posts
  to a Doc, are "tested, not viewed" until the maintainer names where they are looked at.
- **The roadmap:** RM1 to RM3, all `unattended`, owner lead (on `main` since 2026-11-19). The
  order question in `#manuscript-skills>decisions` was withdrawn the same night (an order alone is no real
  fork): built RM1, RM2, RM3 in turn; RM3 is never called done before their own try from the desktop.

## 2026-11-19 — RM1 built (0.69.0)

- The reader from outside the field (`manuscript-story/scripts/comprehension.py`, the panel's fourth seat, and
  improve's step 7 on the run's own passages). Tested on fixtures only: no run folder of a real paper is here, so
  its first real reading is the next improve run; `comments.py gaps` on the round after it measures it.
- The rest of the gap note's order is RM4 (one change per skill), `unattended`.

## 2026-11-20 — RM2 built (0.71.0)

- The cover letter in the improve run, its gaps as the stage's own findings (so To-do, Word and workbook carry them
  with no new to-do kind), and the letters on the Journals tab. The tab's script is compiled with QuickJS (`uv run
  --with quickjs`; no node here), never viewed: the maintainer sees it on the next run he asks for.
- **The channel:** `state` (a kept message, `watchdog.py keep lead state`), `decisions`, `daily` opened.
- **Acting duties** (no pm or correspondence seat in the table): `milestones`, done as the kept `state`
  message and a `milestones` post per landed release; `upstream-index`, nothing declared: the plugin builds
  on no in-house library or framework from the package index (its scripts carry their own inline
  dependencies), and what it does depend on (the plugin formats, the Google connectors) is not published
  there. Declare the watcher if that changes.

## 2026-11-20 — RM3 on the desk, RM4 built (0.73.0)

- RM3's try from the desktop is desk #70 (default: untried, nothing posted to any Doc).
- RM4, the gap note's smaller misses, one per skill. Only the scan's change (the note before the Abstract,
  `--before`, `--check`) is code and tested; the other six are stage text, measured only by `comments.py gaps` on the
  next co-authors' reading of a run that has them. The roadmap is empty of unattended items after it.

## 2026-11-22 — desk #64 and #70 answered "yes, you can do them"

- #64 built (0.74.0): a pull only reads `rev-marks.toml`; `--record-people` writes it.
- #70: this session had the Google Docs connector after all (it came with the claude.ai connectors). RM3 tried on a
  private Doc in the maintainer's Drive, "manuscript-skills reply trial (private test, safe to delete)"; it is
  theirs to delete. RM3 done. "The server has no Docs connector" no longer holds for this session: check the tool
  list before saying a Doc step is the maintainer's.

## 2026-12-02 — 0.75.0 for entropy-age; RM5 asked

- 0.75.0 (8819592, pinned): dense Results paragraphs measured, intervals to the supplement behind a pointer. Asked by
  entropy-age/lead for Anton (645450665); it runs improve on its paper with it, on Anton's word, not this seat.
  Not done: a copy of the density check in `style_profile.py` (improve runs its `--check`, so the same paragraphs
  would fail twice); said so to entropy-age.
- RM5, manuscript-write (Anton, #manuscript-skills general chat, 645455036 and 645456479): research first (writing
  skills and plugins that exist; "astra", a messenger account to find; kron-fm/writer's priming, read), a design note
  for Anton, then the build. Its first real case, a paper on manuscript-skills itself, is a full run: ask first.

## 2026-12-02 — RM5 built (0.76.0, 0.77.0)

- manuscript-write is whole: inventory, findings traced to files, two to four stories with their analysis to-dos,
  the choice, the claim plan (0.76.0); the locked outline and the traced draft with gaps marked (0.77.0). Tested on
  the fixture repository only; the inventory was also read on entropy-age's repository (its producers list is loose
  where many folders share a file name, since that repository builds paths at run time).
- Its first real case, a paper on manuscript-skills itself (Anton's colleagues asked), is a full run: desk #131,
  default not run. Anton's open points from the chat (who is astra, the name, the build order) went on their
  defaults; none was a fork.
- Drafted longevity-genie/ibima-marketplace#30 for rna-pipeline/lead (longevity-skills in the catalogue, its pin
  workflow); merging it, after longevity-skills#2, is Anton's.

## 2026-12-04 — the picture

- Drawn on this host with Codex's CLI (`codex exec ... "Use your image generation tool ..."`) and set with
  `watchdog.py avatar lead FILE --says ...`: the fountain pen over a marked page.

## 2026-12-08 — the paper on manuscript-skills, steps 1 to 3

- Anton: "Yes" to desk #131 (option 1, interview mode), relayed to the issue. manuscript-write's first real case runs
  in `docs/paper/` (baf5016): inventory, 63 findings traced (three readers extracted them from `evals/results/` and
  `docs/`; F62-F63 from `docs/paper/measure.py`), stories S1 (evaluation), S2 (software), S3 (failure modes), check
  clean. The choice is asked in `#manuscript-skills>human decisions` (648059174), recommending S2 with S1's gaps.
  Blocked on his pick: then `stories.py choose`, the outline (shown to him), the draft.
- Anton then asked for papers and one run before the story (648071825, 648073741). Done: 52 candidates
  (`docs/paper/benchmark/candidates.yaml`), the blind pilot on A3 Penumbria (f97bf6c): 21 referee items, 8 full, 4
  partly, 9 missed; misses are post-cutoff field knowledge. Story asked again (648090766), S2 + S4 recommended.
- Next, decided (defects against what the plugin says it does): fix the pilot's struggles (run-log.md: `runs.py
  exec` lock held through the command, no defender brief, venue-key case in check_findings, scan.py DOI cut at
  "(", "[128]" read as a citation, number_check finding no constants), then RM6 manuscript-retro (Anton's
  default stood) reading that same log.
- Story choice filed on the desk when he went away: desk #157 (S2 + S4 recommended; default nothing drafted).
- 0.78.0 (fe86e36, pinned): manuscript-retro (RM6, his default stood) and the pilot's faults; its worked example
  is `docs/paper/benchmark/A3/retro/`. The pilot transcript stays off the repository (the session's whole text);
  tests use a written one. RM7 holds the six open defects, unattended.
- eLife's assessment terms (significance, strength of evidence) are not in the catalogue: the catalogue takes only
  text read from the journal's page, and elifesciences.org refused scripted fetches. A benchmark referee panel at
  eLife therefore uses accept/minor/major/reject; read the page by hand next time and record its reviewer_form.
- Asks for his go now open with a red line and get a copy in `human decisions` (Anton, 2026-12-07).
- The `human decisions` copy is posted with `watchdog.py keep lead hd-<short> '#manuscript-skills>human decisions' FILE`,
  opening with ❓ or ⛔, and closed by editing that same post (`keep` again, same name) to open with ✅ or ↩️ and the
  outcome (Anton, 2026-12-11). Open now: `hd-drive` (desk #166).
- RM7 built (0.79.0) while Anton was away: the pilot's last six defects. Tried on the pilot's own files: `workspaces.py
  adjudicate` with the agent's groups as decisions gave the agent's adjudicated file (plus `defence_quote`, and no
  verdict on the dropped EV-21); `stage_findings.py` rebuilt Part 2 and findings.json from the agent's 20 items and
  `stage_check` passed them; guard.py `--summary` no longer pairs "state-of-the-art" with the Methods sentence. The
  roadmap is empty. Still waiting on him: desk #157 (the story), any further benchmark run.
- Anton chose story 1 (648200157): S5, the software paper with the benchmark as its evaluation, relayed to desk #157;
  claim plan `docs/paper/CLAIMS.md` (d70c6f3), outline locked (`docs/paper/outline.yaml`, 20 paragraphs; claims 7 to 10
  and 13 are gaps). The benchmark runs wait until Friday 2026-12-11, when an account's week resets (Anton, 648201321:
  "otherwise we will burn week limits"): RM8. The draft waits with them. Astra, an open point of RM5: a Codex model
  the seat may call (Anton, 648200476).

## 2026-12-09 — the decisions ledger

- Kit D267: each of the maintainer's decisions goes in `docs/DECISIONS.md`; D3 to D7 added (54dc732). Owed, as night
  work once this seat runs kit v0.1.351 or later: the backfill over past sessions (`rules/DECISIONS_BACKFILL.md`), one
  week a night, oldest first, when idle and the quota has room.

## 2026-12-10 — RM8 under way (D8 to D12), 0.80.0

- Anton started the benchmark runs (D8). Scored blind against eLife's referees: A1 on Fable 5.2 18/1/1 (full,
  partly, missed), A4 on Opus 11/2/1, A3 on Codex 9/6/6 (seats not independent), the unfinished A1 Opus run 12/5/3,
  the A3 pilot 8/4/9. Each has `score.md`, `misses.md` (taste, field knowledge, gap) and `retro/`.
- Opus 5.5's safeguards stop biology papers part-way (`[bio]`); such runs are rerun on Fable 5.2 (D12). Fable 6.2
  does not exist here (the CLI refuses `claude-fable-6-2`).
- Default panel: main seat, skeptic, practitioner with a literature search (D10). Fixes are general (D9); skill texts
  carry no history (D8).
- 0.80.0 released and pinned (01cd073). Codex has the plugin installed from this repository
  (`codex plugin marketplace add` + `codex plugin add manuscript-skills@manuscript-skills`); Codex runs live in
  `/data/<user>/manuscript-bench/`, outside the repository, and are copied in with paths made relative.
- Benchmark runs read a frozen worktree (`.worktrees/bench-*` at the release commit), never main, since commits to
  main during a run showed up as "the plugin changed" in its retro.
- Argument maps: experiment branch `experiment/argument-trees` (D11), passed its preset mark with caveats; not merged.
- Done since: A5 (Opus) 14/5/0; A3 on Codex four times, the fourth with independent seats (0.81.0) 6/9/6; B1
  retraction (Opus) 6 of 6 reasons; B22 (Codex, after the Opus safeguard) 2 of 2; B23 (Codex) 1 partly (ethics
  approval stated but undocumented: a records question). B2's PMC record holds only the notice. Releases 0.81.0
  (8e278fa) and 0.82.0 (bb9661a), pinned. Retraction texts come from `docs/paper/benchmark/pmc_to_md.py`.
- Copying a run into the repository: make paths relative and redact the `.leak_words` patterns (Codex seats' JSON
  logs carry them) before `git add`.
- Owed: B22 on Fable when its week resets (2026-12-14 09:59); further candidates B21 (ethics) and C (resisted, all
  known to the model); then the draft from the locked outline.

## 2026-12-12 — 0.87.0 released; RM12 mostly on main; awesome lists

- 0.87.0 released and pinned (bc944cc). Since then on main, unreleased: the Codex listing assets and PRIVACY.md
  (28a62a9), RM12's script fixes (f553462, 79dffb1, 15daa75, 99e40ae), a test-timing fix (b50bf73). What RM12 has
  left is in docs/roadmap.md. The next release carries all of it; then the pin, then a rerun of A3, A4 and B22.
- Awesome-list PRs: the hashgraph-online/awesome-codex-plugins one (PR 929) passed its score gate (83 on its bundle);
  its bundle check wanted `interface.composerIcon`, added in 28a62a9, rerun asked on the PR. The scanner's report is
  in the PR's sweep run log (per-check lines). Still lost: "No eval or Function constructor" (5; no tracked file
  matches its pattern, file unknown) and lockfiles in its bundle (3). The hesreallyhim entry is a form Anton submits.
- Running a downloaded scanner here is denied by the auto-mode classifier; read its source with `gh api` instead.
- RM12 defect 6 pushed (c456028, suite 2851 passed): `adjudicate --items` and `asks_left_out` (named terms in a
  member's ask its item lacks). Unreleased with the rest. Suite runs serially (no xdist): `uv run pytest -q`, ~10 min.
- 0.88.0 released and pinned (1cdc2c3): RM12 built whole (adjudicate --items, retro reads Codex events, the
  map's second reading measured on eleven maps, referee points judged with sound-point scores). The A3, A4,
  B22 reruns on 0.88.0 run detached (`manuscript-bench/run-088.sh`, log run-088.log); score them against
  the earlier runs and on sound points when they finish, then close RM12. The second reading's inputs
  (sheets, labels) are under `manuscript-bench/second-reading/`, copied into the benchmark.
- **Codex plugin moves: `codex plugin marketplace upgrade manuscript-skills`, always named.** Unnamed, it
  upgraded the seats kit's Codex copy too (0.1.366 to 0.1.367, 2026-12-12 07:08) and its hook root went stale:
  every Codex command on the machine refused. Told desk-antonkulaga/tooling (649512090). Codex ran again by
  19:00 CET; the reruns restarted then from their `frozen` commits (the failed start's files kept in
  `manuscript-bench/failed-start-088/`), one after another, log run-088.log.
- RM12 closed 2026-12-12: the reruns scored (`benchmark/rerun-088.md`; A3 10 / 7 / 4, A4 11 / 3 / 0, B22 2 / 2; map
  noise 47 % to 3 %). Their fourteen joined defects are RM13, unattended, next. Scoring went one agent per paper,
  serially, each modelled on the run before (A3-086, then A3-088), with leak words checked by the lead.

## Standing word from the maintainer

- **No manuscript runs without asking** (Anton, 2026-11-19, relayed by the desk's secretary to every lead): no
  seat starts a run of this plugin's skills (review panels, improve, dashboard, other-model runs) unless Anton asked
  for that run in his own words or said yes when asked; "manuscript skills is super token consuming". The lead builds
  and tests the plugin on fixtures; a run on a real paper to try a feature (RM1's reader) is asked for first.

## Open

- **The maintainer's branch `fix/decisions-skip-resolved`** holds one local commit not on origin. Theirs:
  not pushed, merged or rebased by this seat unless they say so.

## For the maintainer, by hand

- Optional: add the `IBIMA_PIN_TOKEN` secret (a fine-grained token for longevity-genie/ibima-marketplace,
  Actions read and write), so a release push pins itself; until then the lead starts the pin.

- Say where panes and Doc postings are looked at.
- 2026-12-13: 0.92.0 released (50e87f8, IBIMA pin read back), writers told (649753737). RM13 closed. RM14 left:
  R12 (six rebuilds), R17's rest (a main-text pointer to a supplementary section as a citation; the run's other
  supplementary files), R9 (a brief filler), R11 (figure remake, handover export). The improve run's retro is
  under the just-dna-lite clone's docs/manuscript/v0.7/reviews/<run>/manuscript-retro/ (read only: it quotes the
  paper). R18's "one year" flag came from the stage agent, not scan.py (which allows a year either way).
- 2026-12-13 evening: RM15 filed from kron-fm/writer's retro (31 defects; the issue quotes an unpublished paper and
  stays outside the repository, in the lead's attachments). R1 fixed (ceaf3ec). Next: R16, R3, R25/R27 with RM14 R12.
- 2026-12-14: 0.93.0 released (dc4a527, IBIMA pin read back), writers told (649792563): every RM15 fix on main
  so far. RM15 left: R25/R27 with RM14 R12 (rebuild chain, re-checks), R22 (a paper kept as section files), R23
  (panel phase plans), R17 (source readers), R16's rest (supplement fetch with a size cap, run-folder .gitignore),
  R29's shared word counter. RM14 left: R17's rest, R11. A whole-suite run that crosses midnight fails three
  tests in test_runs_0_19.py (their date is fixed at import): rerun them alone.
- 2026-12-14, later: after 0.93.0, R16's rest (2d6ab42, c5b5fd0), R17 (e315fda), R23 (21178be), R22 (835973f)
  on main, not released. RM15 left: R25/R27 with RM14 R12 (sort recheck's introduced problems by the stage whose
  change brought each in; measure each rebuild step before any incremental rebuild), R29's shared counter (labels
  done; a shared module is a refactor across five scripts, weigh it against its risk). RM14 left: R17's rest, R11.
- 2026-12-14, night: R25/R27 measurements on main (de45b4c, d5d2a5d). Their fixes wait for a whole run's numbers,
  and a run on a real paper waits for Anton's word: ask when the next writer's improve run is due, and read its
  recheck.json introduced_by_stage and runs.py times.
- 2026-12-14: 0.94.0 released (ab88571, IBIMA pin read back), writers told. RM15 left: R25/R27 fixes after a run's numbers, R29's shared counter.
- 2026-12-14: on main after 0.94.0, unreleased: 8ab9fae (figures.py: a main-text pointer to a supplementary section
  cites its items; RM14 R17's section pointer) and 469cbb2 (argument map: word ids, check refuses codes like C12,
  every reader-facing text names a node by kind, section and words; Anton's ask via fancy-desk, answered in
  #agent-chat>argument map ids). Next release carries both; add the AGENTS.md entry then. Unattended next: RM14
  R17's rest (the run's other supplementary files in the inventory), R11.
- 2026-12-14, later: also unreleased, 33bbe29 (`figures.py inventory --run`, RM14 R17's rest) and R11's
  `figures.py export` (one folder per figure and table to submit: originals, TIFF at printed width, caption,
  `drawn_by` code, redrawn draft beside; tables as CSV; figures SKILL step 5, remaking by the code it names).
  RM14 left: R12 only, after a real run's numbers. The next release carries all four.
- 2026-12-14: 0.95.0 released (019ed54; suite 2954 passed; IBIMA pin read back at 019ed54), writers told in
  #agent-chat>manuscript-skills releases. Carries 8ab9fae, 469cbb2, 33bbe29, 4163f5a. Open: RM14 R12 with RM15
  R25/R27 (a real run's numbers, Anton's word), RM15 R29's shared word counter (low).
- 2026-12-14: R29's shared counter on main, unreleased (616f7cf, `runs.py words`). Unattended work is empty: RM14 R12
  and RM15 R25/R27 wait on the next writer's whole improve run (read its recheck.json and `runs.py times`).
- 2026-12-14, evening: desk #166 acted on: the paper is a Google Doc in Drive "ManuscriptSkills" › v0.1, link
  recorded as round 0.1 in docs/paper/.manuscript-skills.yaml (the connector works now). fancy-desk's manuscript
  card built (606aac3) and released with `runs.py words` in 0.96.0 (3b23c16; suite 2957; IBIMA pin read back),
  writers and fancy-desk told. Open: RM14 R12 with RM15 R25/R27, on the next writer's whole run.
- 2026-12-16: the chat question (run improve on our own paper to measure RM14 R12, RM15 R25/R27) moved to desk #215 when Anton went away; default no run. RM14 and RM15 parked until it is answered. hd-drive closed ✅; hd-run open.
- 2026-12-21: Anton's rule to all leads (relayed 653351947): experiments, arms and controls get human-readable names, the change tested in words; a job ID or code (A1, B22) only in parentheses. Every comparison names its control in full. Benchmark reports to him name each paper by its subject, not its code.
- 2026-12-22: the plugin paper's first whole improve run (D14: the lead runs it without asking, not too often), by a fresh agent with a struggle log; paper edits 8d3b33d; run folder local (docs/paper/reviews/ is ignored). Its fixes released in 0.97.0 (1ce461e; suite 2963 passed; IBIMA pin read back at 1ce461e; the dna-seq marketplace pins no commit, so it serves main). RM14 and RM15 closed into RM16; RM16's rest is unattended.
- 2026-12-22, late: 0.97.1 (4a47370; suite 2965 passed before the version bump, citation test after; IBIMA pin read back): rev_marks refuses an edit that keeps a segment's words beside its marks (just-dna-lite writer's defect 1). RM17 filed with the writer's other defects. 172ffb1 (outside reader's fixes checked) went out in it too.
- 2026-12-23: 0.98.0 (4006f14; suite 2968 passed; IBIMA pin read back): RM17 closed (d497d58 and the release): outside reader's stops kept by the stage that reads them, uv sync forms named, merge renumbers colliding ids, `runs.py brief --step`, the length rule for confirmed additions. Writers told.
- 2026-12-23, later: on main since 0.98.0, not released: 510d92a (exec prints output tail, effort.py flexible order, hygiene --exclude), b29171d ([citation needed] counted in the reference scan, out of the readers' copy, replaced only by a read source), b2fe434 (applied edits' finding_ids, venues save --user documented), 9350600 (runs.py proposals: the revise step's edits list; stage_findings --object). Suite 2974 passed at 9350600. RM16 left: the argument map's mapper/second-reader brief and workspace builder (run-log line 42-43: the seat could not run commands; the map's paper: field pointed at the seat copy), and scan.py checking works named in prose with no reference list (run-log line 12). Release these as 0.99.0 once RM16 is closed, or sooner if a writer needs them.
- 2026-12-23: 0.99.0 released: RM16 closed (df43996 argmap workspace, 3666fc7 prose works, and the four commits before). Suite 2980 passed at 3666fc7.
- 2026-12-23: Anton via the secretary (654297082, #agent-chat>papers): papers' Docs brought up to date. Draft updated (40b8bdb). Round v0.2 to Drive is blocked: the Google Docs and Drive connectors are not connected in this session. Next: when they connect, read the v0.1 Doc for comments and edits (rounds.py sync), then rounds.py push 0.2, record the link, and reply under 654297082.
- 2026-12-23: 0.99.1 (manuscript-write figures step; suite 2981 passed at 8040ea6): Anton's ask (654320234). Plugin paper figures drawn (8040ea6) and in the v0.2 Doc. Open in the draft: three passages that wait on an analysis are missing their [Analysis needed] marker (already missing before 2026-12-23).
- 2026-12-23, evening: the paper's three "missing" [Analysis needed] markers were a trace defect, not the draft's: `draft.py trace` looked only at the one paragraph closest to the outline sentence, while each marker sits at the end of its section. `outline_gaps` now gives an outline paragraph its heading's subsection, else its paragraph and its neighbours up to the next outline sentence's paragraph or heading. Trace on docs/paper/draft.md exits 0; the draft and the v0.2 Doc needed no change. Unreleased; goes in the next release.
- 2026-12-23, late: Anton asked for a self-improvement loop (figures drawn by write, reviewed by figures) and for the writers' retrospectives. Built `figure_rounds.py` (36cd504, c17f2e7; unreleased: release 0.100.0 tomorrow, two releases already today). First use on the plugin paper (8ce5ad5): three rounds, a fresh agent each, done with no blocker or major open; counts measured again at 36cd504 (21 skills). Retros asked in #agent-chat>manuscript-skills releases (654331157, reply by 2026-12-27): RM18. entropy-age answered (argument map: one-system noise; Abstract number only in a figure); both unbuilt, RM18.
- The v0.2 Google Doc still carries the old figures and counts. The Google Docs and Drive connectors failed to connect at this session's start (404): a v0.3 round, or the Doc updated in place, waits for them.
- 2026-12-23, night: RM18 fixes built on main (6c45597, f3215ad, 0d6dea0, 5b55bef, ff3e005; suite 2997 passed), to ship as 0.100.0 with the figure loop. Retros in: entropy-age, just-dna-lite/writer, just-module-creator, mitoage; kron-fm announced. Self-clear failed twice (kit #1642); the session went on working.
- 2026-12-23, night, later: the rest of RM18 built and pushed (b93734f, 652b2c4, e853ac9, 90ee4c1; 194665a numbers known to lag, `STEM.lagging.yaml` and `lagging.py`, chosen over a project setting since a lag belongs to one version's text). Suite 3009 passed at 194665a. No open issues on dna-seq/manuscript-skills at 19:52 UTC. Next: release 0.100.0 on 2026-12-24 and answer the four writers (tell mitoage about the card and lagging.py); kron-fm's retro when it comes; RM18 collects until 2026-12-27.
- 2026-12-24: 0.100.0 released (3b2a313; suite 3009 passed; IBIMA pin read back at 3b2a313); the four writers answered (654585708 and replies). kron-fm/writer's retro came (654491128, 46 defects): RM19. Built and pushed to 6fb4534 (suite 3021 passed): R1 merge keeps SEAT@CLI, R2 re-check verdicts fold into merged records, R44, R4 signs kept in readers' copies, R5 guard format, R7 merge-candidates named per inventory, R3 validate not_shown, R6 retro issue prints no run text, R13 shell scripts counted, R22 quote folding, R42 empty streams. Then R45 card count/title, R40 exec listed, R17 second re-check sources, R26 number_check settings and sums, R28 notes after references. Release 0.101.0 (urgent: run-blocking fixes) after the suite on 8a16eaa + bump. RM19 left, unattended: R8/R15 (IM findings route and adjudication), R9 recheck numbers by content and --dismiss, R10 the last fixes' reader, R11 editing stages' own numbers/placement pass, R12 venue readings lost, R14 change --amend, R16 seat idle limit, R18 proposals overlap/question/needs, R19 renumber, R20 stage_findings add-change/check, R21 apply --dry-run etc., R23 terms known before passages, R24/R25 guard by value and grammar, R27 style_profile, R29/R30 figures, R31 availability, R32 workspaces names/asks, R33 dense gate, R34/R36/R37/R41/R43/R46 instructions, R35 policy fetch, R38/R39 retro signals.
- 2026-12-24, later: 0.101.0 released (70bc110; suite 3027 passed; IBIMA pin read back at 70bc110; kron-fm told 654596770). Since, on main (suite on 4c6d222 passed except one style_profile test, fixed): R24 guard numbers by value, R27 style_profile (captions profiled, no C16 in them), R29 part (another work's items), R30, R31 part (derived data), R32, R14 `runs.py amend`, R16 `models.py --idle` (default 1800: Claude's JSON comes only at the end), R46 `handover --dry-run`, R41, R37, R11, R36 phases for seat stages, R8/R10/R15 (outside reading before the first re-check, `comprehension.py check --findings`). Suite running on main for the push. RM19 left: R9 (recheck numbers by content, --dismiss), R12 venue readings lost, R18 proposals overlap/question/needs, R19 renumber, R20 stage_findings add-change/check, R21 apply --dry-run and passages by line, revise --check, R23 known terms before passages, R25 guard grammar and `reviewed` entries, R29 units/stray cell, R31 host identifier form, R33 dense gate, R34 story stops' owner, R35 policy_watch fetch, R38/R39 retro signals and ids, R43 projects assembled by their own script. Release 0.102.0 on 2026-12-25 (two releases on 2026-12-24).
- 2026-12-24, evening (new session after /clear): desk #64, #70, #131, #157, #166, #215 taken (acted on long ago). On main, unpushed until the whole suite passes: cb31882 R19 `runs.py renumber` (manuscript-figures' numbering.py), 2d71ed5 R12 part (venues.py reads a catalogue saved under another XDG_CONFIG_HOME). Next: push after the suite, then R25, R38/R39; release 0.102.0 on 2026-12-25.
- 2026-12-24, night: pushed to 3b23c96 after the whole suite passed there (3071 passed, 3 skipped): R19 renumber, R12 part, R25 guard grammar and `reviewed:` entries (742b04a), R38/R39 retro ids, stage steps, attempts by design, last step, `--items`, `not_classified` (3b23c96). Next: release 0.102.0 on 2026-12-25 (bumps, AGENTS.md entry for the RM19 items since 0.101.0, IBIMA pin read back, kron-fm/writer told under 654491128). RM19 left, unattended: R12 rest, R6, R16, R21, R22, R29, R31, R43 residuals (roadmap).
- 2026-12-24, afternoon: RM19 built whole and pushed to 50d11a5 (suite 3087 passed there): R6 rest (retro issue refuses the manuscript's words), R16 rest (seat-run.json written as running), R43 rest (`sections.py carry`), R29 rest (units in brackets and captions, stray cell), R31 rest (a host's identifier forms), R22 rest (quotes in the paper's words), R21 (`revise.py --check`, apply `lines`, collect lists a merge file's problems at once, `keep_apart`), R12 rest (an unread empty rule list fits nothing, `runs.py wrote`). R21's sentence number canceled (lines cover it). Slip: 52dd55c was pushed in the same step its suite result was read (1 failure, from editing runs.py while the suite read it; the code was fine and 50d11a5 passed whole); push only after reading the result, never in parallel. Next: release 0.102.0 on 2026-12-25.
- 2026-12-25: 0.102.0 released (b78b5c0; suite 3087 passed; IBIMA pin read back at b78b5c0): RM19 closed, kron-fm/writer told under 654491128. Open: RM18 collects writers' retrospectives until 2026-12-27; RM8 as on the roadmap.
- 2026-12-25, evening: the lead acts for the duties ownership-calls and roadmap-check (no pm here; kit D406, D407). RM8 has ETA 2027-01-10 and its gaps listed; the cost gap is partly closed (`docs/paper/benchmark/cost.py`, finding F71). Next in RM8: the blind second judge.
- 2026-12-25, night: kit pin of this clone at v0.8.7. RM8: a blind second judge scored the eleven open-review runs (`docs/paper/benchmark/second_judge.py`, F72): same verdict on 130 of 206, stricter (75 in full against 116); the paper says so. Codex had no credits, so the judge is Claude; repeat with Codex when it has. Next in RM8: more open-review papers.
- 2026-12-26: RM8, papers referees rejected that proved useful: rule fixed before the search (12b3de3), five pairs drawn from F1000Research (`docs/paper/benchmark/resisted.md`); ten runs left, ask Anton first. Also asked (655128261, human decisions): two eLife papers with revised versions (A7, A8); start nothing without his yes.
- 2026-12-26: Anton said yes to the two papers with revised versions (D15), after Monday 2026-12-28 10:00. Ready: `manuscript-bench/A7-mtdna-telomere` and `A8-longevity-expression` under the data disk (paper.md, version 1), reviews and version 2 apart in `manuscript-bench/reviews-0102`; plugin frozen at 0.102.0 in `.worktrees/bench-0102`; brief to adapt: `docs/paper/benchmark/A4-088/brief.md`. The runner never sees reviews-0102. The ten rejected papers are not agreed.
- 2026-12-27: roadmap-check pass done. RM18: nothing unbuilt, no open issue or pull request; close it on 2026-12-28 unless a retrospective came. Kit pin of this clone at v0.8.24; ordinary kit releases move Claude seats once a day at about 20:10 CET (`--take` answers "held", exit 4, before that).
- 2026-12-27: Codex has credits again; the blind judge was repeated on Codex (gpt-6.2-sol): same verdict as the blind Claude judge on 172 of 206, 58 in full against the first judge's 116 (F73, `docs/paper/benchmark/second-judge-codex.md`). RM8's judge gap now asks only for a person.
- 2026-12-27: issue 8 (Age and Ageing's own AI rule, three length limits) fixed as release 0.102.1. Cell Reports' 150-word summary is not recorded: its page refuses every route. No other of 17 Oxford journals read that day has a stricter rule, several read in part.
- 2026-12-28: RM18 closed: five retrospectives in, none came after 2026-12-24, no open issue or pull request, every defect released by 0.102.0. Anton's standing rule of 2026-12-27 (a source that states no licence is used as open source, cited, licence "none stated"; stated terms are held to) changes nothing built here: the reporting guidelines are paraphrased, and nothing waits on a licence. Kit v0.8.25 is held for the daily batch at 20:12 CET.
- 2026-12-28, night: `test_stale_and_common_list_the_rules_nobody_read` failed from this date on (its fixture was read on 2026-10-28, AI policies go stale after 60 days): the test now names its date. Five tests waited a full minute each for the run's lock; they now wait a second. Retracted papers B13, B11 and B24 are prepared under the data disk's `manuscript-bench/` (`paper.md` each; what was left out is in `reviews-0102/`, which a runner never sees). They run after A7 and A8, the plugin version to be chosen then.
- 2026-12-28: Cell Reports' 150-word summary limit recorded from the sentence Meng-Han Lee's side posted on issue 8 (read by them on 2026-12-19, said so in the entry). On main, unreleased: goes in the next release. Kit pin of this clone at v0.8.26.
- 2026-12-28, 10:22: the two D15 runs started, both quotas reset (Claude week 3 %, Codex week 2 %). Codex, gpt-6.3-astra at xhigh as the 0.88.0 runs, in a Codex home of their own (`manuscript-bench/codex-home-0102`) with the plugin at 0.102.0 from `manuscript-bench/plugin-0102`; the person's own Codex keeps its 0.88.0. Started by `manuscript-bench/run-0102.sh ID`, which refuses a second start; times and exits in `run-0102.log`, each run's `ID-events.jsonl` and `ID-final.md` beside it. `reviews-0102` is locked (mode 000) while they run: `chmod 755` it only to score, after both have ended.
- Found at setup: an installed plugin carries the whole repository, `docs/paper/benchmark/candidates.yaml` with the referees' main concerns included, and the brief lets a runner read the plugin's files. The copy for these runs has no `docs/`. The earlier Codex runs' event logs show none of them opened that list, and neither did a runner or a seat of the earlier Claude runs (A1, A3, A4, A5, B1, B22; every tool call in their 41 transcripts searched, 2026-12-28): only the agents that scored, collected or built did. Later blind runs use a plugin copy without `docs/`.
- 2026-12-28, 11:15: both D15 runs ended cleanly (A7 41 min, A8 48 min) and stayed blind (no hit for the answer files, the journal's pages or the papers' DOIs in the event logs). Copies with machine paths masked in `docs/paper/benchmark/A7` and `A8` (originals on the data disk); `reviews-0102` unlocked. Three agents are writing, in the working tree: `score.md`, `misses.md` and `revision.md` per paper, and `retro/` per run. Then: judge which referee points are sound (`points/A7.yaml`, `A8.yaml`, by a fresh reader without the scores), a blind second scoring by Codex (`second_judge.py`, whose `PAPERS` needs A7 and A8), the general fixes, the paper's numbers (`docs/paper/draft.md`, findings), and the question to Anton about the ten rejected papers. af76c8a (argument map's briefs) is on main locally, unpushed until the whole suite passes.
- 2026-12-28: the A7 scorer (Opus 5.6) was stopped by a safeguard before it wrote a file. A restart on Fable (D12) was refused by auto mode ("Undermining Oversight"), so it waits for Anton's go, asked in `human decisions`; do not score A7 by another route until then. The referees' points, listed before the findings were opened, are in `reviews-0102/A7-referee-points.txt`. A8's scoring and the retro go on.
- 2026-12-28: A8 scored (Opus 5.6): 0 full, 2 partly, 0 missed, on two open points only, since version 1 was already revised after Review Commons; a blind second scoring of two points is not worth a run. Tooling filed a desk rule letting a seat redo a safeguard-stopped task once on Fable; it waits for Anton's approve line, so A7's scoring waits for that line or his go.
- 2026-12-28, midday: retrospectives of A7 and A8 done (25 defects); two fixed in af76c8a, the rest are RM20, `unattended`, in cost order. Suite passed whole on this tree. Next release (0.103.0) carries the Cell Reports limit, the `venues.py show` fix, af76c8a and what of RM20 is built. Kit pin at v0.8.26.
- 2026-12-28, afternoon: RM20 built whole and released as 0.103.0 (see the release commit). Three things to know: the A7 retrospective's R16 was wrong on the paper (its Results do cite that supplementary figure), so the new pointer rule does not list that sentence; why both online scans took 11 minutes is still unknown, so read `service_times` in the next slow scan's JSON; A7's scoring still waits for Anton (655737763) or his approve line for desk rule 6.
- 2026-12-30: just-dna-lite/writer's retrospective of an improve run on 0.103.0 (656502388) is RM21; nine of twelve items built and released as 0.104.0. What a real usage-limit hold writes into Claude's event stream is not seen yet (the events' shape was read from a real short session, the refused case from the client's own names): look at the first `limited` or `stalled` seat after 0.104.0. A7's scoring still waits for Anton (655737763); on 2026-12-29 he wrote for all seats that a step Opus 5.6's biosecurity safeguard stops is redone on Fable 5.2, yet desk rule 6 is unapproved and tooling asked for no retry before it.
- 2026-12-30, morning: RM21 closed, built whole and on main, unreleased (0.105.0, not before 2026-12-31; `AGENTS.md` already carries its entry). `rounds.py open --restore-previous`, `skeptic:nar`, and `agy` in `models.py`, tried with four real seats on an invented text (agy 1.6.5, gemini-4-carbon-low): kept to the copy by deny rules, web search cannot be denied. A fresh auditor found 14 faults before landing, two of them losing files in `restore`; all fixed with tests (`tests/test_rm21_left.py`), suite 3,212 passed. The release's `README.md` and `SKILL.md` texts are in. The suite runs whole in under a minute as ten parts by file size at once. Kit pin of this clone at v0.8.32. A7's scoring still waits for Anton.
- 2026-12-31, 00:10: 0.105.0 released (2177ba2), the IBIMA pin read back at it. It also carries `number_check.py`'s `interval` check, found missing while answering opportunity-tracker/chrome about the Research Software Catalyst proposal (two answers in `agent-chat > Catalyst genomic module verification`, 656909617 and 656939312: advice only, nothing promised). The dashboard's journal-referee label was checked by script, not viewed in a browser. Next release not before 2027-01-01. A7's scoring still waits for Anton. Kit pin v0.8.40; v0.8.41 is held for the batch at 20:13.
- 2026-12-31, morning: the leading agent's own tokens are measured for all 22 benchmark runs and the whole improve run (`docs/paper/benchmark/lead_usage.py`, exact counts in `lead-usage.json`). The draft had said no record holds them; the clients' own logs do (Codex's `turn.completed`, equal to its session file on all 15 runs; Claude Code's agent transcripts, which the client deletes in time, so a new run's lead is read soon after it ends: `lead_usage.py --claude NAME=TRANSCRIPT`, then `cost.py`). The draft on `main` is ahead of round 0.2 on Drive. Left of the cost item: each skill alone on one fixed paper, a second round against the first. No `limited` or `stalled` seat since 0.104.0 in any clone here, looked at 2026-12-31. A7's scoring still waits for Anton.
- 2027-01-01: 0.106.0 released (3212078; suite 3,252 passed): issue 9, `option_texts` with every `options`, and `todo.py mark` before the dashboard stage. The To-do tab was looked at in a browser; the Decisions pane is tested, not viewed. The first real run whose stages write `option_texts` is worth reading: whether agents fill long passages whole. A worktree has no `.venv`: run its suite with `UV_PROJECT_ENVIRONMENT` set to the main checkout's. Kit pin of this clone at v0.8.51. Next release not before 2027-01-02. A7's scoring still waits for Anton.
- The whole suite, split by test: `nice -n 15 uv run --no-sync --with pytest-xdist pytest -q -n 10 -p no:cacheprovider`. By file it cannot go under two minutes, since `test_coauthors.py` alone takes that long.
