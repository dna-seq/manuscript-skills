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


def test_a_run_on_an_assembled_manuscript_carries_its_recorded_edits_into_the_section_files(tmp_path: Path) -> None:
    """RM19 R43 (rest): a project whose own script assembles the paper ran on the assembled file, and the run's edits
    had to be carried back into the section files by hand."""
    intro, results = tmp_path / "intro.md", tmp_path / "results.md"
    intro.write_text("# Introduction\n\nWe study mice. It is very important.\n", encoding="utf-8")
    results.write_text("# Results\n\nThe effect was large. The effect was large.\n\nTable 2 shows sites.\n",
                       encoding="utf-8")
    run = tmp_path / "run"
    changes = run / "manuscript-prose-edit" / "changes"
    changes.mkdir(parents=True)
    records = [("Introduction", " It is very important.", ""),          # carried (a deletion)
               ("Results", "The effect was large.", "The effect was 2.1-fold."),  # in two places: left
               ("Results", None, "A new paragraph."),                    # an addition: left
               ("Results", "Table 2 shows sites.", "Table 1 shows sites."),  # carried
               ("Results", "Table 9 shows sites.", "Table 1 shows sites.")]  # its after-text stands already
    entries = []
    for n, (section, before, after) in enumerate(records, 1):
        path = changes / f"{n:04d}.md"
        path.write_text(f"# {section}\n\nReason: r.\n\n## Before\n\n"
                        + (before if before is not None else "(No previous block.)\n") + "\n\n## After\n\n"
                        + (after if after is not None and after != "" else ("" if after == "" else "(Block removed.)\n")),
                        encoding="utf-8")
        entries.append({"section": section, "path": path.relative_to(run).as_posix(), "exact": True,
                        "recorded_at": f"2026-12-24T10:0{n}:00+00:00"})
    (run / "run.json").write_text(json.dumps({"inputs": [], "skills": {"manuscript-prose-edit": {"changes": entries}}}),
                                  encoding="utf-8")
    checked = runner.invoke(sections.app, ["carry", str(run), str(intro), str(results), "--check"])
    assert checked.exit_code == 1 and json.loads(checked.output)["written"] is False
    assert "important" in intro.read_text(encoding="utf-8")
    result = runner.invoke(sections.app, ["carry", str(run), str(intro), str(results)])
    report = json.loads(result.output)
    assert [c["id"] for c in report["carried"]] == ["prose-edit.C1", "prose-edit.C4"]
    assert [a["id"] for a in report["already"]] == ["prose-edit.C5"]
    assert {l["id"]: l["why"].split(":")[0] for l in report["left"]} == {
        "prose-edit.C2": "its before-text is in 2 places (results.md)", "prose-edit.C3": "an addition"}
    assert intro.read_text(encoding="utf-8") == "# Introduction\n\nWe study mice.\n"
    assert "Table 1 shows sites." in results.read_text(encoding="utf-8")
