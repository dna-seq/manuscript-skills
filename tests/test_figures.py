"""Offline tests for manuscript-figures' figures.py: finding figures and their citations, rendering them at
their printed size and measuring what looking cannot.

Run with `uv run --group dev pytest tests/test_figures.py -q`.
"""
from __future__ import annotations

import importlib.util
import json
import math
import re
import sys
from pathlib import Path

import pytest
from PIL import Image
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "evals" / "fixtures" / "manuscript-figures"
spec = importlib.util.spec_from_file_location("figures", ROOT / "skills" / "manuscript-figures" / "scripts" / "figures.py")
figures = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = figures
spec.loader.exec_module(figures)
runner = CliRunner()


def png(path: Path, width: int = 600, height: int = 300, colour: str = "white") -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (width, height), colour).save(path)
    return path


def notes_of(output_dir: Path) -> list[str]:
    return [n["note"] for n in json.loads((output_dir / "figures.json").read_text())["findings"]]


MARKDOWN = """# A paper

## 1. Introduction

The overview is in Figure 1, the result in Figs. 2b and 3, and the controls in Supplementary Figure 1.

![](fig/one.png)

**Figure 1.** The overview, as in Figure 3.

![](fig/two.png)

Figure 2: The result.

![The third figure, with its caption in the alt text](fig/three.png)

![](fig/four.png)

*Figure S1.* The controls.

Figure 2 shows the result again, and Figure 7 does not exist.
"""


def test_markdown_figures_take_their_caption_number_and_files(tmp_path: Path) -> None:
    for name in ("one", "two", "three", "four"):
        png(tmp_path / "fig" / f"{name}.png")
    (tmp_path / "paper.md").write_text(MARKDOWN)
    source, found = figures.find_figures(tmp_path / "paper.md")
    assert [(f.id, f.files) for f in found] == [("Figure 1", ["fig/one.png"]), ("Figure 2", ["fig/two.png"]),
                                                ("Unnumbered figure 3", ["fig/three.png"]), ("Figure S1", ["fig/four.png"])]
    assert found[0].caption.startswith("**Figure 1.**") and found[2].caption.startswith("The third figure")
    # "Figure 2 shows ..." is a sentence, not a caption: it does not number anything.
    assert figures.caption_number("Figure 2 shows the result again.") is None
    assert figures.caption_number("Supplementary Figure 3. Controls.") == "S3"


def test_figures_without_numbered_captions_are_numbered_in_order(tmp_path: Path) -> None:
    (tmp_path / "paper.md").write_text("# P\n\n![A first](a.png)\n\nText.\n\n![A second](b.png)\n")
    _, found = figures.find_figures(tmp_path / "paper.md")
    assert [f.id for f in found] == ["Figure 1", "Figure 2"]


def test_citations_skip_the_own_caption_and_report_order_absence_and_missing_figures(tmp_path: Path) -> None:
    (tmp_path / "paper.md").write_text(MARKDOWN)
    source, found = figures.find_figures(tmp_path / "paper.md")
    cites = figures.citations(source, found)
    body = [c["id"] for c in cites if not c["in_caption_of"]]
    assert body[:4] == ["Figure 1", "Figure 2", "Figure 3", "Figure S1"]  # "Figs. 2b and 3" is two citations
    assert any(c["in_caption_of"] == "Figure 1" and c["id"] == "Figure 3" for c in cites)
    notes = [n["note"] for n in figures.citation_problems(found, cites)]
    assert "Unnumbered figure 3 is never cited in the text." in notes
    assert "The text cites Figure 7, which does not exist (1. Introduction, paper.md line 21)." in notes
    # A caption without its number leaves the citations of that number pointing nowhere: both are reported.
    assert "The text cites Figure 3, which does not exist (1. Introduction, paper.md line 5)." in notes
    assert figures.cited_numbers(False, "2–4") == ["2", "3", "4"] and figures.cited_numbers(True, "1 and 3") == ["S1", "S3"]


def test_a_figure_first_cited_after_a_later_one_is_out_of_order(tmp_path: Path) -> None:
    (tmp_path / "paper.md").write_text("# P\n\nSee Figure 2, then Figure 1.\n\n![](a.png)\n\n**Figure 1.** A.\n\n![](b.png)\n\n**Figure 2.** B.\n")
    source, found = figures.find_figures(tmp_path / "paper.md")
    notes = [n["note"] for n in figures.citation_problems(found, figures.citations(source, found))]
    assert notes == ["Figure 2 is first cited before Figure 1 (P, paper.md line 3)."]


