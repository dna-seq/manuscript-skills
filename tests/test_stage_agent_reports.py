"""What stage agents of an improve run reported about the plugin's own tools: a report cited before it exists, a
file name taken for a label, an edit that empties a revision segment, a registered file written over, a ledger
whose answers moved, supplement quotes refused, a seat's JSON with stray text after it, and the story stage's fourth
seat. Each test is one class of mistake on a small paper of its own."""

from __future__ import annotations

import importlib.util
import json
import sys
from datetime import date
from pathlib import Path
from types import ModuleType

import pytest
import yaml
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/manuscript-integrity-check/scripts"))

import project as projects  # noqa: E402
import runs  # noqa: E402

runner = CliRunner()


def _load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


stage_findings = _load("stage_findings_reports", ROOT / "skills/manuscript-dashboard/scripts/stage_findings.py")
marks = _load("rev_marks_reports", ROOT / "skills/manuscript-revision-marks/scripts/rev_marks.py")
skeptic = _load("skeptic_reports", ROOT / "skills/manuscript-reference-check/scripts/skeptic.py")
comments = _load("comments_reports", ROOT / "skills/manuscript-coauthors/scripts/comments.py")
workspaces = _load("workspaces_reports", ROOT / "skills/manuscript-peer-review/scripts/workspaces.py")

PAPER = """# A small tool for counting seeds

## Abstract

We count seeds in images with a small tool that runs on a laptop.

## Results

The tool counted 412 seeds in ten images, against 409 counted by hand.
"""
SUPPLEMENT = """# Supplementary note

## S1 Images

Each image was taken under the same lamp at a fixed height of 30 cm.
"""


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _run(tmp_path: Path, monkeypatch, text: str, skill: str) -> tuple[Path, Path]:
    """A configured project with one manuscript, and a run of SKILL on it."""
    monkeypatch.setenv("MANUSCRIPT_SKILLS_CONFIG", str(tmp_path / "global"))
    paper = _write(tmp_path / "paper one" / "paper.md", text)
    configured = runner.invoke(projects.app, ["configure", str(paper.parent), "--manuscript", paper.name, "--no-code",
                                              "--output-dir", "reviews"])
    assert configured.exit_code == 0, configured.output
    started = runner.invoke(runs.app, ["start", str(paper), "--skill", skill])
    assert started.exit_code == 0, started.output
    return paper, Path(started.output.strip())


def _finding(**extra) -> dict:
    base = {"id": "IC-1", "summary": "The hand count is not described.", "detail": "No one says who counted.",
            "action": "Say who counted the seeds and how.", "severity": "minor", "stage": "now",
            "quote": "against 409 counted by hand"}
    return base | extra


# 1. A proposal's evidence names stage-report.md, the report this very call writes.

def test_a_proposal_citing_the_report_it_is_written_with_is_accepted_and_follows_the_attempt(tmp_path: Path):
    paper = _write(tmp_path / "paper.md", PAPER)
    head = _write(tmp_path / "head.md", "# Integrity check\n\nThe hand count needs one sentence of method.\n")
    items = _write(tmp_path / "items.yaml", yaml.safe_dump({"findings": [_finding()], "changes": [{
        "id": "IC-C1", "kind": "Proposed edit", "section": "Results", "summary": "Say who counted",
        "status": "proposed", "before": "against 409 counted by hand.",
        "after": "against 409 counted by hand by one of us.", "why": "The method of the reference count is missing.",
        "finding_ids": ["IC-1"],
        "evidence": [{"path": "stage-report.md", "quote": "The hand count needs one sentence of method."}]}]}))
    run = tmp_path / "run"
    args = [str(items), "--run", str(run), "--skill", "manuscript-integrity-check", "--paper", str(paper),
            "--head", str(head)]
    assert stage_findings.main(args) == 0
    folder = run / "manuscript-integrity-check"
    first = json.loads((folder / "findings.json").read_text(encoding="utf-8"))
    assert first["changes"][0]["evidence"][0]["path"] == "stage-report.md"
    assert stage_findings.main(args) == 0  # a second attempt cites its own report, not the first one
    second = json.loads((folder / "findings.2.json").read_text(encoding="utf-8"))
    assert second["changes"][0]["evidence"][0]["path"] == "stage-report.2.md"
    assert stage_findings.stage_check().placement(second, "manuscript-integrity-check", folder, []) == []


