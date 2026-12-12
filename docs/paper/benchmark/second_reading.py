# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""The argument map's second reading measured against an independent judge.

    uv run --script second_reading.py [--out second-reading.md]

`second-reading/<MAP>.yaml` is the second reader's worksheet as `argmap.py reading` wrote it and the reader filled it
(an item is kept when claim, undermined_by and change are filled and answered is empty, as `argmap.py findings
--reading` keeps it). `second-reading/<MAP>.labels.yaml` is another reader's label for each item, made without the
first reader's answers: right (a real problem), repeat (a real problem another item names at the same place) or noise.
The table says, per map, how many of each the reading kept and held back.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent / "second-reading"
LABELS = ("right", "repeat", "noise")


def kept(reading: dict) -> bool:
    r = reading or {}
    return bool(r.get("claim") and r.get("undermined_by") and str(r.get("change") or "").strip() and not r.get("answered"))


def measure(name: str) -> dict:
    readings = (yaml.safe_load((HERE / f"{name}.yaml").read_text(encoding="utf-8")) or {}).get("readings") or {}
    labels = (yaml.safe_load((HERE / f"{name}.labels.yaml").read_text(encoding="utf-8")) or {}).get("labels") or {}
    out = {f"{l}_{k}": 0 for l in LABELS for k in ("kept", "held")}
    unlabelled = []
    for iid, r in readings.items():
        label = (labels.get(iid) or {}).get("label")
        if label not in LABELS:
            unlabelled.append(iid)
            continue
        out[f"{label}_{'kept' if kept(r) else 'held'}"] += 1
    return {"map": name, "items": len(readings), "unlabelled": unlabelled, **out}


def main(argv: list[str]) -> int:
    rows = [measure(p.stem) for p in sorted(HERE.glob("*.yaml")) if not p.stem.endswith(".labels")
            and (HERE / f"{p.stem}.labels.yaml").is_file()]
    total = {k: sum(r[k] for r in rows) for k in rows[0] if k not in ("map", "unlabelled")} if rows else {}
    lines = ["# The argument map's second reading, against an independent judge", "",
             "Per map: the items the gate kept as findings and held back to the graph, by the judge's label (right: a "
             "real problem; repeat: one another item names at the same place; noise). Written by `second_reading.py`.",
             "", "| Map | Items | Right kept / held | Repeat kept / held | Noise kept / held |", "|---|---|---|---|---|"]
    for r in [*rows, {"map": "All", **total}]:
        lines.append(f"| {r['map']} | {r['items']} | {r['right_kept']} / {r['right_held']} | "
                     f"{r['repeat_kept']} / {r['repeat_held']} | {r['noise_kept']} / {r['noise_held']} |")
    if total:
        noise = total["noise_kept"] + total["noise_held"]
        right = total["right_kept"] + total["right_held"]
        lines += ["", f"Noise removed: {total['noise_held']} of {noise} ({round(100 * total['noise_held'] / max(noise, 1))} %). "
                  f"Right kept: {total['right_kept']} of {right} ({round(100 * total['right_kept'] / max(right, 1))} %). "
                  f"Findings: {total['items']} flags' items before, "
                  f"{sum(total[f'{l}_kept'] for l in LABELS)} after."]
    missing = [f"{r['map']} {i}" for r in rows for i in r["unlabelled"]]
    if missing:
        lines += ["", "Not labelled: " + ", ".join(missing) + "."]
    text = "\n".join(lines) + "\n"
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