def test_latex_follows_inputs_graphicspath_figure_star_refs_and_ignores_comments(tmp_path: Path) -> None:
    (tmp_path / "figs").mkdir()
    (tmp_path / "main.tex").write_text(
        "\\graphicspath{{figs/}}\n\\section{Intro}\nSee Figures~\\ref{fig:a} and \\cref{fig:b,fig:gone}.\n"
        "% \\ref{fig:old} is commented out\n\\input{part}\n")
    (tmp_path / "part.tex").write_text(
        "\\begin{figure}\\includegraphics[width=\\columnwidth]{a}\\caption{The \\textbf{first} result.}\\label{fig:a}\\end{figure}\n"
        "\\begin{figure*}\\includegraphics{b.pdf}\\caption[short]{The second.}\\label{fig:b}\\end{figure*}\n"
        "\\renewcommand{\\thefigure}{S\\arabic{figure}}\n"
        "\\begin{figure}\\includegraphics{c}\\caption{Controls.}\\label{fig:c}\\end{figure}\n")
    png(tmp_path / "figs" / "a.png")
    source, found = figures.find_figures(tmp_path / "main.tex")
    assert [(f.id, f.wide, f.caption) for f in found] == [("Figure 1", False, "The first result."), ("Figure 2", True, "The second."),
                                                          ("Figure S1", False, "Controls.")]
    assert figures.resolve("a", source) == (tmp_path / "figs" / "a.png").resolve()
    assert source.where(found[0].start) == "part.tex line 1"
    notes = [n["note"] for n in figures.citation_problems(found, figures.citations(source, found))]
    assert "The text cites a figure labelled fig:gone, which does not exist (Intro, main.tex line 3)." in notes
    assert "Figure S1 is never cited, in the paper or the supplement." in notes and not any("fig:old" in n for n in notes)


def vector_pdf(path: Path, width_pt: float = 1152, size: float = 9, line: float = 0.5) -> Path:
    import pymupdf

    with pymupdf.open() as doc:
        page = doc.new_page(width=width_pt, height=width_pt / 2)
        page.insert_text((72, 72), "Time (s)", fontsize=size)
        page.draw_line((72, 100), (500, 100), width=line)
        doc.save(str(path))
    return path


def test_vector_text_and_lines_are_measured_as_printed(tmp_path: Path) -> None:
    page = figures.Page(vector_pdf(tmp_path / "fig.pdf"), 1, True, width_pt=1152)
    record, notes = figures.measure(page, tmp_path / "out", 85.0, {"min_pt": 6, "min_line_pt": 0.25, "min_dpi": 300})
    scale = 85 / 25.4 * 72 / 1152  # a 16-inch figure printed in an 85 mm column
    assert record["min_text_pt"] == pytest.approx(9 * scale, abs=0.1)
    assert record["min_line_pt"] == pytest.approx(0.5 * scale, abs=0.01)
    assert record["smallest_text"][0]["text"] == "Time (s)"
    assert any("text as small as 1.9 pt" in n for n in notes) and any("lines as thin as" in n for n in notes)
    with Image.open(tmp_path / "out" / "sheet.png") as sheet, Image.open(tmp_path / "out" / "view.png") as view:
        assert view.width == round(85 / 25.4 * 300)
        assert sheet.width == 2 * round(85 / 25.4 * 150) + 36  # colour, greyscale and two simulations, two by two


def test_a_raster_is_measured_by_its_resolution_as_printed(tmp_path: Path) -> None:
    page = figures.pages_of(png(tmp_path / "small.png", width=600), tmp_path)[0][0]
    record, notes = figures.measure(page, tmp_path / "out", 85.0, {"min_pt": 6, "min_line_pt": 0.25, "min_dpi": 300})
    assert record["dpi"] == 179 and "text" not in json.dumps(record).lower().replace("text_source", "")
    assert notes == ["is 600 pixels wide, 179 dpi printed 85 mm wide; the minimum used is 300 dpi"]


def test_red_and_green_merge_under_simulated_deuteranopia() -> None:
    image = Image.new("RGB", (2, 1))
    image.putpixel((0, 0), (214, 39, 40))
    image.putpixel((1, 0), (44, 160, 44))
    seen = figures.simulated(image, figures.CVD["Deuteranopia"])
    assert math.dist(image.getpixel((0, 0)), image.getpixel((1, 0))) > 150
    assert math.dist(seen.getpixel((0, 0)), seen.getpixel((1, 0))) < 60


def test_unreadable_files_are_reported_not_fatal(tmp_path: Path) -> None:
    (tmp_path / "notes.txt").write_text("not an image")
    assert figures.pages_of(tmp_path / "notes.txt", tmp_path) == ([], ".txt is not an image format this script renders")
    (tmp_path / "paper.md").write_text("# P\n\nFigure 1 shows it.\n\n![](missing.png)\n\n**Figure 1.** Gone.\n")
    result = runner.invoke(figures.app, ["inventory", str(tmp_path / "paper.md"), "--output-dir", str(tmp_path / "out")])
    assert result.exit_code == 0, result.output
    assert notes_of(tmp_path / "out") == ["Figure 1: missing.png was not found."]