# 2. runs.py add --name is a file's path; a seat's findings never land on the stage's own findings.json.

def test_add_refuses_a_label_for_a_name_and_a_seat_file_on_the_stage_s_own(tmp_path: Path, monkeypatch):
    paper, run = _run(tmp_path, monkeypatch, PAPER, "manuscript-peer-review")
    brief = _write(tmp_path / "brief.md", "You are the skeptic.\n")
    seat_findings = _write(tmp_path / "ws" / "findings.json", '{"findings": []}\n')

    def add(source: Path, *args: str):
        return runner.invoke(runs.app, ["add", str(run), "--skill", "manuscript-peer-review", "--file", str(source),
                                        *args])

    for label in ("brief: skeptic", "stage report", "findings"):
        result = add(brief, "--role", "brief", "--seat", "skeptic", "--name", label)
        said = " ".join(result.output.replace("│", " ").split())
        assert result.exit_code == 1 and "not a label" in said, (label, said)
    seat = add(seat_findings, "--role", "referee", "--seat", "skeptic", "--isolation", "fresh-agent")
    said = " ".join(seat.output.replace("│", " ").split())
    assert seat.exit_code == 1 and "the stage's own file" in said and "seats/skeptic/findings.json" in said
    assert not (run / "manuscript-peer-review" / "findings.json").exists()
    assert add(seat_findings, "--role", "referee", "--seat", "skeptic", "--isolation", "fresh-agent",
               "--name", "seats/skeptic/findings.json").exit_code == 0
    assert add(brief, "--role", "brief", "--seat", "skeptic", "--name", "briefs/skeptic.md").exit_code == 0


# 3. An edit that takes a segment's last words drops the segment with its marks and is marked where it sits.

BY = marks.Entry("claude", date(2026, 10, 28))
INLINE = ("# P\n\n## Methods\n\n1. Load the images. <!-- @rev I2 rounds=1 by=anna:2026-10-01 -->The counter runs on "
          "the CPU.<!-- @/rev I2 --> Then count.\n\nNext step.\n")
OWN_LINE = ("# P\n\n## Methods\n\nLoad the images.\n\n<!-- @rev I2 rounds=1 by=anna:2026-10-01 -->\nThe counter runs "
            "on the CPU.\n<!-- @/rev I2 -->\n\nNext step.\n")


@pytest.mark.parametrize("text, before, after", [
    (INLINE, "The counter runs on the CPU.", ""),                      # inside the segment, its words exactly
    (INLINE, " The counter runs on the CPU. Then", " Then"),           # across its marks, the space beside them
    (OWN_LINE, "The counter runs on the CPU.", ""),                    # a paragraph segment's text alone
    (OWN_LINE, "images.\n\nThe counter runs on the CPU.\n\nNext", "images.\n\nNext"),  # with its paragraph breaks
])
def test_an_edit_that_empties_a_segment_drops_it_and_is_marked(text: str, before: str, after: str):
    done = marks.apply_edits(text, [marks.Edit(before, after)], BY)
    found = marks.parse(done.text)
    assert not found.errors and done.removed == ("I2",) and "I2" not in done.text
    assert found.clean_text() == marks.strip_marks(text).replace(before, after, 1)
    assert done.opened and found.segment(done.opened[0]) is not None  # the deletion is marked by this pass


def test_runs_apply_makes_and_records_an_edit_that_empties_a_segment(tmp_path: Path, monkeypatch):
    paper, run = _run(tmp_path, monkeypatch, INLINE, "manuscript-prose-edit")
    edits = _write(tmp_path / "edits.json", json.dumps([{"before": "The counter runs on the CPU.", "after": "",
                                                         "reason": "Said again in step 4."}]))
    result = runner.invoke(runs.app, ["apply", str(run), "--skill", "manuscript-prose-edit", "--edits", str(edits),
                                      "--by", "claude"])
    assert result.exit_code == 0, (result.output, result.exception)
    assert json.loads(result.output)["segments_removed"] == ["I2"]
    assert "The counter" not in paper.read_text(encoding="utf-8")


