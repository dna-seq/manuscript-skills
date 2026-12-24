"""RM19: the defects of a long improve run on 0.99.0, each as a test on a fixture free of any paper's text."""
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
collect = load("collect", SCRIPTS / "collect.py")
runner = CliRunner()

TEXT = "# Tool paper\n\n## Results\n\nIn all, 12,431 genes passed the filter.\n\nThe score rose by 0.42.\n"


def stage(run: Path, skill: str, findings: list[dict]) -> None:
    folder = run / skill
    folder.mkdir()
    (folder / "README.md").write_text(f"# {skill}\n\nStatus: **completed**. Covered.\n", encoding="utf-8")
    (folder / "report.md").write_text("Checked.", encoding="utf-8")
    (folder / "findings.json").write_text(json.dumps({"findings": findings}), encoding="utf-8")


def finding(fid: str, quote: str) -> dict:
    return {"id": fid, "category": "Numbers", "section": "Results", "quote": quote, "summary": f"Problem {fid}",
            "severity": "major", "stage": "now", "confidence": "confirmed",
            "evidence": [{"path": "report.md", "quote": "Checked."}]}


def two_stage_run(tmp_path: Path) -> Path:
    paper = tmp_path / "paper.md"
    paper.write_text(TEXT, encoding="utf-8")
    run = tmp_path / "run"
    (run / "inputs").mkdir(parents=True)
    (run / "inputs/01-paper.md").write_text(TEXT, encoding="utf-8")
    stage(run, "manuscript-integrity-check", [finding("IC-1", "12,431 genes passed the filter")])
    stage(run, "manuscript-figures", [finding("FG-1", "12,431 genes passed the filter"),
                                      finding("FG-2", "The score rose by 0.42.")])
    skills = {s: {"status": "completed", "reason": "Covered.", "artifacts": [], "issues": [], "changes": [], "commands": []}
              for s in ("manuscript-integrity-check", "manuscript-figures")}
    (run / "run.json").write_text(json.dumps({"run_id": "R1", "started_at": "2026-12-24T00:00:00+00:00", "skills": skills,
        "inputs": [{"original": str(paper), "snapshot": "inputs/01-paper.md", "sha256": "0" * 64}]}), encoding="utf-8")
    return run


def report_of(result) -> dict:
    return json.loads(result.stdout[result.stdout.index("{"):])


def test_r7_merge_candidates_sit_beside_their_inventory_and_are_never_written_over(tmp_path: Path) -> None:
    run = two_stage_run(tmp_path)
    out = run / "manuscript-dashboard"
    first = runner.invoke(collect.app, [str(run), "--output", str(out / "findings.draft.json")])
    assert first.exit_code == 0, first.output
    assert report_of(first)["merge_candidates"]["file"].endswith("merge-candidates.draft.json")
    assert report_of(first)["merge_candidates"]["new"] == 1
    draft = (out / "merge-candidates.draft.json").read_text(encoding="utf-8")
    # The adjudication keeps the two apart, then collects the final inventory: no group is new.
    (out / "merges.json").write_text(json.dumps({"keep_apart": [{"ids": ["IC-1", "FG-1"], "why": "Two problems."}]}),
                                     encoding="utf-8")
    final = runner.invoke(collect.app, [str(run), "--output", str(out / "findings.json"), "--merge", str(out / "merges.json")])
    assert final.exit_code == 0, final.output
    assert report_of(final)["merge_candidates"] == {"file": str(out / "merge-candidates.json"), "groups": 1, "new": 0}
    assert (out / "merge-candidates.draft.json").read_text(encoding="utf-8") == draft  # the first is left as it was
    # A candidates file already beside the next attempt's name refuses the collection, which writes nothing.
    (out / "merge-candidates.2.json").write_text("{}", encoding="utf-8")
    again = runner.invoke(collect.app, [str(run), "--output", str(out / "findings.2.json")])
    assert again.exit_code == 1 and "merge-candidates.2.json exists" in again.output
    assert not (out / "findings.2.json").exists()