def test_the_seeded_fixture_shows_an_uncited_figure_and_the_clean_control_shows_nothing(tmp_path: Path) -> None:
    for name in ("seeded", "clean"):
        result = runner.invoke(figures.app, ["inventory", str(FIXTURES / name / "paper.md"), "--output-dir", str(tmp_path / name)])
        assert result.exit_code == 0, result.output
    assert notes_of(tmp_path / "seeded") == ["Figure 4 is never cited in the text."]
    assert notes_of(tmp_path / "clean") == []
    document = json.loads((tmp_path / "seeded" / "figures.json").read_text())
    assert [f["id"] for f in document["items"]] == ["Figure 1", "Figure 2", "Figure 3", "Table 1", "Figure 4"]
    figure_2 = document["items"][1]
    assert (tmp_path / "seeded" / figure_2["files"][0]["sheet"]).is_file()
    # The script cannot see that Figure 2's labels are unreadable: it is a sharp raster. Looking at the sheet can.
    assert figure_2["files"][0]["dpi"] > 300
    table = document["items"][3]
    assert (table["kind"], table["part"], table["columns"], table["rows"], table["fits"]) == ("table", "main", 3, 2, "column")
    again = runner.invoke(figures.app, ["inventory", str(FIXTURES / "seeded" / "paper.md"), "--output-dir", str(tmp_path / "seeded")])
    assert again.exit_code == 1 and "exists" in again.output


def test_the_latex_fixture_measures_vector_text_and_finds_a_missing_label(tmp_path: Path) -> None:
    result = runner.invoke(figures.app, ["inventory", str(FIXTURES / "latex" / "main.tex"), "--output-dir", str(tmp_path / "out"),
                                         "--column-mm", "89", "--min-pt", "7"])
    assert result.exit_code == 0, result.output
    notes = notes_of(tmp_path / "out")
    assert any(n.startswith("Figure 1: runtime has text as small as") and "the minimum used is 7 pt" in n for n in notes)
    assert "The text cites a figure labelled fig:peak, which does not exist (Discussion, main.tex line 15)." in notes
    document = json.loads((tmp_path / "out" / "figures.json").read_text())
    assert document["items"][1]["printed_mm"] == 178.0 and document["items"][1]["printed_width"] == "page (figure*)"


def test_a_seat_workspace_gets_the_figures_and_their_captions_and_nothing_else(tmp_path: Path) -> None:
    into = tmp_path / "seat" / "figures"
    result = runner.invoke(figures.app, ["workspace", str(FIXTURES / "seeded" / "paper.md"), "--into", str(into)])
    assert result.exit_code == 0, result.output
    assert sorted(p.name for p in into.iterdir()) == ["figure-1.png", "figure-2.png", "figure-3.png", "figure-4.png", "index.md"]
    index = (into / "index.md").read_text()
    assert "**Figure 4**: `figure-4.png`. **Figure 4.** Resident memory of Varlens during one annotation run." in index
    assert not re.search(r"\d\s?pt\b|dpi|never cited|greyscale", index)  # no measurement or note: the seat looks for itself
    assert runner.invoke(figures.app, ["workspace", str(FIXTURES / "seeded" / "paper.md"), "--into", str(into)]).exit_code == 1


def test_empty_space_is_measured_as_printed_and_spacing_is_not_counted() -> None:
    image = Image.new("RGB", (500, 500), "white")
    image.paste((40, 40, 40), (0, 0, 500, 100))  # content in the top fifth, the rest blank
    record = figures.empty_space(image, 85.0)
    assert record["printed_mm"] == [85.0, 85.0] and record["margins_mm"] == [0.0, 0.0, 68.0, 0.0]
    assert record["trimmed_mm"] == [85.0, pytest.approx(19.0, abs=0.1)] and record["empty_share"] == pytest.approx(0.78, abs=0.01)
    spaced = Image.new("RGB", (500, 500), "white")
    for top in (20, 260):  # two panels 3.4 mm apart, 3.4 mm in from the edge: only the margins beyond 2 mm count
        spaced.paste((40, 40, 40), (20, top, 480, top + 220))
    assert figures.empty_space(spaced, 85.0)["empty_share"] == pytest.approx(0.06, abs=0.01)
    assert figures.empty_space(Image.new("RGB", (50, 50), "white"), 85.0)["empty_share"] == 1.0


