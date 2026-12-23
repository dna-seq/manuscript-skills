"""manuscript-write, part one (0.76.0): the inventory, findings traced to files, candidate stories, the claim plan."""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path
from types import ModuleType

import pytest
import yaml
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT / "evals" / "fixtures" / "manuscript-write" / "repo"
SCRIPTS = ROOT / "skills" / "manuscript-write" / "scripts"


def _load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


inv = _load("write_inventory", SCRIPTS / "inventory.py")
st = _load("write_stories", SCRIPTS / "stories.py")

FINDINGS = {"findings": [
    {"id": "F1", "statement": "Essential promoters drift less with age than random CpGs in blood.",
     "numbers": [{"value": "0.41", "file": "results/blood/gaps.csv"}, {"value": "412", "file": "results/blood/gaps.csv"}]},
    {"id": "F2", "statement": "The gap holds in cortex, smaller.",
     "numbers": [{"value": "0.29", "file": "results/cortex/gaps.csv"}]},
    {"id": "F3", "statement": "Higher expression goes with a larger gap in blood.",
     "numbers": [{"value": "-0.318", "file": "results/expression.json"}]},
    {"id": "F4", "statement": "The entropy clock is less accurate than Horvath's on the test split.",
     "numbers": [{"value": "4.62", "file": "results/clock_mae.tsv"}, {"value": "3.91", "file": "results/clock_mae.tsv"}]},
]}


def story(sid: str, **over: object) -> dict:
    s = {
        "id": sid, "title": "Essential promoters are shielded from age-related drift",
        "abt": "Methylation drifts with age, but essential promoters drift less, so drift is constrained by function.",
        "findings": ["F1", "F2", "F3"], "left_out": [{"finding": "F4", "where": "another paper"}],
        "matrix": [{"claim": "The shield holds in two tissues", "evidence": ["F1", "F2"], "status": "supported"},
                   {"claim": "The shield follows expression", "evidence": ["F3"], "status": "partly"},
                   {"claim": "The shield is not a matching artefact", "evidence": [], "status": "needs analysis"}],
        "todo": [{"analysis": "Permuted matched null", "for_claim": 3, "why": "control",
                  "if_negative": "the shield is an artefact and the story falls"}],
        "weakest_link": "Expression is measured in blood only.",
    }
    s.update(over)
    return s


def two_stories() -> dict:
    return {"stories": [story("S1"), story(
        "S2", title="An entropy clock and what it misses",
        abt="Entropy clocks are simple, but ours is less accurate than Horvath's, so entropy needs the promoter context.",
        findings=["F4", "F1"], left_out=[{"finding": "F2", "where": "supplement"}, {"finding": "F3", "where": "dropped"}],
        matrix=[{"claim": "The clock is less accurate", "evidence": ["F4"], "status": "supported"}],
        todo=[], selected_on="the test split's MAE")]}


