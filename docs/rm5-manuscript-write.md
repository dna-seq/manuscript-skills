# RM5 design note: manuscript-write, a paper from code and results

For Anton, 2026-12-02. What the skill does, what it borrows, and what it leaves to the existing skills. Built in
0.76.0 (steps 1 to 4) and 0.77.0 (steps 5 and 6); the skill's own text is `skills/manuscript-write/SKILL.md`.

## What it is for

Every skill of the plugin starts from a draft. This one starts from a research repository: its code, its results
files, its figures, its notes and its history. Results are mostly there; the paper is not. The hard part is not the
prose but the story: which of the findings make a paper, in what order, for whom, and what is still missing before
that paper can be argued. AI writing is weakest exactly there. A run of it that skips the choice produces a paper that
is technically correct but "neither interesting nor important" (a reviewer of the Agents4Science 2025 papers).

## What exists, and what it lacks

A survey of the tools that write papers from results (December 2026) found none that builds several candidate stories
from finished results and chooses one with the author:

| Tool | What it does about the story | What we take |
|---|---|---|
| ARIS paper-plan (Claude Code skills) | 3 to 5 core claims in a claims-evidence matrix: claim, evidence, status, section; "every experiment must carry an argumentative duty or leave the main line" | the matrix, per candidate story; the duty test for each result |
| DeepScientist write | outline candidates recorded, one selected and "locked" before prose; every claim cites an artifact, a citation or an explicit gap | the lock; the three answers to an unsupported claim: get evidence, narrow it, or mark the gap |
| data-to-paper (Kishony lab) | no story step; every number in the paper links back to the code that made it | number tracing |
| PaperBridge | several narrative perspectives, each with its contribution statement, side by side; the researcher picks | the side-by-side choice |
| AI Scientist, Agent Laboratory | story fixed at the idea; 57 % of AI Scientist manuscripts had wrong or invented numbers; co-pilot mode beat autonomous | interview as the default; no number from memory |

From practice: Mensh and Kording's rules (one central contribution in the title; results as a sequence of statements
each backed by a figure; an outline of one sentence per paragraph before prose), Whitesides (outline as soon as the
project's structure shows; the outline's Results lists the data still to collect, which is our per-story analysis
to-do), Olson's And-But-Therefore as the one-sentence test of a story.

From kron-fm/writer, the seat that wrote KronGenome alongside the work: a running record (each result and decision
the day it lands, with its commit and run) and a claim plan (each claim, the evaluation that backs it, its state, its
published baseline or the lack of one). A claim with no evaluation is marked, never written as if backed.

## How a run goes

1. **Inventory.** `inventory.py` lists what the repository holds: results files (tables, JSON, logs) with their
   columns and sizes, figures, the scripts and notebooks that write each (by path and, where it can tell, by the
   output name in the code), the commits that changed them, and existing notes or drafts. It reads; it runs nothing.
   The running record (`RECORD.md`) starts from it, or is read when the project keeps one.
2. **Findings.** Each result the inventory holds is written as a finding: one sentence, its numbers with the file,
   row or key each comes from, its strength (effect, n, interval), and what it is about. No number from memory:
   `trace.py` refuses a finding whose number is not in the file it names.
3. **Candidate stories.** Two to four, each with:
   - an And-But-Therefore sentence and a draft title (one central contribution);
   - the findings it strings together, in order, and those it leaves out (supplement, another paper, dropped);
   - its claims-evidence matrix: claim, evidence (finding ids), status (supported, partly, needs analysis), section;
   - **its analysis to-do**: each "needs analysis" row as an analysis to run, why the story needs it (the comparison
     that makes the claim, the control a referee will ask for, the published baseline), what a negative result does
     to the story, and a rough cost; the existing skills supply what referees ask for (peer-review's seats) and the
     reporting guidelines' required analyses (reporting-check);
   - its readers and the venues it suits (journal-select's ladder, briefly);
   - its weakest link: the claim that rests on the least, checked against its weakest supporting result.
   A story is never chosen because it makes the best number: a candidate built on a held-out or test result picked
   after the fact says so.
4. **The choice.** Interview mode (the default): the candidates side by side, then questions only the authors can
   answer (what surprised you, who must read this, what you will not claim, which analysis you can still run), one at
   a time, and the authors choose, merge or reject. Automatic mode: the skill scores the candidates (support, how
   much the to-do costs, novelty against the literature it reads, coherence) and records why it chose one and what
   the others would have needed, so the authors can change it later. Either way the choice and the to-do are written
   to the claim plan (`CLAIMS.md`).
5. **The outline, locked.** One sentence per paragraph, a figure plan (each Results statement with its figure), the
   supplement plan (what goes there: intervals, variants, per-series numbers, as 0.75.0's story rule says). Prose
   starts only from a locked outline; changing the story means changing the outline first.
6. **The draft.** Sections written from the outline, every number traced (a sidecar `NUMBERS.json`: number,
   sentence, file, key, script), each claim still waiting on an analysis written as a marked gap (`[ANALYSIS NEEDED:
   ...]`), which integrity-check and the dashboard's to-do already read as unfinished content. Methods from the code.
7. **Then the existing skills**, as manuscript-improve stages: story (the reader panel on the draft), integrity-check
   (claims, numbers, gaps), reference-check, figures, reporting-check, prose-edit, deslop, journal-select. The draft
   is the input improve expects, so nothing new is needed there beyond recognising a draft that came from this skill.

When a missing analysis is run later, its result lands in the record, the claim plan's row moves to supported, and
the next run of the skill fills the gap.

## Files it keeps, in the paper's project

`RECORD.md` (the running record), `CLAIMS.md` (the claim plan: the chosen story, its matrix, its to-do),
`stories.yaml` (every candidate, kept, so a later change of story starts from them), `NUMBERS.json`, and the draft.
Settings in `.manuscript-skills.yaml` as a `write` block (mode: interview or automatic).

## What it will not do

Run analyses itself (it lists them; running them is the authors' or their seats' work), invent a result or a
citation, or call a claim supported that rests on a gap.

## Its first real case

A paper on manuscript-skills itself, which Anton's colleagues asked for: the record is the repository (its releases,
the gap measure on Paper 1 v0.7, the runs on real papers). That is a full run and starts on Anton's word.

## Open for Anton

- Who or what is "astra" (named as a source to ask)? The messenger shows the account offline and nothing here names
  it.
- Name: `manuscript-write` (default) or another.
- Build order: inventory, findings and stories first (usable alone, as "what paper is in this repository?"), then the
  outline and draft. Default: in that order, released as each part works.
