"""A paper kept as several files, run as one manuscript (manuscript-improve's sections.py)."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("sections", ROOT / "skills/manuscript-improve/scripts/sections.py")
sections = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = sections
spec.loader.exec_module(sections)
runner = CliRunner()


def test_a_paper_in_section_files_is_joined_and_its_edits_land_in_their_own_files(tmp_path: Path) -> None:
    parts = tmp_path / "paper" / "sections"
    parts.mkdir(parents=True)
    intro = parts / "01-intro.md"
    intro.write_text("# Intro\n\n<!-- a note the authors keep -->\nWe ask a question.\n", encoding="utf-8")
    methods = parts / "02-methods.md"
    methods.write_text("## Methods\n\nWe counted things.\n", encoding="utf-8")
    joined = tmp_path / "paper" / "paper.md"
    assert runner.invoke(sections.app, ["join", str(intro), str(methods), "--out", str(joined)]).exit_code == 0
    text = joined.read_text(encoding="utf-8")
    assert text.startswith("<!-- @file sections/01-intro.md -->\n# Intro") and "a note the authors keep" in text
    joined.write_text(text.replace("We counted things.", "We counted every thing twice."), encoding="utf-8")
    checked = runner.invoke(sections.app, ["split", str(joined), "--check"])
    assert json.loads(checked.output)["changed"] == [str(methods.resolve())]
    assert "every thing" not in methods.read_text(encoding="utf-8")  # --check writes nothing
    assert runner.invoke(sections.app, ["split", str(joined)]).exit_code == 0
    assert methods.read_text(encoding="utf-8") == "## Methods\n\nWe counted every thing twice.\n"
    assert intro.read_text(encoding="utf-8") == "# Intro\n\n<!-- a note the authors keep -->\nWe ask a question.\n"
    # A boundary an edit removed leaves its text with the part before it: refused when that names no file.
    joined.write_text(text.replace("sections/02-methods.md", "sections/99-gone.md"), encoding="utf-8")
    refused = runner.invoke(sections.app, ["split", str(joined)])
    assert refused.exit_code != 0 and "99-gone.md" in refused.output
    assert runner.invoke(sections.app, ["join", str(intro), "--out", str(joined)]).exit_code != 0  # never over a file


def test_latex_parts_get_comment_boundaries(tmp_path: Path) -> None:
    a = tmp_path / "a.tex"
    a.write_text("\\section{A}\nText % a comment\n", encoding="utf-8")
    joined = tmp_path / "main.tex"
    assert runner.invoke(sections.app, ["join", str(a), "--out", str(joined)]).exit_code == 0
    assert joined.read_text(encoding="utf-8").startswith("% @file a.tex\n\\section{A}")
    assert json.loads(runner.invoke(sections.app, ["split", str(joined)]).output)["changed"] == []
