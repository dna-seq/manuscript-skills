# Time and tokens of the benchmark runs

Time: each stage's start to finish in run.json, and the run's span from its first stage's start to its last stage's
finish; stages overlap, so their times do not add up to the span. Sessions: the referees, critics and readers that
models.py started (seat-run.json), failed ones included. Codex records their tokens, Claude their price in US dollars
at the API's rates. The coordinating agent's own tokens and price are in no record, so each total is a lower bound.

`--also NAME=RUN` adds a run kept elsewhere, such as an improve run whose folder is not committed.

| Run | Stages timed | Span, min | Sessions | Answered | Input tokens | of them cached | Output tokens | Claude sessions, USD |
|---|---|---|---|---|---|---|---|---|
| A1 | 0 |  | 3 | 3 |  |  |  | 3.26 |
| A1-fable | 3 | 33 | 5 | 5 |  |  |  | 7.57 |
| A3 | 2 | 30 | 8 | 8 |  |  |  | 5.93 |
| A3-086 | 5 | 15 | 5 | 5 | 1,971,613 | 1,846,528 | 32,236 | |
| A3-088 | 5 | 36 | 7 | 7 | 6,734,144 | 6,482,304 | 104,360 | |
| A3-codex | 2 | 16 | 9 | 0 |  |  |  | |
| A3-codex-2 | 4 | 16 | 9 | 9 | 1,326,205 | 1,173,632 | 4,946 | |
| A3-codex-3 | 2 | 14 | 11 | 0 | 1,519,764 | 1,333,888 | 6,037 | |
| A3-codex-4 | 2 | 13 | 7 | 7 | 2,841,392 | 2,571,264 | 53,553 | |
| A4 | 3 | 30 | 5 | 5 |  |  |  | 6.83 |
| A4-086 | 3 | 14 | 5 | 5 | 2,145,704 | 1,989,632 | 34,708 | |
| A4-088 | 5 | 35 | 7 | 7 | 10,192,991 | 9,840,000 | 113,460 | |
| A5 | 3 | 41 | 8 | 5 |  |  |  | 8.01 |
| B1 | 3 | 19 | 4 | 4 |  |  |  | 4.15 |
| B21-codex | 5 | 13 | 5 | 5 | 1,602,992 | 1,464,832 | 31,731 | |
| B22-086 | 4 | 15 | 5 | 5 | 1,102,987 | 1,003,648 | 22,818 | |
| B22-088 | 6 | 30 | 7 | 7 | 5,347,581 | 5,119,488 | 77,522 | |
| B22-codex | 3 | 16 | 4 | 4 | 1,243,306 | 1,116,288 | 28,207 | |
| B22-fable | 3 | 29 | 4 | 4 |  |  |  | 6.12 |
| B23-codex | 3 | 16 | 4 | 4 | 2,041,205 | 1,888,128 | 40,901 | |
| plugin paper, whole improve run | 15 | 102 | 14 | 14 |  |  |  | 8.16 |

| Stage | Runs | Median, min | Range, min |
|---|---|---|---|
| manuscript-argument-map | 7 | 8.4 | 4.2 to 19.8 |
| manuscript-coauthors | 1 | 1.5 | 1.5 to 1.5 |
| manuscript-dashboard | 1 | 22.1 | 22.1 to 22.1 |
| manuscript-deslop | 1 | 4.3 | 4.3 to 4.3 |
| manuscript-figures | 1 | 5.1 | 5.1 to 5.1 |
| manuscript-improve | 1 | 101.6 | 101.6 to 101.6 |
| manuscript-integrity-check | 20 | 13.3 | 3.8 to 34.8 |
| manuscript-journal-adapt | 1 | 5.7 | 5.7 to 5.7 |
| manuscript-journal-select | 1 | 12.7 | 12.7 to 12.7 |
| manuscript-peer-review | 20 | 13.9 | 9.9 to 33.6 |
| manuscript-policy-fit | 7 | 0.7 | 0.1 to 9.6 |
| manuscript-prose-edit | 1 | 7.1 | 7.1 to 7.1 |
| manuscript-reference-check | 10 | 20.0 | 3.1 to 34.0 |
| manuscript-reporting-check | 8 | 9.2 | 4.0 to 28.8 |
| manuscript-story | 1 | 20.3 | 20.3 to 20.3 |
