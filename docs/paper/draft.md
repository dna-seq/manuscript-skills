# manuscript-skills: an auditable agent plugin for scientific manuscripts, and would it have caught what referees and retractions did?

<!-- First draft from the locked outline (outline.yaml, story S5), written by manuscript-write's drafting step.
Every number comes from findings.yaml or a file a finding names; gaps are marked [Analysis needed: ...]. -->

## Introduction

Coding agents can now review and edit a whole manuscript, but an edit nobody can trace may change a claim or a number
unseen. An agent that reads a draft, checks its references and rewrites its prose in one session leaves the authors a
new text and a summary of what it did [citation needed]. The summary is the agent's own account. If a sentence lost a
qualifier, a confidence interval moved or a cited result was turned around, the authors find out only by reading the
whole paper again against the old one, which is the work they hoped to hand over.

Artificial intelligence (AI) reviewers are judged on one paper, by their own authors or against reviews the model may have read, and seldom against what real referees and retractions later
showed. Published evaluations of language-model reviewing compare a model's comments with reviews of papers the model
may already have read, or report the authors' own impression of a few runs [citation needed]. Neither tells a reader
whether an agent would have raised, before review, what referees went on to raise, or would have seen what later got a
paper retracted. A fair test needs papers whose outcome is public and became public after the model was trained.

Skill collections for agents exist, but none of the six popular ones we compared records each edit, guards each claim and replays a run. Several public
repositories package instructions for scientific writing, reviewing and literature search as agent skills
[citation needed]. They tell an agent what to do; they do not keep a record that would let someone else check what it
did, refuse an edit that changes a claim, or rebuild the corrected text from the record.

