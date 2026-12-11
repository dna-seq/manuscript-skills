# manuscript-skills: an auditable agent plugin for scientific manuscripts, and would it have caught what referees and retractions did?

<!-- First draft from the locked outline (outline.yaml, story S5), written by manuscript-write's drafting step.
Every number comes from findings.yaml or a file a finding names; gaps are marked [Analysis needed: ...]. -->

## Introduction

Coding agents can now review and edit a whole manuscript, but an edit nobody can trace may change a claim or a number
unseen. An agent that reads a draft, checks its references and rewrites its prose in one session leaves the authors a
new text and a summary of what it did [citation needed]. The summary is the agent's own account. If a sentence lost a
qualifier, a confidence interval moved or a cited result was turned around, the authors find out only by reading the
whole paper again against the old one, which is the work they hoped to hand over.

AI reviewers are judged on one paper or by their own authors, never against what real referees and retractions later
showed. Published evaluations of language-model reviewing compare a model's comments with reviews of papers the model
may already have read, or report the authors' own impression of a few runs [citation needed]. Neither tells a reader
whether an agent would have raised, before review, what referees went on to raise, or would have seen what later got a
paper retracted. A fair test needs papers whose outcome is public and became public after the model was trained.

Skill collections for agents exist, but none records each edit, guards each claim and replays a run. Several public
repositories package instructions for scientific writing, reviewing and literature search as agent skills
[citation needed]. They tell an agent what to do; they do not keep a record that would let someone else check what it
did, refuse an edit that changes a claim, or rebuild the corrected text from the record.

We present manuscript-skills, an open plugin whose runs are recorded and replayable, and score it on recent papers whose
reviews and retraction reasons are public. The plugin runs in Claude Code and Codex as 19 skills, from a draft's
first check to the cover letter. Each run is a folder of recorded commands, findings and edits, from which the
corrected version can be rebuilt. We describe how it is built and tested, what its checks found in the maintainers'
own drafts, and how a blind run compares with the public referee reports and retraction notices of papers that
appeared after the model's training data ends.

## Results

### Nineteen skills from draft to submission, tested without a model

The plugin covers the path from draft to submission in 19 skills, tested deterministically (Figure 1). One skill runs
the whole revision as stages; the others check claims and numbers, references, reporting, figures, journal fit and
policy, simulate referees and readers, edit the language, answer real referees and work with co-authors. They hold 49
scripts of 45,677 lines and 57 reference documents, and 2,699 tests in 64 files exercise the scripts without calling a
model. The plugin was built in 241 commits, 103 of them releases, between 2026-10-15 and 2026-12-04. The tests check
code paths, not the quality of what a model writes: at the time of the first runs on real manuscripts the offline suite
passed 1,188 tests, which established that files were delivered and coverage was consistent, not that any judgement
was right. Structural checks also catch what an agent host would refuse: the package validator once failed five of 13
skills on their descriptions, and all 13 passed after the descriptions were shortened.

### A run can be replayed from its records

Every edit of a run replays byte for byte, and each stage's output is checked when it is written (Figure 2). This was
not true at first. The first full run on Paper 1 finished only because the coordinating agent wrote five scripts of its
own and the editing stages wrote about 1,100 lines of ad hoc edit scripts, one of which crashed mid-stage. Stage
outputs were validated only at final assembly, so a contract error surfaced hours after the agent that made it had
gone, and the assembly script counted 50 of the 129 applied main-text edits as proposals. After three releases, the
plugin's own scripts reproduced that run without wrappers: all 144 recorded edits applied to the marked manuscript,
and the corrected version was rebuilt byte for byte as handed over. A stage's findings are now checked when the stage
finishes. Independent forward testing of the run machinery found six defects, among them lost output on interruption
and a deleted manuscript passing final validation; each was reproduced as fixed on retest, with 395 relevant tests
passing.

### The checks find real errors in real drafts