def test_space_notes_go_to_figures_that_would_gain_and_a_page_figure_is_tried_in_one_column(tmp_path: Path) -> None:
    result = runner.invoke(figures.app, ["inventory", str(FIXTURES / "devices" / "main.tex"), "--output-dir", str(tmp_path / "out")])
    assert result.exit_code == 0, result.output
    assert notes_of(tmp_path / "out") == [
        "Figure 2: figures/runtime spans the page, and printed in one column (85 mm) its smallest text would still be 6.7 pt, at or above "
        "the 6 pt minimum: column.png shows whether it reads at that width.",
        "Figure 3: figures/memory prints 85 × 91 mm and about 57% of that is empty (blank margins, or gaps wider than 4 mm between its "
        "parts); cut to its content it would print 85 × 43 mm."]
    files = {r["id"]: r["files"][0] for r in json.loads((tmp_path / "out" / "figures.json").read_text())["items"] if r["kind"] == "figure"}
    assert files["Figure 2"]["column"] == "figure-2/column.png" and "column" not in files["Figure 3"]
    with Image.open(tmp_path / "out" / "figure-2" / "column.png") as column:
        assert column.width == round(85 / 25.4 * 150)
    # The report is 31% blank between its rows and columns, but cut it would print barely smaller: no note.
    assert files["Figure 1"]["empty_share"] > 0.3 and files["Figure 1"]["trimmed_scale"] < 1.25
    assert "[in one column](figure-2/column.png)" in (tmp_path / "out" / "figures.md").read_text()


def test_small_text_in_a_column_says_what_the_page_width_would_give(tmp_path: Path) -> None:
    page = figures.Page(vector_pdf(tmp_path / "fig.pdf", width_pt=500, size=4), 1, True, width_pt=500)
    settings = {"min_pt": 6, "min_line_pt": 0.1, "min_dpi": 300}
    _, notes = figures.measure(page, tmp_path / "column", 85.0, settings, other_mm=178.0)
    # 1.9 pt in the column and 4.0 pt across the page: widening alone would not do, so it is not offered.
    assert any("text as small as 1.9 pt" in n for n in notes) and not any("across the page" in n for n in notes)
    _, notes = figures.measure(figures.Page(vector_pdf(tmp_path / "big.pdf", width_pt=500, size=8), 1, True, width_pt=500),
                               tmp_path / "big", 85.0, settings, other_mm=178.0)
    assert any("text as small as 3.9 pt" in n and n.endswith("; across the page (178 mm) it would print at 8.2 pt") for n in notes)
    _, notes = figures.measure(page, tmp_path / "supplement", 85.0, settings)  # the supplement is not asked to save space
    assert not any("empty" in n or "across the page" in n for n in notes)


def test_eval_cases_are_well_formed_and_use_files_that_exist() -> None:
    import yaml

    cases = yaml.safe_load((ROOT / "evals" / "manuscript-figures.yaml").read_text(encoding="utf-8"))
    assert 3 <= len(cases) <= 8 and len({c["id"] for c in cases}) == len(cases)
    for case in cases:
        assert {"id", "skill", "prompt", "files", "planted", "rubric", "fail_if"} <= set(case), case["id"]
        assert all((ROOT / "evals" / f).is_file() for f in case["files"]), case["id"]
    assert {c["skill"] for c in cases} == {"manuscript-figures", "manuscript-peer-review"}
    assert any(all("/clean/" in f for f in c["files"]) for c in cases)  # the clean control


TABLES = """# A paper

## Results

Runtimes are in Table 2 and the agreement in Table 1; Figure 1 has no image yet.

**Table 1.** Agreement with the reference (2,184 variants).

| Tool | Agreement | Disagreement |
|---|---|---|
| Varlens | 2,171 (99.4%) | 13 |
| Server | 2,160 (98.9%) | 24 |

**Table 2.** Runtime of each configuration.

| Configuration | Runtime | Peak | Note |
|---|---|---|---|
| warm | 38.9 | 512.25 | |
| cold | 203.3 | 640.5 | first run |

**Figure 1.** The upload page.

Details are in Supplementary Table 1.
"""

SUPPLEMENT = """# Supplementary material

**Table 1.** Every run.

| Run | Seconds |
|---|---|
| 1 | 38.2 (s) |

![](low.png)

**Figure 1.** A screenshot of the settings page, as in Figure 1 of this supplement.

As Figure S1 shows, the settings are the defaults.
"""


def test_tables_are_measured_and_a_caption_without_an_image_is_a_figure_with_no_file(tmp_path: Path) -> None:
    (tmp_path / "paper.md").write_text(TABLES)
    result = runner.invoke(figures.app, ["inventory", str(tmp_path / "paper.md"), "--output-dir", str(tmp_path / "out")])
    assert result.exit_code == 0, result.output
    document = json.loads((tmp_path / "out" / "figures.json").read_text())
    assert [(r["id"], r["kind"]) for r in document["items"]] == [("Table 1", "table"), ("Table 2", "table"), ("Figure 1", "figure")]
    notes = notes_of(tmp_path / "out")
    assert "Table 2 is first cited before Table 1 (Results, paper.md line 5)." in notes
    assert "Table 2 column “Runtime” holds measured values, and neither its header nor its cells name a unit." in notes
    assert "Table 2 column “Peak” gives numbers to 1, 2 decimal places." in notes
    assert "Table 2 has 1 empty or dashed cells: say whether each means zero, not measured or not applicable." in notes
    assert not any(n.startswith("Table 1 column") for n in notes)  # counts and percentages carry their own meaning
    assert any(n.startswith("Figure 1 has a caption but no image") for n in notes)
    assert "The text cites Table S1, which does not exist (Results, paper.md line 23)." in notes


