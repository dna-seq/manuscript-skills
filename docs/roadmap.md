# Roadmap

Open work only. Each item says what it is, why it is not built yet, and the shape it would take. An item is a
heading `## RM<n> — <title>` with its state and its owner under it, which the lead keeps true
([docs/seats/LEAD.md](seats/LEAD.md)); a built item leaves this file in the commit that lands it.

## RM7 — the A3 pilot's open defects

**State:** unattended
**Owner:** lead

From manuscript-retro's reading of the A3 pilot (`docs/paper/benchmark/A3/retro/retro.yaml`), the defects 0.78.0 did
not fix: R6, guard.py pairs an Abstract claim with an unrelated body sentence; R7, the integrity check's findings are
written twice (report and findings.json) by hand; R9, adjudication is all by hand (fill each finding's defence outcome
from defence.json through the id map); R10, check_findings says no words when it reads a concern as a prior-work
claim; R13, the panel's Part 2 and findings.json are written by hand from findings.adjudicated.json; R14, support.py
fetches the sources itself but asks for quotes "after reading" them (a fetch-only step). Each is decided: a defect
against what the plugin says it does.
