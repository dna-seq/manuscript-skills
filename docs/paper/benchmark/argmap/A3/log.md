# Argument map of A3 (Penumbria): log

- Started 2026-12-10 13:36:01 +01:00; map checked (exit 0) and drawn 13:40:12. About 4 minutes of wall time
  for reading, writing the map in five parts, one check, one fix and the graph. Read only
  `docs/paper/benchmark/A3/paper.md` of the paper's folder.
- Result: 91 nodes, 95 links, 12 roots (10 Abstract, 2 Discussion conclusion), median depth 3, deepest 4;
  31 flags. The first check exited 0; one revision changed two fields (below), which removed two flags.

## Unclear in the method, and how I decided

- **Which Discussion claims are roots.** "Each claim of the Discussion's conclusion" was read as the last
  paragraph only (R11, R12). The earlier "First, we showed ..." / "Further ablation experiments demonstrated
  ..." sentences are Discussion claims but not the conclusion, so they are inner claims (C5, C26, C30 ...).
- **"second-best method" as a compared group (R7).** The abstract names no group; the 38% is Mouse Skull,
  where the second-best is Cellpose-SAM (E5). With `compares: [Penumbria, second-best method]` the check
  read it as one-sided, an artefact of the name; I set `compares: [Penumbria, Cellpose-SAM]`.
- **"very powerful" (C15).** First typed comparative with an invented comparison group; it states no
  comparison, so it is descriptive now.
- **A qualitative "quantity".** The Abstract says the Zernike layer corrects "defocus and tilt"; Methods
  keeps only j in {3,4,12}, "longitudinal shift, defocus, and primary spherical aberration". I used the
  `quantity` field with text values (name "aberration modes corrected") to make the two statements meet;
  the method speaks of numbers, so this stretches it.
- **Rounding.** 38% (Abstract, Discussion) and 38.1% (Results) share a quantity name, so the check flags
  them as conflicting; that flag is rounding, not a conflict. The 7 vs 6 zebrafish volumes is a real one.
- **Evidence without numbers.** "our own experiments confirm" (E17) and "We observe that FRN significantly
  reduces false positives" (E18) report measurements the paper never shows. The method has no field for
  "reported but not shown", so they are `evidence` with `system: unspecified` and no `shown_in`.
- **One sentence, several nodes.** C22/E17/CT4 are three pieces of one sentence (the claim, the authors'
  experiments, the cited paper), so the claim can be told apart from its two kinds of support.

## Unsure whether to link

- **E11 (fine-tuned Cellpose-SAM failed on Platynereis) as an attack.** The paper raises it itself and
  answers it (replicated, SAM-specific, earlier Cellpose fine, report zero-shot), so `attacks` C1 with
  answered_by [E12, C4, CT1, E13]; E13 also `qualifies` R6, since "outperforms Cellpose-SAM on all four"
  is against zero-shot Cellpose-SAM on that dataset.
- **E20 (Zernike stabilizes folds "except for the Mouse Skull dataset").** Both support and caveat; mapped
  as `attacks` C26 answered by C27 ("the SGG layer specifically addresses this outlier"), with E19 as the
  support.
- **E23 (the two ablations used different baselines).** The paper notes it and only says why ("how we
  developed these modifications in turn"), which I did not count as an answer: unanswered attack on C26 and C30.
- **C19 (threshold seeding fluctuates, GPU pipeline "auxiliary").** Linked as an unanswered attack on R2's
  "permitting end-to-end GPU inference"; the supplementary ablation (E16) is where it is measured, not an answer.
- **C20 (needs training data, postprocessing must be tuned)** attacks R1 ("general-purpose") and R10
  ("easily and quickly trained"), and qualifies R12. Whether it attacks R1 is my reading of "general-purpose".
- **C24 (FRN a necessity) to R11.** The conclusion does not name FRN; I linked it because the paper presents
  FRN as what makes native 3D training work. Weak.
- **C26 to R1.** "across different imaging conditions" matches R1's "imaging conditions"; linked.
- **E1/E2 (datasets) to C1.** Three of four datasets are nuclei (Platynereis, Mouse Skull, Parhyale nuclei);
  the paper never presents this as a limit, so no `qualifies` on R1's "morphologically distinct cell
  populations". A referee might raise it; the map cannot without adding a node the paper does not state.
- **Left unlinked:** C28 (first learnable Zernike phase mask; the paper ties it to nothing), C37, C38
  (padding and crop sampling improve results; stated, never tied to a claim), E28 (120,000 iterations; not
  tied to "quickly trained" by the paper).