def test_apply_dry_run_reports_every_refused_edit_at_once_and_writes_nothing(tmp_path: Path, monkeypatch):
    """RM19 R21: a long edit list was refused one miss at a time, so agents wrote builders to check it first."""
    paper, run = _run(tmp_path, monkeypatch, INLINE, "manuscript-prose-edit")
    before = paper.read_text(encoding="utf-8")
    edits = _write(tmp_path / "edits.json", json.dumps([
        {"before": "The counter runs on the CPU.", "after": "The counter runs on a CPU.", "reason": "Article."},
        {"before": "A sentence the paper lacks.", "after": "x", "reason": "Missing."},
        {"before": "Another sentence it lacks.", "after": "y", "reason": "Missing too."}]))
    result = runner.invoke(runs.app, ["apply", str(run), "--skill", "manuscript-prose-edit", "--edits", str(edits),
                                      "--by", "claude", "--dry-run"])
    assert result.exit_code == 1
    report = json.loads(result.output)
    assert [r["edit"] for r in report["refused"]] == [2, 3]
    assert paper.read_text(encoding="utf-8") == before
    assert not runs.read(run)["skills"].get("manuscript-prose-edit", {}).get("changes")
    good = _write(tmp_path / "good.json", json.dumps([json.loads(edits.read_text())[0]]))
    ok = runner.invoke(runs.app, ["apply", str(run), "--skill", "manuscript-prose-edit", "--edits", str(good),
                                  "--by", "claude", "--dry-run"])
    assert ok.exit_code == 0 and json.loads(ok.output)["whole_list"] == "applies"


# 4. The skeptic's answers never write over a claims file the run registered.

def test_skeptic_apply_writes_the_next_attempt_beside_a_registered_claims_file(tmp_path: Path):
    run = tmp_path / "run"
    claims = _write(run / "manuscript-reference-check" / "claims.yaml", yaml.safe_dump({"claims": [
        {"id": "C1", "location": "Results", "claim": "Seeds were counted", "reference": "[1]", "source": "a.txt",
         "outcome": "confirmed"}]}))
    original = claims.read_text(encoding="utf-8")
    _write(run / "run.json", json.dumps({"skills": {"manuscript-reference-check": {"artifacts": [
        {"path": "manuscript-reference-check/claims.yaml", "role": "check"}]}}}))
    answers = _write(tmp_path / "skeptic.json", json.dumps([{"id": "C1", "outcome": "partial"}]))
    result = runner.invoke(skeptic.app, ["apply", str(claims), str(answers)])
    assert result.exit_code == 0, result.output
    assert claims.read_text(encoding="utf-8") == original
    written = run / "manuscript-reference-check" / "claims.2.yaml"
    assert json.loads(result.output)["claims"] == str(written)
    assert yaml.safe_load(written.read_text(encoding="utf-8"))["claims"][0]["skeptic_outcome"] == "partial"
    # A claims file no run registered is updated in place, as before.
    loose = _write(tmp_path / "loose" / "claims.yaml", original)
    assert runner.invoke(skeptic.app, ["apply", str(loose), str(answers)]).exit_code == 0
    assert "skeptic_outcome" in loose.read_text(encoding="utf-8")


# 5. A ledger answer whose passage was rewritten later: named with what the paragraph reads now, and set by command.

def test_a_moved_answer_is_named_with_the_paragraph_now_and_set_from_a_differences_file(tmp_path: Path, capsys):
    old = _write(tmp_path / "v0.1" / "paper.md", PAPER)
    new = _write(tmp_path / "v0.2" / "paper.md",
                 PAPER.replace("against 409 counted by hand.", "against 409 counted by hand by two of us."))
    ledger = tmp_path / "v0.1" / "comments.yaml"
    comments.write_ledger(ledger, {"round": "0.1", "master": "paper.md", "items": [
        {"id": "C1", "author": "A Reader", "date": "2026-11-01", "anchor": "counted by hand",
         "comment": "Who counted?", "status": "addressed", "now": "against 409 counted by hand by one of us."}]})
    before = ledger.read_text(encoding="utf-8")
    out = tmp_path / "run" / "findings.json"
    assert comments.main(["findings", str(ledger), "--old", str(old), "--new", str(new), "--out", str(out)]) == 1
    said = capsys.readouterr().err
    assert "now is not in the new round, verbatim" in said and "by two of us" in said and "comments.py set" in said
    fields = _write(tmp_path / "differences.json", json.dumps({"C1": {"now": "counted by hand by two of us."}}))
    copy = tmp_path / "run" / "ledger-as-read.yaml"
    assert comments.main(["set", str(ledger), str(fields), "--new", str(new), "--out", str(copy)]) == 0
    assert ledger.read_text(encoding="utf-8") == before  # the ledger stays as it was; the copy carries the change
    assert comments.main(["findings", str(copy), "--old", str(old), "--new", str(new), "--out", str(out)]) == 0
    wrong = _write(tmp_path / "wrong.yaml", yaml.safe_dump({"C1": {"now": "words the paper lacks"}, "C9": {"why": "x"}}))
    assert comments.main(["set", str(ledger), str(wrong), "--new", str(new)]) == 1
    said = capsys.readouterr().err
    assert "C1: now is not in paper.md" in said and "C9: no such item" in said
    assert ledger.read_text(encoding="utf-8") == before


