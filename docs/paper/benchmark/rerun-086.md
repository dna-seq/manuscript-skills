# The 0.86.0 reruns: A3, A4 and B22 in Codex

Three benchmark papers run again, blind, with the released plugin 0.86.0 (dbd164b) installed in Codex (model
gpt-6.3-astra): the integrity check, the default referee panel and the defender, policy fit for the case report, and
the argument map as the optional stage of the peer review. Every referee, defender and mapper started as a fresh Codex
session and none fell back; all three runs passed `runs.py validate --final`, in 15 to 16 minutes each. Each run's
folder holds its score (`<ID>-086/score.md`, against the same referee items and scale as the earlier runs) and its
retro (`<ID>-086/retro/`: `signals.md`, `retro.yaml`, `issue.md`). One judge, the lead's agent (Claude Opus 5.5).

## Scores

| Paper | 0.86.0: full / partly / missed | Best earlier run | Map findings (noise) 0.86.0 | maps-085 (0.85.0) |
|---|---|---|---|---|
| A3 (21 referee items) | 7 / 10 / 4 | 9 / 6 / 6 (`A3-codex`, one agent in turn); 6 / 9 / 6 (`A3-codex-4`, independent seats) | 54 (27, 50 %) | 20 (3, 15 %) |
| A4 (14 referee items) | 11 / 3 / 0 | 11 / 2 / 1 (`A4`, Claude) | 23 (8, 35 %) | 32 (8, 25 %) |
| B22 (2 retraction reasons) | 2 / 0 / 0 | 2 / 0 / 0 (`B22-codex`, `B22-fable`) | 10 (6, 60 %) | 8 (4, 50 %) |
| All three | | | 87 (41, 47 %) | 60 (15, 25 %) |

- **0.86.0 held its points and missed fewer.** A3 has the fewest misses of any A3 run (4 against 6 to 9), with
  R2.m1 and R2.m5 caught in part for the first time; it lost R2.7 to partly. A4 caught R1.3b, the one item no earlier
  run or map caught in full (centre and phenotype overlap in one cohort), and lost R1.4b to partly. B22 kept both
  retraction reasons, from policy fit as on Fable.
- **Points lost in adjudication.** On A3 the practitioner asked for "Cellpose 3D mode" (R1.3.2 in full) and called
  "the general inferiority of 2D aggregation untested" (R2.3 in part); both were lost when the agent's own script
  joined the grouped report items to the decisions and replaced each seat's ask with its group's action. Counted, A3
  would be 8 / 10 / 3. On A4 the Chen point survived in the referee's report but not in the ranked list. Defect 6
  below.
- **The map:** 87 findings; 32 repeat another stage (37 %), 8 complement one, 6 are new and correct (all minor), 41
  are noise (47 %). It caught no referee point in full that the panel missed; on A3 it added R2.3 in part (as in
  maps-085); on A4 the panel itself now caught the point the 0.85.0 map had added. Its noise share rose against
  maps-085 because the 0.86.0 mappers mapped the Methods' procedure (A3: 251 nodes against 75; A4: 320 against 142)
  and the checks read each procedure sentence as a claim, and because the 0.85.0 noise classes the RM11 rules meant to
  remove still come through when a mapper does not mark them. The adjudications absorbed most of it: of 87, 46 were
  merged into other stages' findings and 24 dismissed, leaving 17 on the three dashboards (11, 5, 1).

## The retro defects, by owner

Sixteen defects after joining the same cause across runs (A3-086 R1 to R8, A4-086 R1 to R6, B22-086 R1 to R7).
**Known** means an earlier retro (`*/retro/retro.yaml`, `maps-085/retro/`) or release named the same class;
docs/roadmap.md names none of them.

### skills/manuscript-argument-map/scripts/argmap.py (and its method.md)

