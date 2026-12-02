"""manuscript-write, part one (0.76.0): the inventory, findings traced to files, candidate stories, the claim plan."""

from __future__ import annotations

import importlib.util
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
