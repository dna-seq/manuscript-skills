"""Renumbering tables, figures, equations and sections as one operation (RM19 R19): two review stages each wrote a
generator and proposed the whole renumbering, and later edits brought the old labels back."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/manuscript-integrity-check/scripts"))

import project as projects  # noqa: E402
import runs  # noqa: E402

spec = importlib.util.spec_from_file_location("numbering", ROOT / "skills/manuscript-figures/scripts/numbering.py")
numbering = importlib.util.module_from_spec(spec)
sys.modules["numbering"] = numbering
spec.loader.exec_module(numbering)

runner = CliRunner()

PAPER = """# A paper

## Results

The cohort is described in Table 3, and the main effect in Table 1. Tables 1–2 compare models, as in Table 2 of
Smith et al. (2020) and (Jones 2019, Table 4).

Supplementary Table S2 lists sites; Table S1 the rest. Table 7 is a slip.

**Table 1.** Effects.

**Table 2.** Models.

**Table 3.** Cohort.

**Table S1.** Rest.

**Table S2.** Sites.

## References

1. Smith J. A study, with its Table 2.
"""


def test_tables_take_the_order_of_their_first_mention_each_series_apart():
    plan = numbering.plan(PAPER, "table").as_dict()
    assert plan["series"]["main"]["mapping"] == {"3": "1", "1": "2", "2": "3"}
    assert plan["series"]["S"]["mapping"] == {"2": "1", "1": "2"}
    text = PAPER
    for edit in plan["edits"]:
        assert text.count(edit["before"]) == 1
        text = text.replace(edit["before"], edit["after"])
    assert "described in Table 1, and the main effect in Table 2. Tables 2–3 compare" in text
    assert "**Table 1.** Cohort." in text and "**Table 3.** Models." in text
    assert "Supplementary Table S1 lists sites; Table S2 the rest." in text and "**Table S1.** Sites." in text
    # Another work's tables stay as they are, and so does everything after the reference list.
    assert "as in Table 2 of\nSmith et al. (2020) and (Jones 2019, Table 4)." in text
    assert "1. Smith J. A study, with its Table 2." in text
    assert {c["number"] for c in plan["cited_work"]} == {"2", "4"}
    assert [(u["number"], u["why"].split(":")[0]) for u in plan["undecided"]] == [
        ("7", "no table 7 is captioned or numbered in the text")]


def test_a_paper_in_order_needs_no_edit_and_a_range_that_breaks_is_left_and_listed():
    ordered = "Table 1 and Table 2.\n\n**Table 1.** A.\n\n**Table 2.** B.\n"
    assert numbering.plan(ordered, "table").as_dict()["in_order"] is True
    broken = "See Table 2, then Tables 1–3.\n\n**Table 1.** A.\n\n**Table 2.** B.\n\n**Table 3.** C.\n"
    plan = numbering.plan(broken, "table").as_dict()
    assert plan["series"]["main"]["mapping"] == {"2": "1", "1": "2"}
    assert plan["undecided"] == []  # 1–3 names the same three items after the swap: the range stays as written
    assert "Tables 1–3" in plan["edits"][0]["after"]
    gapped = "See Table 3, then Tables 1–2.\n\n**Table 1.** A.\n\n**Table 2.** B.\n\n**Table 3.** C.\n"
    plan = numbering.plan(gapped, "table").as_dict()
    assert plan["series"]["main"]["mapping"] == {"3": "1", "1": "2", "2": "3"}
    assert "Tables 2–3" in plan["edits"][0]["after"]


def test_a_range_whose_items_scatter_is_listed_for_the_authors():
    text = "See Table 2, Table 4, then Tables 1–3.\n\n" + "".join(f"**Table {n}.** T{n}.\n\n" for n in range(1, 5))
    plan = numbering.plan(text, "table").as_dict()
    assert plan["series"]["main"]["mapping"] == {"2": "1", "4": "2", "1": "3", "3": "4"}
    assert [u["number"] for u in plan["undecided"]] == ["1–3"]
    assert "Tables 1–3" in plan["edits"][0]["after"]  # left as written


def test_sections_and_equations_follow_their_position_and_figures_keep_panels_and_supplements():
    sections = "# P\n\n## 1. Intro\n\nAs Section 3.2 shows.\n\n## 3. Data\n\n### 3.2 Sites\n\n## 2. Results\n"
    plan = numbering.plan(sections, "section").as_dict()
    assert plan["series"]["main"]["mapping"] == {"3": "2", "2": "3"}
    text = sections
    for edit in plan["edits"]:
        text = text.replace(edit["before"], edit["after"])
    assert "As Section 2.2 shows." in text and "## 2. Data" in text and "## 3. Results" in text
    assert "### 2.2 Sites" in text and "captioned_twice" not in plan["series"]["main"]  # subsections follow
    equations = "$$a = b \\tag{2}$$\n\nBy Eq. (2) and Eq. (1).\n\n$$c = d \\tag{1}$$\n"
    plan = numbering.plan(equations, "equation").as_dict()
    assert plan["series"]["main"]["mapping"] == {"2": "1", "1": "2"}
    figures = ("Figure 2b and Figure 2—figure supplement 1 come before Fig. 1A.\n\n![Figure 1. One.](a.png)\n\n"
               "![Figure 2. Two.](b.png)\n")
    plan = numbering.plan(figures, "figure").as_dict()
    after = plan["edits"][0]["after"]
    assert after.startswith("Figure 1b and Figure 1—figure supplement 1 come before Fig. 2A.")


def test_a_given_mapping_wins_and_latex_is_refused():
    plan = numbering.plan(PAPER, "table", mapping=numbering.parse_map("1=2,2=1")).as_dict()
    assert plan["series"]["main"]["mapping"] == {"1": "2", "2": "1"}
    with pytest.raises(ValueError):
        numbering.parse_map("S1=2")
    with pytest.raises(ValueError, match="LaTeX"):
        numbering.plan("\\documentclass{article}\nTable 1", "table")


def _run(tmp_path: Path, monkeypatch, text: str) -> tuple[Path, Path]:
    monkeypatch.setenv("MANUSCRIPT_SKILLS_CONFIG", str(tmp_path / "global"))
    paper = tmp_path / "paper one" / "paper.md"
    paper.parent.mkdir(parents=True)
    paper.write_text(text, encoding="utf-8")
    configured = runner.invoke(projects.app, ["configure", str(paper.parent), "--manuscript", paper.name,
                                              "--no-code", "--output-dir", "reviews"])
    assert configured.exit_code == 0, configured.output
    started = runner.invoke(runs.app, ["start", str(paper), "--skill", "manuscript-improve"])
    assert started.exit_code == 0, started.output
    return paper, Path(started.output.strip())


def test_runs_renumber_applies_records_and_keeps_its_plan(tmp_path: Path, monkeypatch):
    paper, run = _run(tmp_path, monkeypatch, PAPER)
    dry = runner.invoke(runs.app, ["renumber", str(run), "--skill", "manuscript-improve", "--kind", "table",
                                   "--by", "claude", "--dry-run"])
    assert dry.exit_code == 0, (dry.output, dry.exception)
    assert json.loads(dry.output)["placed"]["whole_list"] == "applies"
    assert paper.read_text(encoding="utf-8") == PAPER
    result = runner.invoke(runs.app, ["renumber", str(run), "--skill", "manuscript-improve", "--kind", "table",
                                      "--by", "claude", "--finding", "FG-3"])
    assert result.exit_code == 0, (result.output, result.exception)
    report = json.loads(result.output)
    assert report["applied"]["applied"] == len(report["applied"]["records"]) > 0
    assert [u["number"] for u in report["undecided"]] == ["7"]
    now = paper.read_text(encoding="utf-8")
    assert "**Table 1.** Cohort." in now and "Table 2 of\nSmith" in now
    changes = runs.read(run)["skills"]["manuscript-improve"]["changes"]
    assert all(c["finding_ids"] == ["FG-3"] for c in changes)
    assert (run / "manuscript-improve" / "renumber-table.json").is_file()
    again = runner.invoke(runs.app, ["renumber", str(run), "--skill", "manuscript-improve", "--kind", "table",
                                     "--by", "claude"])
    assert again.exit_code == 0 and json.loads(again.output)["in_order"] is True
