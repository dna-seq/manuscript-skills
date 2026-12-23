"""Numbers the authors know lag the analysis (STEM.lagging.yaml beside the manuscript, lagging.py): a run lists the
problems that quote one, shows each as a limitation, and warns when the text no longer holds a listed passage."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/manuscript-dashboard/scripts"


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


viz = load("dashboard", SCRIPTS / "dashboard.py")
sys.path.insert(0, str(SCRIPTS))
lagging = load("lagging", SCRIPTS / "lagging.py")
collect = load("collect", SCRIPTS / "collect.py")
runner = CliRunner()

TEXT = ("# Tool paper\n\n## Results\n\nIn all, 12,431 genes passed the filter. The filter keeps genes expressed in "
        "every tissue, which makes the 12,431 genes a conservative set.\n\nThe score rose by 0.42 in the held-out "
        "cohort.\n")


def finding(fid: str, quote: str, summary: str) -> dict:
    return {"id": fid, "category": "Numbers", "section": "Results", "quote": quote, "summary": summary,
            "severity": "major", "stage": "now", "confidence": "confirmed",
            "evidence": [{"path": "report.md", "quote": "Checked."}]}


def synthetic_run(tmp_path: Path) -> Path:
    paper = tmp_path / "paper.md"
    paper.write_text(TEXT, encoding="utf-8")
    run = tmp_path / "run"
    (run / "inputs").mkdir(parents=True)
    (run / "inputs/01-paper.md").write_text(TEXT, encoding="utf-8")
    stage = run / "manuscript-integrity-check"
    stage.mkdir()
    (stage / "README.md").write_text("# manuscript-integrity-check\n\nStatus: **completed**. Covered.\n", encoding="utf-8")
    (stage / "report.md").write_text("Checked.", encoding="utf-8")
    (stage / "findings.json").write_text(json.dumps({"findings": [
        finding("IC-1", "12,431 genes passed the filter", "The count disagrees with the results table (12,977)"),
        finding("IC-2", "the 12,431 genes a conservative set", "The count is given twice"),
        finding("IC-3", "The score rose by 0.42 in the held-out cohort.", "No interval for the score")]}),
        encoding="utf-8")
    skills = {"manuscript-integrity-check": {"status": "completed", "reason": "Covered.", "artifacts": [], "issues": [],
                                             "changes": [], "commands": []}}
    (run / "run.json").write_text(json.dumps({"run_id": "R1", "started_at": "2026-12-23T00:00:00+00:00", "skills": skills,
        "inputs": [{"original": str(paper), "snapshot": "inputs/01-paper.md", "sha256": "0" * 64}]}), encoding="utf-8")
    return run


def test_add_takes_a_passage_the_manuscript_holds_once_with_a_number_and_list_says_whether_it_is_still_there(
        tmp_path: Path) -> None:
    paper = tmp_path / "paper.md"
    paper.write_text(TEXT, encoding="utf-8")
    # No digit, held twice, held nowhere: refused, and nothing written.
    for quote in ("passed the filter", "12,431 genes", "13,000 genes passed"):
        result = runner.invoke(lagging.app, ["add", str(paper), "--quote", quote, "--why", "rerun"])
        assert result.exit_code == 1, quote
    assert not (tmp_path / "paper.lagging.yaml").exists()
    result = runner.invoke(lagging.app, ["add", str(paper), "--quote", "12,431 genes  passed the filter",
                                         "--why", "the rerun of 20 December moved it", "--since", "2026-12-20"])
    assert result.exit_code == 0, result.output
    assert lagging.read(tmp_path / "paper.lagging.yaml") == [
        {"quote": "12,431 genes passed the filter", "why": "the rerun of 20 December moved it", "since": "2026-12-20"}]
    assert runner.invoke(lagging.app, ["add", str(paper), "--quote", "12,431 genes passed the filter",
                                       "--why", "again"]).exit_code == 1
    # The authors refresh the number: list says the passage is gone, and remove takes it out.
    paper.write_text(TEXT.replace("12,431 genes passed", "12,977 genes passed"), encoding="utf-8")
    listed = json.loads(runner.invoke(lagging.app, ["list", str(paper)]).stdout)
    assert listed["refreshed"] == ["12,431 genes passed the filter"]
    assert runner.invoke(lagging.app, ["remove", str(paper), "--quote", "12,431 genes passed the filter"]).exit_code == 0
    assert lagging.read(tmp_path / "paper.lagging.yaml") == []


def test_a_problem_touches_a_listed_number_by_its_passage_or_by_every_number_it_gives() -> None:
    entry = {"quote": "In all, 12,431 genes passed the filter", "why": "rerun"}
    assert lagging.touches(entry, ["12,431 genes passed"])             # inside the passage
    assert lagging.touches(entry, ["of the 12431 genes, a conservative set"])  # the number, written without a comma
    assert not lagging.touches(entry, ["The score rose by 0.42"])
    assert not lagging.touches({"quote": "12 of 40 runs", "why": "x"}, ["12 runs"])  # every number, not one


def test_collect_names_the_problems_on_a_lagging_number_and_shows_it_as_a_limitation(tmp_path: Path) -> None:
    run = synthetic_run(tmp_path)
    (tmp_path / "paper.lagging.yaml").write_text(
        "numbers:\n  - quote: In all, 12,431 genes passed the filter\n    why: the rerun of 20 December moved it.\n"
        "  - quote: 9,000 cells\n    why: an old count\n", encoding="utf-8")
    out = run / "manuscript-dashboard/findings.draft.json"
    result = runner.invoke(collect.app, [str(run), "--output", str(out)])
    assert result.exit_code == 0, result.output
    report = json.loads(result.stdout[result.stdout.index("{"):])
    first, second = report["lagging"]["numbers"]
    assert (first["found"], first["findings"]) == (True, ["IC-1", "IC-2"])  # IC-3 is about another number
    assert (second["found"], second["findings"]) == (False, [])
    assert any("9,000 cells" in w for w in report["warnings"])
    inventory = viz.Inventory.model_validate_json(out.read_text(encoding="utf-8"))
    shown = [line for line in inventory.limitations if "lags the analysis" in line]
    assert shown == ["The authors say this number lags the analysis and changes when it is rerun, so the run did not "
                     "count it against the paper: “In all, 12,431 genes passed the filter” (the rerun of 20 "
                     "December moved it)."]
    # The findings themselves are untouched: the adjudication dismisses what rests on the number alone.
    assert {f.assessment for f in inventory.findings} == {"confirmed"}


def test_collect_refuses_a_lagging_file_it_cannot_read(tmp_path: Path) -> None:
    run = synthetic_run(tmp_path)
    (tmp_path / "paper.lagging.yaml").write_text("numbers:\n  - quote: 12,431 genes\n", encoding="utf-8")
    out = run / "manuscript-dashboard/findings.draft.json"
    result = runner.invoke(collect.app, [str(run), "--output", str(out)])
    assert result.exit_code == 1
    assert "needs `quote`" in result.output and not out.exists()
