# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Each benchmark score counted again on the referees' sound points only.

    uv run --script sound_points.py [--out sound-points.md]

A referee can be right, too opinionated or wrong; a run that echoes an opinion or a mistake earns nothing. Each
referee point is judged against the paper in `points/<PAPER>.yaml` (sound, opinion or mistaken, why, and the passage
of `<PAPER>/paper.md` the judgement rests on). This reads every `*/score.md` whose first table has an Item column,
takes each column whose cells are full / partly / missed as one run, and counts it twice: on every point, and on the
sound points alone. A point with no judgement is said, never counted as sound.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
OUTCOMES = ("full", "partly", "missed")


def table(path: Path) -> tuple[list[str], list[list[str]]]:
    """The first Markdown table whose header starts with Item: its header and rows."""
    rows: list[list[str]] = []
    header: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else None
        if not header:
            if cells and cells[0] == "Item":
                header = cells
            continue
        if cells is None:
            break
        if not set("".join(cells)) <= set("-: "):
            rows.append(cells)
    return header, rows


def outcome(cell: str) -> str | None:
    m = re.match(r"\**(full|partly|missed)\b", cell.strip().lower())
    return m.group(1) if m else None


def item_id(cell: str) -> str:
    """`R1.3.2 Cellpose-SAM's 3D mode` and `R1.3.2` alike: the id is the first word."""
    return cell.split()[0].strip("*") if cell.split() else cell


def judgements(paper: str) -> dict[str, dict]:
    path = HERE / "points" / f"{paper}.yaml"
    if not path.is_file():
        return {}
    return (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("points") or {}


def count(score: Path) -> list[dict]:
    paper = score.parent.name.split("-")[0]
    if not (HERE / paper / "paper.md").is_file():
        return []  # a study across papers (maps-085), not one paper's referees
    header, rows = table(score)
    judged = judgements(paper)
    runs = []
    for col in range(1, len(header)):
        cells = [(item_id(r[0]), outcome(r[col]) if col < len(r) else None) for r in rows]
        if not cells or sum(o is not None for _, o in cells) < len(cells) / 2:
            continue  # the Point or Where column
        tally = {"all": dict.fromkeys(OUTCOMES, 0), "sound": dict.fromkeys(OUTCOMES, 0)}
        unjudged = []
        for iid, o in cells:
            if o is None:
                continue
            tally["all"][o] += 1
            j = (judged.get(iid) or {}).get("judgement")
            if j is None:
                unjudged.append(iid)
            elif j == "sound":
                tally["sound"][o] += 1
        runs.append({"score": score.relative_to(HERE).as_posix(), "paper": paper, "run": header[col], **tally,
                     "cells": tuple(cells),
                     "unjudged": unjudged,
                     "set_aside": sorted(i for i, _ in cells if (judged.get(i) or {}).get("judgement") in
                                         ("opinion", "mistaken"))})
    return runs


def fmt(t: dict) -> str:
    return " / ".join(str(t[o]) for o in OUTCOMES)


def main(argv: list[str]) -> int:
    out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else None
    lines = ["# The benchmark scores on sound referee points", "",
             "Each run's full / partly / missed, on every referee point and on the points judged sound against the "
             "paper (`points/<PAPER>.yaml`). Written by `sound_points.py`; the judgements are a fresh reader's, made "
             "without the runs' scores.", "",
             "| Score | Run | All points | Sound points | Set aside (opinion or mistaken) |", "|---|---|---|---|---|"]
    missing, seen, seen_runs = [], set(), set()
    for score in sorted(HERE.glob("*/score.md")):
        for r in count(score):
            # A column names its run by a folder (`../A4-086/`), or "this run" for the score's own; the same run
            # compared again in a later score file is left out, by its folder or, unnamed, by its cells. A run of its
            # own that scores every item as an earlier run did is still a row.
            named = re.search(r"\.\./([^/`]+)/", r["run"])
            run_id = named.group(1) if named else score.parent.name if "this run" in r["run"] else None
            if (r["paper"], run_id) in seen_runs or (
                    (r["paper"], r["cells"]) in seen and "this run" not in r["run"]):
                continue
            seen.add((r["paper"], r["cells"]))
            if run_id:
                seen_runs.add((r["paper"], run_id))
            lines.append(f"| {r['score']} | {r['run']} | {fmt(r['all'])} | {fmt(r['sound'])} | "
                         f"{', '.join(r['set_aside']) or 'none'} |")
            missing += [f"{r['paper']} {i}" for i in r["unjudged"]]
    if missing:
        lines += ["", "Not judged, counted under all points only: " + ", ".join(sorted(set(missing))) + "."]
    text = "\n".join(lines) + "\n"
    if out:
        out.write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
