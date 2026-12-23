"""0.78.0: the faults the A3 benchmark pilot met (docs/paper/benchmark/A3/run-log.md).

A blind run of the integrity check and the referee panel on an eLife reviewed preprint (Penumbria v1). Each test is
one place the run log says the plugin made its agent struggle or reported something false. The lock held through a
slow command is tested in tests/test_project_runs.py.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path
from types import ModuleType

from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
runner = CliRunner()


def _load(name: str, path: Path) -> ModuleType:
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


scan = _load("scan_0_78", ROOT / "skills/manuscript-integrity-check/scripts/scan.py")
support = _load("support_0_78", ROOT / "skills/manuscript-reference-check/scripts/support.py")
numbers = _load("number_check_0_78", ROOT / "skills/manuscript-integrity-check/scripts/number_check.py")
check = _load("check_findings_0_78", ROOT / "skills/manuscript-peer-review/scripts/check_findings.py")
workspaces = _load("workspaces_0_78", ROOT / "skills/manuscript-peer-review/scripts/workspaces.py")
availability = _load("check_availability_0_78", ROOT / "skills/manuscript-reporting-check/scripts/check_availability.py")
runs = _load("runs_0_78", ROOT / "skills/manuscript-integrity-check/scripts/runs.py")


def test_a_doi_with_brackets_is_read_whole():
    # Zernike's 1934 Physica paper: the scan cut its DOI at "(" and reported it as unresolvable.
    assert scan.DOI_RE.search("https://doi.org/10.1016/s0031-8914(34)80259-5.").group(1).rstrip(".") == "10.1016/s0031-8914(34)80259-5"
    assert scan.DOI_RE.search("(doi: 10.1038/s41592-020-01018-x)").group(1) == "10.1038/s41592-020-01018-x"
    assert scan.DOI_COLON_LINK.search("https://doi.org:10.1016/s0031-8914(34)80259-5").group(1).endswith("80259-5")


def test_a_bracketed_list_of_values_is_no_citation():
    line = "crop sizes [[7], [1], [1]]: [128, 128, 128], as in [3, 4] and [12]"
    flagged = {m.group(0): scan._value_list(line, m) for m in scan.NUMERIC_CITE_RE.finditer(line)}
    assert flagged == {"[7]": True, "[1]": True, "[128, 128, 128]": True, "[3, 4]": False, "[12]": False}
    plain = "refs [3], [5] and [7-9]"
    assert not any(scan._value_list(plain, m) for m in scan.NUMERIC_CITE_RE.finditer(plain))


def test_3d_is_no_number_a_passage_must_hold():
    assert [n for n, _ in support.numbers_in("3D segmentation of 2d slices, 5 mM, 3 runs, 10x")] == ["5", "3", "10"]


def test_training_constants_are_found(tmp_path: Path):
    paper = tmp_path / "paper.md"
    paper.write_text("# Methods\n\nWe train with SGD at a learning rate of 1e-4 and a momentum of 0.9 for 120,000 "
                     "iterations. The background is set at -5.0.\n\nWe ran 300 trials, tuned on the validation fold.\n",
                     encoding="utf-8")
    found = [f for f in numbers.run(paper).findings if f.check == "constant"]
    named = " ".join(f.message for f in found)
    assert "learning rate of 1e-4" in named and "momentum of 0.9" in named and "120,000 iterations" in named
    assert "set at -5.0" in named and "300 trials" not in named  # "tuned" gives the reason


def test_one_journal_under_two_spellings_is_one_venue():
    reports = [{"seat": "skeptic", "recommendations": [{"venue": "eLife"}]},
               {"seat": "champion", "recommendations": [{"venue": "elife"}]}]
    spelled: dict[str, str] = {}
    for r in reports:
        for rec in r["recommendations"]:
            spelled.setdefault(rec["venue"].casefold(), rec["venue"])
    assert list(spelled.values()) == ["eLife"]
    source = (ROOT / "skills/manuscript-peer-review/scripts/check_findings.py").read_text(encoding="utf-8")
    assert "casefold()" in source


def test_a_dropped_finding_needs_no_verdict():
    source = (ROOT / "skills/manuscript-peer-review/scripts/check_findings.py").read_text(encoding="utf-8")
    assert 'if adjudicated and verdict is None and f.get("route") != "dropped":' in source


def test_the_defender_gets_a_brief(tmp_path: Path):
    brief = workspaces.defender_brief(tmp_path / "defender", ["manuscript.md", "findings-to-answer.json"])
    assert "You are the **defender**" in brief and (tmp_path / "defender").as_posix() in brief
    assert "`manuscript.md`, `findings-to-answer.json`" in brief and "defence.json" in brief
    assert not re.search(r"\{[a-z_]+\}", brief) and "\n> " not in brief


def test_the_seats_findings_merge_into_one_file(tmp_path: Path):
    for seat, fid in (("skeptic", "SK-1"), ("champion", "CH-1"), ("evidence-statistics@codex", "7")):
        folder = tmp_path / "seats" / seat
        folder.mkdir(parents=True)
        (folder / "findings.json").write_text(json.dumps({
            "findings": [{"id": fid, "concern": "c"}], "strengths": [{"text": "s"}],
            "report": {"recommendations": [{"venue": "eLife", "recommendation": "major revision"}]}}), encoding="utf-8")
    result = runner.invoke(workspaces.app, ["merge", str(tmp_path), "skeptic", "champion", "evidence-statistics@codex"])
    assert result.exit_code == 0, result.output
    merged = json.loads((tmp_path / "findings.merged.json").read_text(encoding="utf-8"))
    assert [f["seat"] for f in merged["findings"]] == ["skeptic", "champion", "evidence-statistics"]
    assert [r["seat"] for r in merged["reports"]] == ["skeptic", "champion", "evidence-statistics"]
    assert json.loads(result.output)["ids_without_prefix"] == ["evidence-statistics@codex: 7"]
    again = runner.invoke(workspaces.app, ["merge", str(tmp_path), "skeptic"])
    assert again.exit_code != 0  # never written over without --replace


def test_the_same_seat_on_another_model_gets_ids_of_its_own(tmp_path: Path):
    findings = [{"id": "SK-1", "concern": "a"}, {"id": "SK-2", "concern": "b", "related": ["SK-1"]}]
    for seat in ("skeptic", "skeptic@codex"):
        folder = tmp_path / "seats" / seat
        folder.mkdir(parents=True)
        (folder / "findings.json").write_text(json.dumps({"findings": findings, "report": {
            "recommendations": [{"venue": "eLife", "rests_on": ["SK-2"]}]}}), encoding="utf-8")
    result = runner.invoke(workspaces.app, ["merge", str(tmp_path), "skeptic", "skeptic@codex"])
    assert result.exit_code == 0, result.output
    merged = json.loads((tmp_path / "findings.merged.json").read_text(encoding="utf-8"))["findings"]
    assert [f["id"] for f in merged] == ["SK-1", "SK-2", "SK-3", "SK-4"]
    assert merged[3]["related"] == ["SK-3"]  # the seat's own reference follows its finding
    assert (merged[2]["original_id"], merged[2]["from_workspace"]) == ("SK-1", "skeptic@codex")
    assert "original_id" not in merged[0]
    reports = json.loads((tmp_path / "findings.merged.json").read_text(encoding="utf-8"))["reports"]
    assert [r["recommendations"][0]["rests_on"] for r in reports] == [["SK-2"], ["SK-4"]]
    assert json.loads(result.output)["renumbered"] == [
        {"workspace": "skeptic@codex", "from": "SK-1", "to": "SK-3"},
        {"workspace": "skeptic@codex", "from": "SK-2", "to": "SK-4"}]


def test_an_empty_data_statement_is_current_when_the_abstract_offers_the_data():
    lines = ["# Abstract", "", "We release a hand-labeled confocal dataset of 1,543 neurons.", "", "# Data availability",
             "", "6 annotated images of neurons in zebrafish.", ""]
    assert availability._abstract_releases(lines, (1, 4)) == "We release"
    assert availability._abstract_releases(["A new annotated dataset of cells."], (0, 1)) == "new annotated dataset"
    assert availability._abstract_releases(lines[3:], None) is None


def test_briefs_have_a_role():
    assert "brief" in runs.ROLES
