# /// script
# requires-python = ">=3.11"
# ///
"""Merge the seats' findings.json into findings.merged.json (A3 benchmark run)."""
import json, sys
from pathlib import Path

W = Path(sys.argv[1])
out = {"findings": [], "strengths": [], "reports": []}
for seat in sys.argv[2:]:
    d = json.loads((W / "seats" / seat / "findings.json").read_text(encoding="utf-8"))
    if isinstance(d, list):
        d = {"findings": d}
    for f in d.get("findings", []):
        f.setdefault("seat", seat)
        out["findings"].append(f)
    for s in d.get("strengths", []):
        s.setdefault("seat", seat)
        out["strengths"].append(s)
    r = d.get("report")
    if r:
        r = dict(r)
        r["seat"] = seat
        out["reports"].append(r)
    else:
        print(f"{seat}: no report")
    print(seat, len(d.get("findings", [])), "findings", len(d.get("strengths", [])), "strengths")
(W / "findings.merged.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
