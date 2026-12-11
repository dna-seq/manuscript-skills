# The argument map's graphs, read as a reader sees them

Anton: "also use figure analysis skill to actually see if the graph it produces as visualization is usable at all".
Each graph was rendered to PNG in headless Chromium (Playwright, `graph-review/scripts/shoot.py`; the dashboards
built from each map as `tests/test_argmap.py` does, `graph-review/scripts/build_dash.py`) and read the way
manuscript-figures reads a figure: can the labels be read at the size shown, do marks overlap, do lines cross or run
through boxes, do the important marks (root claims, flags, attacks) stand out, and does the whole fit where it is
shown. Counts are computed from the rendered SVG: **overlaps** (two node boxes, text included, intersecting),
**crossings** (pairs of links that cross, links sharing an end aside), **through** (a link passing through a box that
is not its end), **width** in pixels. Images: `graph-review/before/` (0.85.0) and `graph-review/after/` (this branch),
downscaled to 3,000 pixels wide; the metrics as JSON beside them.

## Before: what 0.85.0 drew

### argmap.py `graph --html` (Mermaid, all eight maps): not usable

| Map | Nodes | Width (px) | Crossings | Through |
|---|---|---|---|---|
| A1 | 83 | 10,609 | 62 | 44 |
| A3 | 75 | 10,860 | 66 | 42 |
| A4 | 142 | 21,333 | 384 | 206 |
| A5 | 71 | 11,158 | 118 | 138 |
| B1 | 99 | 14,344 | 94 | 50 |
| B21 | 90 | 14,870 | 155 | 112 |
| B22 | 59 | 9,206 | 120 | 48 |
| B23 | 112 | 17,436 | 146 | 136 |

