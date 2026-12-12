# The argument map's second reading, against an independent judge

Per map: the items the gate kept as findings and held back to the graph, by the judge's label (right: a real problem; repeat: one another item names at the same place; noise). Written by `second_reading.py`.

| Map | Items | Right kept / held | Repeat kept / held | Noise kept / held |
|---|---|---|---|---|
| A1 | 23 | 9 / 1 | 1 / 1 | 0 / 11 |
| A3-086 | 42 | 10 / 3 | 1 / 3 | 3 / 22 |
| A3 | 19 | 8 / 4 | 0 / 1 | 0 / 6 |
| A4-086 | 19 | 3 / 0 | 0 / 0 | 3 / 13 |
| A4 | 13 | 5 / 2 | 1 / 0 | 0 / 5 |
| A5 | 13 | 4 / 2 | 2 / 0 | 0 / 5 |
| B1 | 13 | 6 / 0 | 0 / 0 | 0 / 7 |
| B21 | 15 | 1 / 0 | 0 / 0 | 4 / 10 |
| B22-086 | 8 | 1 / 1 | 1 / 0 | 1 / 4 |
| B22 | 8 | 1 / 0 | 0 / 0 | 3 / 4 |
| B23 | 14 | 3 / 1 | 0 / 0 | 3 / 7 |
| All | 187 | 51 / 14 | 6 / 5 | 17 / 94 |

Noise removed: 94 of 111 (85 %). Right kept: 51 of 65 (78 %). Findings: 187 flags' items before, 74 after.

## What it shows

Two readers, each a fresh agent given the paper and the flagged items and nothing of the runs, the referees or each
other: one filled the worksheets (`<MAP>.yaml`), the other labelled the items (`<MAP>.labels.yaml`). On all eleven
maps the gate holds back 94 of 111 items the judge called noise and keeps 51 of 65 it called right; the stage's
findings fall from 187 to 74, of which 17 are still noise (23 %, against 59 % before). The 14 right items held back
are mostly minor and on the A papers. An item whose reader copied an answer and still wrote a change is kept, the
answer taken as partial (one B21 item; on the 0.88.0 reruns, three right points had been held that way).

The catches the maps had added: A4's causal-from-observation groups (the Chen and Zhu points) are kept on both
maps. A3 AM-4, the 2D-aggregation sentence the maps-085 score counted as a partial catch of R2.3, is held back:
both readers called it no problem, and the referee point itself was judged mistaken (`points/A3.yaml`). Per paper
the gate does least on B21, B22 and B23, where the map has few right items and the reader kept some noise.
