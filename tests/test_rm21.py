"""The defects of a 25-hour improve run on 0.103.0 (docs/roadmap.md RM21), on invented text."""

from __future__ import annotations

import importlib.util
import json
import os
import sys
import time
from pathlib import Path
from types import ModuleType

import pytest
from typer.testing import CliRunner

SKILLS = Path(__file__).resolve().parents[1] / "skills"
runner = CliRunner()


def _load(name: str, path: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, SKILLS / path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


models = _load("rm21_models", "manuscript-other-models/scripts/models.py")
workspaces = _load("rm21_workspaces", "manuscript-peer-review/scripts/workspaces.py")
guard = _load("rm21_guard", "manuscript-prose-edit/scripts/guard.py")
runs = _load("rm21_runs", "manuscript-integrity-check/scripts/runs.py")
project = _load("rm21_project", "manuscript-integrity-check/scripts/project.py")
collect = _load("rm21_collect", "manuscript-dashboard/scripts/collect.py")


# ---------- a usage-limit hold is no hung seat ----------

REJECTED = {"type": "rate_limit_event", "rate_limit_info": {"status": "rejected", "resetsAt": 1798605600,
                                                            "rateLimitType": "five_hour"}}
ALLOWED = {"type": "rate_limit_event", "rate_limit_info": {"status": "allowed", "resetsAt": 1798605600}}
RETRY = {"type": "system", "subtype": "api_retry", "attempt": 3, "error_status": 429, "error": "rate_limit"}
SAID = {"type": "assistant", "message": {"content": [{"type": "text", "text": "Reading on."}]}}
RESULT = {"type": "result", "subtype": "success", "is_error": False, "result": "Done.", "session_id": "s1",
          "modelUsage": {"claude-opus-5-6": {}}, "total_cost_usd": 0.1}


def _stream(*events: dict) -> str:
    return "\n".join(json.dumps(e) for e in events) + "\n"


def test_a_hold_is_read_from_the_events_and_ends_when_the_model_answers_again() -> None:
    assert models.held_by_limit(_stream(SAID, REJECTED))["reset"]
    assert models.held_by_limit(_stream(SAID, RETRY))
    assert models.held_by_limit(_stream(REJECTED, SAID)) is None  # it went on after the hold
    assert models.held_by_limit(_stream(ALLOWED, SAID)) is None
    assert models.held_by_limit("") is None


def test_the_claude_answer_is_read_from_the_last_event_and_from_plain_json() -> None:
    for text in (_stream(ALLOWED, SAID, RESULT), json.dumps(RESULT)):
        out = models.claude_read(text, "", Path("x"))
        assert out.answer == "Done." and out.models == ["claude-opus-5-6"] and out.session == "s1"
    cut = models.claude_read(_stream(ALLOWED, SAID), "", Path("x"))
    assert not cut.answer and "before it gave an answer" in cut.error


def test_the_papers_words_in_a_claude_stream_are_no_limit() -> None:
    read = {"type": "user", "message": {"content": [{"type": "tool_result", "content": "The API answered HTTP 429, "
                                                                                       "too many requests."}]}}
    failed = {"type": "result", "subtype": "error_during_execution", "is_error": True, "result": "Broken pipe"}
    assert models.usage_limit(models.service_lines(_stream(read, failed))) is None
    assert models.usage_limit(models.service_lines(_stream(read, {**failed, "result": "You've hit your 5-hour limit"})))


FAKE = '''#!{python}
import json, os, sys, time
from pathlib import Path
if sys.argv[1:] == ["--version"]:
    print("claude 9.9.9"); sys.exit(0)
sys.stdin.read()
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
if os.environ.get("FAKE_WRITES"):
    Path("defence.json").write_text(os.environ["FAKE_WRITES"])
if Path("worksheet.md").exists():
    Path("worksheet.md").write_text("filled")
print(os.environ["FAKE_STREAM"], flush=True)
if os.environ.get("FAKE_HANGS"):
    time.sleep(60)
'''


@pytest.fixture
def claude(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    folder = tmp_path / "bin"
    folder.mkdir()
    (folder / "claude").write_text(FAKE.format(python=sys.executable), encoding="utf-8")
    (folder / "claude").chmod(0o755)
    monkeypatch.setenv("PATH", str(folder))
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "log"))
    for name in ("FAKE_HANGS", "FAKE_WRITES"):
        monkeypatch.delenv(name, raising=False)
    return tmp_path / "log"


def _referee(tmp_path: Path) -> tuple[Path, Path, Path]:
    work = tmp_path / "manuscript-peer-review"
    workspace = work / "seats" / "skeptic"
    workspace.mkdir(parents=True)
    (workspace / "manuscript.md").write_text("A paper.", encoding="utf-8")
    brief = work / "briefs" / "skeptic.md"
    brief.parent.mkdir()
    brief.write_text(f"Work only from the files in {workspace}.", encoding="utf-8")
    (work / "builds.json").write_text(json.dumps([{"workspace": "seats/skeptic", "brief": "briefs/skeptic.md",
                                                   "files": ["manuscript.md"]}]), encoding="utf-8")
    return work, workspace, brief


