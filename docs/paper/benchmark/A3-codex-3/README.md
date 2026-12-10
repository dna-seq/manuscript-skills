# A3 on Codex, third run (plugin 0.80.0 with the seat fix of 003199a)

The seats still could not start as fresh Codex sessions: a Codex child cannot build its own sandbox inside Codex's
("error building bubblewrap command: app-server socket directory must be a user-owned directory with mode 0700"),
even with private state, temporary and runtime folders. The fix now catches it: `models.py run --expect` failed every
seat (exit 1) instead of reporting an answer, and the run fell back to one agent reading in turn, said so, and is not
scored as a panel. Its catches match the first Codex run (`../A3-codex/score.md`).

Two defects for the plugin:
- `models.py`: inside a Codex session (CODEX_THREAD_ID set), start a Codex child without a sandbox of its own; the
  outer sandbox still confines its writes, and the record says so.
- `runs.py exec`: two commands running at once in separate tool calls live in separate PID namespaces, so each saw the
  other's attempt as interrupted, registered its empty logs and raised on completion. A process exec cannot see is
  not proof it ended.
