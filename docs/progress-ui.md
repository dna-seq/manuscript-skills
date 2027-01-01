# Progress view for a run (prototype)

A `manuscript-improve` run takes two to four hours, and until now the authors followed it only through chat
messages. The prototype is a Claude Code mod (a plugin hooks module) that reads the run folder and shows
where the run stands, without anyone asking. It reads; it never writes in the run folder or the manuscript.
The one file it writes is the authors' to-do marks beside the manuscript (`STEM.todo.json`, from 0.50.0),
which it shares with the dashboard's To-do tab.

Status: shipped in 0.30.0 as `hooks/progress/` (tested against the Paper 1 v0.6 run of 2026-10-27). The
pane opens by itself only when a `runs.py` call in the session names a run (once per run), or on
`/manuscript-status` and `show_run`; at session start a run of the folder's project only sets the status
line, and runs of other folders are never shown unasked. The minimum for the view is Claude Code 2.1.299,
the oldest release tested.

The hooks file is `hooks/modules.json`, named in `.claude-plugin/plugin.json` as `"hooks"`, not the
default `hooks/hooks.json`: Codex 0.152 reads `hooks/hooks.json` from a plugin and warns on every start
that it cannot parse a file holding `modules` (`unknown field modules`). The file also carries an empty
`hooks` record beside `modules`, because Claude Code 2.1.227 otherwise reports the plugin's hooks as
failed to load (its skills still load); with it, 2.1.227 loads cleanly and ignores the view.

## What the authors see

- **Status line**: `Paper 1 v0.6 · 9 of 18 stages · deslop running · 86 edits applied · 48 held`.
- **Pane "Manuscript Skills · run: <paper>"**: under the paper's name and title, the manuscript's file, its
  folder and the run folder, each whole (0.68.0); then one bar per phase (review; editing: revise, prose edit, deslop, story, journal
  adaptation; assembly: dashboard, corrected version, re-check, Word review, changes workbook, handover);
  each stage's state, elapsed time and counts (findings, proposals, applied edits, decisions held for the
  authors); a button to open each stage's report; the referees' recommendations as seats by journals once
  peer review has them; the decisions held for the authors, every one of them, as a list whose header folds
  it (folded while the run goes on, open while it waits for the authors) and whose rows each unfold to the
  whole summary, the section, the finding's detail and what the authors are asked; the settings the run
  started with and where each came from (`edits: apply (project)`, `versions: in-place (default)`), with
  what each means; and buttons that open what the authors can read while the run goes on: the run index,
  the manuscript being edited, the newest edit's before/after, and later the dashboard, the corrected
  version, the Word review and the changes workbook.
- **Band above the prompt**, only while the run waits for the authors, with a button that opens the
  decisions, unfolded, at the top of the pane.
- **Toast** when a stage finishes (`Prose edit finished: 5 findings · 1 proposals · 30 edits · 3 held`),
  and a native notification when the run ends or starts waiting for the authors. In the desktop app the
  native notification is not available to mods yet, so it shows as a longer toast.
- **`/manuscript-status [path]`** opens the pane and answers with the same state as text; `forget` stops
  watching. A tool, `show_run`, does the same for the model, so a coordinator that starts a run can open
  the pane for the authors.

The pane, band, status line and toasts draw in the terminal and in the desktop app alike. Claude Code labels a
pane or a notification by the title the module gives it, not by the plugin, so every title starts with the
plugin's name (`Manuscript Skills · run: <paper>`, `Manuscript Skills · decisions: <paper>`, notifications headed
`Manuscript Skills`); before 0.50.1 the pane was titled "Manuscript run" and read as a plugin of its own.

## Which run it shows

The newest run folder under the output folder of the nearest `.manuscript-skills.yaml` (its `output_dir`,
`reviews` by default), from the session's folder upwards; or the run, project or output folder given to
`/manuscript-status`; or the run a `runs.py` command names (a `tool.call` hook on Bash and PowerShell commands
that run `runs.py`; the path may hold spaces, and the first candidate that holds a `run.json` is taken). The choice is remembered across sessions. It refreshes every 15 seconds and right after each
`runs.py` call, re-reading `run.json` only when its size or modification time changed.

## What it reads, and what it guesses in a run without records