`before/B22-mermaid.png` (the smallest map): one strip 9,206 pixels wide. At a screen's width the labels are a few
pixels high; at full size a reader scrolls sideways through nine screens, and links run across several of them
(RS's supports come from boxes 3,000 pixels away), so a link cannot be followed. Every node has the same lilac fill:
claim, evidence and citation differ only by corner shape, and the flagged nodes' dashed orange border is the one
mark that stands out. No overlaps (Mermaid wraps its labels). A4's strip is 21,333 pixels.

### The dashboard's Argument map tab (B22, A3, A4): usable only by clicking from the side lists

| Map, whole | Nodes drawn | Width (px) | Overlaps | Crossings | Through |
|---|---|---|---|---|---|
| B22 | 46 | 3,120 | 12 | 157 | 53 |
| A3 | 61 | 3,292 | 12 | 101 | 52 |
| A4 | 116 | 6,560 | 35 | 252 | 148 |

- `before/B22-tab.png`: the pane is 706 pixels wide and opened on the left edge of a 3,120-pixel graph. The root
  claims (the top row, centred) were off screen; what showed was a row of the paper's caveats and three folded
  clusters. A reader sees no headline claim until they scroll.
- `before/B22-whole.png` (the whole SVG): labels ran out of their boxes ("RP The patient has this list" over the
  box edge into the next one): the 12 overlaps are text, not boxes. Every piece of evidence sat on the bottom row,
  so its link to its claim ran up across the map: 53 links through other boxes on 46 nodes.
- `before/A4-whole.png`: 6,560 pixels; 148 links through boxes, 252 crossings; on the bottom row, folded clusters and
  evidence hang from claims thousands of pixels away. Rings (a flag on the node) were drawn on every node a flag
  named, the evidence it rests on included, so most nodes were ringed and the ring did not single anything out.
- Clicking a node opened its quote, links and flags in the side panel, which reads well; in the graph its links
  were lost among the others.

## What changed (commits 0cb01b8, 4871673)

1. **One headline claim at a time.** A map of more than 40 nodes with several roots opens on the root with the
   largest part (its claims, evidence and caveats); a bar of buttons ("Headline claim: Whole map RT RB RP ...")
   shows another root's part or the whole. Opening a node of another part moves there.
2. **Links run down the page.** Each node sits one level under the lowest node it links to (evidence directly
   under its claim, not on a common bottom row), and each level is ordered by neighbour sweeps up and down, keeping
   the order with the fewest crossings.
3. **The view opens where the reader needs it**: on the selected node, else on the root claims, also when the tab
   was hidden while drawn.
4. **Labels stay in their boxes** (the first line shares its width with the node's id).
5. **Rings mark what a flag is about**, not every node it names; an open node's links are drawn thick and the rest
   fade.
6. **`graph --html` draws one Mermaid diagram per root claim**, coloured by kind (blue claims, green evidence, purple
   citations, yellow assumptions, orange caveats), each under its root's words; nodes under no root last.
7. **A force-directed layout was tried** in the tab (rows kept as bands, nodes pulled toward their links and pushed
   apart) and measured on the same maps: it drew more crossings in every view (A4 whole 181 against 176 for the
   layered layout at that stage, A4's default part 13 against 11, B22's whole 34 against 28) and wider. It was not
   kept, and there is no toggle: it was not clearly useful.

## After

### The tab (default view: one root's part; whole: every node)

| Map, view | Nodes drawn | Width (px) | Overlaps | Crossings | Through |
|---|---|---|---|---|---|
| B22, default (RS) | 24 | 1,400 | 0 | 3 | 4 |
| B22, whole | 47 | 3,120 | 0 | 38 | 9 |
| A3, default | 26 | 1,744 | 0 | 2 | 4 |
| A3, whole | 73 | 3,292 | 0 | 64 | 18 |
| A4, default | 58 | 3,120 | 0 | 19 | 18 |
| A4, whole | 107 | 5,872 | 0 | 278 | 68 |

- `after/B22-tab.png`: opens on RS, "The variants are pathogenic", centred; its findings below it, their evidence
  below them; every label whole inside its box. The part is 1,400 pixels, two pane widths, and a reader follows each
  link down. Readable.
- `after/B22-tab-node.png`: RP opened in the whole map: the view centres on it, its supports are thick blue, the
  unanswered caveat K4's attack thick red, the rest faint; the side panel quotes it and lists its flag with the
  finding. The flag and the attack stand out.
- `after/A3-default.png`: 26 nodes, 2 crossings: a tree a reader takes in at a glance at full size.
- `after/A4-default.png` (R2, 58 nodes): 3,120 pixels, 19 crossings, 18 links through boxes; readable by scrolling
  across about four pane widths, each link followable.
- `after/A4-whole.png`: still 5,872 pixels and 278 crossings: the whole of a 142-node map is not a picture a reader
  can read, and no layout of these maps made it one (the force layout neither). It stays one click away for the
  overview of shape; reading is done one root at a time, which is the default.
- Unfolding a cluster on the whole map adds its evidence under the claim (A3: 73 to 74 nodes, A4: 107 to 110)
  without moving the rest far.

### `graph --html`, one diagram per root

| Map | Diagrams | Crossings (all) | Through (all) | Median width (px) | Widest (px) |
|---|---|---|---|---|---|
| A1 | 15 | 12 | 5 | 1,678 | 4,041 |
| A3 | 14 | 6 | 14 | 984 | 3,855 |
| A4 | 9 | 111 | 106 | 1,574 | 13,222 |
| A5 | 11 | 2 | 7 | 1,130 | 6,266 |
| B1 | 18 | 6 | 5 | 1,380 | 4,017 |
| B21 | 15 | 47 | 32 | 1,399 | 6,390 |
| B22 | 9 | 20 | 10 | 1,522 | 4,790 |
| B23 | 11 | 3 | 8 | 3,764 | 8,370 |

Crossings fell from 62-384 per map to 2-111, and most diagrams are one or two screens wide (`after/B22-perroot.png`:
labels legible at full size, kinds told apart by colour). A node that carries two roots is drawn under each. A4's
largest root (R2, the technical determinants) is still a 13,222-pixel diagram: one root that carries 90 nodes cannot
be drawn as one readable figure; the tab's folding is the way to read it.

## Verdict

**Usable, read one headline claim at a time, in the layered layout.** The tab's default view of each map reads at
full size with almost no crossings (2 to 19), labels inside their boxes, the selected node and its links standing
out, and the flags on the nodes they are about. The whole map of a large paper stays an overview of its shape, not
a figure to read; the per-root Mermaid page is a usable print of the same thing outside the dashboard. Not done: no
zoom-to-fit control (at the scale that fits A4 whole in the pane, labels are 2 pixels high, so it would show shape
only), and long links from a caveat to a root two levels up still pass through boxes between them.
