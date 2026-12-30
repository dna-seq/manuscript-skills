"""The last three defects of a 25-hour improve run (RM21): a round whose files were moved to the next with `git mv`, a
referee's seat named with its journal, and Antigravity's `agy` as a CLI a seat can run on. The `agy` events are cut down
from real sessions of agy 1.6.5 on an invented text."""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
runner = CliRunner()


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


rounds_py = SKILLS / "manuscript-coauthors/scripts/rounds.py"
rounds_mod = load("rm21_rounds", rounds_py)
workspaces = load("rm21_workspaces", SKILLS / "manuscript-peer-review/scripts/workspaces.py")
check_findings = load("rm21_check_findings", SKILLS / "manuscript-peer-review/scripts/check_findings.py")
models = load("rm21_models", SKILLS / "manuscript-other-models/scripts/models.py")


# ------------------------------------------------------------------------------------- open --restore-previous

def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.org", *args], cwd=root, check=True,
                          capture_output=True, text=True, encoding="utf-8").stdout.strip()


@pytest.fixture
def tree(tmp_path: Path) -> tuple[Path, str]:
    """Rounds under git with one project file above them: v0.5 as the co-authors got it, committed."""
    root = tmp_path / "paper"
    (root / "v0.5" / "reviews").mkdir(parents=True)
    (root / "v0.5" / "paper.md").write_text("# A paper (v0.5)\n\nAs sent.\n", encoding="utf-8")
    (root / "v0.5" / "reviews" / "report.md").write_text("a run's report\n", encoding="utf-8")
    (root / ".manuscript-skills.yaml").write_text(
        "schema_version: 1\nmanuscripts: [v0.5/paper.md]\ncoauthors:\n  drive: connector\n  rounds: {}\n", encoding="utf-8")
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "round 0.5")
    return root, git(root, "rev-parse", "HEAD")


def open_round(root: Path, *args: str):
    return runner.invoke(rounds_mod.app, ["open", *args, "--project", str(root)], catch_exceptions=True)


def test_a_round_moved_with_git_mv_is_opened_and_the_old_folder_restored(tree) -> None:
    root, sent = tree
    git(root, "mv", "v0.5", "v0.6")
    (root / "v0.6" / "paper.md").write_text("# A paper (v0.5)\n\nRewritten since.\n", encoding="utf-8")
    result = open_round(root, "0.6", "--from", "0.5", "--restore-previous", sent)
    assert result.exit_code == 0, result.output
    said = json.loads(result.output)
    assert (root / "v0.5" / "paper.md").read_text(encoding="utf-8").endswith("As sent.\n")
    assert (root / "v0.5" / "reviews" / "report.md").is_file()
    assert (root / "v0.6" / "paper.md").read_text(encoding="utf-8").endswith("Rewritten since.\n")
    assert sorted(said["restored"]) == ["v0.5/paper.md", "v0.5/reviews/report.md"]
    assert said["moved_along"] == ["reviews"]  # the old round's run outputs came with the move: said, never deleted
    assert (root / "v0.6" / "reviews").is_dir()
    text = (root / ".manuscript-skills.yaml").read_text(encoding="utf-8")
    assert "v0.6/paper.md" in text and sent[:7] in text  # the new round's base is what the co-authors got


def test_restoring_puts_the_old_round_back_as_sent_after_the_copy(tree) -> None:
    """The old folder edited since it was sent: the edits go into the new round, the old one is as sent again. An edit
    the copy leaves behind (a run's output) is kept, never written over."""
    root, sent = tree
    (root / "v0.5" / "paper.md").write_text("# A paper\n\nEdited after sending.\n", encoding="utf-8")
    (root / "v0.5" / "reviews" / "report.md").write_text("noted by hand\n", encoding="utf-8")
    result = open_round(root, "0.6", "--restore-previous", sent)
    assert result.exit_code == 0, result.output
    said = json.loads(result.output)
    assert (root / "v0.6" / "paper.md").read_text(encoding="utf-8").endswith("Edited after sending.\n")
    assert (root / "v0.5" / "paper.md").read_text(encoding="utf-8").endswith("As sent.\n")
    assert (root / "v0.5" / "reviews" / "report.md").read_text(encoding="utf-8") == "noted by hand\n"
    assert said["restored"] == ["v0.5/paper.md"] and said["kept_as_it_is"] == ["v0.5/reviews/report.md"]


