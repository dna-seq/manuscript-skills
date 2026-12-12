# The 0.88.0 reruns: A3, A4 and B22 in Codex

The same three papers as [rerun-086.md](rerun-086.md), run again blind with the released plugin 0.88.0 (1cdc2c3)
installed in Codex, on the same prompt plus the argument map's second reading (`argmap.py reading`, filled by a fresh
reader, then `findings --reading`). Every referee, defender, mapper and reader started as a fresh Codex session and
none fell back; all three runs passed `runs.py validate --final`, in 31 to 38 minutes each (15 to 16 on 0.86.0: these
runs also ran the reference and reporting substages, and the map took about 20 minutes with its reading). Each run's
folder holds its score (`<ID>-088/score.md`, on the same items and scale) and its retro (`<ID>-088/retro/`). Scored by
agents of the lead (Claude Opus 5.5), one paper at a time, each from the paper, the reviews and the run's files.

## Scores

| Paper | 0.88.0: full / partly / missed | 0.86.0 | On sound points, 0.88.0 / 0.86.0 | Map findings (noise), 0.88.0 / 0.86.0 |
|---|---|---|---|---|
| A3 (21 referee items) | 10 / 7 / 4 | 7 / 10 / 4 | 8 / 2 / 1 against 6 / 4 / 1 (11 sound) | 16 (1) / 54 (27) |
| A4 (14 referee items) | 11 / 3 / 0 | 11 / 3 / 0 | the same (all 14 sound) | 13 (0) / 23 (8) |
| B22 (2 retraction reasons) | 2 / 0 / 0 | 2 / 0 / 0 | not judged | 3 (0) / 10 (6) |
| All three | | | | 32 (1, 3 %) / 87 (41, 47 %) |

- **A3 gained three points and lost none.** R1.3.2 (Cellpose-SAM's 3D mode), lost in grouping on 0.86.0, is kept:
  `adjudicate --items` left the practitioner's own ask under PR-4. R2.7 (tile stride, test-time augmentation) and
  R2.m5 went from partly to full. The four misses are the same as before (R2.3, R2.m3, R2.m7, R2.m8). `asks_left_out`
  ended empty on all three runs.
- **A4 held its score, and one point was lost a new way.** R1.4b (whole-library NG80 penalises random-primed
  libraries) was raised by two seats (EV-12, FP-8) and narrowed away at adjudication: the defender "answered" it with
  the paper's own recommendation, which is the other side of the referee's point, and the drafted decision narrowed
  both concerns to the defender's open part. Kept, it would have scored full. The Chen point (R1.3b) now reaches the
  ranked list (PR-15).
- **B22 kept both retraction reasons**, from policy fit as on every earlier run; the panel still names no consent.
- **The map:** noise fell from 47 % to 3 %, and findings from 87 to 32 (12 + 8 + 3 repeat another stage, 6 complement
  one, 2 are new and correct). It caught no referee point the panel missed; 0.86.0's A3 map had R2.3 in part, now held.
  The second reading held back 21 prompts: mostly noise, but three fair points among them (A3 AM-20, which the panel
  made anyway; A4 AM-13, 0.86.0's one new and correct map point; A4 AM-10). Two of the three were held only because
  the reader filled both `answered` and `change` (defect 2).

## The retro defects, joined

Thirty-nine retro defects (A3-088 R1 to R12, A4-088 R1 to R17, B22-088 R1 to R10) join into fourteen. **Known** means
an earlier retro named the same class.

| # | Defect | Owner | Runs | Cost |
|---|---|---|---|---|
| 1 | Narrowing a concern to the defender's open part drops the referee's point when the "answer" is the paper's other side (misleading-instruction: adjudication.md "Narrow it to the part the defence left open") | manuscript-peer-review | A4 R1 | R1.4b, a full point |
| 2 | `findings --reading` holds back an item whose reader filled both `answered` and `change` | argmap.py | A3 R7, A4 R16 | two fair map points |
| 3 | A grouped flag's finding quotes the headline node while the reading concerns another | argmap.py | A3 R6, A4 R17 | a hand-written reading guide |
| 4 | `asks_left_out` false alarms (compound words, synonyms, cited authors, DOIs, "I"), ignores an item's options; `--items` refuses severity `unknown` | workspaces.py | A3 R4, A4 R2 R3, B22 R1 R2 | rework, one failed step |
| 5 | `check_findings.py --adjudicated` regroups report items by shared quotes | check_findings.py | A3 R3, B22 R3 | regrouping by hand |
| 6 | `fold_argument_map` skips a finding that already holds a map finding; collect proposes no cross-stage merges; no `--map` to attach flags to concerns | collect.py, workspaces.py | A3 R5, A4 R6 R7 | a second collect, two scripts |
| 7 | A second `runs.py finish` after hand-off answers moves the stage's finish time | runs.py | A3 R9, B22 R8 | stage times wrong |
| 8 | arXiv DOIs have one route; "[[28]]" read as a figure; dates kept as years only | scan.py | A3 R1 R11, A4 R13 | exit 3 twice; known class (A3-codex) |
| 9 | The eLife entry leaves open source unresearched; `venues.py show` of an unknown venue prints every key | venue catalogue, venues.py | A3 R2, B22 R4 | panel briefed without the rule; known class (A5) |
| 10 | `support.py`: polarity word list, the paper's own numbers flagged, quotes with distant parts or an ellipsis not found, busy-host waits outside the budget, passages copied by hand | support.py | A3 R12, A4 R8 to R12, B22 R5 to R7 | 8 to 16 minutes, false alarms; known (A4, RM7) |
| 11 | A doubled stop after a quote; `section` never rendered | stage_findings.py | A4 R5, B22 R9 | cosmetic |
| 12 | Instructions followed as written: "When the paper has a repository, every…" with no code (174 claims left unsettled); "`action` names both" (options repeated); "Add each finding with `stage_findings.py add`" (every finding re-checked one by one); the reading worksheet's round trip against `models.py` returning new files only | manuscript-integrity-check, manuscript-peer-review, manuscript-argument-map | A3 R8, A4 R4 R15, B22 R10 | time |
| 13 | Seats' failed shell commands are not recorded | models.py | A4 R14 | a script by hand |
| 14 | A grep of runs.py's source counted as a "Run is busy" refusal | retro.py | A3 R10 | a false signal |

What held from 0.88.0's fixes: no run wrote its own decisions script, every cited sentence was sampled (A3: 43), and
hand-off answers no longer read as rebuilt workspaces.