On the maintainers' own drafts the checks found unreproduced evaluation numbers, stale journal facts and misplaced
detail (Table 1). On Paper 2, a tool paper, a fresh run of the paper's own scorer did not reproduce its evaluation
table: the table gave pair recall 0.67, 1.00 and 1.00, the scorer 0.3333, 1.00 and 0.3333. Reading the journals' live
pages corrected the authors' submission strategy, which gave Database an impact factor of 3.6 where the current figure
was 2.7. The section-roles check, which looks for detail placed in the wrong section, found 12 candidates in Paper 1
before the authors moved them by hand and none after. On a seeded case it passed 8 of 8 rubric items where the earlier
skill and no skill each passed 3, and its clean control, which first raised false alarms, passed 2 of 2 once the
guidance was fixed.

### Scoring an AI reviewer without fooling ourselves

Referee models differ by family and inflate severity, so the benchmark scores each family apart (Table 2). On a panel
run on both Claude and Codex, the 29 distinct problems split as 27 raised by Claude referees and 12 by Codex referees,
with 10 shared, and each family alone found a major problem the other missed. Codex referees called 15 of their 18
concerns major and adjudication kept 8; Claude referees called 17 of 44 major and 12 were kept. A defender, shown the
concerns shuffled and stripped of seat, model and severity, found none of 62 fully answered, 26 partly and 36 not.
Pooling the families would therefore mix two different rates of alarm.

A catch counts only against the public outcome, never against a false alarm or a harness that tested nothing. Two
early results show why. The Paper 2 report first called the evaluation table a contradiction; a later look at the
repository's history found that the table came from later runs whose raw archive is missing, and the diagnosis was
withdrawn. An automatic evaluation scored every arm between 0.14 and 0.29 for $1.45 and tested nothing, because nested
sandboxing made every shell call fail. The benchmark therefore scores each referee item or retraction reason by hand,
counts a point the run raised that no referee raised as an extra, never as a catch, and reads a run's log before
trusting its score.

### What a blind run caught on one draft

On one draft a blind run matched about half of what people raised, and what it missed was mostly for the reader
(Figure 3). Against 125 problems people later raised on Paper 1's early draft, a full run that had not seen them
matched 52 in full and 24 in part, and missed 49. It was weakest on the human reviewer's own comments, matching 8 of
38. All twelve items from the authors' own later AI-assisted revision were matched; without them the run matched 40
of 113 in full, so part of the agreement is one model agreeing with another. On a later version, which a full run had
just reviewed and corrected, the co-authors left 104 comments that could be judged: the run had caught 12 in full and
14 in part, and missed 75. Of those 75, 48 fell in a skill's remit and were never looked at, and the misses pointed
most often at the story stage (26) and the prose stage (15), least at the stage for machine-writing patterns (1).

### Papers with open peer review

On papers with public reviews, the run raises most of the concerns the referees raised in round one (Figure 4). We ran
the integrity check and the referee panel, with the reference check on three of the papers, on the reviewed first
version of four eLife reviewed preprints whose public reviews and assessments appeared after the model's training data
ends, and scored each referee item as raised in full, in part, or missed. On A4, a comparison of plasma cell-free RNA
workflows, a Claude Opus 5.5 run matched 11 of 14 items in full, 2 in part and missed 1. On A5, a tumour database, it
matched 14 of 19 in full and 5 in part, and missed none. On A1, on long-lived worm males, the raw referee seats of an
Opus run stopped by the host's safety classifier matched 12 of 20 in full, 5 in part and missed 3; a finished run on
Fable 5.2, with the reference check reading the cited sources, matched 18 in full, 1 in part and missed 1. A3, a 3D
segmentation tool, was hardest: the Claude run matched 8 of 21 in full, 4 in part and missed 9, and two Codex runs
gave 9, 6 and 6 (one agent reading as each referee in turn) and 6, 9 and 6 (independent referees). On every paper
the runs raised the eLife Assessment's main points in full or in part. This is the evidence of four papers, each
scored by one judge, the lead agent (Claude), who chose the papers and was not blind to the runs; the referee items
were split by that judge, and the runs on one paper differ in model, plugin version and panel, so they do not compare
models. [Analysis needed: a second judge, blind to which run wrote which finding, scoring the same referee items; the rest of the open-review set; and whether the revised version answers each concern the run raised]