@pytest.mark.parametrize("commit, message", [("no-such-commit", "names no commit"), ("EMPTY", "holds no v0.5")])
def test_a_commit_without_the_old_round_is_refused_before_anything_is_written(tree, commit: str, message: str) -> None:
    root, _ = tree
    if commit == "EMPTY":
        commit = git(root, "commit-tree", git(root, "hash-object", "-t", "tree", "-w", os.devnull), "-m", "empty")
    result = open_round(root, "0.6", "--restore-previous", commit)
    assert result.exit_code != 0
    assert message in result.output + str(result.exception)
    assert not (root / "v0.6").exists()


def test_two_folders_that_both_exist_are_still_refused(tree) -> None:
    root, sent = tree
    (root / "v0.6").mkdir()
    result = open_round(root, "0.6", "--restore-previous", sent)
    assert result.exit_code != 0 and "exists already" in result.output + str(result.exception)


# ------------------------------------------------------------------------------------- a seat named with its journal

@pytest.fixture
def paper(tmp_path: Path) -> Path:
    (tmp_path / "paper.md").write_text("# T\n\n## Abstract\n\nWe measured three trays of cells.\n", encoding="utf-8")
    (tmp_path / "venue.md").write_text("# Venue\n", encoding="utf-8")
    return tmp_path


def build(paper: Path, *seats: str):
    args = ["seats", str(paper / "work"), "--paper", str(paper / "paper.md"), "--venue", str(paper / "venue.md"),
            "--journal", "Nucleic Acids Research=Database article", "--design", "x"]
    return runner.invoke(workspaces.app, args + [a for s in seats for a in ("--seat", s)])


def test_a_seat_with_its_journal_keeps_its_own_remit_and_prefix(paper: Path) -> None:
    result = build(paper, "evidence-statistics:nar", "skeptic:nar")
    assert result.exit_code == 0, result.output
    built = {s["seat"]: s for s in json.loads(result.output)["seats"]}
    assert Path(built["skeptic:nar"]["workspace"]).name == "skeptic-nar"
    brief = Path(built["skeptic:nar"]["brief"]).read_text(encoding="utf-8")
    assert "SK-1" in brief
    assert build(paper.parent / paper.name, "skeptic", "evidence-statistics").exit_code == 0
    plain = (paper / "work/briefs/skeptic.md").read_text(encoding="utf-8")
    assert brief.replace("skeptic:nar", "skeptic").replace("skeptic-nar", "skeptic") == plain  # the default panel's additions too
    main = Path(built["evidence-statistics:nar"]["brief"]).read_text(encoding="utf-8")
    assert "You also take the reproducibility remit" in main


def test_an_unknown_seat_with_a_journal_is_refused(paper: Path) -> None:
    result = build(paper, "astrologer:nar")
    assert result.exit_code == 1 and "astrologer:nar" in result.output


def test_merging_two_journals_panels_keeps_each_seats_journal_and_unique_ids(paper: Path) -> None:
    assert build(paper, "skeptic:nar", "skeptic:elife").exit_code == 0
    seats = paper / "work" / "seats"
    # The first names itself by its journal, the second forgot its name altogether: the build's record says which it is.
    for folder, named in (("skeptic-nar", {"seat": "skeptic:nar"}), ("skeptic-elife", {})):
        (seats / folder / "findings.json").write_text(json.dumps(
            {"findings": [{"id": "SK-1", "concern": "c", **named}], "report": {"summary": "s", **named}}), encoding="utf-8")
    result = runner.invoke(workspaces.app, ["merge", str(paper / "work"), "skeptic-nar", "skeptic-elife"])
    assert result.exit_code == 0, result.output
    merged = json.loads((paper / "work/findings.merged.json").read_text(encoding="utf-8"))
    assert [(f["id"], f["seat"]) for f in merged["findings"]] == [("SK-1", "skeptic:nar"), ("SK-2", "skeptic:elife")]
    assert [r["seat"] for r in merged["reports"]] == ["skeptic:nar", "skeptic:elife"]


@pytest.mark.parametrize("seat, known", [("skeptic:nar", True), ("skeptic:cell-reports@codex", True), ("skeptic", True),
                                         ("custom:clinician", True), ("astrologer:nar", False), ("skeptic:", False),
                                         ("skeptic:nar:x", False)])
def test_the_checker_knows_a_seat_with_its_journal(seat: str, known: bool) -> None:
    assert check_findings._known_seat(seat) is known


def test_a_seat_with_its_journal_and_model_keeps_both() -> None:
    assert workspaces.seat_of("skeptic:nar@codex.2") == "skeptic:nar"
    assert workspaces.seat_and_model("skeptic:nar@codex.2") == ("skeptic:nar", "codex")


# ------------------------------------------------------------------------------------- Antigravity's agy

