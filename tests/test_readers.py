"""The reader panel's workspaces (manuscript-story's readers.py): one reading copy with what it left out, each
seat's folder with the paper and its figures, and each seat's brief from the panel's own prompt."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

from PIL import Image
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("readers", ROOT / "skills/manuscript-story/scripts/readers.py")
readers = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = readers
spec.loader.exec_module(readers)
runner = CliRunner()

PAPER = """# A tool

<!-- @rev C1 rounds=1 by=anna:2026-10-01 -->
It annotates a genome locally [TODO: say how fast]. <!-- ask Bob -->
<!-- @/rev C1 -->

## Results

It is fast [WHY? compare with the cloud]. Cloud tools are slow [citation needed].
[AUTHORS: keep this paragraph short]

Figure 1. The speed of the tool.
"""


def test_the_panel_gets_one_reading_copy_its_figures_and_a_brief_per_seat_and_model(tmp_path: Path) -> None:
    paper = tmp_path / "draft" / "paper.md"
    paper.parent.mkdir()
    paper.write_text(PAPER, encoding="utf-8")
    (paper.parent / "figures").mkdir()
    Image.new("RGB", (400, 200), "white").save(paper.parent / "figures" / "figure-1.png")
    into = tmp_path / "run" / "manuscript-story" / "readers"
    result = runner.invoke(readers.app, ["prepare", str(paper), "--into", str(into), "--model", "codex"])
    assert result.exit_code == 0, result.output
    out = json.loads(result.output)
    assert sorted(s["seat"] + ("@" + s["model"] if s["model"] else "") for s in out["seats"]) == [
        "informed-outsider", "informed-outsider@codex", "potential-user", "potential-user@codex", "skimmer",
        "skimmer@codex"]
    copy = (into / "skimmer" / "manuscript.md").read_text(encoding="utf-8")
    assert "It annotates a genome locally." in copy and "It is fast." in copy
    for gone in ("@rev", "TODO", "WHY", "AUTHORS", "Bob", "citation needed"):
        assert gone not in copy
    assert out["removed"] == {"revision mark": 2, "comment": 1, "draft note": 4}
    listed = json.loads((into / "reading-copy.json").read_text(encoding="utf-8"))["removed"]
    assert {"kind": "draft note", "line": 3, "text": "[TODO: say how fast]"} in listed
    assert (into / "skimmer@codex" / "figures" / "figure-1.png").is_file()
    brief = (into / "briefs" / "skimmer.md").read_text(encoding="utf-8")
    assert str((into / "skimmer").resolve()) in brief and "a busy researcher in the field" in brief
    assert "reading the title and the Abstract" in brief and "takeaway:" in brief and "answer.md" in brief
    assert "[seat brief]" not in brief and not (into / "reading-copy.json").parent.joinpath("skimmer", "reading-copy.json").exists()
    # The authors' own readers replace the defaults; a folder that holds a panel is never written over.
    again = runner.invoke(readers.app, ["prepare", str(paper), "--into", str(into)])
    assert again.exit_code != 0
    other = tmp_path / "readers.2"
    result = runner.invoke(readers.app, ["prepare", str(paper), "--into", str(other), "--seat",
                                         "clinician: a hospital physician who orders genetic tests", "--seat", "skimmer"])
    assert result.exit_code == 0, result.output
    assert sorted(p.name for p in (other / "briefs").iterdir()) == ["clinician.md", "skimmer.md"]
    assert "a hospital physician who orders genetic tests" in (other / "briefs" / "clinician.md").read_text()