It reads `run.json`; each stage's newest `findings*.json` (counts and the findings marked `decision: true`);
the peer-review adjudication (its `reports[].recommendations`); the newest `revision*/revision.json`
(questions for the authors); and the names of the files in `manuscript-dashboard/` and
`manuscript-improve/`, to see which deliverables exist. Once the dashboard's inventory exists, its decisions
are the ones the pane lists (the adjudication's, then the stages' own none of them links, as the To-do tab
lists them), and it reads `STEM.todo.json` beside the manuscript: a decision marked there for this run counts
as answered, and an option (each alternative the decision's action lists is a button of its own, from 0.60.0)
and **Leave the text as it is** mark a decision there too. A decision's options come from its `options` in
`findings.json` when the stage or the adjudication listed them (0.61.0), else from its action's prose. Answers are
kept by run, kind and ID, never by stage, so they survive the dashboard's inventory taking over the list, and one
given to a stage's decision moves to the adjudicated decision that links it; the waiting count in the pane, the
band, the status line and `/manuscript-status` drops with each answer at once. From 0.67.0 each option is a short
numbered button beside its words, which wrap (a desktop draws a button's label on one line and cuts it), and an
answered decision's summary and the options not taken are struck through. From 0.106.0 each option shows, whole, the
text as it stands and as it would read (`option_texts`), the prompts the pane writes carry the same texts, and a mark
made with `todo.py mark` before the dashboard stage is read; the pane itself still writes marks only after it. A run from before 0.30.0 keeps none of the progress
records below, so for it the view guesses the rest, as it did first; from 0.30.3 it reads the records
wherever a run has them:

| What the view shows | How it is found without the records | The problem |
| --- | --- | --- |
| a stage has started | its entry appears with its first record (`add`, `exec`, `change`) | a stage that has started but recorded nothing yet shows as next, not running |
| elapsed time | review stages from the run's start, editing stages from the end of the one before, to the last record; shown with `~` | `finish` records no time, and nothing records a start |
| the revise stage | `manuscript-improve/stage-brief-revise.md` and `revise/stage-report.md` (`revise/report.md` before 0.33) registered under the coordinator | an internal stage of the coordinator has no entry of its own |
| corrected version, re-check, handover | files in the run folder (`revision*/proposed*`, `recheck.json`) and `handover` in `run.json` | not recorded as stages, so they have no status or time |
| decisions held | findings with `decision: true`, added up over the stages | the same problem found by two stages counts twice until the dashboard's inventory exists |
| the run waits for the authors | the coordinator finished and decisions remain | a run that stops mid-way for an answer records nothing |
| how many stages there are | the stages the full workflow has, whether or not this run will reach them | a stage the run will skip counts until it is skipped |

## Records `runs.py` keeps for the view

Proposed here and added in 0.30.0; all optional, so older runs and the view's fallbacks keep working.
When the coordinator calls each command is in `project-workflow.md` ("Progress records") and the
`manuscript-improve` skill. The view reads all of them from 0.30.3: exact times (no `~`), the coordinator's
stages, the plan's stages as the stages to count, `counts` where a findings file is no longer there (a packed
run), and a wait as its own questions.

1. **Start and finish times.** `ensure_skill` writes `started_at` when it creates an entry, and
   `runs.py begin RUN --skill NAME` writes it before a stage records anything (idempotent: an existing
   `started_at` stays). `finish` writes `finished_at`. The view then shows elapsed time without `~`.
2. **The coordinator's own stages.** `runs.py stage RUN --name revise --status running|completed|...`
   keeps `skills["manuscript-improve"]["stages"][name] = {status, started_at, finished_at, reason}` for
   revise, corrected version, re-check and handover, so they read like the other stages.
3. **Waiting for the authors.** `runs.py wait RUN --question TEXT` (repeatable) writes `waiting = {since,
   questions}` at the top of `run.json`; `runs.py resume RUN` clears it. The view shows the questions in
   the band, the pane and a notification, apart from the decisions held for the end of the run.
4. **The plan.** `start` (or `begin` on the coordinator) writes `plan`, the stages this run means to run,
   so the count is right from the start and a skipped stage is known before it is reached.
5. **Counts at finish.** `finish` already reads the stage's `findings.json`; it stores `counts =
   {findings, proposals, decisions}` in the entry, so the view needs `run.json` alone until the dashboard.

## Shipping it in the plugin

Done in 0.30.0 and 0.30.2, as the status above says. The plugin's hooks file, `hooks/modules.json`
(`{ "hooks": {}, "modules": ["./progress/register.tsx"] }`), names the module; the module, its view model
and tests are in `hooks/progress/`, and the state contract is named in `.claude-plugin/plugin.json` as
`"types"`. Every session with the plugin has the view, and the `runs.py` hook works in the session that
runs the workflow. `tests/test_progress_view.py` runs `claude plugin validate` and `claude plugin test`
beside the Python tests when Claude Code is on PATH. The function-hooks API is early access and changes
between Claude Code releases, so run both after each Claude Code update.

**Codex users would not see it.** Codex has no equivalent of these hooks or panes; there the run's state
stays in the chat and the run index (`README.md` in the run folder). A `runs.py status RUN` command that
prints the same summary as `/manuscript-status` would give both hosts one text view, and the mod could
show that command's output.