### Retracted papers

On retracted papers, the run flags the problem the retraction notice gives as its reason (Figure 5). We ran it on four
papers retracted after the model's training data ends, each read as published with every mark of the retraction
removed, and scored each reason the notice gives. On B1, a children's language test retracted for inconsistent sample
sizes, wrong p-values and degrees of freedom, uncorrected multiple testing and conclusions too strong, the run raised
all 6 reasons in full from the paper's own numbers; all three referees found the inflated degrees of freedom
independently. On B21, retracted for missing ethics approval and consent, it raised both reasons in full and ranked
them first. On B22, a case report retracted for publishing a child's variants without authorization or the guardian's
written consent, it raised both reasons in full on Codex and again on Fable 5.2, where the first attempt on Claude
Opus had been stopped by the model's safeguards. On B23 the notice says the authors could not document their ethics
approval; the paper states an approval, and the run asked which oversight covered each part of the work without
calling the approval missing, which we scored as partly. The run read text only: three of the four retractions are
for ethics or consent and one for statistics, none for manipulated images or data. This is the evidence of four
papers, one judge who was not blind, and runs on three different models. [Analysis needed: retracted papers whose reason is manipulated images, fabricated data or an analysis error invisible in the text, scored by a second blind judge]

### Papers the referees resisted

On papers referees resisted that later proved useful, we cannot yet say whether the run repeats the referees'
rejection. The question matters because a reviewer that only finds faults would turn away good work as readily as
bad. The candidates we collected (among them a paper on insulin antibodies rejected before its authors' work won a
Nobel Prize)
all needed decades to prove useful, so every one is surely known to the model, and none meets the rule that the
outcome postdate its training. No such paper has been run. [Analysis needed: a set of papers with harsh public reports that later became widely used, with a usefulness measure fixed in advance, run blind and scored for whether the run recommends rejection]

The scores do not depend on the model already knowing a paper or its outcome, as far as the models can tell. Before
reading each paper, every run's agent wrote down what it knew of it. None recalled the paper's referee reports,
assessment or retraction. The two Fable runs knew the earlier work the paper builds on, and the B1 agent had "a vague,
unreliable sense" that some paper by the first author was later corrected or retracted, without knowing which; every
catch on B1 rests on the paper's own numbers. These notes are the model's report on itself, and a model may not know
what it knows. No paper the model surely knows was run as a control, so we cannot show that a known outcome would have
raised the score. [Analysis needed: the same runs on papers whose reviews or retraction the model surely knows, scored the same way, compared with the unknown papers]

## Discussion

A recorded, guarded run makes an agent's review something authors can check rather than trust. Every finding in a run
quotes the passage it is about, every edit is stored with the text before and after it, and the corrected version is
rebuilt from those edits, so an author who doubts a change can find the finding behind it and undo that one change.
The guard refuses an edit that raises a claim or adds a number the original did not hold, which is what makes it safe
to let an agent finish the routine fixes rather than hand them all back. This matters more than any single catch rate:
the benchmark shows that the run raises many of the points referees raise, but it also raises points that are wrong,
and only a record lets the authors tell the two apart.

The plugin works in the authors' own Google Docs and differs from the skill collections people use. Co-authors rarely
read a Markdown file; they comment in a shared document. Through a Google Drive connector an agent could read and edit
a Doc and create and resolve anchored comments, but its attempts at tracked suggestions became direct edits; the plugin
now writes a run's review into the authors' Doc as suggested edits and comments, reads back which were accepted, and
carries edits made in the Doc back into the master text. Compared on 25 capabilities with Claude Science and six
popular skill repositories, it was the only one of the eight to show a run inside Claude Code, and its check of the
files that go to a journal was found in none of the six repositories. It trails them on running analyses, on grants
and on writing from scratch. That comparison read the other tools' files and documentation and ran none of them.

