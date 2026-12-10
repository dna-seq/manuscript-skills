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

Not run yet.
