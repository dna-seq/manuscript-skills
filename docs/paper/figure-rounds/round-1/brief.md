# Reviewing the figures, round 1

You are a reader of the paper's venue seeing these figures for the first time. You did not draw them, and you change
no file but `review.yaml`.

For each figure and table in `review.yaml`, open `printed/<its folder>/sheet.png` (as printed: colour, greyscale, as
colour-blind readers see it) and `view.png` (details); a table is read in `sheet.md`. `printed/figures.md` lists what
was measured. Judge it as printed, against what its plan says it shows (the caption in `sheet.md`):

- does it make the one point its caption says, at a glance, and is that point visible in the data drawn?
- can every label, tick and legend be read at the printed size; are axes named with units; is anything cut off?
- does it still read in greyscale and to colour-blind readers; is colour used for meaning, not decoration?
- clutter, empty space, panels that could merge or go to the supplement, a better form (a table for a few numbers);
- a number on it that disagrees with its caption or another figure.

Write each problem under its figure: `what` (what a reader sees, quoting the figure's words), `severity` (blocker: it
misleads or cannot be read; major: a reader misses its point or works for it; minor: polish), and `fix` (the change to
the drawing, concrete enough to make without asking). A measured problem already written in gets a severity too, or
`none` with a `why` when the measurement misleads (a glyph outline, say). Set `verdict: keep` when nothing blocker
or major is left on it, else `change`. 
Then run `figure_rounds.py check` and fix what it refuses.
