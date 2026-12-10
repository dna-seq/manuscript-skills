# A3 on Codex, second run (plugin 0.80.0)

Run to check whether the referee seats start as independent Codex sessions after 0.80.0's private `CODEX_HOME`.
They did not: inside Codex's workspace sandbox, a Codex child cannot start its own sandbox ("error building
bubblewrap command: app-server socket directory must be a user-owned directory with mode 0700"); it answered in
words, wrote no files, and `models.py run` reported it answered. One agent then read as each seat in turn, so this
run is not scored as a panel (its seats are not independent, as in `../A3-codex/`).

Fixed from it: `models.py run --expect` fails a seat that writes none of its files and names the nested-sandbox cause,
and the private state and temporary folders are mode 0700 (003199a); the sampler no longer reads a bracketed list of
values as citations, and the literature search tries briefly (f969310). Codex's own `models.py check codex` then
passed from inside Codex's sandbox; the third run (`../A3-codex-3/`) tests the whole panel.