# 6. A finding about the supplement quotes the supplement.

def test_a_finding_may_quote_a_supplement(tmp_path: Path, capsys):
    paper = _write(tmp_path / "paper.md", PAPER)
    supplement = _write(tmp_path / "supplement.md", SUPPLEMENT)
    finding = _finding(id="IC-2", summary="The lamp is not named.", quote="taken under the same lamp at a fixed height",
                       section="Supplementary S1")
    items = _write(tmp_path / "items.yaml", yaml.safe_dump({"findings": [finding]}))
    args = [str(items), "--run", str(tmp_path / "run"), "--skill", "manuscript-integrity-check", "--paper", str(paper)]
    assert stage_findings.main(args) == 1 and "or a supplement" in capsys.readouterr().out
    assert stage_findings.main([*args, "--supplement", str(supplement)]) == 0
    doc = json.loads((tmp_path / "run/manuscript-integrity-check/findings.json").read_text(encoding="utf-8"))
    assert doc["findings"][0]["quote"] == "taken under the same lamp at a fixed height"
    one = tmp_path / "one.yaml"
    assert stage_findings.main(["add", str(one), "--skill", "manuscript-integrity-check", "--paper", str(paper),
                                "--supplement", str(supplement), "--id", "IC-3", "--summary", "s", "--detail", "d",
                                "--action", "a", "--quote", "at a fixed height of 30 cm", "--severity", "minor"]) == 0


# 7. A seat's findings with stray text after a complete document: the merge says so plainly.

def test_merge_names_stray_text_after_a_complete_document(tmp_path: Path):
    work = tmp_path / "manuscript-peer-review"
    _write(work / "seats" / "skeptic" / "findings.json", '{"findings": []}\n}\n')
    result = runner.invoke(workspaces.app, ["merge", str(work), "skeptic"])
    said = " ".join(result.output.replace("│", " ").split())
    assert result.exit_code != 0 and "one complete JSON document, then stray text from line 2" in said
    assert "a seat folder of its own" in said


# 9. The improve run's stage table names the story stage's fourth seat.

def test_the_improve_stage_table_names_the_outside_expert_seat():
    text = (ROOT / "skills/manuscript-improve/SKILL.md").read_text(encoding="utf-8")
    row = next(line for line in text.splitlines() if line.startswith("| Check how it reads |"))
    assert "`outside-expert`" in row and "comprehension.py prepare" in row


# R4. The outside reader's stops on the corrected version quote that version, and stage_check reads them there.

def test_a_finding_on_the_corrected_version_is_checked_in_the_file_it_quotes(tmp_path: Path):
    check = stage_findings.stage_check()
    folder = tmp_path / "run" / "manuscript-improve"
    _write(folder / "revision" / "proposed.md",
           "## Results\n\nThe tool <!-- @rev N1 rounds=1 by=claude:2026-10-28 -->now counts<!-- @/rev N1 --> seeds "
           "in each image.\n")
    record = {"id": "IM-1", "quote": "now counts seeds in each image", "quoted_in": "revision/proposed.md"}
    doc = {"findings": [record]}
    inputs = stage_findings.paper_inputs(_write(tmp_path / "paper.md", PAPER), PAPER)
    assert check.placement(doc, "manuscript-improve", folder, inputs) == []
    record["quote"] = "words the corrected version lacks"
    assert "not word for word in revision/proposed.md" in check.placement(doc, "manuscript-improve", folder, inputs)[0]
    del record["quoted_in"]  # without it the quote is looked for in the inputs, as before
    assert "not word for word in the manuscript" in check.placement(doc, "manuscript-improve", folder, inputs)[0]


# R13. A paragraph break an applied edit puts in survives the change record, so the records replay to the text.