Later rounds cost less because the sources repeat, while verdicts are never reused. Between two versions of Paper 1,
42 of the 47 works the reference check read for the later version had already been fetched for the earlier one, and
all 34 shared links gave the same online result. The plugin therefore caches what it reads. It does not cache what it
concluded: reusing verdicts would have carried forward 2 of 17 contested reference verdicts and 1 of 9 verdicts on what
the code does, one of them a missed problem. [Analysis needed: the time and tokens of one full run and of each single skill on a fixed paper, and of a second round against the first]

Its use beyond the maintainers' own papers is not yet shown, and newer field knowledge is what it misses most. Every
run reported here was made by the maintainers or their agents, on their own drafts or on benchmark papers they chose.
On the open-review papers, the judge sorted each miss by what catching it would take: of the 9 misses on A3, 3 were
the referee's taste, 4 needed knowledge of the field's current tools and 2 were general checks the skills lacked; on
A1, 4 of 9 missed or partial items needed field knowledge, and on A4 all 3 missed or partial items were missing
checks. The missing checks
(a test of a difference between groups, a confound in the assay's own materials, every analysis checked for
confounding) have been written into the referee seats, so later runs use a different plugin from the one scored.
Field knowledge newer than the model's training is a limit no instruction removes; a referee seat that searches the
recent literature narrows it but can also hand a seat a report the paper could not have cited. [Analysis needed: papers, runs, time and tokens from authors outside the maintainers who installed the plugin and ran it on their own paper]

## Methods

Each skill is a contract with scripts that check its output, and every run is a folder of recorded commands and edits.
A skill is a folder with a `SKILL.md` that states what the agent does and what it must not do, reference documents
the agent reads at the step that needs them, and scripts run with `uv run --script`, each declaring its own
dependencies. A run starts with `runs.py start`, which creates a run folder beside the manuscript and records the
plugin's version; every command a stage runs goes through `runs.py exec`, which stores the command, its output and its
exit code as a numbered attempt. Each stage writes a report and a `findings.json` whose records quote the manuscript,
and `stage_check` refuses a quote the manuscript does not hold when the stage finishes. Edits are recorded with their
text before and after; `revise.py` applies them to the original to build the corrected version, and `guard.py`
compares each changed sentence with the original for raised claims, new numbers and moved caveats. The dashboard is
assembled from the stages' findings by `collect.py`, and `runs.py validate --final` checks that every stage's record
is complete. The scripts are tested offline with pytest; no test calls a model.

Benchmark papers postdate the model's training, are read blind without their reviews, and each run is scored item by
item against the public reviews or notice. The candidates were collected on 2026-12-08 from eLife's reviewed-preprint
interface, for papers whose public reviews appeared after June 2026, the training cutoff of the models under test, and
from Crossref and PubMed retraction notices published after that date (`benchmark/candidates.yaml`). Each paper was
converted to Markdown from eLife's interface or from PubMed Central, with the reviews, the assessment and every mark of
a retraction left out. Before opening the paper, the run's agent wrote what it knew of it (`contamination.md`). The run
used the integrity check and the referee panel (three referees and a defender, each a fresh session where the host
allowed it), with the reference, reporting and policy checks on some papers, on Claude Opus 5.5, Fable 5.2 or Codex.
Only after the run finished did the lead agent read the reviews or the notice, split them into items, and score each as
raised in full, in part, or missed, naming the run's findings that raised it (`score.md`); misses were then sorted as
the referee's taste, field knowledge, or a general check the skills lack (`misses.md`). Points the run raised that no
referee raised were listed apart, confirmed against the paper where a check was quick, and never counted as catches.