def test_r14_the_dashboard_shows_an_amended_reason_and_keeps_the_first_as_evidence(tmp_path: Path) -> None:
    run = two_stage_run(tmp_path)
    data = json.loads((run / "run.json").read_text(encoding="utf-8"))
    changes = run / "manuscript-integrity-check" / "changes"
    changes.mkdir()
    (changes / "0001.md").write_text("# Results\n\nReason: Three readers stopped here.\n\n## Before\n\nThe score rose by "
                                     "0.42.\n\n## After\n\nThe score rose by 0.42 points.\n", encoding="utf-8")
    data["skills"]["manuscript-integrity-check"]["changes"] = [{
        "section": "Results", "path": "manuscript-integrity-check/changes/0001.md", "sha256": "0" * 64,
        "shown_in_chat": False, "recorded_at": "2026-12-24T01:00:00+00:00",
        "amended": [{"at": "2026-12-24T02:00:00+00:00", "why": "Off by one.", "reason": "Two readers stopped here."}]}]
    (run / "run.json").write_text(json.dumps(data), encoding="utf-8")
    out = run / "manuscript-dashboard" / "findings.draft.json"
    result = runner.invoke(collect.app, [str(run), "--output", str(out)])
    assert result.exit_code == 0, result.output
    (change,) = json.loads(out.read_text(encoding="utf-8"))["changes"]
    assert change["summary"] == "Two readers stopped here."
    assert change["evidence"][0]["quote"] == "Three readers stopped here."


STAGE_FINDINGS = SCRIPTS / "stage_findings.py"


def test_r20_stage_findings_check_runs_every_refusal_and_writes_nothing(tmp_path: Path) -> None:
    stage_findings = load("stage_findings", STAGE_FINDINGS)
    run = two_stage_run(tmp_path)
    items = tmp_path / "items.yaml"
    items.write_text("findings:\n  - id: IC-9\n    summary: A count disagrees\n    quote: 12,431 genes passed the "
                     "filter\n    severity: major\n    stage: now\n    section: Results\n  - id: IC-10\n    summary: "
                     "A quote the paper lacks\n    quote: words the manuscript never holds\n    severity: minor\n"
                     "    stage: writing\n    section: Results\n", encoding="utf-8")
    args = ["check", str(items), "--run", str(run), "--skill", "manuscript-integrity-check",
            "--paper", str(tmp_path / "paper.md")]
    before = sorted(p.name for p in (run / "manuscript-integrity-check").iterdir())
    assert stage_findings.main(args) == 1
    assert sorted(p.name for p in (run / "manuscript-integrity-check").iterdir()) == before


def test_r20_a_good_items_file_passes_the_check_and_still_nothing_is_written(tmp_path: Path, capsys) -> None:
    stage_findings = load("stage_findings", STAGE_FINDINGS)
    run = two_stage_run(tmp_path)
    items = tmp_path / "items.yaml"
    items.write_text("findings:\n  - id: IC-9\n    summary: A count disagrees\n    detail: The table gives another.\n"
                     "    action: Give one count.\n    quote: 12,431 genes passed the filter\n    severity: major\n"
                     "    stage: now\n    section: Results\n", encoding="utf-8")
    before = sorted(p.name for p in (run / "manuscript-integrity-check").iterdir())
    code = stage_findings.main(["check", str(items), "--run", str(run), "--skill", "manuscript-integrity-check",
                                "--paper", str(tmp_path / "paper.md")])
    out = capsys.readouterr().out
    assert code == 0, out
    assert json.loads(out)["note"] == "nothing was written"
    assert sorted(p.name for p in (run / "manuscript-integrity-check").iterdir()) == before


def test_a_merge_file_s_problems_are_listed_all_at_once() -> None:
    """RM19 R21 (rest): a long adjudication was refused one fault at a time, so agents wrote builders to check it."""
    merges = {"merge": [{"keep": "IC-1", "ids": ["PR-2"]}, {"keep": "PR-2", "ids": ["ST-9"]}, {"keep": "IC-3"}],
              "update": [{"id": "PR-2", "severity": "major"}, {"id": "IC-1", "evidence": [{"path": "x"}]}],
              "dismiss": [{"id": "IC-3"}, {"id": "FG-1", "why": "a false alarm"}],
              "addressed": ["FG-1"], "change_links": [{"change": "prose-edit.C9", "finding_ids": []}],
              "notes": []}
    problems = collect.merge_problems(merges, {"IC-1", "PR-2", "IC-3", "FG-1"}, {"prose-edit.C1"})
    assert collect.merge_unknown_keys(merges) == ["notes"]  # said as a warning, never refused
    assert problems == [
        "merge 2: PR-2 is already in merge 1; put each id in one group",
        "merge 2: ST-9 is no finding of this run",
        "merge 3: needs `keep` (an id) and `ids` (the ids merged into it)",
        "update 1: PR-2 was merged into IC-1; update that record",
        "update 2 (IC-1): each evidence entry has `path` and `quote`",
        "dismiss 1: needs `id` and `why`",
        "addressed: FG-1 was dismissed",
        "change_links 1: prose-edit.C9 is no change of this run"]
    assert collect.merge_problems({"merge": [{"keep": "IC-1", "ids": ["PR-2"]}]}, {"IC-1", "PR-2"}, set()) == []
