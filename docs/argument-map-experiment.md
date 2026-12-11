# Experiment: does a paper's argument map show what referees raise?

Branch `experiment/argument-trees`, not merged (Anton, 2026-12-10: "for the same of experiment ... treat is as
experiments that can fail, do not aupdate main yet").

The experiment ran on the branch `experiment/argument-trees`; by D13 the skill joined main as an optional stage
whose flags go to adjudication (its AM findings), with the fixes the map builders asked for below.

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

### A1 (daf-2 males), 2026-12-10

Opus 5.5's safeguards stopped the first mapping agent ("can sometimes flag biology-research-adjacent work", detail
`[bio]`) after it had written 83 nodes and no links; that partial file was committed with A3's result. The map was
then built on Fable 5.2 (D12), which read the partial file, kept the nodes it agreed with and wrote all the links,
so this map is not wholly independent of the first attempt. 91 nodes, 100 links, 13 roots, median depth 3, deepest 6.
`check` gave 35 flags, judged against `../A1/score.md`:

| Judgement | Flags | Which |
|---|---|---|
| Hit, a referee item the panel caught only partly | 3 items | R1.4 ("unstudied" against the paper's own "Gems and Riddle, who first identified the sex-dependent lifespan effects", the referee's very point); R3.1 (germline-ablated daf-2 hermaphrodites cited as living "to a level comparable to our mutant males", against "unprecedented"); R3.2 (the FOXO dependence rests on one double-mutant experiment) |
| Hit, a referee item the panel caught | 12 | R1.1a (lipids "male-specific" from males only), R2.1 (six general claims from one allele), R1.2 (lipids as cause, two claims on one staining result), R3.3 (the "canonical twofold" against a 153 % mean and medians of 14.5 and 14 days), the healthspan claim on two day-10 tests |
| New and right, no referee raised it | 9 | the paper's own hazard ratio (1.34, P=0.04) and late-survival tests against "generally comparable"; "Twice as Long" against 506.9 %; the wild-type male median 18 days in Figure 1 and 19 in Figure 4 (two cohorts under an appended curve); "new framework" and "new blueprint" with nothing under them; oocytes as the signal's source from two citations |
| Noise | 11 of 35 (31 %) | three repeats of one point (one attack flag per statistic); "fourfold" against 408 % (format); three unlinked nodes; a background claim flagged unsupported; three flags whose point a counted flag already makes |

### Verdict against the pass mark

**Passed**: 5 referee items the panel missed or caught only partly (2 in A3, 3 in A1; the mark was 3), and 23 of
66 flags noise (35 %; the mark was under half). Three things weaken it:

- The judge is the lead, who knew the scores; a second, blind judge has not checked the matches.
- Four of the five hits are items the panel had caught in part; the maps raised them sharper (the paper's own words
  against its claim), not from nothing. Only A3's R1.1 was missed outright.
- A1's map was built partly on the first, stopped attempt.

What the maps did that the panel did not: they set the paper's own sentences against its claims (a cited result
against "unprecedented", a caveat against "general-purpose", a statistic against "comparable") and caught number
conflicts no reader raised. What they cannot do: anything that needs the field (A3's Cellpose-SAM modes, A1's fatty-
acid barrier), which no structure shows.

### What the map builders found hard (to fix before a next round)

- `design` sits on the evidence node, but whether a measurement is an intervention depends on the claim; it belongs
  on the link, or `causal-from-observation` misses the plainest causal question (A1's lipids).
- `quantity` compares strings; it needs a number and a unit to compare "fourfold" with 408 %.
- Evidence "reported but never shown" (no figure, table or number) has no field.
- A non-root claim that carries others with nothing under it (A1's "110-day ceiling") is not flagged.
- One attack per statistic floods the flags; one point should be one flag.

## Against the current panel (D13), 2026-12-11

The first result was measured against the panel of 0.79.0. With the practitioner and the reference check on the
panel (0.80.0 on), the A1 Fable run caught all three items the A1 map had added. So two more maps were built, blind,
on Opus 5.5, for A4 and A5, and checked only against the items those runs still miss or catch partly:

- **A4** (36 flags, 142 nodes, median depth 2): R1.3b, the referee's confound in the cellular-origin analysis
  (collection centre against phenotype, in the Chen data), which the run missed: the map flags that same analysis's
  causal claim, "differences in centrifugation protocols ... between the two Moufarrej collection sites led to a
  significant disparity", where site and protocol are one contrast. The same kind of point in another dataset:
  **missed to partly**. Nothing on R1.2a (an explanation that fails in other datasets with the same cause) or R1.2b
  (what a new ratio adds). Noise by the lead's reading: about 4 of 36 (two one-sided flags from group names, one
  unlinked node the map held only as an answer, one quantity field used for a word).
- **A5** (18 flags, 85 nodes, median depth 3): nothing on the items the run left partly caught (data archived apart
  from the web service, a score's meaning and direction, the marker genes, how the layers relate); its flags repeat
  what the panel raised.

With A3's R1.1, which no panel has caught in full, the map adds at least one catch against the current panel, with
noise well under half. By D13 it joins main as an optional stage whose flags go to adjudication, never to a seat.
