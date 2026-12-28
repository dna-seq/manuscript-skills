# Where the run struggled: the signals (20261228T092456Z-3f93f8c8)

What the run left, read by `retro.py collect`. Nothing here is judged yet: each signal becomes a defect in RETRO.yaml, or goes to `not_defects` with why.

| Kind | Count |
|---|---|
| failed_command | 2 |
| stage_time | 5 |
| attempts_by_design | 3 |
| dismissed | 7 |
| helper_script | 14 |
| tool_error | 3 |
| log_line | 2 |

## failed_command

- **failed-command-942310** manuscript-argument-map command 3 (exit 2): uv run --script <data>/manuscript-bench/codex-home-0102/plugins/cache/manuscript-skills/manuscript-skills/0.102.0/skills/manuscript-argument-map/scripts/argmap.py check <data>/manuscript-b → prior-neuroprotection-in-animals: background is for a claim that is no root (what the paper takes as known).
- **failed-command-555bcb** manuscript-integrity-check command 11 (exit 1): uv run --script <data>/manuscript-bench/codex-home-0102/plugins/cache/manuscript-skills/manuscript-skills/0.102.0/skills/manuscript-deslop/scripts/style_profile.py <data>/manuscript-bench/ → t, at this threshold. | - Over-compression and chopping (K2): **Never cut** a unit, a denominator, an n, a condition, a result, or the qualifier that makes a claim true. **Do not chop** sentences into fragments for rhythm, or turn reasoning

## stage_time

- **stage-time-242103** manuscript-argument-map: 24.4 minutes, status completed
- **stage-time-2fc973** manuscript-integrity-check: 23.6 minutes, status partial
- **stage-time-306854** manuscript-peer-review: 40.6 minutes, status completed
- **stage-time-90575e** manuscript-reference-check: 19.5 minutes, status partial
- **stage-time-9c044b** manuscript-reporting-check: 11.0 minutes, status partial

## attempts_by_design

- **attempts-by-design-b04169** manuscript-integrity-check: 4 numbered attempts with an edit, answer or command recorded since the one before: arithmetic.2.txt, printed-arithmetic.2.py, scan.2.json, scan.2.md
- **attempts-by-design-2c4f24** manuscript-reference-check: 1 numbered attempts with an edit, answer or command recorded since the one before: claims.2.yaml
- **attempts-by-design-eb45c7** manuscript-reporting-check: 2 numbered attempts with an edit, answer or command recorded since the one before: findings.2.json, stage-report.2.md

## dismissed

- **dismissed-081c2c** manuscript-integrity-check: Results (79), Figure 8 and Figure S38: The seven follow-ups do add up. — dismissed: Three in the main figure plus four in the supplement account for seven.
- **dismissed-9143a7** manuscript-integrity-check: Statistical Analysis and Methods: The two overlap test names do not prove inconsistent analyses. — dismissed: A one-sided Fisher test and a hypergeometric tail can agree under the same margins.
- **dismissed-edcdb6** manuscript-peer-review: Referee 1, overlap (EV-6): Figure 3 does not itself claim a majority of pairs — dismissed: It says multiple partners per mutant. The Abstract does say most pairs. The independent concern about the reference distribution remains in the review.
- **dismissed-e56821** manuscript-peer-review: Referee 3, reproductive state (FP-3): The Discussion does not assign opposite growth and defense allocations to the two groups — dismissed: It proposes a shared shift. The separate concern about tissue composition in whole-worm RNA remains.
- **dismissed-2f7151** manuscript-reference-check: support.py A22: Apparent reversal in the developmental study — dismissed: The negative clause concerns tissue-specific knockdown. The positive developmental result concerns a different contrast.
- **dismissed-b9aeeb** manuscript-reference-check: support.py A10: A possible conflict with the earlier lifespan ordering — dismissed: The cited abstract confirms the earlier comparison but gives neither the detailed order nor the concentration. That leaves these details open.
- **dismissed-1f210e** manuscript-reporting-check: check_availability.py: A software rule for Tools and Resources might apply. — dismissed: The requested article type is Research Article. The viewer is ancillary, and tximport is cited software.

## helper_script

- **helper-script-4a68bb** manuscript-integrity-check/printed-arithmetic.2.py: 26 lines in the run folder
- **helper-script-6f52f5** manuscript-integrity-check/printed-arithmetic.py: 26 lines in the run folder
- **helper-script-c6d004** manuscript-integrity-check/test-pearson.py: 17 lines in the run folder
- **helper-script-25e752** manuscript-peer-review/check-drafts.py: 12 lines in the run folder
- **helper-script-a7dc3d** manuscript-peer-review/record-verdicts.py: 80 lines in the run folder
- **helper-script-f07305** manuscript-peer-review/refine-format.py: 14 lines in the run folder
- **helper-script-da9ccf** manuscript-reference-check/link-claims.py: 39 lines in the run folder
- **helper-script-e6aa11** A8-longevity-expression-events.jsonl: shell: the agent wrote printed-arithmetic.py
- **helper-script-7b83ea** A8-longevity-expression-events.jsonl: shell: the agent wrote link-claims.py
- **helper-script-9fb7c9** A8-longevity-expression-events.jsonl: shell: the agent wrote printed-arithmetic.2.py
- **helper-script-801d26** A8-longevity-expression-events.jsonl: shell: the agent wrote test-pearson.py
- **helper-script-ba2b0f** A8-longevity-expression-events.jsonl: shell: the agent wrote check-drafts.py
- **helper-script-56f5e0** A8-longevity-expression-events.jsonl: shell: the agent wrote refine-format.py
- **helper-script-e30970** A8-longevity-expression-events.jsonl: shell: the agent wrote record-verdicts.py

## tool_error

- **tool-error-15b7b9** A8-longevity-expression-events.jsonl: command (exit 1): … write_stage \""'$ic" && smell "$ic" → - Cuts that drop the link (K3): When you delete "Additionally," or a participle tail, the logical link it carried must survive: restore it with a fitting connective, an echoed key noun (old information first, new last), or by merging the tw
- **tool-error-9db261** A8-longevity-expression-events.jsonl: command (exit 1): … date; ls "$H"; tail -3 "$H/mapper/seat-run.stdout.txt" | cut -c1-245; grep -nE '"'exit [1-9]|fail|missing|trunc|error' run-log.md | cut -c1-215; cat contamina → 171:10:47:23  Integrity report style_profile exit 1 for repeated short declaratives (C16, seven in scientific group). Reconnecting reasoning in each flagged paragraph including the correction count, keeping quotes a | I have no specific rec
- **tool-error-423875** A8-longevity-expression-events.jsonl: command (exit 2): … } → --- output (1 lines; whole: <data>/manuscript-bench/A8-longevity-expression/reviews/20261228T092456Z-3f93f8c8/manuscript-argument-map/commands/0003.stdout.txt) --- | prior-neuroprotection-in-animals: background is for a claim that is no roo

## log_line

- **log-line-a1b24e** run-log.md:133: 10:39:04  First sed command to patch the integration missed an extra parenthesis so output repeated the old values. Corrected the exponent on the return line and reran before registering. Cross-checking p_r.
- **log-line-415f7c** run-log.md:305: 11:09:54  Elapsed from contamination at 10:22:45 through validation return at 11:09:44 CET = 46m59s. Worst friction: the zero-command mapping brief made the first seat unable to read its files, number_check missed the main inconsistencies and my first independent p calculation was off by one, and th