AGY = '''#!{python}
import json, os, sys
from pathlib import Path
args = sys.argv[1:]
if args == ["--version"]:
    print("1.6.5"); sys.exit(0)
prompt = sys.stdin.read()
settings = json.loads(Path(args[args.index("--settings") + 1]).read_text())
Path(os.environ["FAKE_LOG"]).write_text(json.dumps({{"argv": args, "cwd": os.getcwd(), "prompt": prompt, "settings": settings,
    "conversation": os.environ.get("ANTIGRAVITY_CONVERSATION_ID"), "key": os.environ.get("GEMINI_API_KEY")}}))
mode = os.environ.get("FAKE_MODE", "ok")
def say(event, body): print(json.dumps({{"event": event, event: body}}))
if mode == "badmodel":
    print(json.dumps({{"conversation_id": "", "status": "ERROR", "response": "", "error": "invalid model selection (--model \\"x\\")"}}))
    sys.stderr.write("error: invalid model selection\\n"); sys.exit(1)
say("init", {{"model": "gemini-4-carbon-low", "tools": ["search_web"]}})
if mode == "limit":
    say("result", {{"status": "ERROR", "response": "", "error": "RESOURCE_EXHAUSTED: Quota exceeded. Please retry in 30s."}})
    sys.exit(1)
if mode == "denied":
    say("result", {{"status": "SUCCESS", "response": "", "denied_actions": [{{"action": "command", "display_name": "Bash"}}]}})
    sys.stderr.write("agy: no output produced\\n"); sys.exit(0)
if mode == "searched":
    say("step_update", {{"state": "ACTIVE", "step_type": "tool", "tool_name": "search_web"}})
    say("step_update", {{"state": "DONE", "step_type": "tool", "tool_name": "search_web"}})
# The paper's own words must never read as the account's limit.
say("step_update", {{"state": "DONE", "step_type": "agent_response", "text_delta": "The API answered HTTP 429."}})
Path("findings.json").write_text("[]")
say("result", {{"conversation_id": "c1", "status": "SUCCESS", "response": "DONE\\n", "usage": {{"input_tokens": 5}}}})
'''


@pytest.fixture
def agy(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    folder = tmp_path / "bin"
    folder.mkdir()
    (folder / "agy").write_text(AGY.format(python=sys.executable), encoding="utf-8")
    (folder / "agy").chmod(0o755)
    monkeypatch.setenv("PATH", str(folder))
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "log.json"))
    monkeypatch.setenv("GEMINI_API_KEY", "secret")
    for name in ("FAKE_MODE", "CLAUDECODE", "CODEX_THREAD_ID", "CODEX_SESSION_ID", "GEMINI_CLI", "ANTIGRAVITY_CONVERSATION_ID"):
        monkeypatch.delenv(name, raising=False)
    workspace = tmp_path / "project" / "ws"
    workspace.mkdir(parents=True)
    (workspace / "paper.md").write_text("original", encoding="utf-8")
    brief = tmp_path / "brief.md"
    brief.write_text(f"Work only from the files in {workspace}.\n", encoding="utf-8")

    def run(*extra: str):
        done = runner.invoke(models.app, ["run", "agy", "--workspace", str(workspace), "--brief", str(brief), *extra])
        record = workspace / "seat-run.json"
        return done, json.loads(record.read_text(encoding="utf-8")) if record.is_file() else None
    return run, tmp_path


posix = pytest.mark.skipif(os.name == "nt", reason="the fake CLI is a POSIX script")


@posix
def test_an_antigravity_seat_answers_and_is_kept_out_of_every_folder_beside_its_copy(agy, monkeypatch) -> None:
    run, tmp_path = agy
    monkeypatch.setenv("ANTIGRAVITY_CONVERSATION_ID", "outer")
    done, record = run("--model", "gemini-4-carbon-low", "--effort", "low", "--expect", "findings.json")
    assert done.exit_code == 0, done.output
    call = json.loads((tmp_path / "log.json").read_text())
    assert call["conversation"] is None and call["key"] is None
    assert "accept-edits" in call["argv"] and "--dangerously-skip-permissions" not in call["argv"]
    assert "file tools only" in call["prompt"] and "web" in call["prompt"]
    deny = call["settings"]["permissions"]["deny"]
    assert "command(*)" in deny  # refused by a rule, the session goes on; refused for want of one, it ends
    denied = [Path(m[1]) for rule in deny if (m := re.fullmatch(r"read_file\((/.*)\)", rule))]
    copy = Path(call["cwd"])
    assert any((tmp_path / "project").is_relative_to(d) for d in denied)
    assert not any(copy.is_relative_to(d) for d in denied)
    assert {f"write_file({d})" for d in denied} <= set(deny)
    assert record["status"] == "answered" and record["model"] == "agy/gemini-4-carbon-low"
    assert record["read_isolation"] == "deny-rules" and "deny rules" in record["write_isolation"]
    assert record["returned"] == ["findings.json"] and record["family"] == "Google" and "web_searches" not in record