def test_a_table_wider_than_the_page_and_a_long_main_table_are_noted() -> None:
    wide = figures.Figure("1", 1, 0, 0, kind="table", cells=[["A" * 30] * 8, ["word " * 2] * 8], columns=8, rows=1)
    long = figures.Figure("2", 2, 0, 0, kind="table", cells=[["a", "b"]] + [["1", "2"]] * 40, columns=2, rows=40)
    settings = {"column_mm": 85, "page_mm": 178, "table_pt": 8, "max_rows": 30}
    record, notes = figures.table_notes(wide, settings)
    assert record["fits"] == "neither" and any("wider than the page" in n for n in notes)
    assert any("has 40 rows" in n for n in figures.table_notes(long, settings)[1])
    long.part = "supplement"
    assert not any("rows" in n for n in figures.table_notes(long, settings)[1])  # length is fine in the supplement


def test_the_supplement_is_read_numbered_s_and_held_to_looser_minimums(tmp_path: Path) -> None:
    (tmp_path / "paper.md").write_text(TABLES)
    (tmp_path / "supplement.md").write_text(SUPPLEMENT)
    png(tmp_path / "low.png", width=1500, height=900)  # 214 dpi across the 178 mm page: below 300, above 150
    result = runner.invoke(figures.app, ["inventory", str(tmp_path / "paper.md"), "--supplement", str(tmp_path / "supplement.md"),
                                         "--output-dir", str(tmp_path / "out")])
    assert result.exit_code == 0, result.output
    document = json.loads((tmp_path / "out" / "figures.json").read_text())
    supp = {r["id"]: r for r in document["items"] if r["part"] == "supplement"}
    assert set(supp) == {"Table S1", "Figure S1"} and supp["Figure S1"]["printed_width"] == "page (supplement)"
    notes = notes_of(tmp_path / "out")
    assert not any(n.startswith("Figure S1: low.png is") for n in notes)  # 214 dpi passes the supplement's 150
    assert "Figure S1 is cited only within the supplement; the main text never points a reader to it." in notes
    assert not any("caption of Figure S1" in n for n in notes)  # within the supplement, "Figure 1." is its own Figure S1
    assert not any("Table S1" in n and "does not exist" in n for n in notes)
    assert "## Supplement" in (tmp_path / "out" / "figures.md").read_text()


def test_the_runs_other_supplementary_files_are_read_or_listed(tmp_path: Path) -> None:
    (tmp_path / "paper.md").write_text(TABLES)
    (tmp_path / "supplement.md").write_text(SUPPLEMENT)
    (tmp_path / "data.xlsx").write_bytes(b"PK")
    (tmp_path / "refs.bib").write_text("@article{a, title={A}}")
    png(tmp_path / "low.png", width=1500, height=900)
    run = tmp_path / "RUN"
    run.mkdir()
    inputs = [{"original": (tmp_path / name).as_posix(), "snapshot": f"inputs/0{i}-{name}"}
              for i, name in enumerate(("paper.md", "supplement.md", "data.xlsx", "refs.bib"), 1)]
    (run / "run.json").write_text(json.dumps({"inputs": inputs}))
    result = runner.invoke(figures.app, ["inventory", str(tmp_path / "paper.md"), "--run", str(run),
                                         "--output-dir", str(tmp_path / "out")])
    assert result.exit_code == 0, result.output
    document = json.loads((tmp_path / "out" / "figures.json").read_text())
    assert {r["id"] for r in document["items"] if r["part"] == "supplement"} == {"Table S1", "Figure S1"}
    assert document["not_read"] == [{"path": (tmp_path / "data.xlsx").as_posix(), "format": ".xlsx"}]  # no .bib
    page = (tmp_path / "out" / "figures.md").read_text()
    assert "## Supplementary files not read" in page and "data.xlsx is one of the run's supplementary files" in page
    again = runner.invoke(figures.app, ["inventory", str(tmp_path / "paper.md"), "--supplement", str(tmp_path / "supplement.md"),
                                        "--run", str(run), "--output-dir", str(tmp_path / "out2")])
    assert again.exit_code == 0 and len(json.loads((tmp_path / "out2" / "figures.json").read_text())["supplements"]) == 1