def _run(workspace: Path, brief: Path, *more: str):
    return runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief), *more])


@pytest.mark.skipif(os.name == "nt", reason="the fake CLI is a POSIX script")
def test_a_seat_held_by_the_limit_is_limited_and_not_started_again(claude, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_STREAM", _stream(SAID, REJECTED))
    monkeypatch.setenv("FAKE_HANGS", "1")
    work, workspace, brief = _referee(tmp_path)
    started = time.monotonic()
    result = _run(workspace, brief, "--idle", "1")
    assert result.exit_code == 4 and time.monotonic() - started < 30, result.output
    record = json.loads((workspace / "seat-run.json").read_text(encoding="utf-8"))
    assert record["status"] == "limited" and record["limit"]["reset"] and "restarted_after_stall" not in record
    assert len(claude.read_text().splitlines()) == 1
    assert f"workspaces.py again {work} skeptic`" in result.output


@pytest.mark.skipif(os.name == "nt", reason="the fake CLI is a POSIX script")
def test_a_stalled_seat_keeps_what_it_wrote_and_names_the_way_on(claude, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_STREAM", _stream(SAID))
    monkeypatch.setenv("FAKE_HANGS", "1")
    monkeypatch.setenv("FAKE_WRITES", '{"answers": []}')
    work, workspace, brief = _referee(tmp_path)
    result = _run(workspace, brief, "--idle", "1")
    assert result.exit_code == 5, result.output
    assert (workspace / "seat-partial" / "defence.json").is_file()  # the first attempt's, before the second start
    assert f"workspaces.py again {work} skeptic`" in result.output
    again = _run(workspace, brief)
    assert again.exit_code == 2 and "workspaces.py again" in " ".join(again.output.split())


@pytest.mark.skipif(os.name == "nt", reason="the fake CLI is a POSIX script")
def test_a_read_only_worksheet_can_be_filled_in_the_seats_copy(claude, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_STREAM", _stream(RESULT))
    _, workspace, brief = _referee(tmp_path)
    (workspace / "worksheet.md").write_text("empty", encoding="utf-8")
    (workspace / "worksheet.md").chmod(0o444)
    result = _run(workspace, brief, "--expect", "worksheet.md")
    assert result.exit_code == 0, result.output
    assert (workspace / "worksheet.md").read_text(encoding="utf-8") == "filled"


# ---------- a defence that stopped part of the way ----------

def _finding(n: int) -> dict:
    return {"id": f"SK-{n}", "seat": "skeptic", "location": "Results", "quote": "Growth doubled.",
            "concern": f"Concern number {n}.", "claim": "Growth doubled.", "consequence": "c", "severity": "major",
            "change_my_mind": "m", "route": "authors"}


def _answer(did: str) -> dict:
    return {"id": did, "outcome": "not answered", "quote": None, "location": "", "open_part": None,
            "looked_in": ["Results"], "note": "Nothing answers it."}


def _defence(tmp_path: Path) -> Path:
    work = tmp_path / "work"
    work.mkdir()
    paper = tmp_path / "paper.md"
    paper.write_text("# Paper\n\n## Results\n\nGrowth doubled.\n", encoding="utf-8")
    merged = work / "findings.merged.json"
    merged.write_text(json.dumps({"findings": [_finding(n) for n in range(1, 6)]}), encoding="utf-8")
    result = runner.invoke(workspaces.app, ["defender", str(work), "--paper", str(paper), "--findings", str(merged)])
    assert result.exit_code == 0, result.output
    return work


def _asked(folder: Path) -> list[str]:
    return [f["id"] for f in json.loads((folder / "findings-to-answer.json").read_text(encoding="utf-8"))["findings"]]


def test_a_stopped_defence_goes_on_from_its_answers(tmp_path: Path) -> None:
    work = _defence(tmp_path)
    # What the stopped defender left: two answers, a third cut off, and no closing brackets.
    left = '{"answers": [' + json.dumps(_answer("D1")) + ",\n" + json.dumps(_answer("D3")) + ',\n{"id": "D4", "outc'
    (work / "defender" / "defence.json").write_text(left, encoding="utf-8")
    result = runner.invoke(workspaces.app, ["again", str(work), "defender", "--keep-answers"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["answers_kept"] == 2
    assert _asked(work / "defender.2") == ["D2", "D4", "D5"]
    # It stops once more, and the third attempt has only what is still open.
    (work / "defender.2" / "seat-partial").mkdir()
    (work / "defender.2" / "seat-partial" / "defence.json").write_text(json.dumps({"answers": [_answer("D2")]}), encoding="utf-8")
    assert runner.invoke(workspaces.app, ["again", str(work), "defender.2", "--keep-answers"]).exit_code == 0
    assert _asked(work / "defender.3") == ["D4", "D5"]
    (work / "defender.3" / "defence.json").write_text(json.dumps({"answers": [_answer("D4"), _answer("D5")]}), encoding="utf-8")
    result = runner.invoke(workspaces.app, ["adjudicate", str(work)])
    assert json.loads(result.stdout)["unanswered"] == [], result.output


def test_keeping_answers_needs_some_and_only_the_defender_has_them(tmp_path: Path) -> None:
    work = _defence(tmp_path)
    none = runner.invoke(workspaces.app, ["again", str(work), "defender", "--keep-answers"])
    assert none.exit_code == 1 and "no complete answer" in none.output
    assert not (work / "defender.2").exists()


def test_the_defenders_brief_says_to_save_as_it_goes(tmp_path: Path) -> None:
    work = _defence(tmp_path)
    assert "after every" in (work / "briefs" / "defender.md").read_text(encoding="utf-8")


# ---------- the guard, a reviewed entry that matches nothing ----------

def test_a_reviewed_entry_that_matches_no_sentence_is_reported_not_a_crash(tmp_path: Path) -> None:
    before, after, asked = tmp_path / "a.md", tmp_path / "b.md", tmp_path / "asked.yaml"
    before.write_text("# P\n\n## Results\n\nGrowth doubled in the treated plants.\n", encoding="utf-8")
    after.write_text("# P\n\n## Results\n\nGrowth doubled in the plants we treated.\n", encoding="utf-8")
    asked.write_text("- passage: a sentence of another file entirely\n  reviewed: not a claim change\n"
                     "  reason: the guard read a noun as a verb\n", encoding="utf-8")
    result = runner.invoke(guard.app, [str(before), str(after), "--revision", "--authorised", str(asked)])
    assert result.exception is None or isinstance(result.exception, SystemExit), result.exception
    assert "reviewed" in result.output and "another file entirely" in result.output


# ---------- a registered file is not written over ----------

@pytest.mark.skipif(os.name == "nt" or (hasattr(os, "geteuid") and os.geteuid() == 0), reason="permissions do not hold")
def test_a_registered_file_refuses_a_second_writer(tmp_path: Path) -> None:
    run = tmp_path / "run"
    folder = run / "manuscript-reference-check"
    folder.mkdir(parents=True)
    report = folder / "support.json"
    report.write_text("{}", encoding="utf-8")
    runs.artifact(run, {"skills": {}}, "manuscript-reference-check", report, "check")
    with pytest.raises(PermissionError):
        report.write_text("a stage agent that woke hours later", encoding="utf-8")
    assert report.read_text(encoding="utf-8") == "{}"


# ---------- rounds, briefs, letters ----------

def test_a_round_keeps_its_drive_folder() -> None:
    block = {"drive": "connector", "rounds": {"0.8": {"folder": "https://drive.google.com/drive/folders/x"}}}
    project.check_coauthors(block, "here")
    with pytest.raises(project.ProjectError, match="folder"):
        project.check_coauthors({**block, "rounds": {"0.8": {"folder": " "}}}, "here")


def test_a_brief_says_when_marked_text_has_no_clean_copy(tmp_path: Path) -> None:
    run = tmp_path / "run"
    (run / "inputs").mkdir(parents=True)
    snapshot = run / "inputs" / "01-paper.md"
    data = {"inputs": [{"snapshot": "inputs/01-paper.md", "original": str(tmp_path / "paper.md")}], "context": {}}
    snapshot.write_text("Plain text.\n", encoding="utf-8")
    assert "keeps no revision marks" in runs.brief_fields(run, data, "manuscript-figures", "figures", "a")["CLEAN"]
    snapshot.write_text("Plain <!-- @rev C1 by:me -->text<!-- @/rev C1 -->.\n", encoding="utf-8")
    with pytest.raises(ValueError, match="rev_marks.py strip"):
        runs.brief_fields(run, data, "manuscript-figures", "figures", "a")


def test_letters_in_a_folder_per_venue_reach_the_dashboard(tmp_path: Path) -> None:
    for venue, folder in (("nar", "."), ("iscience", "letters/iscience")):
        place = tmp_path / "manuscript-journal-adapt" / folder
        place.mkdir(parents=True, exist_ok=True)
        (place / f"cover-letter.{venue}.md").write_text(f"Dear editor of {venue}", encoding="utf-8")
        (place / f"cover-letter.{venue}.json").write_text(json.dumps({"venue": venue}), encoding="utf-8")
    found = {l["venue"]: l["text"] for l in collect.letters(tmp_path)}
    assert found == {"nar": "Dear editor of nar", "iscience": "Dear editor of iscience"}
    # A copy kept in both places is one letter.
    copy = tmp_path / "manuscript-journal-adapt" / "letters" / "nar"
    copy.mkdir()
    (copy / "cover-letter.nar.json").write_text(json.dumps({"venue": "nar"}), encoding="utf-8")
    assert len(collect.letters(tmp_path)) == 2
