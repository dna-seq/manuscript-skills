# Read these points again, from the paper

`reading.yaml`, in this folder, lists points a structural check raised about the paper in `paper.md`. Most are
noise. For each item, read the paper (you are not given the map, on purpose) and fill its four fields in
`reading.yaml` itself, keeping its ids:

- `claim`: the precise claim at stake, copied word for word from `paper.md`;
- `undermined_by`: the passage (evidence, caveat, method) that undermines it, copied word for word;
- `answered`: a passage elsewhere in the paper that answers the point, copied; empty when none;
- `change`: what the authors should change, one sentence; empty when the answer settles the point.

Leave all four empty when the item names no real problem. Of two items on one problem at one place, fill only one.
Run no command and write no other file: the coordinator reads `reading.yaml` back.