def test_a_working_copy_given_as_the_paper_is_not_read_again_as_a_supplement(tmp_path: Path) -> None:
    """RM19 R30: with the stage's working copy as the paper, --run read the manuscript itself as a supplement and
    listed every table twice."""
    (tmp_path / "paper.md").write_text(TABLES)
    stage = tmp_path / "RUN" / "manuscript-figures"
    stage.mkdir(parents=True)
    (stage / "working.md").write_text(TABLES.replace("\n\n", "\n\nEdited line.\n\n", 1))
    (tmp_path / "RUN" / "run.json").write_text(json.dumps({"inputs": [
        {"original": (tmp_path / "paper.md").as_posix(), "snapshot": "inputs/01-paper.md"}]}))
    result = runner.invoke(figures.app, ["inventory", str(stage / "working.md"), "--run", str(tmp_path / "RUN"),
                                         "--output-dir", str(tmp_path / "out")])
    assert result.exit_code == 0, result.output
    document = json.loads((tmp_path / "out" / "figures.json").read_text())
    assert not [r for r in document["items"] if r["part"] == "supplement"] and document["supplements"] == []


def test_a_figure_supplement_is_an_item_of_its_own_and_its_citations_are_its_own(tmp_path: Path) -> None:
    """"Figure 3—figure supplement 1" is never Figure 3: not its caption, not its image, not a citation of it."""
    assert figures.caption_number("**Figure 3—figure supplement 1.** Two views.") == "3—figure supplement 1"
    assert figures.caption_number("Figure 3 – figure supplement 2: More.") == "3—figure supplement 2"
    assert figures.caption_number("**Figure 3—source data 1.** The numbers.") is None
    assert figures.caption_number("**Figure 31.** Late.") == "31"
    assert figures.caption_number("**Supplementary Figure S2.** Its own.") == "S2"
    for name in ("f3.png", "f3s1.png"):
        png(tmp_path / name)
    paper = tmp_path / "paper.md"
    paper.write_text("## Results\n\nThe view is in Figure 3—figure supplement 1B, and the list in Figure 3A.\n\n"
                     "![](f3.png)\n\n**Figure 3.** The list.\n\n![](f3s1.png)\n\n**Figure 3—figure supplement 1.** The view.\n",
                     encoding="utf-8")
    source, items = figures.find_figures(paper)
    assert [(f.id, f.slug, f.files, f.part) for f in items] == [
        ("Figure 3", "figure-3", ["f3.png"], "main"),
        ("Figure 3—figure supplement 1", "figure-3-supplement-1", ["f3s1.png"], "supplement")]
    cites = figures.citations(source, items)
    assert [c["id"] for c in cites] == ["Figure 3—figure supplement 1", "Figure 3"]
    assert all(c["exists"] for c in cites)


def test_a_box_a_supplements_plain_pointer_and_table_headers_read_right(tmp_path: Path) -> None:
    """A Box set as a table is Box 1 and cited as such; a supplement that captions its own items "Figure S1" means the
    main text's Figure 4 by "Figure 4"; "Time, s" names a unit; a group-heading row has no missing values."""
    main = tmp_path / "paper.md"
    main.write_text(
        "# P\n\n## 1. Users\n\nBox 1 says who it is for.\n\n**Box 1.** Who the tool is for.\n\n"
        "| User | Starts at |\n|---|---|\n| Clinician | Report |\n| Student | Notebook |\n\n"
        "Table 1 gives the times.\n\n**Table 1.** Times.\n\n"
        "| Step | Time, s |\n|---|---|\n| Generation I | |\n| Annotation | 31.5 |\n| Scoring | 12.25 |\n\n"
        "![A plot](f4.png)\n\n**Figure 4.** The plot.\n\nFigure 4 shows it; Box 1 again.\n", encoding="utf-8")
    supp = tmp_path / "supp.md"
    supp.write_text("# S\n\nThese are quantitative summaries. Figure 4 uses recorded fields; see Figure S1.\n\n"
                    "![A](s1.png)\n\n**Figure S1.** More.\n", encoding="utf-8")
    source, items = figures.find_figures(main)
    ssource, sitems = figures.find_figures(supp, "supplement")
    assert {f.id for f in items} == {"Box 1", "Table 1", "Figure 4"}
    every = items + sitems
    cites = figures.citations(source, every) + figures.citations(ssource, every, "supplement")
    assert not [c for c in cites if not c["exists"]], [c["id"] for c in cites if not c["exists"]]
    assert "Box 1" in {c["id"] for c in cites}
    table = next(f for f in items if f.id == "Table 1")
    _, notes = figures.table_notes(table, {"table_pt": 8, "column_mm": 85, "page_mm": 170, "max_rows": 12})
    assert not [n for n in notes if "unit" in n or "empty" in n], notes