1. **Procedure and design rationale mapped as claims** (A3 R3). Methods sentences that say what was done were flagged
   unsupported-intermediate, and design rationale ("permitting end-to-end GPU inference") causal-from-observation on
   an unrelated node; 14 dismissed as "Describing a procedure". Fix: such sentences are method evidence or left out;
   no unsupported-intermediate on Methods-only chains; one minor "design choice not tested" per root. **New.**
2. **The 0.85.0 noise classes still raised** (A3 R5, A4 R6, B22 R7): background roots flagged major unsupported, a
   modal "can" or "supports the hypothesis that" flagged causal (also at a root), a headline on its own restatement
   outside the Results flagged single-support, a future-work sentence used as support, background and case history
   flagged unlinked. Fix: modals in the quote count as hedges whatever the strength field says; a restatement in any
   section is no single support; future-work sentences cannot support; no unlinked flag for Introduction, Abstract or
   case-history prose. **Known** (maps-085 R1, R11, R12, R13), fix incomplete.
3. **"between 0.1 and 0.9" against "0.1 - 0.9"** read as two values (A3 R4). Fix: RANGE reads "between X and Y",
   "from X to Y", "X and Y". **Known** class (maps-085 R3), fix incomplete.
4. **absent-from-results misses word forms** (B22 R4): "ataxia" called absent beside "ataxic gait", since a six-letter
   stem of a six-letter word is the word. Fix: a shorter stem or common endings stripped, tested across fields.
   **New.**
5. **Quotes clipped in the map's findings** (B22 R5): "(37%)" printed "(37", nested quotes cut mid-word. Fix:
   `verbatim` keeps closing brackets and symbols; nested quotes cut at a word with "[...]". **New.**

### skills/manuscript-peer-review/scripts/workspaces.py

6. **Joining the grouped report items to the decisions is still the agent's script, and it loses seats' asks** (A3
   R1, A4 R1). Both agents wrote one (decide.py, link-decisions.py); both set every member's change_my_mind to the
   group's action, losing points a referee had made in full. Fix: `adjudicate --items ITEMS.yaml` applies group fields
   without replacing a member's own concern or ask; check_findings --adjudicated lists what a member names that its
   report item drops. **Known** class (A3 R9, A1-fable G33), recurs; the lost points are **new**.

### skills/manuscript-peer-review/scripts/check_findings.py

7. **--adjudicated exits 0 with a finding failing** (A4 R2); the agent noticed only from the report and ran two more
   checks. Fix: exit 1 on any failure. **New.**
8. **"incremental" read as a prior-work claim** about the paper's own two-arm comparison (A4 R3). Fix: a novelty word
   is a prior-work claim only beside other work, a field, "previous"/"existing" studies or a citation. **Known** class
   (A3 R10, RM7 R10, 0.84.0), recurs.
9. **--resolve-prior calls a consortium's paper "another work"** although Crossref's title is its own (A4 R4). Fix:
   match identifier and title first; group or abbreviated authors match when the title does. **New.**

### skills/manuscript-reference-check/scripts/sample_claims.py

10. **Its citation reader is not scan.py's** (A3 R2, B22 R2): nested brackets "[[6], [7]]" not read (one cited
    sentence found of about forty), "[0, 1]" and "[13C4, 15N]" read as citations. Fix: one citation reader shared by
    scan.py, sample_claims.py and guard.py, with scan.py's value-list rule and a rule for fused letter-digit labels.
    **Known** class (0.81.0 value lists), recurs; the nested form is **new**.

### skills/manuscript-reference-check/scripts/support.py

11. **Refuses `priority: all`**, which `sample_claims.py --all` writes on every row (B22 R1). Fix: one shared list
    of priorities, and a test that feeds every sample_claims mode to support.py. **New.**

### skills/manuscript-reporting-check/scripts/check_availability.py

12. **A controlled-access archive named in words read as an offer on request** (A4 R5). Fix: an archive named in the
    same or next sentence makes the route controlled access; a missing accession is a separate minor item. **Known**
    (A4 R8, 917aef9 covered an archive with its accession), fix incomplete.

