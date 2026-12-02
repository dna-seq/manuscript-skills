---
name: manuscript-write
description: >-
  Find the paper in a research repository's code and results when there is no draft yet: list what the repository
  holds (results tables, figures, the scripts that write them, notes), write each result as a finding with every
  number traced to its file, build two to four candidate stories (each an And-But-Therefore sentence, a title, the
  findings it strings together and those it leaves out, its claims-evidence matrix, the analyses it still needs and
  its weakest link), and choose one with the authors (interview, the default) or alone (automatic mode), recording
  why, as a claim plan. Use when someone asks what paper their results make, or to start a manuscript from code and
  results. Use manuscript-story for how an existing draft reads, manuscript-improve for a draft's full revision, and
  manuscript-journal-select for where to submit.
---

# What paper is in these results?

Every other skill of this plugin starts from a draft. This one starts from a repository whose results are mostly
there and whose paper is not. Its first job is the story: AI writing is weakest at it, and a paper that strings
every result together in the order it was produced is correct and uninteresting. So it builds several candidate
stories from the results, each with what it still needs, and chooses with the authors before anything is written.

**This release does the first part: the inventory, the findings, the stories and the choice.** The outline and the
draft come next (RM5 in the repository's roadmap); until then, the claim plan is what the authors write from, or
what a later run of this skill drafts from.

Method, formats and sources: [references/stories.md](references/stories.md).

## Settings

- **Mode:** interview (the default) or automatic, from the request ("decide yourself", "no questions" is
  automatic). Interview asks the authors only what the files cannot say; automatic chooses by the rubric in
  references/stories.md and writes down why.
- **Where its files go:** a folder `write/` in the paper's project (beside the manuscript when there is one, else at
  the repository's root), unless the authors name another. It holds `inventory.md` and `inventory.json`,
  `findings.yaml`, `stories.yaml`, `stories.md` and `CLAIMS.md`. A private repository's results stay where they are:
  the files name them by path, never copy them.

## 1. Inventory

From this skill's folder:

```bash
uv run --script scripts/inventory.py REPO --json write/inventory.json --md write/inventory.md
```

It lists results tables with their columns and rows, data and logs, figures, notes and drafts, the code that names
each output, and each file's last commit. It runs nothing. Read the notes, the README, any draft and the commit
subjects that changed the results: they say what each result was for. A project that keeps a running record (a
`RECORD.md`, a results index) is read first.

## 2. Findings

Write `write/findings.yaml`: one result per finding, one sentence a reader could repeat, every number with the file
it came from (references/stories.md). Read the numbers from the files, never from memory: the check fails a number
its file does not hold. Null and failed results are findings too.

## 3. Candidate stories

Write `write/stories.yaml`: two to four stories that argue different papers (a mechanism, a resource, a method; depth
or breadth; a different lead result or readers), the authors' own framing as one of them when their notes have one.
Each accounts for every finding (used, or left out with where it goes), carries its claims-evidence matrix, and lists
the analyses it still needs, each with why (the comparison, the control or baseline a referee will ask for) and what
a negative result does to it. Name each story's weakest link. Never build a story around a held-out or test result
picked after seeing it; if one is, `selected_on` says so.

```bash
uv run --script scripts/stories.py check write/findings.yaml write/stories.yaml --root REPO
uv run --script scripts/stories.py show write/findings.yaml write/stories.yaml --root REPO --md write/stories.md
```

`check` exits 1 on an untraced number, a finding no story accounts for, a claim with no evidence, a "needs analysis"
claim with no analysis listed, or an analysis that does not say what a negative result would mean. Fix and run again.

## 4. The choice

**Interview:** show `stories.md` (the table and each story), then ask the questions of references/stories.md one at a
time, in the chat, never in a blocking dialog on a cluster. The authors choose, merge two (write the merge into
`stories.yaml` and check again) or reject them all (write new candidates from their answers).
**Automatic:** score the candidates by the rubric and choose.

```bash
uv run --script scripts/stories.py choose write/findings.yaml write/stories.yaml --root REPO \
    --story S2 --by authors --why "their words" --out write/CLAIMS.md
```

## 5. Hand over

Tell the authors, in a few lines: the chosen story's title and its And-But-Therefore sentence, how many claims are
supported, the analyses still needed (the one whose negative result would sink the story first), and where
`CLAIMS.md` and `stories.md` are. The other stories stay in `stories.yaml`.

Then, when they have a draft: manuscript-improve for the full revision, manuscript-story for how it reads,
manuscript-journal-select for where it goes, manuscript-peer-review for the analyses referees will still ask for.

## Never

- A number in a finding that no file holds, or a result the repository does not show.
- A claim marked supported on a finding that does not say it.
- Running the analyses: they are listed for the authors or their own agents to run.
- A story chosen in interview mode without the authors' word.