def test_a_figure_of_a_cited_paper_is_no_missing_figure_and_cell_units_count(tmp_path: Path) -> None:
    main = tmp_path / "paper.md"
    main.write_text("# P\n\nThe model was tuned as before (Boshar et al. 2025, Fig. 3E; Agarwal 2025, Table S6), "
                    "and Figure 1 shows ours.\n\n![A](f1.png)\n\n**Figure 1.** Ours.\n\n**Table 1.** Sizes.\n\n"
                    "| Model | Parameters | Peak memory |\n|---|---|---|\n| A | 110.5 M | 12.25 GiB |\n"
                    "| B | 350.75 M | 30.5 GiB |\n", encoding="utf-8")
    source, items = figures.find_figures(main)
    assert not [c for c in figures.citations(source, items) if not c["exists"]]
    table = next(f for f in items if f.kind == "table")
    _, notes = figures.table_notes(table, {"table_pt": 8, "column_mm": 85, "page_mm": 170, "max_rows": 12})
    assert not [n for n in notes if "unit" in n], notes


UNLINKED = """# A paper

## Results

The model fits (Figure 1), and the panels agree (Figure 2; Supplementary Figure S1).

Figure 1. The fit of the model.

Figure 2. The panels.

Supplementary Figure S1. The residuals.

Figure 10. A figure with no file.
"""


def test_figures_kept_beside_the_text_are_found_by_their_number(tmp_path: Path) -> None:
    paper = tmp_path / "draft" / "paper.md"
    paper.parent.mkdir()
    paper.write_text(UNLINKED, encoding="utf-8")
    png(tmp_path / "draft" / "figures" / "Figure_1.png")
    png(tmp_path / "draft" / "figures" / "fig2a.png")
    png(tmp_path / "draft" / "figures" / "fig2b.png")
    png(tmp_path / "draft" / "figures" / "FigS1.png")
    (tmp_path / "draft" / "figures" / "fig1-notes.txt").write_text("notes", encoding="utf-8")  # no image: never taken
    _, found = figures.find_figures(paper)
    files = {f.id: f.files for f in found}
    assert files["Figure 1"] == ["figures/Figure_1.png"]
    assert files["Figure 2"] == ["figures/fig2a.png", "figures/fig2b.png"]
    assert files["Figure S1"] == ["figures/FigS1.png"]  # "FigS1" is the supplement's, not Figure 1's
    assert files["Figure 10"] == []  # "fig1" never matches Figure 10
    assert all(f.unlinked for f in found if f.files)
    # A folder elsewhere, named on the command line, as the seats' and the readers' workspaces take it.
    elsewhere = tmp_path / "images"
    png(elsewhere / "figure-10.png")
    into = tmp_path / "seat" / "figures"
    result = runner.invoke(figures.app, ["workspace", str(paper), "--into", str(into), "--figures-dir", str(elsewhere)])
    assert result.exit_code == 0, result.output
    index = (into / "index.md").read_text(encoding="utf-8")
    assert "- **Figure 10**: `figure-10.png`" in index
    assert "- **Figure 1**: (no image)" in index  # only the folder named is searched
    out = tmp_path / "inventory"
    assert runner.invoke(figures.app, ["inventory", str(paper), "--output-dir", str(out)]).exit_code == 0
    assert any("Figure 1 is not linked from the manuscript; its image was read from figures/Figure_1.png" in n
               for n in notes_of(out))


def test_a_main_text_pointer_to_a_supplementary_section_cites_the_tables_in_it(tmp_path: Path) -> None:
    paper = tmp_path / "paper.md"
    paper.write_text("# Paper\n\n## Results\n\nThe benchmarks are in Supplementary Note 2.\n", encoding="utf-8")
    supplement = tmp_path / "supplement.md"
    supplement.write_text("# Supplement\n\n## Supplementary Note 1. Data\n\nTable S1. Samples.\n\n| a | b |\n|---|---|\n"
                          "| 1 | 2 |\n\n## Supplementary Note 2. Benchmarks\n\nTable S2. Times.\n\n| a | b |\n|---|---|\n"
                          "| 1 | 2 |\n", encoding="utf-8")
    out = tmp_path / "out"
    result = runner.invoke(figures.app, ["inventory", str(paper), "--supplement", str(supplement), "--output-dir", str(out)])
    assert result.exit_code == 0, result.output
    notes = notes_of(out)
    assert not any(n.startswith("Table S2") for n in notes)  # the reader is sent to Note 2, which holds it
    assert any(n.startswith("Table S1") for n in notes)  # Note 1 is pointed to by nothing