@pytest.fixture()
def work(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    shutil.copytree(REPO, repo)
    (tmp_path / "findings.yaml").write_text(yaml.safe_dump(FINDINGS), encoding="utf-8")
    (tmp_path / "stories.yaml").write_text(yaml.safe_dump(two_stories()), encoding="utf-8")
    return tmp_path


def test_inventory_lists_tables_with_shape_and_their_producers(work: Path):
    result = inv.inventory(work / "repo")
    entries = {e["path"]: e for e in result["entries"]}
    blood = entries["results/blood/gaps.csv"]
    assert blood["kind"] == "table" and blood["rows"] == 2 and blood["columns"][:3] == ["group", "n", "gap_sd"]
    assert entries["results/clock_mae.tsv"]["columns"] == ["model", "test_mae_years", "train_mae_years"]
    assert entries["results/clock_mae.tsv"]["written_by"] == ["scripts/clock.py"]
    assert entries["results/expression.json"]["keys"][:2] == ["tissue", "spearman_rho"]
    assert entries["NOTES.md"]["kind"] == "text"
    text = inv.markdown(result)
    assert "## Results tables" in text and "`results/blood/gaps.csv`" in text


def test_inventory_cli_refuses_a_missing_folder(tmp_path: Path):
    assert CliRunner().invoke(inv.app, [str(tmp_path / "nowhere")]).exit_code == 2


@pytest.mark.parametrize("value, found, ok", [
    ("0.41", "0.4132", True), ("0.413", "0.4132", True), ("0.42", "0.4132", False),
    ("41%", "0.4132", True), ("412", "412", True), ("-0.318", "-0.318", True), ("4.6", "4.62", True),
    ("1,840", "1840", True), ("0.0002", "0.00021", True), ("5", "4.62", True), ("4", "4.62", False),
])
def test_a_number_matches_as_written_or_rounded(value: str, found: str, ok: bool):
    assert st._matches(value, st._decimal(found)) is ok


def test_traced_findings_and_good_stories_pass(work: Path):
    result = CliRunner().invoke(st.app, ["check", str(work / "findings.yaml"), str(work / "stories.yaml"),
                                         "--root", str(work / "repo")])
    assert result.exit_code == 0, result.output


def test_a_number_no_file_holds_fails(work: Path):
    bad = yaml.safe_load((work / "findings.yaml").read_text())
    bad["findings"][0]["numbers"][0]["value"] = "0.52"
    bad["findings"][1]["numbers"][0].pop("file")
    bad["findings"][2]["numbers"][0]["file"] = "../outside.json"
    problems = st.check_findings(bad["findings"], (work / "repo").resolve())
    assert any("0.52 is not in results/blood/gaps.csv" in p for p in problems)
    assert any("names no file" in p for p in problems)
    assert any("no file ../outside.json" in p for p in problems)


def test_story_problems_are_named(work: Path):
    findings = FINDINGS["findings"]
    one = st.check_stories([story("S1")], findings)
    assert any("1 stories" in p for p in one)
    broken = story("S1", abt="Drift is constrained by function.", left_out=[],
                   matrix=[{"claim": "x", "evidence": [], "status": "supported"},
                           {"claim": "y", "evidence": ["F9"], "status": "partly"},
                           {"claim": "z", "evidence": [], "status": "needs analysis"}],
                   todo=[{"analysis": "a", "for_claim": 1, "why": "control"}], weakest_link="")
    problems = st.check_stories([broken, story("S2")], findings)
    joined = "\n".join(problems)
    assert "And-But-Therefore" in joined
    assert "says nothing of F4" in joined
    assert "supported with no finding" in joined
    assert "cites F9" in joined
    assert "needs an analysis no todo entry names (for_claim: 3)" in joined
    assert "negative result" in joined
    assert "weakest link" in joined


def test_show_puts_the_stories_side_by_side_and_flags_post_hoc(work: Path):
    out = work / "stories.md"
    result = CliRunner().invoke(st.app, ["show", str(work / "findings.yaml"), str(work / "stories.yaml"),
                                         "--root", str(work / "repo"), "--md", str(out)])
    assert result.exit_code == 0, result.output
    text = out.read_text()
    assert "| | S1 | S2 |" in text and "| Analyses still needed | 1 | 0 |" in text
    assert "post-hoc selection" in text and "Permuted matched null" in text


def test_choose_writes_the_claim_plan_with_the_others(work: Path):
    out = work / "CLAIMS.md"
    result = CliRunner().invoke(st.app, ["choose", str(work / "findings.yaml"), str(work / "stories.yaml"),
                                         "--root", str(work / "repo"), "--story", "S1", "--by", "authors",
                                         "--why", "the gap was the surprise", "--out", str(out)])
    assert result.exit_code == 0, result.output
    text = out.read_text()
    assert "Story S1, chosen by the authors" in text and "the gap was the surprise" in text
    assert "- [ ] Permuted matched null (claim 3; control)" in text
    assert "F4 (another paper)" in text and "- S2, *An entropy clock and what it misses*" in text


def test_choose_refuses_an_unknown_story_or_a_missing_reason(work: Path):
    base = ["choose", str(work / "findings.yaml"), str(work / "stories.yaml"), "--root", str(work / "repo"),
            "--by", "automatic", "--out", str(work / "CLAIMS.md")]
    assert CliRunner().invoke(st.app, base + ["--story", "S9", "--why", "x"]).exit_code == 2
    assert CliRunner().invoke(st.app, base + ["--story", "S1", "--why", " "]).exit_code == 2


# --- part two: the outline and the draft (0.77.0) -------------------------------------------------------------------

dr = _load("write_draft", SCRIPTS / "draft.py")

OUTLINE = {"story": "S1", "paragraphs": [
    {"section": "Introduction", "says": "Methylation drifts with age, and nobody knows whether function constrains it."},
    {"section": "Results", "says": "Essential promoters drift less than random CpGs in blood and cortex.",
     "claims": [1], "figure": "Figure 1"},
    {"section": "Results", "says": "The shield follows expression in blood.", "claims": [2], "figure": "Figure 2"},
    {"section": "Results", "says": "The shield is not an artefact of matching.", "claims": [3]},
    {"section": "Discussion", "says": "Function constrains drift, which clocks built on random CpGs miss."},
    {"section": "Methods", "says": "Gaps are differences in standardised drift between matched sets."},
], "figures": {
    "Figure 1": {"shows": "The drift gap of essential promoters in blood and cortex.",
                 "from": ["results/blood/gaps.csv", "results/cortex/gaps.csv"],
                 "script": "figures/draw.py", "file": "figures/figure-1.png"},
    "Figure 2": {"shows": "Drift against expression in blood.", "from": "results/expression.json",
                 "script": "figures/draw.py", "file": "figures/figure-2.png"},
}}

DRAFT = """# Essential promoters are shielded from age-related drift

## Introduction

Methylation drifts with age across the genome (Horvath 2013), and nobody knows whether function constrains it.

## Results

Essential promoters drift less than random CpGs in blood (0.41 SD, n = 412; Figure 1) and in cortex (0.29 SD).

The shield follows expression in blood: promoters of more highly expressed genes drift less (rho = -0.318).

The shield is not an artefact of matching. [Analysis needed: a permuted matched null for the essential set]

## Discussion

Function constrains drift, which clocks built on random CpGs miss.

## Methods

Gaps are differences in standardised drift between matched sets, with 1,000 permutations.

## References

1. Horvath S. DNA methylation age of human tissues. Genome Biol. 2013;14:R115.
"""


@pytest.fixture()
def drafted(work: Path) -> Path:
    (work / "outline.yaml").write_text(yaml.safe_dump(OUTLINE, sort_keys=False), encoding="utf-8")
    (work / "draft.md").write_text(DRAFT, encoding="utf-8")
    figures = work / "repo" / "figures"
    figures.mkdir(exist_ok=True)
    (figures / "draw.py").write_text("# draws both figures from the results\n", encoding="utf-8")
    for n in (1, 2):
        (figures / f"figure-{n}.png").write_bytes(b"\x89PNG")
    return work


def _outline(work: Path):
    return CliRunner().invoke(dr.app, ["outline", str(work / "findings.yaml"), str(work / "stories.yaml"),
                                       str(work / "outline.yaml"), "--root", str(work / "repo")])


def _trace(work: Path, *extra: str):
    return CliRunner().invoke(dr.app, ["trace", str(work / "draft.md"), str(work / "findings.yaml"), "--root",
                                       str(work / "repo"), "--outline", str(work / "outline.yaml"), "--stories",
                                       str(work / "stories.yaml"), *extra])


def test_the_outline_locks_and_lists_its_gap_and_missing_figure(drafted: Path):
    result = _outline(drafted)
    assert result.exit_code == 0, result.output
    assert (drafted / "outline.lock.json").is_file()
    assert "gap: paragraph 4 (Results): carries claim 3" in result.output
    assert "note: paragraph 4 (Results): names no figure or table" in result.output


def test_outline_problems_are_named():
    story_s1 = story("S1")
    bad = {"story": "S1", "paragraphs": [
        {"section": "Results", "says": "One thing. And another thing.", "claims": [1, 7]},
        {"section": "Results", "says": "Nothing carried."}]}
    problems, _, _ = dr.outline_problems(bad, story_s1, "S1")
    joined = "\n".join(problems)
    for needle in ("no Introduction paragraph", "no Discussion paragraph", "no Methods paragraph",
                   "more than one sentence", "claim 7 is no row", "carries no claim", "claim 2 of S1", "claim 3 of S1"):
        assert needle in joined
    assert dr.outline_problems(bad, None, "S9")[0] == ["stories.yaml has no story S9"]


def test_a_traced_draft_from_the_locked_outline_passes(drafted: Path):
    assert _outline(drafted).exit_code == 0
    numbers = drafted / "NUMBERS.json"
    result = _trace(drafted, "--numbers", str(numbers))
    assert result.exit_code == 0, result.output
    traced = {n["value"]: n["from"] for n in json.loads(numbers.read_text())}
    assert traced["0.41"] == "F1" and traced["412"] == "F1" and traced["0.29"] == "F2" and traced["-0.318"] == "F3"
    assert "1" not in traced and "2013" not in traced and "14" not in traced  # pointers, years, references
    assert "check by hand: line" in result.output and "1,000" in result.output
    assert "gap: line" in result.output and "permuted matched null" in result.output


def test_an_untraced_number_fails(drafted: Path):
    assert _outline(drafted).exit_code == 0
    (drafted / "draft.md").write_text(DRAFT.replace("(0.29 SD)", "(0.35 SD)"), encoding="utf-8")
    result = _trace(drafted)
    assert result.exit_code == 1 and "0.35 is in no finding and no results file" in result.output


def test_a_missing_gap_marker_and_a_changed_outline_fail(drafted: Path):
    assert _outline(drafted).exit_code == 0
    (drafted / "draft.md").write_text(DRAFT.replace(
        " [Analysis needed: a permuted matched null for the essential set]", ""), encoding="utf-8")
    result = _trace(drafted)
    assert result.exit_code == 1 and "no [Analysis needed: ...] marker" in result.output
    (drafted / "outline.yaml").write_text(yaml.safe_dump({**OUTLINE, "story": "S1 "}), encoding="utf-8")
    assert "changed since it was locked" in _trace(drafted).output


def test_a_gap_marker_later_in_the_paragraphs_an_outline_sentence_grew_into_counts(drafted: Path):
    """A drafted claim often grows into several paragraphs, with the gap at the end of the last one."""
    assert _outline(drafted).exit_code == 0
    grown = DRAFT.replace(
        "The shield is not an artefact of matching. [Analysis needed: a permuted matched null for the essential set]",
        "The shield is not an artefact of matching.\n\nWe have not yet run a null that keeps the matching and permutes"
        " which genes count. [Analysis needed: a permuted matched null for the essential set]")
    (drafted / "draft.md").write_text(grown, encoding="utf-8")
    assert "outline paragraph 4" not in _trace(drafted).output
    # a marker under the next heading belongs to another outline sentence and does not count
    moved = DRAFT.replace(" [Analysis needed: a permuted matched null for the essential set]", "").replace(
        "which clocks built on random CpGs miss.",
        "which clocks built on random CpGs miss. [Analysis needed: a permuted matched null for the essential set]")
    (drafted / "draft.md").write_text(moved, encoding="utf-8")
    assert "no [Analysis needed: ...] marker" in _trace(drafted).output


def test_an_outline_heading_names_the_draft_subsection_that_carries_its_gap(drafted: Path):
    outline = {**OUTLINE, "paragraphs": [dict(p) for p in OUTLINE["paragraphs"]]}
    outline["paragraphs"][3]["heading"] = "Matching"
    (drafted / "outline.yaml").write_text(yaml.safe_dump(outline), encoding="utf-8")
    assert _outline(drafted).exit_code == 0
    sub = DRAFT.replace(
        "The shield is not an artefact of matching. [Analysis needed: a permuted matched null for the essential set]",
        "### Matching\n\nMatched sets were drawn by CpG density alone.\n\nIts null is open."
        " [Analysis needed: a permuted matched null for the essential set]")
    (drafted / "draft.md").write_text(sub, encoding="utf-8")
    assert "outline paragraph 4" not in _trace(drafted).output


def test_a_draft_from_an_outline_never_locked_fails(drafted: Path):
    result = _trace(drafted)
    assert result.exit_code == 1 and "was never locked" in result.output


def test_the_gap_marker_is_a_placeholder_for_the_integrity_scan():
    scan = _load("write_scan", ROOT / "skills" / "manuscript-integrity-check" / "scripts" / "scan.py")
    m = scan.BRACKET.search("The shield is not an artefact. [Analysis needed: a permuted matched null]")
    assert m and scan.COLON_INSTRUCTION.match(m.group(1))


def test_every_figure_the_outline_names_has_a_plan_and_is_drawn_before_it_is_cited(drafted: Path):
    """A paper cited five figures nobody drew: the outline plans each, figures says which are drawn, trace fails a
    cited figure with no file."""
    bare = {**OUTLINE, "figures": {"Figure 1": OUTLINE["figures"]["Figure 1"],
                                   "Figure 2": {"shows": "", "from": "results/nothing.csv"}}}
    (drafted / "outline.yaml").write_text(yaml.safe_dump(bare, sort_keys=False), encoding="utf-8")
    result = _outline(drafted)
    assert result.exit_code == 1
    assert "Figure 2: its plan says nothing under shows" in result.output
    assert "Figure 2: draws from results/nothing.csv, which is no file" in result.output
    no_plan = {**OUTLINE, "figures": {"Fig. 1": OUTLINE["figures"]["Figure 1"]}}
    assert "Figure 2: no plan under figures" in dr.plan_problems(no_plan, drafted / "repo")[0]
    assert dr.plan_problems(no_plan, drafted / "repo")[1:] == []  # "Fig. 1" is Figure 1
    (drafted / "outline.yaml").write_text(yaml.safe_dump(OUTLINE, sort_keys=False), encoding="utf-8")
    assert _outline(drafted).exit_code == 0
    figs = ["figures", str(drafted / "outline.yaml"), "--root", str(drafted / "repo")]
    done = CliRunner().invoke(dr.app, figs)
    assert done.exit_code == 0 and "Figure 1: drawn (figures/figure-1.png)" in done.output
    (drafted / "repo" / "figures" / "figure-1.png").unlink()
    missing = CliRunner().invoke(dr.app, figs)
    assert missing.exit_code == 1 and "Figure 1: not drawn (figures/figure-1.png is not there)" in missing.output
    traced = _trace(drafted)
    assert traced.exit_code == 1 and "the draft cites Figure 1, which is not drawn" in traced.output
    (drafted / "draft.md").write_text(DRAFT.replace("Figure 1", "Table 3"), encoding="utf-8")
    assert "the draft cites Table 3, which the outline plans no figure for" in _trace(drafted).output


# ---------- figure rounds: drawn, reviewed as printed, drawn again ----------

fr = _load("write_figure_rounds", SCRIPTS / "figure_rounds.py")
figmod = _load("figures_for_rounds", ROOT / "skills" / "manuscript-figures" / "scripts" / "figures.py")


def _inventory_in_process(sheet: Path, out: Path, extra: list[str]):
    result = CliRunner().invoke(figmod.app, ["inventory", str(sheet), "--output-dir", str(out), *extra])
    return type("Done", (), {"returncode": result.exit_code, "stdout": result.output, "stderr": ""})()


def _png(path: Path, width: int, shade: int = 0) -> None:
    from PIL import Image, ImageDraw
    image = Image.new("RGB", (width, width * 2 // 3), "white")
    ImageDraw.Draw(image).rectangle([width // 8, width // 8, width // 2, width // 2], fill=(shade, 80, 160))
    image.save(path)


@pytest.fixture
def rounds(tmp_path: Path, monkeypatch) -> Path:
    monkeypatch.setattr(fr, "run_inventory", _inventory_in_process)
    repo = tmp_path / "repo"
    (repo / "figures").mkdir(parents=True)
    (repo / "results").mkdir()
    (repo / "results" / "gaps.csv").write_text("tissue,gap\nblood,0.41\ncortex,0.29\n", encoding="utf-8")
    (repo / "figures" / "draw.py").write_text("# draws\n", encoding="utf-8")
    _png(repo / "figures" / "figure-1.png", 200)  # 200 px across an 85 mm column: 60 dpi, measured as too coarse
    (repo / "figures" / "table-1.csv").write_text("tissue,gap\nblood,0.41\n", encoding="utf-8")
    outline = {"story": "S1", "paragraphs": [], "figures": {
        "Figure 1": {"shows": "The drift gap in blood and cortex.", "from": "results/gaps.csv",
                     "script": "figures/draw.py", "file": "figures/figure-1.png"},
        "Table 1": {"shows": "The gaps.", "from": "results/gaps.csv", "script": "figures/draw.py",
                    "file": "figures/table-1.csv"}}}
    (tmp_path / "outline.yaml").write_text(yaml.safe_dump(outline), encoding="utf-8")
    return tmp_path


def _rounds(work: Path, command: str, *extra: str):
    return CliRunner().invoke(fr.app, [command, str(work / "outline.yaml"), "--root", str(work / "repo"),
                                       "--into", str(work / "rounds"), *extra])


def _fill(work: Path, n: int, edit) -> None:
    path = work / "rounds" / f"round-{n}" / "review.yaml"
    review = yaml.safe_load(path.read_text(encoding="utf-8"))
    edit(review["figures"])
    path.write_text(yaml.safe_dump(review, sort_keys=False), encoding="utf-8")


def test_a_round_lays_out_the_planned_figures_measures_them_and_writes_the_worksheet(rounds: Path):
    result = _rounds(rounds, "start")
    assert result.exit_code == 0, result.output
    here = rounds / "rounds" / "round-1"
    assert "![Figure 1. The drift gap in blood and cortex.](" in (here / "sheet.md").read_text(encoding="utf-8")
    assert "| blood | 0.41 |" in (here / "sheet.md").read_text(encoding="utf-8")
    assert (here / "printed" / "figure-1" / "sheet.png").is_file() and (here / "brief.md").is_file()
    review = yaml.safe_load((here / "review.yaml").read_text(encoding="utf-8"))
    measured = review["figures"]["Figure 1"]["problems"]
    assert any("dpi" in p["what"] for p in measured) and all(p["source"] == "measured" for p in measured)
    assert not any("cited" in p["what"] for e in review["figures"].values() for p in e["problems"])
    assert json.loads((here / "round.json").read_text())["files"]["Figure 1"]["sha256"]
    assert "is not finished" in _rounds(rounds, "start").output  # round 1 unreviewed


def test_rounds_go_on_until_nothing_major_is_left(rounds: Path):
    assert _rounds(rounds, "start").exit_code == 0
    unfilled = _rounds(rounds, "check")
    assert unfilled.exit_code == 1 and "verdict must be one of" in unfilled.output and "severity must be" in unfilled.output

    def first(figs):
        figs["Figure 1"]["verdict"] = "change"
        for p in figs["Figure 1"]["problems"]:
            p.update(severity="major", fix="draw at 1,200 px across, cropped")
        figs["Figure 1"]["problems"].append({"id": "own-1", "what": "the cortex bar has no label", "severity": "major"})
        figs["Table 1"]["verdict"] = "keep"
    _fill(rounds, 1, first)
    assert "own-1: a major problem needs a fix" in _rounds(rounds, "check").output
    _fill(rounds, 1, lambda f: f["Figure 1"]["problems"][-1].update(fix="label the cortex bar"))
    again = _rounds(rounds, "check")
    assert again.exit_code == 1 and "draw again" in again.output and "label the cortex bar" in again.output

    assert _rounds(rounds, "start").exit_code == 0  # nothing redrawn
    review = yaml.safe_load((rounds / "rounds" / "round-2" / "review.yaml").read_text(encoding="utf-8"))
    assert {e["id"] for e in review["figures"]["Figure 1"]["earlier"]} == {"R1-figure-1-1", "R1-figure-1-2", "own-1"}

    def second(figs):
        figs["Figure 1"]["verdict"] = "keep"
        for p in figs["Figure 1"]["problems"]:
            p.update(severity="none", why="checked by eye")
        for e in figs["Figure 1"]["earlier"]:
            e["status"] = "fixed"
        figs["Table 1"]["verdict"] = "keep"
    _fill(rounds, 2, second)
    unchanged = _rounds(rounds, "check")
    assert unchanged.exit_code == 1 and "file is unchanged since" in unchanged.output

    shutil.rmtree(rounds / "rounds" / "round-2")
    _png(rounds / "repo" / "figures" / "figure-1.png", 1200, shade=40)
    assert _rounds(rounds, "start").exit_code == 0
    _fill(rounds, 2, second)
    done = _rounds(rounds, "check")
    assert done.exit_code == 0 and "done" in done.output, done.output
    summary = json.loads((rounds / "rounds" / "rounds.json").read_text())
    assert summary["state"] == "done" and [r["round"] for r in summary["rounds"]] == [1, 2]


def test_the_last_allowed_round_stops_and_hands_the_rest_to_the_authors(rounds: Path):
    assert _rounds(rounds, "start").exit_code == 0

    def still(figs):
        figs["Figure 1"]["verdict"] = "change"
        for p in figs["Figure 1"]["problems"]:
            p.update(severity="blocker", fix="redraw it larger")
        figs["Table 1"]["verdict"] = "keep"
    _fill(rounds, 1, still)
    stopped = _rounds(rounds, "check", "--max-rounds", "1")
    assert stopped.exit_code == 2 and "stop:" in stopped.output and "redraw it larger" in stopped.output


def test_a_page_wide_plan_is_measured_at_the_page_and_a_vector_twin_in_place_of_its_raster(rounds: Path):
    outline = yaml.safe_load((rounds / "outline.yaml").read_text(encoding="utf-8"))
    outline["figures"]["Figure 1"]["width"] = "page"
    (rounds / "outline.yaml").write_text(yaml.safe_dump(outline), encoding="utf-8")
    from PIL import Image
    Image.open(rounds / "repo" / "figures" / "figure-1.png").save(rounds / "repo" / "figures" / "figure-1.pdf")
    assert _rounds(rounds, "start").exit_code == 0
    here = rounds / "rounds" / "round-1"
    assert "figure-1.pdf" in (here / "sheet-page.md").read_text(encoding="utf-8")
    assert "Figure 1" not in (here / "sheet.md").read_text(encoding="utf-8")
    assert (here / "printed-page" / "figure-1" / "sheet.png").is_file()
    review = yaml.safe_load((here / "review.yaml").read_text(encoding="utf-8"))
    assert review["figures"]["Figure 1"]["folder"] == "printed-page/figure-1"
    assert "prints 178 ×" in " ".join(p["what"] for p in review["figures"]["Figure 1"]["problems"])


def test_check_names_the_problems_a_reviewer_wrote_without_an_id(rounds: Path):
    assert _rounds(rounds, "start").exit_code == 0

    def fill(figs):
        figs["Figure 1"]["verdict"] = "change"
        for p in figs["Figure 1"]["problems"]:
            p.update(severity="minor")
        figs["Table 1"].update(verdict="change", problems=[{"what": "no units", "severity": "major", "fix": "add mm"}])
    _fill(rounds, 1, fill)
    assert _rounds(rounds, "check").exit_code == 1
    review = yaml.safe_load((rounds / "rounds" / "round-1" / "review.yaml").read_text(encoding="utf-8"))
    assert review["figures"]["Table 1"]["problems"][0]["id"] == "R1-table-1-own-1"
    assert _rounds(rounds, "start").exit_code == 0
    again = yaml.safe_load((rounds / "rounds" / "round-2" / "review.yaml").read_text(encoding="utf-8"))
    assert again["figures"]["Table 1"]["earlier"][0]["id"] == "R1-table-1-own-1"


def test_a_figure_renamed_in_the_outline_after_a_round_does_not_block_the_next(rounds: Path):
    assert _rounds(rounds, "start").exit_code == 0
    _fill(rounds, 1, lambda f: [f["Figure 1"].update(verdict="change"),
                                [p.update(severity="minor") for p in f["Figure 1"]["problems"]],
                                f["Table 1"].update(verdict="keep")])
    outline = yaml.safe_load((rounds / "outline.yaml").read_text(encoding="utf-8"))
    outline["figures"]["Table 2"] = outline["figures"].pop("Table 1")
    (rounds / "outline.yaml").write_text(yaml.safe_dump(outline), encoding="utf-8")
    assert _rounds(rounds, "check").exit_code == 0
    result = _rounds(rounds, "start")
    assert result.exit_code == 0, result.output
    assert "Table 2" in (rounds / "rounds" / "round-2" / "review.yaml").read_text(encoding="utf-8")
