# Roadmap

Open work only. Each item says what it is, why it is not built yet, and the shape it would take. An item is a
heading `## RM<n> — <title>` with its state and its owner under it, which the lead keeps true
([docs/seats/LEAD.md](seats/LEAD.md)); a built item leaves this file in the commit that lands it.


## RM6 — manuscript-retro: a run reads its own records for where it struggled

**State:** after: the benchmark pilot run (its first input); default build, asked in #manuscript-skills>human decisions (648074050)
**Owner:** lead

Anton, 2026-12-08: "does manuscript skills have self optimize skill to analyze its own logs and find where it had
issues to fix them?" Nothing does: `comments.py gaps` scores a run against co-author comments, `runs.py issue`
records setup notes, and the audits that drove fixes (the v0.6 run audit, the co-author gaps, entropy-age's 0.77.1
defects) were written by hand. Shape: a skill that reads a run folder and its session transcript (scripts the agent
wrote around ours, failed commands and retries, contract errors and when they surfaced, time and tokens per stage,
the gap report's misses by owner) and lists each defect with its evidence and owner skill, as a to-do for this
repository or an issue for an outside user to send.