@posix
def test_a_web_search_of_an_antigravity_seat_is_recorded_and_said(agy, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_MODE", "searched")
    done, record = agy[0]()
    assert record["status"] == "answered" and record["web_searches"] == 1
    assert "searched the web once" in done.output


@posix
@pytest.mark.parametrize("mode, status, says", [("badmodel", "failed", "invalid model selection"),
                                                ("denied", "failed", "refused (command)"),
                                                ("limit", "limited", "usage or rate limit")])
def test_how_an_antigravity_seat_fails_is_said(agy, monkeypatch, mode: str, status: str, says: str) -> None:
    monkeypatch.setenv("FAKE_MODE", mode)
    done, record = agy[0]()
    assert record["status"] == status and says in record["error"], record
    assert done.exit_code == (4 if status == "limited" else 1)


def test_a_claude_model_through_antigravity_is_anthropics_family() -> None:
    assert models.family_of("agy", "claude-opus-5-5-high") == "Anthropic"
    assert models.family_of("agy", "gemini-4-carbon-low") == models.family_of("agy", None) == "Google"
    assert models.family_of("codex", None) == "OpenAI"


def test_a_session_inside_antigravity_is_the_host(monkeypatch) -> None:
    for name in ("CODEX_THREAD_ID", "CODEX_SESSION_ID", "GEMINI_CLI"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("CLAUDECODE", "1")
    monkeypatch.setenv("ANTIGRAVITY_CONVERSATION_ID", "c")
    assert models.host() == "agy"


# ------------------------------------------------------------------------------------- what the audit of the above found

def restored(root: Path, *args: str) -> dict:
    result = open_round(root, *args)
    assert result.exit_code == 0, result.output + str(result.exception)
    return json.loads(result.output)


@pytest.mark.skipif(os.name == "nt", reason="needs symlinks")
def test_a_folder_or_link_where_the_commit_has_a_file_is_never_removed(tree, tmp_path: Path) -> None:
    root, _ = tree
    (root / "v0.5" / "build").symlink_to("elsewhere")
    (root / "v0.5" / "reviews" / "b.md").write_text("b\n", encoding="utf-8")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "a linked build")
    (root / "v0.5" / "build").unlink()
    (root / "v0.5" / "build").mkdir()
    (root / "v0.5" / "build" / "out.docx").write_text("built", encoding="utf-8")
    storage = tmp_path / "storage"
    (root / "v0.5" / "reviews").rename(storage)
    (storage / "b.md").unlink()
    (root / "v0.5" / "reviews").symlink_to(storage)
    said = restored(root, "0.6", "--restore-previous", "HEAD")
    assert (root / "v0.5" / "build" / "out.docx").read_text(encoding="utf-8") == "built"
    assert (root / "v0.5" / "reviews").is_symlink() and not (storage / "b.md").exists()
    assert said["restored"] == []
    assert set(said["kept_as_it_is"]) >= {"v0.5/build", "v0.5/reviews/b.md"}


def test_a_project_file_edited_in_the_old_round_is_kept(tree) -> None:
    root, _ = tree
    text = (root / ".manuscript-skills.yaml").read_text(encoding="utf-8").replace("v0.5/paper.md", "paper.md")
    git(root, "mv", ".manuscript-skills.yaml", "v0.5/.manuscript-skills.yaml")
    (root / "v0.5" / ".manuscript-skills.yaml").write_text(text, encoding="utf-8")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "project file inside the round")
    (root / "v0.5" / ".manuscript-skills.yaml").write_text(text + "# ask Dana first\n", encoding="utf-8")
    said = restored(root / "v0.5", "0.6", "--restore-previous", "HEAD")
    assert "ask Dana first" in (root / "v0.5" / ".manuscript-skills.yaml").read_text(encoding="utf-8")
    assert said["kept_as_it_is"] == ["v0.5/.manuscript-skills.yaml"]


def test_a_locked_repository_does_not_stop_it_half_way(tree) -> None:
    root, _ = tree
    (root / "v0.5" / "paper.md").write_text("edited\n", encoding="utf-8")
    (root / ".git" / "index.lock").write_text("", encoding="utf-8")
    assert restored(root, "0.6", "--restore-previous", "HEAD")["restored"] == ["v0.5/paper.md"]


