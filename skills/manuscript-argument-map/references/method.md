# Building a paper's argument map

The map is the paper's own argument, not your view of it: what it claims, what it offers for each claim, and what
it says against itself. Every node quotes the paper. Judgement comes later, from `argmap.py check`, which reads only
the map's structure; so the map must say what the paper says and no more, and leave out nothing the paper offers.

## Nodes

Each node is one statement the paper makes, quoted word for word (`quote`), with its section and a short
paraphrase (`text`) in your own plain words.

- `kind`:
  - `claim`: a statement the paper asks the reader to accept: a finding, an interpretation, a conclusion.
  - `evidence`: something the paper reports having measured, computed or observed itself, with its figure,
    table or number where it gives one (`shown_in: "Figure 2B"`).
  - `citation`: support the paper takes from other work.
  - `assumption`: something the argument needs and the paper states without support.
- `root: true` on each claim of the title and the Abstract, and on each claim of the Discussion's conclusion. A
  root may also stand in the Results when the Abstract repeats it.
- `type` on a claim, as the wording makes it:
  - `causal` (causes, drives, fuels, is required for, mediates, because);
  - `comparative` (differs, more than, specific to, unlike, outperforms);
  - `general` (in all, universal, establishes X as a determinant, across, robust);
  - `novel` (first, unprecedented, previously unknown, new);
  - `descriptive` (anything else).
- `strength` on a claim: `strong` (establish, demonstrate, prove, unprecedented, strictly), `plain`, or `hedged`
  (suggest, may, consistent with).
- On a `comparative` claim, `compares`: the groups or conditions it sets against each other, in short names
  (`[male daf-2, hermaphrodite daf-2]`).
- On evidence, `about`: the groups or conditions it measured, in the same short names; `design`: `intervention`
  (the paper changed something and measured the effect: a mutant, a treatment, an ablation, a knock-down) or
  `observation` (it measured without manipulating the factor the claim is about); `system`: the model, strain,
  allele, dataset or cohort it was measured in.
- `quantity` on any node that states a number for something the paper states elsewhere too: `{name: short name,
  value: "4", unit: "fold"}`. Use the same name each time the paper speaks of the same quantity.

## Links

- `supports`: the source node gives a reason to accept the target. Add `warrant`: one sentence on why it bears on
  it, in the paper's terms.
- `attacks`: the paper itself states something against the target: a caveat, a conflicting result, a limitation,
  an alternative explanation it raises. Add `answered_by` with the nodes where the paper answers it, or leave it
  empty when the paper does not.
- `qualifies`: the source limits the target's scope (one strain, one temperature, under these conditions).

Link to the most specific claim a node bears on. A root claim is reached through the Results claims that carry
it, not straight from the evidence, unless the paper itself goes straight there. Most papers argue in three or
more levels: a conclusion, the findings it rests on, the measurements under each finding. Build those levels as
the paper gives them; a map that is one level deep, or deep under one root and bare under another, is read by the
check as a sign of a leap in the paper, so make the map's depth the paper's, never your shortcut.

## Rules

- Quote; never paraphrase into `quote`. A quote is short (one clause to one sentence) and occurs in the paper.
- Map what the paper offers, not what it should have offered: a missing control is visible as a comparative claim
  whose evidence covers one group, never as a node you add.
- Every claim of the Abstract is a root. Every Results subsection gives at least one claim.
- Do not mark a link `supports` unless the paper presents it as support; a node the paper never ties to a claim is
  left unlinked, and the check lists it.
- Use `assumption` only for what the argument needs and the paper states; an assumption it never states is not in
  the map.

## The file

```yaml
paper: paper.md
nodes:
  - {id: C1, kind: claim, root: true, type: comparative, strength: strong, section: Abstract,
     compares: [male daf-2, hermaphrodite daf-2], quote: "...", text: "..."}
  - {id: E1, kind: evidence, section: Results, design: intervention, system: daf-2(e1370),
     about: [male daf-2, male wild type], shown_in: Figure 1, quantity: {name: male lifespan extension, value: "4", unit: fold},
     quote: "...", text: "..."}
links:
  - {from: E1, to: C1, type: supports, warrant: "..."}
  - {from: C7, to: C2, type: attacks, answered_by: []}
```
