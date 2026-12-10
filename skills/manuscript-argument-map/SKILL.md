---
name: manuscript-argument-map
description: >-
  EXPERIMENTAL. Map a paper's own argument as a graph: the claims of its title and Abstract at the root, the
  findings that carry them, and the evidence, citations and assumptions under each, every node quoted from the
  paper, with what the paper says against its own claims. A script then reads the graph's structure only and flags
  root claims with no evidence beneath, support that is only cited, causal claims resting on observation,
  comparisons that measured one side, general claims from one system, one quantity given two values, unanswered
  caveats, circular support, and a graph too shallow or uneven for the paper's claims; it draws the graph too. Use
  to test whether an argument map finds problems a referee would raise. Use manuscript-peer-review for a referee
  panel and manuscript-integrity-check for claims and numbers.
---

# Argument map (experimental)

An experiment on the branch `experiment/argument-trees`: whether a paper's argument, drawn as a graph and read for
its structure alone, shows what referees later raise. It writes no findings and changes no manuscript.

1. **Build the map.** Read [references/method.md](references/method.md) whole, then the paper, and write
   `argument.yaml` beside the run's other outputs. Map what the paper offers, not what it should offer.
2. **Check it** from this skill's folder:

   ```bash
   uv run --script scripts/argmap.py check argument.yaml --paper PAPER.md --json flags.json --md flags.md
   ```

   Exit 2 lists what makes the map not the paper's (a quote it lacks, an unknown node or link): fix the map and
   run it again. Exit 0 writes the flags with the map's shape (each root claim's depth and evidence).
3. **Draw it**, when wanted: `uv run --script scripts/argmap.py graph argument.yaml --md graph.md --html
   graph.html` (a Mermaid diagram; the HTML page loads Mermaid from a CDN to draw it).
4. Report the flags in plain words, each with the paper's quotes. A flag is a question for the authors, never a
   verdict: the paper may answer it in words the map did not catch.
