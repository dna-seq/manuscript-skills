# A second, blind judge of the benchmark scores

Full / partly / missed per run. Written by `second_judge.py`; the packets, the brief and which report was which run are described there and in `second-judge/`.

| Run | First judge | Second judge | Same verdict |
|---|---|---|---|
| A1-fable | 18 / 1 / 1 | 15 / 4 / 1 | 17 of 20 |
| A1 | 11 / 5 / 4 | 9 / 5 / 6 | 14 of 20 |
| A3-088 | 10 / 7 / 4 | 5 / 8 / 8 | 12 of 21 |
| A3-086 | 7 / 10 / 4 | 3 / 9 / 9 | 12 of 21 |
| A3-codex | 9 / 6 / 6 | 2 / 9 / 10 | 10 of 21 |
| A3 | 8 / 4 / 9 | 3 / 7 / 11 | 13 of 21 |
| A3-codex-4 | 6 / 9 / 6 | 2 / 9 / 10 | 11 of 21 |
| A4-086 | 11 / 3 / 0 | 7 / 5 / 2 | 9 of 14 |
| A4 | 11 / 2 / 1 | 8 / 4 / 2 | 10 of 14 |
| A4-088 | 11 / 3 / 0 | 7 / 6 / 1 | 9 of 14 |
| A5 | 14 / 5 / 0 | 14 / 3 / 2 | 13 of 19 |

- All points: the same verdict on 130 of 206 (63 %), the second judge lower on 71 and higher on 5; weighted kappa 0.57. Raised in full or in part: 171 by the first judge, 144 by the second; in full: 116 and 75.
- Sound points: the same verdict on 93 of 148 (63 %), the second judge lower on 52 and higher on 3; weighted kappa 0.45. Raised in full or in part: 139 by the first judge, 128 by the second; in full: 109 and 69.

The judge was a fresh Claude Opus 5.6 session per paper (2026-12-25), with no network and nothing but its folder. It is
not of another model family: Codex, the first choice, had no credits. The first judge, the lead agent, was Claude too.

It was run twice. The first packets held the findings only and gave the same verdict on 122 of 206 points (59 %), with
73 raised in full and 138 in full or in part (`second-judge/findings-only/`). Those scores showed that the first judge
had also counted points made only in the reports' prose, so the packets were built again with the prose, and the table
above is that second run. The two runs of the judge read the same findings, so they are not independent.

The brief tells the judge to take the lower of two equally fair verdicts; the first judge had no such rule, which can
account for part of the difference. A report's length and headings may still tell a careful reader that two reports
came from different versions; the judge was told not to guess.
