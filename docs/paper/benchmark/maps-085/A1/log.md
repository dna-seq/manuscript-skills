# A1 argument map: log

- Model: Fable 5.2 (`claude-fable-5-2`), one agent, no sub-agents.
- Plugin: the frozen 0.85.0 checkout; nothing under `skills/` changed.
- Time: `date` read 04:11:15 at the start and 04:17:06 after the graph (2026-12-11, CET): about 6 minutes of
  working time. The coordinator said a usage limit had stopped an earlier attempt; the folder held only `paper.md`
  when this one started, so nothing was carried over.
- Read: `SKILL.md` and `references/method.md` whole, then `paper.md`. Nothing else under `docs/paper/`, no web.
  I also read `argmap.py`'s `norm`, `measure`, `agree` and `check` to learn how quotes and quantity values are read.
- Commands (from `skills/manuscript-argument-map`): `check` exited 0 on the first run (no refusals, 27 flags,
  `flags.md`); `findings --run .../A1/run` wrote 27 records; `graph --md graph.md --html graph.html`.
- The map was written in one Write and three shell appends (the brief said Edit calls; a heredoc append did the
  same job in smaller pieces). It was not changed after `findings`, so map, flags and findings agree.

## What was unclear in the method, and what I decided

1. **"Every claim of the Abstract is a root" and background sentences.** The Abstract's first three sentences are
   background (aging is universal, IIS inhibition long established, the hermaphrodite focus). I made them roots
   B0, B1, B2 as the rule says. They rest on citations or a stated assumption only, so the check gives each a major
   "unsupported" finding. These three are an effect of the rule, not a fault of the paper; the method could say
   whether background claims are roots.
2. **One `type` per claim.** "it fuels a male-specific metabolic reprogramming that uncouples aging from stunted
   growth" is causal (fuels) and comparative (male-specific). I typed it comparative (A4), because male-specific
   is what the evidence can be read against, and put the causal lipid claim in A5 ("to support sustained somatic
   preservation"). A1 ("amplified by male-specific biology") is comparative for the same reason; sex was not
   manipulated.
3. **Design on a link, and "an intervention on any route counts".** The oil red O measurements are an intervention
   for "daf-2 males accumulate more lipids" (R2) and an observation for "lipids contribute to long life" (D12), the
   method's own example. Had R2 been placed under D12, the default intervention design on E22/E23 to R2 would have
   hidden that. So E22 and E23 link straight to D12 with `design: observation`, and R2 carries only the
   reprogramming claim (D13 to A4). Same for the oocyte claim D9: the only data of the paper that bears on it is
   the male against hermaphrodite survival (E12), linked with `design: observation`; the warrant is mine, since the
   paper says only "our data presented here".
4. **Median and mean under one quantity name.** The paper says "fourfold" without naming the statistic and reports
   408.3 % (median) and 360.3 % (mean). I used one name ("male daf-2 lifespan extension"), likewise for the
   hermaphrodite extension (twofold claimed, 153.1 % mean reported; medians 14.5 against 14 days) and for the
   heading's "twice as long" (506.9 % median, 310.7 % mean). The method does not say whether two statistics of one
   comparison are one quantity.
5. **Two cohorts, one quantity.** Wild-type male median is 18 days in Figure 1 and 19 days in Figure 4. Same name,
   so a major conflicting-quantity finding; it is two experiments, and the flag mainly points at the Figure 4 curve
   borrowed from Figure 1 (K4).
6. **Quantity values as words.** "doubled" and "twice" are read as ratios only with `unit: fold`, which I added;
   the flag text then prints "doubled fold" and "twice fold". "nearly fourfold" does not parse, so D6 has
   `fourfold`.
7. **A citation that cuts against a claim without the paper saying so.** Hsin and Kenyon's germline-ablated daf-2
   hermaphrodites living "to a level comparable to our mutant males" is offered as consistent with the paper, yet
   it bears against "previously unobserved in metazoans" (Z1). I mapped it as support for D8 and D9 and as an
   unanswered attack on Z1. Gems and Riddle's longer-lived daf-2 males attack the novelty claim A2; the paper
   answers that (D2), so it is `answered_by`. The method says "the paper itself states something against the
   target"; whether the paper must frame it as against is not said.
8. **Evidence that contradicts with "however".** The hermaphrodite median "comparable" to wild type is an attack on
   RH answered by the mean and the logrank test (E3, E4), as the sentence itself does.
9. **Method statements as caveats.** Temperature (K1), the transfer schedule by sex (K2), heat-shock generation of
   daf-16 and double-mutant males (K3), the Figure 4 curve appended from Figure 1 (K4), peroxide on day 1 males
   only (K5), a 15 mM condition in the Methods that the Results do not report (K9), lower lipid at day 1 (K6): all
   `qualifies`, following the method's list of scope statements. `qualifies` raises no flag, so K4 and K9 show only
   on the map.
10. **Left out.** Cited background that motivates an experiment and supports no claim (impaired motility and
    oxidative-stress resistance of daf-2 hermaphrodites; Gems and Riddle on wild-type males; Kirkwood), the strain
    sources, and the remaining percentile statistics. Wild-type males outliving wild-type hermaphrodites (E8) is in
    the map and unlinked, since the paper notes it ("Interestingly") and uses it nowhere.
11. **Where "These findings" and "This provides" point.** A7 rests on A1 and I2, Z2 and Z3 on Z1: the paper gives no
    more specific support, so these roots are deep and thin rather than unsupported.