def test_an_applied_paragraph_break_replays_from_its_record(tmp_path: Path, monkeypatch):
    collect = _load("collect_reports", ROOT / "skills/manuscript-dashboard/scripts/collect.py")
    text = PAPER.replace("by hand.\n", "by hand. **Scope.** Ten images only.\n")
    paper, run = _run(tmp_path, monkeypatch, text, "manuscript-story")
    edits = _write(tmp_path / "edits.json", json.dumps([{"before": "by hand. ", "after": "by hand.\n\n",
                                                         "reason": "The scope note is a paragraph of its own."}]))
    result = runner.invoke(runs.app, ["apply", str(run), "--skill", "manuscript-story", "--edits", str(edits),
                                      "--by", "claude"])
    assert result.exit_code == 0, (result.output, result.exception)
    data = json.loads((run / "run.json").read_text(encoding="utf-8"))
    current = paper.read_text(encoding="utf-8")
    [record] = collect.recorded_changes(run, data, run, current, text)
    assert record["after"] == "by hand.\n\n"  # the break is the edit's whole after-text, at its end
    assert text.replace(record["before"], record["after"], 1) == current


# After the run: a strict ledger check without the next round's master checks no `now` passage, so it is refused.

def test_a_strict_status_without_the_new_master_is_refused(tmp_path: Path, capsys):
    ledger = tmp_path / "v0.1" / "comments.yaml"
    _write(tmp_path / "v0.1" / "paper.md", PAPER)
    comments.write_ledger(ledger, {"round": "0.1", "master": "paper.md", "items": [
        {"id": "C1", "author": "A Reader", "date": "2026-11-01", "anchor": "counted by hand",
         "comment": "Who counted?", "status": "addressed", "now": "a passage no master holds"}]})
    assert comments.main(["status", str(ledger), "--strict"]) == 2
    assert "needs --new" in capsys.readouterr().err
    assert comments.main(["status", str(ledger)]) == 0 and "no --new master" in capsys.readouterr().err


# R15. The claim guard reads one value however it is set.

def test_the_guard_reads_a_ratio_and_a_number_before_a_comma_as_the_same_values(tmp_path: Path):
    guard = _load("guard_reports", ROOT / "skills/manuscript-prose-edit/scripts/guard.py")
    rx = guard.PROTECTED["numbers"]
    before = guard._items("The engine was 181-fold faster on 22 genomes.", rx)
    after = guard._items("On 22, the engine was faster by a factor of 181.", rx)
    assert before == after == {"181": 1, "22": 1}
    assert guard._items("It took 5 ms, then 5 s.", rx) == {"5 ms": 1, "5 s": 1}  # a unit that changes the value stays


def test_a_quote_copied_across_a_line_break_of_the_manuscript_is_word_for_word(tmp_path: Path, monkeypatch):
    """Markdown wraps its lines, and a quote written on one line from it reads the break as a space: stage_findings,
    stage_check and the dashboard all accept it, as check_findings does."""
    wrapped = PAPER.replace("in ten images, against 409", "in ten images,\nagainst 409")
    paper, run = _run(tmp_path, monkeypatch, wrapped, "manuscript-integrity-check")
    items = _write(tmp_path / "items.yaml", yaml.safe_dump({"findings": [
        _finding(quote="counted 412 seeds in ten images, against 409 counted by hand")]}))
    assert stage_findings.main([str(items), "--run", str(run), "--skill", "manuscript-integrity-check",
                                "--paper", str(paper)]) == 0
    folder = run / "manuscript-integrity-check"
    written = json.loads((folder / "findings.json").read_text(encoding="utf-8"))
    check = stage_findings.stage_check()
    inputs = check.input_texts(run, json.loads((run / "run.json").read_text(encoding="utf-8")))
    assert check.placement(written, "manuscript-integrity-check", folder, inputs) == []


@pytest.mark.parametrize("before, after", [
    ("images. The counter runs on the CPU. Then count.", "images, and the counter runs on the CPU. Then they count."),
    ("Load the images. The counter runs on the CPU.", "We load the images. The counter runs on the CPU only."),
])
def test_an_edit_that_keeps_a_segment_s_words_beside_its_marks_is_refused_not_unmarked(before: str, after: str):
    """An edit whose before-text spans a segment and the words beside it, keeping the segment's own words, used to
    drop the segment with its marks (a co-author's revision lost, the lint clean). It is refused, to be split."""
    with pytest.raises(marks.EditRefused, match="keeps most of segment I2"):
        marks.apply_edits(INLINE, [marks.Edit(before, after)], BY)
