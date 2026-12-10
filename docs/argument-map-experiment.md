# Experiment: does a paper's argument map show what referees raise?

Branch `experiment/argument-trees`, not merged (Anton, 2026-12-10: "for the same of experiment ... treat is as
experiments that can fail, do not aupdate main yet").

## Question

A fresh agent, blind to the reviews, maps a paper's argument (`skills/manuscript-argument-map`); `argmap.py check`
reads only the map's structure. Do its flags catch referee points the referee panel missed?

## Set before any run

- Papers: A1 and A3 of `docs/paper/benchmark/`, whose referee points are already scored against the panel
  (`score.md`, `misses.md`).
- Each flag is judged by the lead against the referees' items: **hit** (it raises a scored item), **new and right**
  (a real issue in the paper no referee raised, checked in the paper), **noise** (wrong, or a fault of the map).
- **Success:** across both papers, the flags hit at least 3 referee items that the panel missed or caught only
  partly, and fewer than half of all flags are noise.
- **Failure** otherwise. Either way the result is written here with why.

## Results

### A3 (Penumbria), 2026-12-10

A fresh agent built the map from the paper alone in about five minutes: 91 nodes, 95 links, 12 root claims, median
depth 3 (not shallow). `check` gave 31 flags, judged by the lead against `../A3/score.md` (files under
`docs/paper/benchmark/argmap/A3/`):

| Judgement | Flags | Which |
|---|---|---|
| Hit, a referee item the panel missed or caught partly | 2 items | R1.1 (missed: training data is the bottleneck) and R2.5 (partly: no generalisation test), both from the paper's own caveat "effectiveness depends on the availability of training data" left unanswered against "general-purpose" and "easily and quickly trained" |
| Hit, a referee item the panel already caught | 10 | R2.2 (gains of the components not attributed: four single-support and citation-only flags), R2.6 (the Zernike ablation), R2.7 (unablated choices: FRN normalisation, the SGG tuning) |
| New and right, no referee raised it | 8 | "defocus and tilt" in the Abstract against modes 3, 4 and 12 (no tilt) in the Methods; seven zebrafish volumes against six; end-to-end GPU inference against a pipeline the paper calls auxiliary; downstream uses never tested; "easily and quickly trained" with no numbers; two "first" claims citing no prior work; the distance-regression benefit resting on "we found" alone |
| Noise | 12 of 31 (39 %) | two comparisons flagged one-sided because the map did not link Table 2 (which holds all three methods); 38 % against 38.1 % (rounding); four unlinked nodes; three structural flags with nothing behind them (R7, R12, citation-only background) |

Partial verdict: 2 counted hits (the pass mark is 3 across both papers), noise under half. The structure found
the referee's main framing point that the panel missed, from the paper's own words, and two factual conflicts no
reader raised. The map builder found the method's fields fit biology better than software papers (evidence
"reported but not shown" has no field; group names drive the one-sided flag), which is where the noise came from.

### A1 (daf-2 males)

Not built: Opus 5.5's safeguards stopped the mapping agent ("can sometimes flag biology-research-adjacent work",
detail `[bio]`). Waiting on the maintainer's word on another model for the biology papers.
