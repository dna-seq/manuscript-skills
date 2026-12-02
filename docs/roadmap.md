# Roadmap

Open work only. Each item says what it is, why it is not built yet, and the shape it would take. An item is a
heading `## RM<n> — <title>` with its state and its owner under it, which the lead keeps true
([docs/seats/LEAD.md](seats/LEAD.md)); a built item leaves this file in the commit that lands it.

## RM5 — manuscript-write: a paper from code and results

**State:** unattended
**Owner:** lead

Part two is what remains. Asked by Anton on 2026-12-02 in #manuscript-skills ("I think we need to
make one"). Part one (inventory, findings, stories, the choice, the claim plan) built in 0.76.0; part two is the locked
outline, the draft with every number traced (`NUMBERS.json`) and gaps marked, and the hand-over to improve.

Every skill today starts from a draft. This one starts from a repository's code, results and notes. Its core is the
story, the weakest part of AI writing: it reads the results and any drafts, lists the candidate stories they could
carry (each the findings it strings into a plot, what it leaves out, the readers and venues it suits), and picks one
with the authors (interview, the default) or alone (automatic mode) before a section is written. Each candidate
carries a to-do of the analyses it still needs (the comparison that makes its claim, the control a referee will ask
for, a baseline), since results are dug until an idea appears and then analysed for the story. The draft marks what
waits on an analysis instead of writing it as done. From kron-fm/writer's priming: a running record (each result and
decision the day it lands, with its commit) and a claim plan (each claim, the evaluation behind it, its state, its
baseline). Later stages are the existing skills (story, integrity-check, journal-select, improve).

Steps: research first (writing skills and plugins that exist, astra, the kron-fm writer), a design note for Anton,
then the build on fixtures. Its first real case is a paper on manuscript-skills itself, asked for by Anton's
colleagues; that run is a full one and starts on Anton's word.