### skills/manuscript-integrity-check/scripts/scan.py

13. **Asks for an AI-use statement about the sentence that is the statement** (A3 R6), under "Use of AI tools". Fix: a
    sentence under an AI-use declaration heading is the disclosure; check only what the venue wants in it. **New.**

### skills/manuscript-prose-edit/scripts/guard.py

14. **A scope said to be missing that the summary sentence names** (B22 R3): "Yeast complementation assays showed"
    flagged for leaving out "in yeast". Fix: a scope phrase is kept when its head word is in the sentence in any
    form. **New.**

### skills/manuscript-other-models/scripts/models.py

15. **A model family name diagnosed as a CLI too old** (A3 R7, B22 R6): `check --model gpt-6` advised updating Codex;
    the default model worked. Fix: say the name may not be a model id, name the CLI's default, advise an update only
    when the default fails too. **New.**

### skills/manuscript-retro/scripts/retro.py

16. **A hand-off answer read as a workspace built again** (A3 R8): the findings.2.json that `stage_findings.py answer`
    writes by design were three "retried" signals. Fix: an attempt that only adds `answers` or `changes` is no signal.
    **New.**

Worst first: 6 (points lost from the report), 10 and 11 (the claim-support check could not run on two of three papers
without hand work), 7 (a failing contract check that says it passed), then the map's noise (1, 2), which the
adjudication absorbs at the cost of the agent's time.

## Instructions that read as logical and misled (the maintainer's question, 2026-12-12)

Each of the sixteen defects read again with one question: was the agent doing what a skill's text says when it went
wrong? Two were, and they are the two that cost the most.

- **Defect 1, procedure mapped as claims.** The mapper's only guide is `references/method.md`, which says the map
  must "leave out nothing the paper offers" and names no section to leave out. The text did not change between the
  maps-085 run and this one (its last change is the skill's first commit), yet A3's map went from 75 nodes to 251 and
  A4's from 142 to 320, the Codex mapper taking it literally and mapping the Methods sentence by sentence. Kind
  `misleading-instruction`; fix: the method says what an argument map leaves out (how the work was done, unless the
  paper offers the procedure itself as support for a claim) and the check stops reading Methods-only chains as
  unsupported steps.
- **Defect 6, seats' asks lost in grouping.** `references/output-format.md` says "One item per root cause, merging the
  referees", each item ending "with what to do", and step 4 of the skill says "Merge by root cause". Both agents
  followed it and gave every member of a group the group's action, so the practitioner's "Cellpose 3D mode" became
  "clarify the benchmark settings". Kind `misleading-instruction`; fix: an item keeps each member's own ask under the
  group's action (the general item, then the specific asks it covers), and `workspaces.py adjudicate` applies group
  fields without overwriting a member's `change_my_mind`.
- The other fourteen are scripts that did the wrong thing or did nothing; no text the agent followed led there.

## The retro skill's own retro

How manuscript-retro served the three retros above (the maintainer: "the retro skill also deserves its retro"):

- **It never asked about instructions.** All sixteen defects were written as script faults or manual work; the two
  above surfaced only when the question was put by hand. Fixed with this audit: a `misleading-instruction` kind whose
  `instruction: {file, quote}` the check finds in the skill's text, and a step asking of every defect which written
  instruction the agent was following.
- **It cannot read a Codex session.** `retro.py collect --transcript` reads a Claude Code transcript only; these runs
  were in Codex, so failed commands, tool errors and scripts the agent wrote came only from the agent's own log, which
  is what the agent chose to say. Open: read Codex's `exec --json` events too.
- **A false alarm of its own:** `collect` counts a `findings.2.json` written by `stage_findings.py answer` as a
  workspace built again (defect 16 above).
- **One judge, no second look.** The same agent collected, wrote and checked each retro, as it scored the runs. Open:
  the class of question above is what a second reader of the retro should ask.