We present manuscript-skills (https://github.com/dna-seq/manuscript-skills), an open plugin whose runs are recorded and replayable, and score it on recent papers whose
reviews and retraction reasons are public. The plugin runs in Claude Code and Codex as 21 skills, from a draft's
first check to the cover letter. Each run is a folder of recorded commands, findings and edits, from which the
corrected version can be rebuilt. We describe how it is built and tested, what its checks found in the maintainers'
own drafts, and how a blind run compares with the public referee reports and retraction notices of papers that
appeared after the model's training data ends.

A skill is a set of instructions and scripts that an agent follows for one kind of check or edit, and a run applies skills to a manuscript as stages, keeping their findings and edits in its folder (Methods). The referee panel has three seats, each a referee played by a fresh agent session where the host, the program the plugin runs in (Claude Code or Codex), allows it. A defender answers the referees' concerns, the agent running the panel checks each concern against the paper (adjudication), and the concerns that stand are kept. The benchmark's papers are labelled A (open peer review) and B (retracted) and numbered by their place in the list of candidates (Methods). The lead agent is the agent of the plugin's maintainers that chose and scored them.

## Results

### Twenty-one skills from draft to submission, tested without a model

The plugin covers the path from draft to submission in 21 skills, tested deterministically (Figure 1). One skill runs
the whole revision as stages; the others check claims and numbers, references, reporting, figures, journal fit and
policy, simulate referees and readers, edit the language, answer real referees and work with co-authors.

They hold 57
scripts of 54,855 lines and 59 reference documents, and 2,994 tests in 72 files exercise the scripts without calling a
model. The plugin was built in 551 commits, 127 of them releases, between 2026-10-15 and 2026-12-23.

The tests check code paths, not the quality of what a model writes. At the time of the first runs on real manuscripts the offline suite
passed 1,188 tests; that established only that files were delivered and coverage was consistent. Structural checks also catch what an agent host would refuse: the package validator once failed five of 13 skills on their descriptions, and all 13 passed after the descriptions were shortened.

### A run can be replayed from its records

The edits of a recorded run can be replayed, and each stage's findings are checked when the stage finishes (Figure 2). This was
not true at first. The full run on Paper 1's v0.6 draft, the maintainers' paper on a genome-annotation tool that runs locally, finished only because its agents wrote their own scripts: five by the agent coordinating the stages and about 1,100 lines of ad hoc edit scripts by the stages that edit the text. One of those edit scripts crashed mid-stage.

Stage outputs were validated only at final assembly, so a contract error surfaced hours after the agent that made it had
gone, and the assembly script counted 50 of the 129 applied main-text edits as proposals.

After three releases, the
plugin's own scripts reproduced that run without the wrapper scripts its agents had written. All 144 recorded edits applied to the manuscript carrying the run's revision marks and to its supplement: 129 to the main text and 15 to the supplement. The corrected version was rebuilt byte for byte as
handed over. Independent forward testing of the run machinery found six defects, among them lost output on interruption and a deleted manuscript passing final validation; a retest showed each fixed, with 395 relevant tests
passing.

### The checks find real problems in real drafts

On the maintainers' own drafts the checks found unreproduced evaluation numbers, stale journal facts and misplaced
detail (Table 1). On Paper 2, a knowledge-module authoring tool paper, a fresh run of the paper's own scorer did not reproduce its evaluation
table: the table gave pair recall 0.67, 1.00 and 1.00, the scorer 0.3333, 1.00 and 0.3333.

Reading the journals' live
pages corrected the authors' submission strategy, which gave Database an impact factor of 3.6 where the current figure
was 2.7 (its 2025 impact factor on the journal's About page, read on 2026-10-19). The section-roles check, which looks for detail placed in the wrong section, found 12 candidates in Paper 1
before the authors moved them by hand and none after.

On a seeded case the section-roles check passed 8 of 8 rubric items, where the integrity check before it was added and an agent with no skill each passed 3. Its clean control first raised false alarms and passed 2 of 2 once the guidance was fixed.

### Scoring an AI reviewer without fooling ourselves

Referee models differ by family: on one paper, Codex referees inflated severity more than Claude referees, so the benchmark scores each family apart (Table 2). On a panel
run on both Claude and Codex, the 29 distinct problems split as 27 raised by Claude referees and 12 by Codex referees,
with 10 shared, and each family alone found a major problem the other missed.

Codex referees called 15 of their 18
concerns major and adjudication kept 8; Claude referees called 17 of 44 major and 12 were kept. Pooling the families would therefore mix two different rates of alarm. A defender, shown all 62 concerns of both families shuffled and stripped of seat, model and severity, found none fully answered, 26 partly and 36 not.

A catch counts only when it matches the public outcome; a false alarm, or a score from a harness that tested nothing, never counts. Two
early results show why. The Paper 2 report first called the evaluation table a contradiction; a later look at the
repository's history found that the table came from later runs whose raw archive is missing, and the diagnosis was
withdrawn. An automatic evaluation scored every arm between 0.14 and 0.29 for $1.45 and tested nothing, because nested
sandboxing made every shell call fail. The benchmark therefore scores each referee item or retraction reason by hand,
counts a point the run raised that no referee raised as an extra, never as a catch, and reads a run's log before
trusting its score.

### What a blind run caught on one draft

On one draft, a blind run matched in full two in five of the problems people raised, and three in five at least in part;
what it missed was mostly for the reader (Figure 3). Against 125 problems people later raised on Paper 1's early draft, a full run that had not seen them
matched 52 in full and 24 in part, and missed 49.

The run was weakest on the human reviewer's own comments, matching 8 of
38. All twelve items from the authors' own later AI-assisted revision were matched; without them the run matched 40
of 113 in full, so part of the agreement is one model agreeing with another.

On a later version, which a full run had
just reviewed and corrected, the co-authors left 104 comments that could be judged: the run had caught 12 in full and
14 in part, and missed 75; the other 3 were on passages the run had written itself.

Of those 75 missed comments, 48 fell in a skill's remit, but the run never looked at them. The co-authors' comments it did not catch in full pointed most often at the story stage (26) and the prose stage (15), and least at the stage for machine-writing patterns (1). The story stage checks how the paper reads; the prose stage edits its language.

### Papers with open peer review

On four papers with public reviews, the runs taken together raised most of the concerns the referees raised in round one, in full or in part, by the count of each of three judges (Figure 4). The scores below are the first judge's. We ran
the integrity check and the referee panel, with the reference check on three of the papers, on the reviewed first
version of four eLife reviewed preprints whose public reviews and assessments appeared after the model's training data
ends, and scored each referee item as raised in full, in part, or missed.

On A4, a comparison of plasma cell-free RNA
workflows, a Claude Opus 5.5 run matched 11 of 14 items in full, 2 in part and missed 1. On A5, a tumour database, it
matched 14 of 19 in full and 5 in part, and missed none.

On A1, on long-lived worm males, an Opus run was stopped by the host's safety classifier; the findings its referee seats wrote before adjudication matched 11 of 20 in full, 5 in part and missed 4. A finished run on
the Fable 5.2 model, with the reference check reading the cited sources, matched 18 in full, 1 in part and missed 1. That run's referee seats carried three questions added from the first run's misses on this paper, and three of the seven items on which it scored higher than the first run are on
the points those questions ask about.

A3, a 3D segmentation tool, was hardest: the Claude run matched 8 of 21 in full, 4 in part and missed 9. Two Codex runs gave 9, 6 and 6 (in full, in part and missed; one agent reading as each referee in turn) and 6, 9 and 6 (independent referees). On every paper
the runs raised in full or in part the main points of the eLife Assessment, the short evaluation eLife publishes with the reviews.

Not every referee point is right, and the scores rise when only the sound ones are counted. A fresh agent, given
each paper and its reviews but none of the runs or their scores, judged each referee item sound, a matter of
opinion, or mistaken. On A3 it set aside 10 of the 21 items, and on sound items alone the Claude run matched 8 of 11
in full, 1 in part and missed 2. On A1 two items were set aside, on A5 four, and on A4 none.

Fixing what the runs' own records showed raised the hardest score. After each run, a retrospective listed where its
agent had struggled, with the evidence for each defect, and the fixes went into the next release. Run again blind in
Codex on release 0.88.0, A3 matched 10 items in full, 7 in part and missed 4; on release 0.86.0 it had matched 7, 10
and 4. A4 held at 11, 3 and 0, and B22 kept both retraction reasons. One A4 point was lost at adjudication: the
defender "answered" it with the paper's own recommendation, which is the other side of the referee's point, and the
concern was narrowed away. The instruction that allowed this was rewritten for the next release.

An argument map of the paper, read for its structure, added little to the referees, and most of its flags were
noise. On eight papers its flags caught no referee point in full that the panels had missed, and two in part. A
second fresh agent now rereads each flag against the paper, and only the flags it holds become findings. On eleven
maps, that reader held back 94 of the 111 items an independent judge called noise and kept 51 of the 65 the judge
called right. On the 0.88.0 reruns, 1 of the map's 32 findings was noise; on 0.86.0, 41 of 87 had been.

A second judge, blind to which run wrote which review, was stricter. A fresh Claude session per paper read each run's
findings and reports under a neutral letter and scored the same items. Over the eleven runs, the two judges gave the
same verdict on 130 of 206 items, and the second was lower on 71 and higher on 5. The first judge counted 116 items as raised in full and
the second 75. They differ less on whether a run raised an item at all: 171 against 144, in full or in part.
On the hardest paper, A3, the second judge counted 10 of the 21 items as raised by the Claude run, fewer than half.

A third judge, from another model family, mostly agreed with the second. A fresh Codex session per paper scored the same
reviews under the same instructions and gave the second judge's verdict on 172 of 206 items. It counted 58 items as
raised in full, half of the first judge's 116, and 145 in full or in part. On A3 it counted 9 of the 21 items as raised by
the Claude run. Six of the eleven runs were made in Codex, and it did not clearly favour them: it counted 75 of their items as
raised, and the second judge 72.

The scores in full given above are therefore the generous reading, and most of the gap is between "in full" and "in part".

This is the evidence of four papers. The first judge was the lead agent (Claude), who chose the papers and was not blind to
the runs. The other two were blind, but both were told to take the lower of two equally fair verdicts, which can account for part of
their strictness and of their agreement. No person has scored the items. The first judge split
the referee reports into the items scored. The runs on one paper differ in model, plugin version and panel, so they do not compare
models. [Analysis needed: a person, blind to the runs, scoring the same referee items; the rest of the open-review set; and whether the revised version answers each concern the run raised]

### Retracted papers

On four retracted papers, scored by one judge, the run raised in full every reason three of the notices give, and the fourth notice's reason in part (Table 3). We ran it on four
papers retracted after the model's training data ends, each read as published with every mark of the retraction
removed, and scored each reason the notice gives.

On B1, a children's language test retracted for inconsistent sample
sizes, wrong p-values and degrees of freedom, uncorrected multiple testing and conclusions too strong, the run raised
all 6 reasons in full from the paper's own numbers; all three referees found the inflated degrees of freedom
independently. On B21, retracted for missing ethics approval and consent, it raised both reasons in full and ranked them first.

On B22, a case report retracted for publishing a child's variants without authorization or the guardian's
written consent, the run raised both reasons in full on Codex and again on Fable 5.2; the first attempt, on Claude
Opus, had been stopped by the model's safeguards for biology research. On B23 the notice says the authors could not document their ethics
approval. The paper states an approval, and the run asked which oversight covered each part of the work without
calling the approval missing, which we scored as partly.

The run read text only: three of the four retractions are
for ethics or consent and one for statistics, none for manipulated images or data. This is the evidence of four
papers, one judge who was not blind, and runs on three different models. [Analysis needed: retracted papers whose reason is manipulated images, fabricated data or an analysis error invisible in the text, scored by a second blind judge]

### Papers the referees resisted

On papers referees resisted that later proved useful, we cannot yet say whether the run repeats the referees'
rejection. The question matters because a reviewer that only finds faults would turn away good work as readily as
bad. The famous cases needed decades to prove useful, so the model surely knows every one, and their reports are not
public. Among them is a paper on insulin antibodies rejected before its
authors' work won a Nobel Prize (Berson et al., 1956, https://doi.org/10.1172/jci103262; Yalow, Nobel Lecture, 1977,
https://www.nobelprize.org/uploads/2018/06/yalow-lecture.pdf). We therefore fixed a rule
before searching F1000Research, which prints every version with its referees' verdicts: a paper whose first version a
referee did not approve, and which is now among the most cited of its field, type and year. Five such papers were drawn by
a fixed seed, each paired with a paper rejected in the same way and little cited since (`benchmark/resisted.md`). These
papers also predate the model's training, so what it knew of each has to be recorded. No such paper has been run. [Analysis needed: the plugin run blind on the five pairs, scored for whether it recommends rejecting the useful papers as often as the others]

### What the models knew of the papers

The scores do not depend on the model already knowing a paper or its outcome, as far as the models can tell. Before
reading each paper, every run's agent wrote down what it knew of it. None recalled the paper's referee reports,
assessment or retraction. The two Fable runs knew the earlier work the paper builds on, and the B1 agent had "a vague,
unreliable sense" that some paper by the first author was later corrected or retracted, without knowing which; every
catch on B1 rests on the paper's own numbers. These notes are the model's report on itself, and a model may not know
what it knows. No paper the model surely knows was run as a control, so we cannot show that a known outcome would have
raised the score. [Analysis needed: the same runs on papers whose reviews or retraction the model surely knows, scored the same way, compared with the unknown papers]

## Discussion

A recorded, guarded run makes an agent's review something authors can check rather than trust. Every finding in a run
quotes the passage it is about, or says where the stage looked for what is missing. Every edit is stored with the text
before and after it, and the corrected version is rebuilt from those edits. An author who doubts a change can therefore
find the finding behind it and undo that one change. The guard flags an edit that raises a claim or adds a number the
original did not hold, and the editing stage is told to fix what it flags before it finishes. The record and the guard make it safe to let an agent finish the routine fixes rather than hand them all back. The record matters more than any single catch rate:
the benchmark shows that the run raises many of the points referees raise, but it also raises points that are wrong,
and only a record lets the authors tell the two apart.

Co-authors rarely read a Markdown file; they comment in a shared document. The plugin therefore works in the authors' own Google Docs. Through a Google Drive connector an agent could read and edit
a Doc and create and resolve anchored comments, but its attempts at tracked suggestions became direct edits; the plugin
now writes a run's review into the authors' Doc as suggested edits and comments, reads back which were accepted, and
carries edits made in the Doc back into the master text.

The plugin also differs from the skill collections people use. We compared it on 25 capabilities with Claude Science (https://claude.com/product/claude-science) and
six popular skill repositories on GitHub, as they stood on 2026-10-28. The six were blader/humanizer, K-Dense-AI/scientific-agent-skills, Imbad0202/academic-research-skills, wanshuiyin/Auto-claude-code-research-in-sleep, Galaxy-Dawn/claude-scholar and Boom5426/Nature-Paper-Skills. It was the only one of the eight to show a run inside
Claude Code, and none of the six repositories had its check of the files that go to a journal. It trails them on running analyses, on grants
and on writing from scratch. That comparison read the other tools' files and documentation and ran none of them.

Each round with co-authors starts a new run on a new version. Later rounds can reuse most of what the earlier round read, while its verdicts, what each check concluded, are never reused. Between two versions of Paper 1,
42 of the 47 works the reference check read for the later version had already been fetched for the earlier one, and
all 34 links and identifiers both versions cite gave the same result when checked online. The plugin therefore caches what it reads. It does not cache what it
concluded: reusing verdicts would have carried forward 2 of 17 contested reference verdicts and 1 of 9 verdicts on what
the code does, one of them a missed problem. The one whole run timed from first stage to last, on a draft of this paper, took 102 minutes. Six blind reviews of benchmark papers whose referees were Claude sessions took 19 to 41 minutes each. The separate sessions a review started, its referees among them, cost 4.15 to 8.01 US dollars by Claude Code's own estimate. That sum leaves out the agent that led each review, whose client logs its tokens but not their price. In those six reviews the leading agent, with any helpers it started, read 13.5 to 46.5 million tokens and wrote 77 to 140 thousand. In the whole run on this paper it read 173 million and wrote 711 thousand. At least 97% of what it read was the same context, read again from the cache at each step. [Analysis needed: the same measures for each single skill on one fixed paper, and for a second round against the first]

Its use beyond the maintainers' own papers is not yet shown. Every run reported here was made by the maintainers or their agents, on their own drafts or on benchmark papers they chose. [Analysis needed: papers, runs, time and tokens from authors outside the maintainers who installed the plugin and ran it on their own paper]

Newer field knowledge is what it misses most. On the open-review papers, the judge sorted each miss by what catching it would take: of the 9 misses on A3, 3 were
the referee's taste, 4 needed knowledge of the field's current tools and 2 were general checks the skills lacked. On
A1's first run, 4 of 9 missed or partial items needed field knowledge; on A4, all 3 missed or partial items were missing
checks. The missing checks have been written into the referee seats: a test of a difference between groups, a confound
in the assay's own materials, and every analysis checked for confounding. Runs made after that change, the second A1 run among them, therefore use a different plugin from the runs before it.
No instruction can give a model field knowledge newer than its training; a referee seat that searches the
recent literature narrows that gap but can also give the seat a work published after the paper, which the paper could not have cited.

## Methods

Each skill is a contract with scripts that check its output, and every run is a folder of recorded commands and edits.
A skill is a folder with a `SKILL.md` that states what the agent does and what it must not do, reference documents
the agent reads at the step that needs them, and scripts run with `uv run --script`, each declaring its own
dependencies. A run starts with `runs.py start`, which creates a run folder beside the manuscript and records the
plugin's version. Every command a stage runs goes through `runs.py exec`, which stores the command, its output and its
exit code as a numbered attempt. Each stage writes a report and a `findings.json` whose records quote the manuscript,
and `stage_check` refuses a quote the manuscript does not hold when the stage finishes. Edits are recorded with their
text before and after; `revise.py` applies them to the original to build the corrected version, and `guard.py`
compares each changed sentence with the original for raised claims, new numbers and moved caveats. The dashboard, an offline page that shows the authors what the run found, changed and left open, is
assembled from the stages' findings by `collect.py`, and `runs.py validate --final` checks that every stage's record
is complete. The scripts are tested offline with pytest; no test calls a model.

Benchmark papers postdate the model's training, are read blind without their reviews, and each run is scored item by
item against the public reviews or notice. The candidates, 18 eLife reviewed preprints and 26 retracted papers, were collected on 2026-12-08, and four of each
were run (A1, A3, A4 and A5; B1, B21, B22 and B23). The preprints came from eLife's reviewed-preprint interface, for papers whose public reviews appeared after
June 2026, the training cutoff of the models under test; the retracted papers came
from Crossref and PubMed retraction notices published after that date (`benchmark/candidates.yaml`). Each paper was
converted to Markdown from eLife's interface or from PubMed Central, with the reviews, the assessment and every mark of
a retraction left out. Before opening the paper, the run's agent wrote what it knew of it (`contamination.md`). The run
used the integrity check and the referee panel (three referees and a defender, each a fresh session where the host
allowed it), on Claude Opus 5.5, Fable 5.2 or Codex, with the reference, reporting and policy checks on some papers.
Only after the run finished did the lead agent read the reviews or the notice, split them into items, and score each as
raised in full (the run raised the same point), in part (a related point, or part of it), or missed, naming the run's findings that raised it (`score.md`). A second judge, a fresh Claude Opus 5.6 session
per paper, then scored every open-review run again from its findings and reports, with the runs' names, models and versions taken out and
their order shuffled (`second_judge.py`). It was run twice, because its first packets lacked the reports' prose; the second run is reported. A third judge, a fresh Codex session per paper (gpt-6.2-sol), scored the same packets under the same brief (`second-judge-codex.md`). Misses were sorted as
the referee's taste, field knowledge, or a general check the skills lack (`misses.md`). Points the run raised that no
referee raised were listed apart, confirmed against the paper where a check was quick, and never counted as catches.

## Code availability

The plugin's source code is public at https://github.com/dna-seq/manuscript-skills under the MIT licence; the
repository's README gives the commands that install it in Claude Code and Codex. The counts of skills, scripts and
tests in the Results were measured at version 0.99.1 (commit 36cd504), and the benchmark runs used versions 0.77.1
to 0.83.0, and the reruns 0.86.0 and 0.88.0, as each run's record states.

## Figures and tables

![Figure 1](figures/figure-1.png)

**Figure 1. The plugin's skills.** The skills grouped by what they do; manuscript-improve runs the others as the
stages of one revision. The line at the bottom gives the plugin's size and its tests, none of which calls a model.
Printed across the page.

![Figure 2](figures/figure-2.png)

**Figure 2. A run's record.** Each box is a file in the run folder; the program or step that writes it is named
above the arrow. The orange arrow is the replay: the corrected version is rebuilt from the draft and the recorded
edits alone, as Paper 1's v0.6 run was. Printed across the page.

**Table 1. What the checks found on the maintainers' own drafts, and on one seeded case.**

| Problem | Where | Found | After |
|---|---|---|---|
| Evaluation numbers | Paper 2's evaluation table | pair recall printed as 0.67, 1.00, 1.00; a fresh scorer gave 0.33, 1.00, 0.33 | the table came from later runs whose raw archive is missing; the claim of a contradiction was withdrawn |
| Stale journal facts | Paper 2's submission strategy | Database's impact factor given as 3.6 | 2.7 on the journal's page, 63-day first decision; Database dropped |
| Detail in the wrong section | Paper 1 v0.6 | 12 misplaced passages, the ones the authors had moved by hand | none after the authors' repair |
| The section-roles check | a seeded evaluation case | 8 of 8 rubric items (earlier skill and no skill: 3) | its clean control's false passages cleared in 0.48.1 |

**Table 2. One referee panel run on two model families (Paper 1 v0.5).**

| | Claude referees | Codex referees |
|---|---|---|
| Concerns raised | 44 | 18 |
| Called major | 17 (39%) | 15 (83%) |
| Major after adjudication | 12 of 17 | 8 of 15 |
| Distinct problems raised | 27 | 12 |
| Raised by both | 10 | 10 |

29 distinct problems in all.

![Figure 3](figures/figure-3.png)

**Figure 3. A blind run against what people raised on one paper.** (a) Paper 1's v0.3 draft against every problem
people raised later, and the human reviewer's comments among them; and the co-authors' comments on v0.7, after a full
run had corrected it (hatched: comments on passages the run had written). (b) The 92 v0.7 comments the run did not catch
in full (in part, missed, or on its own passages): 78 fall in a skill's remit, the other 14 are wording preferences
or what only the authors could settle.

![Figure 4](figures/figure-4.png)

**Figure 4. Papers with open peer review.** The first judge's scores: each run's share of the round-one referee points raised in full, in part
or missed, on every point (a) and on the points a fresh agent judged sound (b). The number at the right of each bar
is the count of points. Runs differ in model and plugin version, so they do not compare models. Printed across the
page.

**Table 3. Retracted papers: the reasons each notice gives, and how many the run raised.**

| Paper (why retracted) | Model | Reasons | Raised in full | Raised in part | Missed |
|---|---|---|---|---|---|
| B1 language test (statistics) | Claude | 6 | 6 | 0 | 0 |
| B21 (ethics and consent) | Codex | 2 | 2 | 0 | 0 |
| B22 case report (consent) | Codex | 2 | 2 | 0 | 0 |
| B22 case report (consent) | Fable | 2 | 2 | 0 | 0 |
| B23 (ethics approval) | Codex | 1 | 0 | 1 | 0 |

B22's first run, on Claude Opus, was stopped by the model's safeguards for biology research before it finished; the two rows for B22 are its reruns.