def test_the_moved_round_is_found_without_from_also_when_its_outputs_stayed(tree) -> None:
    root, _ = tree
    (root / "v0.4").mkdir()
    (root / "v0.4" / "paper.md").write_text("older\n", encoding="utf-8")
    (root / "v0.6").mkdir()
    git(root, "mv", "v0.5/paper.md", "v0.6/paper.md")  # reviews/ stays where it is
    said = restored(root, "0.6", "--restore-previous", "HEAD")
    assert said["restored"] == ["v0.5/paper.md"] and Path(said["from"]).name == "v0.5"
    assert (root / "v0.4" / "paper.md").read_text(encoding="utf-8") == "older\n"


def test_what_the_commit_lacks_and_outputs_in_subfolders_are_said(tree) -> None:
    root, _ = tree
    (root / "v0.5" / "added.md").write_text("new\n", encoding="utf-8")
    assert restored(root, "0.6", "--restore-previous", "HEAD")["not_in_the_commit"] == ["v0.5/added.md"]
    (root / "v0.6" / "sup" / "build").mkdir(parents=True)
    (root / "v0.6" / "sup" / "build" / "x.docx").write_text("x", encoding="utf-8")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "0.6")
    git(root, "mv", "v0.6", "v0.7")
    assert restored(root, "0.7", "--restore-previous", "HEAD")["moved_along"] == ["sup/build"]


@pytest.mark.skipif(sys.platform != "linux", reason="needs a file system that takes any bytes")
def test_a_file_name_that_is_not_utf8_is_restored(tree) -> None:
    root, _ = tree
    odd = os.fsencode(root / "v0.5") + b"/\xe9.md"
    with open(odd, "wb") as out:
        out.write(b"odd\n")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "odd")
    os.remove(odd)
    assert len(restored(root, "0.6", "--restore-previous", "HEAD")["restored"]) == 1
    assert os.path.exists(odd)


@pytest.mark.parametrize("wrote", ["skeptic", "skeptic-elife", "skeptic:nar"])
def test_a_merged_seat_keeps_its_journal_whatever_it_called_itself(paper: Path, wrote: str) -> None:
    assert build(paper, "skeptic:elife").exit_code == 0
    (paper / "work/seats/skeptic-elife/findings.json").write_text(json.dumps(
        {"findings": [{"id": "SK-1", "seat": wrote}], "report": {"seat": wrote}}), encoding="utf-8")
    assert runner.invoke(workspaces.app, ["merge", str(paper / "work"), "skeptic-elife"]).exit_code == 0
    merged = json.loads((paper / "work/findings.merged.json").read_text(encoding="utf-8"))
    assert merged["findings"][0]["seat"] == merged["reports"][0]["seat"] == "skeptic:elife"


def test_a_custom_seat_may_have_its_journal_and_a_journals_seat_tells_whose_finding_it_is() -> None:
    assert check_findings._known_seat("custom:clinician:nar@codex")
    for seat in ("skeptic:nar", "practitioner:nar", "skeptic@codex"):
        assert workspaces.WHOSE.search(f"As {seat} says, the sample is small."), seat


@posix
def test_searches_while_fixing_files_are_counted_and_the_family_is_the_reported_models(agy, monkeypatch) -> None:
    run, tmp_path = agy
    fake = tmp_path / "bin" / "agy"
    fake.write_text(fake.read_text().replace('if mode == "searched":', 'if mode == "fix" and "fail a check" in prompt:')
                    .replace("gemini-4-carbon-low", "claude-opus-5-5-high"), encoding="utf-8")
    monkeypatch.setenv("FAKE_MODE", "fix")
    _, record = run("--check", f"{sys.executable} -c 'raise SystemExit(1)'")
    assert record["web_searches"] == 1 and record["family"] == "Anthropic"


def test_the_home_folder_and_the_project_are_denied_even_where_a_folder_above_cannot_be_listed(tmp_path, monkeypatch) -> None:
    home, project = tmp_path / "home", tmp_path / "project"
    copy = tmp_path / "t" / "copy"
    for folder in (home, project, copy):
        folder.mkdir(parents=True)
    monkeypatch.setattr(Path, "home", lambda: home)
    listed = Path.iterdir
    monkeypatch.setattr(Path, "iterdir", lambda self: listed(self) if self != tmp_path else (_ for _ in ()).throw(PermissionError()))
    deny = models.agy_settings(copy, project)["permissions"]["deny"]
    assert {f"read_file({home})", f"write_file({project})"} <= set(deny)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)  # the copy lies inside it: denying it would deny the copy
    assert f"read_file({tmp_path})" not in models.agy_settings(copy, project)["permissions"]["deny"]