def test_export_writes_one_folder_per_item_to_submit(tmp_path: Path) -> None:
    """Each figure's own file unchanged, a TIFF at its printed width (never enlarged), its caption, the code that
    names it and a redrawn draft beside it; each table as CSV; a raster under the venue's resolution is said."""
    import pymupdf

    doc = pymupdf.open()
    page = doc.new_page(width=300, height=150)
    page.insert_text((20, 60), "Survival by group", fontsize=9)
    doc.save(tmp_path / "survival_curves.pdf")
    png(tmp_path / "low.png", width=600, height=300)
    (tmp_path / "paper.md").write_text(
        "# P\n\n## Results\n\nSee Figure 1, Figure 2 and Table 1.\n\n![](survival_curves.pdf)\n\n**Figure 1.** Survival.\n\n"
        "![](low.png)\n\n**Figure 2.** A photo.\n\n**Table 1.** Counts.\n\n| Group | n |\n|---|---|\n| A | 4 |\n| B | 5 |\n",
        encoding="utf-8")
    code = tmp_path / "code"
    code.mkdir()
    (code / "plot.py").write_text("plt.savefig('survival_curves.pdf')\n")
    (code / "other.py").write_text("print('nothing')\n")
    proposed = tmp_path / "proposed" / "figure-1"
    proposed.mkdir(parents=True)
    (proposed / "plot.py").write_text("# redrawn\n")
    out = tmp_path / "export"
    result = runner.invoke(figures.app, ["export", str(tmp_path / "paper.md"), "--into", str(out), "--code", str(code),
                                         "--proposed", str(tmp_path / "proposed")])
    assert result.exit_code == 0, result.output
    document = json.loads((out / "export.json").read_text())
    one, two, table = document["items"]
    assert one["folder"] == "main/figure-1" and one["drawn_by"] == [(code / "plot.py").as_posix()]
    assert (out / "main" / "figure-1" / "figure-1.pdf").read_bytes() == (tmp_path / "survival_curves.pdf").read_bytes()
    with Image.open(out / "main" / "figure-1" / "figure-1.tif") as image:
        assert image.width == round(85 / 25.4 * 600) and round(image.info["dpi"][0]) == 600
    assert one["proposed"] == ["proposed/plot.py"]
    with Image.open(out / "main" / "figure-2" / "figure-2.tif") as image:
        assert image.width == 600  # never enlarged
    assert two["drawn_by"] == [] and two["files"][0]["tiff"][0]["dpi"] == 179
    assert (out / "main" / "table-1" / "table-1.csv").read_text().splitlines() == ["Group,n", "A,4", "B,5"]
    assert (out / "main" / "figure-2" / "caption.md").read_text().startswith("Figure 2\n\n**Figure 2.** A photo.")
    readme = (out / "README.md").read_text()
    assert "## Before you send them" in readme and "179 dpi printed 85 mm wide" in readme
    assert "drawn by" in readme and "no code found that names it" in readme and "redrawn draft" in readme
    again = runner.invoke(figures.app, ["export", str(tmp_path / "paper.md"), "--into", str(out)])
    assert again.exit_code == 1  # an earlier export stays


def test_another_works_figures_and_tables_are_not_this_papers(tmp_path: Path) -> None:
    """RM19 R29: a cited paper's figure named in the Introduction, and a cited work's supplementary table in notes
    after the References, were listed as this paper's missing items."""
    text = ("# Paper\n\n## Introduction\n\nThe curve in Fig. 3 of Smith et al. motivated us, as did their Table 2.\n\n"
            "## Results\n\nFigure 1 shows the result.\n\n![Figure 1. The result.](low.png)\n\n## References\n\n"
            "Smith, J. (2020). A paper. *J*, 1, 1.\n\nCompare with Supplementary Table 7 when we revise.\n")
    (tmp_path / "paper.md").write_text(text)
    png(tmp_path / "low.png", width=1500, height=900)
    result = runner.invoke(figures.app, ["inventory", str(tmp_path / "paper.md"), "--output-dir", str(tmp_path / "out")])
    assert result.exit_code == 0, result.output
    notes = notes_of(tmp_path / "out")
    assert not any("does not exist" in n for n in notes), notes


def test_a_unit_in_any_brackets_or_in_the_caption_counts_and_a_stray_cell_is_named() -> None:
    """RM19 R29 (rest): "Age (years)", "Latency [ms]" and a caption's "Times are in seconds" were read as no unit,
    and a row with one cell more than its header was counted as empty cells."""
    settings = {"table_pt": 8, "column_mm": 85, "page_mm": 170, "max_rows": 30}
    rows = [["Group", "Age (years)", "Latency [ms]", "Time", "Weight (mean)"],
            ["A", "41.25", "12.5", "3.75", "7.5"], ["B", "38.5", "14.25", "2.5", "8.25"]]
    table = figures.Figure("1", 1, 0, 0, kind="table", cells=rows, columns=5, rows=2,
                           caption="Latencies per group. Times are in seconds.")
    _, notes = figures.table_notes(table, settings)
    units = [n for n in notes if "unit" in n]
    assert units == ["column “Weight (mean)” holds measured values, and neither its header nor its cells name a unit"]
    table.caption = "Latencies per group."
    assert any("“Time”" in n for n in figures.table_notes(table, settings)[1])
    table.cells = [rows[0], rows[1] + ["stray"], rows[2]]
    _, notes = figures.table_notes(table, settings)
    assert any(n.startswith("row 1 has more cells than the header's 5") for n in notes)
    assert not any("empty" in n for n in notes)
