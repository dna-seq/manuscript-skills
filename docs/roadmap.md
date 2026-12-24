# Roadmap

Open work only. Each item says what it is, why it is not built yet, and the shape it would take. An item is a
heading `## RM<n> — <title>` with its state and its owner under it, which the lead keeps true
([docs/seats/LEAD.md](seats/LEAD.md)); a built item leaves this file in the commit that lands it.

## RM8 — the benchmark runs for the paper

**State:** building (D8, 2026-12-10)
**Owner:** lead

The paper's story is S5 (Anton, desk #157): the plugin, with a benchmark as its evaluation. Claims 7 to 10 of
`docs/paper/CLAIMS.md` need runs of the integrity check and the referee panel on papers from
`docs/paper/benchmark/candidates.yaml` (open review, retractions, resisted-but-useful), each read blind and scored
against its public reviews or notice like the A3 pilot, one paper at a time with each score reported before the next.
Started 2026-12-10 on Anton's word (D8): each run by a fresh agent that knows nothing of the others, then
manuscript-retro on it and the skills fixed, and each miss sorted into the referee's taste or a check the skills
lack. Order: A1, A4, A5 (open review), then B1, B2 (retractions). A run Opus 5.5's safeguards stop is rerun on
Fable 5.2 (D12): A1's benchmark run waits for A4 to finish, then runs fresh on Fable with Fable seats. The draft
from the locked outline follows. Done 2026-12-10: A1 (Fable), A3 (Codex, four runs), A4, A5, B1; B2 holds only its
notice in PMC. B22 was stopped by the Opus safeguard and ran in Codex and on Fable (both 2 of 2); B21 and B23 ran in Codex.

## RM18 — the writers' retrospectives

**State:** unattended (collecting until 2026-12-27; each defect built as it comes)
**Owner:** lead

Anton, 2026-12-23: ask the seats that run the plugin as a skill for a retrospective and recommendations. Asked in
`#agent-chat>manuscript-skills releases` (654331157), reply by 2026-12-27. Each defect becomes a failing test on a
fixture free of the paper's text, then the fix. Built on main for 0.100.0: the argument map's spans (6c45597), summary
numbers the text never states (f3215ad), the changelog's Why from run edits (0d6dea0), `push --via connector` and a
missing rclone remote (5b55bef), collect keeping a .bib edit (ff3e005), a round's Doc build with citeproc, wide tables
and TikZ named (b93734f), the Word review of a LaTeX paper (652b2c4), `rounds.py adopt` (e853ac9), typeset.py on a
tectonic that cannot start (90ee4c1). Answer each writer
with the release (entropy-age 654332807, just-dna-lite/writer 654339052, just-module-creator 654364214, mitoage
654383095; tell mitoage the manuscript card, `runs.py handover`'s `<stem>.card.json`, is the small run record kept
beside the manuscript). Open:
- Built: mitoage's flag for numbers known to lag the analysis (Anton's point), as `STEM.lagging.yaml` beside the
  manuscript (`manuscript-dashboard/scripts/lagging.py`), not a project setting: a lag belongs to one version's text,
  and a listed passage the text no longer holds expires by itself. Collect names the problems on a listed number for
  the adjudication to dismiss and shows each as a limitation; the referee seats never see it.
- kron-fm/writer's retro came on 2026-12-24 (654491128): 46 defects, filed as RM19.

## RM19 — a long improve run's 46 defects (kron-fm/writer, 0.99.0)

**State:** building, claimed by lead since 2026-12-24; built in 0.101.0: R1 to R7, R13, R17, R22, R26, R28, R40, R42, R44, R45. On main for 0.102.0: R8, R9, R10, R11, R12 (where the readings went: a catalogue saved under another XDG_CONFIG_HOME, now read and named; an empty rule list with no page behind it fits nothing; `runs.py wrote` records a file a stage wrote outside the run), R14, R15, R16 (and seat-run.json written as `running` at the start), R18, R19 (`runs.py renumber`, `numbering.py plan`), R20, R21 (apply --dry-run; `revise.py --check` lists every change not placed at once; an edit's passage by `lines`; collect lists every problem of a merge file at once, `keep_apart`), R22 (a quote matched after folding is written in the paper's own words), R23, R24, R25 (claim words read with their grammar, provider attributions, `reviewed: not a claim change`), R27, R29 (another work's items; a unit in any brackets or stated in the caption, a stray cell named), R30, R31 (derived data; a host's own identifier forms: an install line, owner/name), R32, R33, R34, R35, R36, R37, R38 (dismissed flags from each stage's newest attempt, never the dashboard; attempts by design counted once; a compound command's last step), R6 (rest: `issue` refuses eight of the manuscript's words in a row in the agent's own text), R39 (stable signal ids, `--items`, `not_classified`, any plugin file as owner, coordinator steps' times), R41, R43 (the instruction, and `sections.py carry RUN FILE...`), R46. Left: none; R21's passage by sentence number canceled: an agent reads a file's line numbers, never its sentence numbers, and `lines` covers the case. Release 0.102.0 on 2026-12-25 (from 2026-12-24)
**Owner:** lead

An eleven-hour improve run on a long Markdown paper, with every stage on a delegated agent and the panels on two
models. Its defects, in order:
- Runs that stopped: R1, where `workspaces.py merge` names a second model's seat without `@CLI` and renumbers only
  the ids that collide; R2, where the renderer refuses re-check ids that sit in a merged record's sources; R3, where
  `validate --final` has no end state when the dashboard was finished partial or blocked.
- Wrong results: R4, where reader_metrics strips a leading sign from a wrapped line; R5, where guard.py reads Markdown
  with `\begin{aligned}` as LaTeX; R6, where retro.py `issue` prints the run's text; R7, where collect writes
  `merge-candidates.json` over the registered file; R8 and R15, where the outside reader's IM findings have no route
  into the inventory and no adjudication; R9, where `recheck.py numbers` names a candidate by its wording and has no
  dismiss; R10, where the run's last fixes go unread; R11, where the editing stages skip the numbers and placement
  comparison; R12, where venue readings are lost between runs; R13, where shell-written scripts are not counted in
  Claude Code transcripts; R14, a change record that cannot be amended; R17, where `prepare --since` gives the second
  reader findings never judged; R44, where the dashboard reads the first requested-claims attempt; R45, the card's
  count and title.
- False alarms: R24 and R25 (guard numbers by spelling, claim words without grammar), R26 (number_check), R27
  (style_profile), R28 (scan.py after the references), R29 and R30 (figures.py), R31 (check_availability), R32
  (workspaces), R33 (the dense-paragraph gate that a split raises), R38 (retro signals).
- Work by hand: R16 (idle limit for seats), R18 (proposals that overlap, notes, needs), R19 (`runs.py renumber`), R20
  (`stage_findings.py add-change`, `check`), R21 (apply `--dry-run`, passages by line, `revise.py --check`, the merge
  file's shape), R22 and R23 (comprehension quotes folded, terms defined earlier), R35 (`policy_watch.py fetch URL`),
  R36, R37, R41, R43, R46 (instructions: seat stages' phases, a model refusal, begin time, projects assembled by
  their own script, `handover --dry-run`), R39 and R40 (retro ids, the exit codes of checks that list), R42 (empty
  stream files).
