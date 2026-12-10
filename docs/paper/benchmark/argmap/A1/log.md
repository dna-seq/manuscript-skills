# A1 argument map: log

- Model: Fable 5.2 (`claude-fable-5-2`), as a subagent. Read only `skills/manuscript-argument-map/` (SKILL.md,
  method.md, argmap.py) and `docs/paper/benchmark/A1/paper.md`. No web search.
- Time: started 13:49 CET, check and graph done 13:54 CET, 2026-12-10 (about 6 minutes with this log, by `date`). The check
  exited 0 on its first run.
- An `argument.yaml` was already in this folder when I started (committed in a7e750e, 83 nodes, no `links`
  section): apparently an earlier attempt that was cut off. It is replaced in the working tree, not committed;
  `git diff` shows the change and `git checkout` restores the old file. I read it, kept the nodes I agreed with after my own
  reading of the paper, and rewrote the file whole (changes: the Abstract's reprogramming sentence split in two,
  the opening claim of the Discussion no longer a root, the DAF-16 sentence made a claim with its statistics under
  it, the ratios split into median and mean, several nodes added). All links are mine.
- Result: 91 nodes, 100 links, 13 roots, median depth 3, deepest 6, 35 flags.

## Unclear in the method, and how I decided

1. **`design` is a property of the evidence, but "observation" is defined against "the factor the claim is about".**
   The lipid staining compares daf-2 with wild type (an intervention on genotype, for R4), yet the Abstract's claim
   A6 is that the lipids support somatic preservation, and lipids were never manipulated. One node has one design. I
   set design against the most specific claim the evidence is linked to (R4), so `causal-from-observation` does not
   fire for A6, D8 or D10, although a referee would ask exactly that. The same holds for A2 ("amplified by
   male-specific biology"): only the male-against-hermaphrodite comparisons (E6a, E6b, E7) are marked observation.
2. **When is a rounded claim "the same quantity" as a measured ratio?** I gave "fourfold" / "twofold" / "twice as
   long" and the measured median and mean ratios one name per pair of groups, with the values as the paper writes
   them. So the check flags all three pairs; for male daf-2 against wild type the median (408.3 %) agrees with
   "fourfold" and only the mean (360.3 %) differs, so that flag is partly a matter of format.
3. **Wild-type male median 18 days (Figure 1) and 19 days (Figure 4)** carry one quantity name. They are two
   experiments; the flag is a question about cohorts, not an error in the paper.
4. **Roots.** "Each claim of the Discussion's conclusion" I read as the last paragraph only (S1, S2, S3). The
   Discussion's opening claim (S4) is not a root; it supports A3, which it restates. The Abstract's background
   sentence on the pathway (A1) is a root because the method says every claim of the Abstract is; it rests on
   citations only, and the check calls that `unsupported`, not `citation-only`. The Abstract's first sentence
   (ageing is universal) I left out as no claim of the paper's.
5. **One sentence, two claims.** "it fuels a male-specific metabolic reprogramming that uncouples aging from stunted
   growth" is split into A5 (comparative: male-specific) and A5c (the uncoupling), since one node takes one type.
   A2 ("amplified by male-specific biology") I typed causal rather than comparative.
6. **Kinds for scope statements.** Methods and legend statements that only limit scope (temperature Q1, day 1 males
   Q2, the appended daf-2 curve Q3, heat-treated parents Q4) have no kind of their own; I made them `evidence`
   with no design, linked by `qualifies` only.
7. **Is an attack only what the paper offers as a caveat?** I also linked statements the paper makes elsewhere that
   go against a claim without being presented as caveats (see below).

## Links I was unsure of

- **Q3 (the daf-2 male curve in Figure 4 is "appended from figure 1 for visual reference")** qualifies R8 and is
  not support for it. So R8's "notably shorter than the male daf-2 mutants" has no evidence that measured male
  daf-2 beside the others, and the check flags the comparison as one-sided. Counting the Figure 1 data as support
  would remove the flag.
- **CI9 (Hsin and Kenyon: germline-ablated daf-2 hermaphrodites reach "a level comparable to our mutant males")**
  attacks A3 ("unprecedented extreme") and S1 ("previously unobserved in metazoans"), unanswered. The paper offers
  it as consistent with its work, not as a caveat; it also supports D7 (oocytes).
- **CI14 (Gems and Riddle noted the daf-2 male advantage)** attacks A3, answered by D15 ("a far more focused genetic
  expansion"), and attacks AS2 ("leaving the impact of sex unstudied"), unanswered.
- **X1 to X4** (higher hazard, lower late survival in daf-16 and double-mutant males) attack R8's "generally
  comparable", unanswered: four flags for one point.
- **E4a** (hermaphrodite medians comparable) attacks RH, answered by the mean and the logrank test (E4b, E5).
- **Unlinked on purpose:** E8 (wild-type males outlive wild-type hermaphrodites; the paper says "Interestingly" and
  ties it to nothing), CI5 (hermaphrodite motility impaired: sets up the question, supports nothing), CI7 (Gems and
  Riddle on wild-type males: background to the DAF-16 question).
- **AS1** (hermaphrodite models tie longevity to restricted growth) supports A5c; **AS2** supports A3; **AS3**
  (impaired motility may mean poor health) and CI6 support R6. The paper states each as framing, not as an argument.
- **D2 (the 110-day ceiling)** has nothing under it: no Results sentence gives 110 days. It supports D1, S4, D14 and
  S2 as the paper words it ("By identifying ..."). No flag shows this, since D2 is a leaf claim and not a root.
- **D14** ends a paragraph and supports no root; **D7** likewise.
