# A blind judge of another model family

Full / partly / missed per run. Written by `second_judge.py`; the packets, the brief and which report was which run are described there and in `second-judge/`.

| Run | First judge | Second judge | Same verdict |
|---|---|---|---|
| A1-fable | 18 / 1 / 1 | 12 / 7 / 1 | 14 of 20 |
| A1 | 11 / 5 / 4 | 6 / 7 / 7 | 10 of 20 |
| A3-088 | 10 / 7 / 4 | 4 / 10 / 7 | 10 of 21 |
| A3-086 | 7 / 10 / 4 | 2 / 11 / 8 | 10 of 21 |
| A3-codex | 9 / 6 / 6 | 1 / 10 / 10 | 9 of 21 |
| A3 | 8 / 4 / 9 | 2 / 7 / 12 | 10 of 21 |
| A3-codex-4 | 6 / 9 / 6 | 0 / 10 / 11 | 10 of 21 |
| A4-086 | 11 / 3 / 0 | 5 / 9 / 0 | 8 of 14 |
| A4 | 11 / 2 / 1 | 8 / 4 / 2 | 10 of 14 |
| A4-088 | 11 / 3 / 0 | 7 / 6 / 1 | 10 of 14 |
| A5 | 14 / 5 / 0 | 11 / 6 / 2 | 10 of 19 |

- All points: the same verdict on 111 of 206 (54 %), the second judge lower on 88 and higher on 7; weighted kappa 0.47. Raised in full or in part: 171 by the first judge, 145 by the second; in full: 116 and 58.
- Sound points: the same verdict on 76 of 148 (51 %), the second judge lower on 69 and higher on 3; weighted kappa 0.32. Raised in full or in part: 139 by the first judge, 129 by the second; in full: 109 and 50.
- The two blind judges, Claude and Codex: the same verdict on 172 of 206 (83 %), Codex lower on 25 and higher on 9; weighted kappa 0.81.

The judge was a fresh Codex session per paper (gpt-6.2-sol, high reasoning effort, 2026-12-27), of another model family
than the first judge and the first blind judge, both Claude. It was given the same packets as the Claude judge's second
run and the same brief, so it too was told to take the lower of two equally fair verdicts. Its sandbox let it write only
in its folder and gave its commands no network; its event log shows no command that read a file outside that folder.
Six of the eleven runs were made in Codex, its own family (A3-codex, A3-codex-4, A3-086, A3-088, A4-086, A4-088), and
the packets did not say which. On those six the Codex judge counts 75 points as raised in full or in part and the Claude
judge 72; on the five runs made in Claude, 70 and 72. In full it is the lower of the two on both groups: 19 against 26,
and 39 against 49. Neither judge clearly favours its own family.

The two blind judges were given the same points, split by the first judge, and neither saw the other's verdicts.
