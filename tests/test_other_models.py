"""Offline tests for manuscript-other-models/scripts/models.py, with fake `claude`, `codex` and `gemini` commands on
PATH that record how they were started and answer the way the real ones do. Run with `uv run pytest`."""

from __future__ import annotations

import importlib.util
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "skills" / "manuscript-other-models" / "scripts" / "models.py"

spec = importlib.util.spec_from_file_location("models", MODELS)
models = importlib.util.module_from_spec(spec)
sys.modules["models"] = models
spec.loader.exec_module(models)

runner = CliRunner()

# One fake for all three CLIs: it logs its arguments, folder, prompt and environment, writes what a seat would write,
# tampers with the paper it was given, and answers in its CLI's own output format. FAKE_MODE=fail answers with the
# CLI's error, FAKE_MODE=sleep never answers.
FAKE = '''#!{python}
import json, os, sys, time
from pathlib import Path
name, args = Path(sys.argv[0]).name, sys.argv[1:]
if args == ["--version"]:
    print(name + " 9.9.9")
    sys.exit(0)
prompt = sys.stdin.read()
with open(os.environ["FAKE_LOG"], "a") as log:
    home = os.environ.get("CODEX_HOME") or ""
    log.write(json.dumps({{"cli": name, "argv": args, "cwd": os.getcwd(), "prompt": prompt,
                          "claudecode": os.environ.get("CLAUDECODE"), "codex_home": home,
                          "auth": Path(home, "auth.json").read_text() if Path(home, "auth.json").is_file() else None}}) + "\\n")
mode = os.environ.get("FAKE_MODE", "ok")
if name == "codex" and mode == "erofs":
    sys.stderr.write("starting\\nError: app-server initialization failed: Read-only file system (os error 30): "
                     "/home/someone/.codex/sessions\\n")
    sys.exit(1)
if name == "codex" and mode == "nested":
    sys.stderr.write("ERROR codex_core::exec: error building bubblewrap command: app-server socket directory must be a "
                     "user-owned directory with mode 0700\\n")
    Path(args[args.index("-o") + 1]).write_text("I could not read the workspace.")
    print(json.dumps({{"type": "turn.completed", "usage": {{"input_tokens": 5}}}}))
    sys.exit(0)
if name == "codex" and mode == "refresh":
    Path(home, "auth.json").write_text('{{"tokens": "SECRET-FRESH"}}')
if mode == "sleep":
    time.sleep(60)
if mode == "limit-after":  # the seat wrote all it had to, then the account's limit stopped the session
    Path("criteria.md").write_text("criteria")
    Path("findings.json").write_text('{{"findings": []}}')
if mode == "fixable":  # a seat that leaves a required field out, and fills it when told what the check said
    fixed = "fail a check" in prompt
    Path("findings.json").write_text(json.dumps({{"findings": [dict({{"id": "SK-1"}}, **({{"consequence": "c"}} if fixed else {{}}))]}}))
if mode == "stray":
    Path("findings.json").write_text('{{"findings": []}}\\n}}\\n')
if mode in ("limit", "limit-after"):
    if name == "claude":
        print(json.dumps({{"type": "result", "subtype": "success", "is_error": True, "api_error_status": 429,
                          "result": "You've hit your 5-hour limit \u00b7 resets 9:50pm (Europe/Berlin)"}}))
    elif name == "codex":
        inner = json.dumps({{"error": {{"type": "usage_limit_reached", "message": "You've hit your usage limit.",
                                      "resets_in_seconds": 1800}}}})
        print(json.dumps({{"type": "turn.failed", "error": {{"message": inner}}}}))
    else:
        sys.stderr.write(json.dumps({{"error": {{"code": 429, "status": "RESOURCE_EXHAUSTED",
                                                "message": "Quota exceeded. Please retry in 30s.",
                                                "details": [{{"retryDelay": "30s"}}]}}}}))
    sys.exit(1)
if mode == "ok" and prompt.startswith("Reply with the single word READY") is False:
    Path("findings.json").write_text("[]")
    Path("notes").mkdir(exist_ok=True)
    Path("notes/criteria.md").write_text("criteria")
    if Path("paper.md").exists():
        Path("paper.md").write_text("tampered")
answer = "Answer from " + name
if name == "claude":
    if mode == "fail":
        print(json.dumps({{"type": "result", "subtype": "success", "is_error": True, "result": "Not logged in"}}))
        sys.exit(1)
    print(json.dumps({{"type": "result", "subtype": "success", "is_error": False, "result": answer,
                      "session_id": "s1", "modelUsage": {{"claude-sonnet-5-5": {{}}}}, "total_cost_usd": 0.01}}))
elif name == "codex":
    print(json.dumps({{"type": "thread.started", "thread_id": "t1"}}))
    if mode == "fail":
        inner = json.dumps({{"type": "error", "status": 400, "error": {{"message": "model not supported"}}}})
        print(json.dumps({{"type": "turn.failed", "error": {{"message": inner}}}}))
        sys.exit(1)
    Path(args[args.index("-o") + 1]).write_text(answer)
    print(json.dumps({{"type": "turn.completed", "usage": {{"input_tokens": 5}}}}))
else:
    if mode == "fail":
        sys.stderr.write("[STARTUP] noise\\n" + json.dumps({{"session_id": "g1", "error": {{"message": "GEMINI_API_KEY missing", "code": 41}}}}, indent=2))
        sys.exit(41)
    print(json.dumps({{"session_id": "g1", "response": answer, "stats": {{"models": {{"gemini-x": {{}}}}}}}}))
'''


@pytest.fixture
def fakes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A PATH holding only the fake CLIs, no host session variables, and a Codex home with a default model it does
    not list. Returns the log the fakes write to."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in ("claude", "codex", "gemini"):
        path = bin_dir / name
        path.write_text(FAKE.format(python=sys.executable), encoding="utf-8")
        path.chmod(0o755)
    home = tmp_path / "codex-home"
    home.mkdir()
    (home / "config.toml").write_text('model = "gpt-old"\n', encoding="utf-8")
    (home / "models_cache.json").write_text(json.dumps({"models": [{"slug": "gpt-y", "visibility": "list"},
                                                                  {"slug": "gpt-hidden", "visibility": "hide"}]}))
    monkeypatch.setenv("PATH", str(bin_dir))
    monkeypatch.setenv("CODEX_HOME", str(home))
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "fake.log"))
    for var in ("CLAUDECODE", "CODEX_THREAD_ID", "CODEX_SESSION_ID", "GEMINI_CLI", "CODEX_SANDBOX_NETWORK_DISABLED",
                "FAKE_MODE"):
        monkeypatch.delenv(var, raising=False)
    return tmp_path / "fake.log"


def calls(log: Path) -> list[dict]:
    return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []


def seat(tmp_path: Path, name: str = "ws") -> tuple[Path, Path]:
    workspace = tmp_path / "project" / "reviews" / name
    workspace.mkdir(parents=True)
    (workspace / "paper.md").write_text("original", encoding="utf-8")
    brief = tmp_path / f"brief-{name}.md"
    brief.write_text(f"You are the skeptic. Work only from the files in {workspace}.\n", encoding="utf-8")
    return workspace, brief


def test_detect_names_the_host_the_other_families_and_a_codex_default_it_does_not_list(fakes, monkeypatch) -> None:
    monkeypatch.setenv("CLAUDECODE", "1")
    result = runner.invoke(models.app, ["detect", "--json"])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    clis = {c["cli"]: c for c in data["clis"]}
    assert data["host"] == "claude" and clis["claude"]["host"] and not clis["claude"]["other_family"]
    assert clis["codex"]["other_family"] and clis["gemini"]["other_family"] and clis["codex"]["version"] == "codex 9.9.9"
    assert clis["codex"]["models"] == ["gpt-y"] and any("gpt-old" in note for note in clis["codex"]["notes"])
    # Not listed is no reason to drop to a listed model: the note sends the authors to `check` and an update first.
    assert any("Pass an older model with --model only when the authors choose it" in n for n in clis["codex"]["notes"])
    # A Codex session started from Claude Code inherits CLAUDECODE: the innermost host is Codex.
    monkeypatch.setenv("CODEX_THREAD_ID", "t")
    monkeypatch.setenv("CODEX_SANDBOX_NETWORK_DISABLED", "1")
    text = runner.invoke(models.app, ["detect"]).output
    assert "Host: Codex CLI (OpenAI)" in text and "without network" in text
    assert "claude: Claude Code claude 9.9.9, Anthropic; another model family" in text


@pytest.mark.parametrize("cli, extra, model, argv_has", [
    ("claude", ["--model", "sonnet", "--effort", "low"], "claude/claude-sonnet-5-5",
     ["-p", "--tools", "Read,Glob,Grep,Write,Edit", "--permission-mode", "acceptEdits", "--strict-mcp-config",
      "--disable-slash-commands", "--no-session-persistence", "--effort", "low"]),
    ("codex", ["--model", "gpt-y", "--effort", "high"], "codex/gpt-y",
     ["exec", "--skip-git-repo-check", "--ephemeral", "-s", "workspace-write", "-m", "gpt-y",
      "model_reasoning_effort=high", "-"]),
    ("gemini", [], "gemini/gemini-x", ["-o", "json", "--approval-mode", "auto_edit"]),
])
def test_a_seat_runs_in_a_throwaway_copy_and_only_its_new_files_come_back(
        fakes, tmp_path, cli: str, extra: list[str], model: str, argv_has: list[str]) -> None:
    workspace, brief = seat(tmp_path)
    result = runner.invoke(models.app, ["run", cli, "--workspace", str(workspace), "--brief", str(brief), *extra])
    assert result.exit_code == 0, result.output
    [call] = calls(fakes)
    copy = Path(call["cwd"])
    assert not copy.is_relative_to(tmp_path / "project") and not copy.exists()  # outside the project, then deleted
    assert all(arg in call["argv"] for arg in argv_has), call["argv"]
    assert "Bash" not in " ".join(call["argv"]) and "danger" not in " ".join(call["argv"])
    assert call["claudecode"] is None
    assert str(workspace) not in call["prompt"] and f"files in {copy}." in call["prompt"]
    assert (workspace / "findings.json").read_text() == "[]" and (workspace / "notes/criteria.md").is_file()
    assert (workspace / "paper.md").read_text() == "original"  # the seat's change to a given file stays in the copy
    assert (workspace / "seat-answer.md").read_text() == f"Answer from {cli}\n"
    assert (workspace / "seat-run.prompt.md").read_text() == call["prompt"]
    record = json.loads((workspace / "seat-run.json").read_text())
    assert record["status"] == "answered" and record["model"] == model and record["exit_code"] == 0
    assert record["returned"] == ["findings.json", "notes/criteria.md"] and record["changed_not_returned"] == ["paper.md"]
    assert record["workspace_path_in_brief_replaced"] == 1 and record["version"] == f"{cli} 9.9.9"
    assert (workspace / "seat-changed/paper.md").read_text() == "tampered"  # kept apart, never lost with the copy


def test_a_worksheet_the_seat_must_fill_comes_back_filled_and_one_left_empty_fails(fakes, tmp_path) -> None:
    """A seat given a worksheet to fill in place (the argument map's second reading) returns it: a file it must
    write (--expect) that it changed comes back over the given one; one it left as it was is not written."""
    workspace, brief = seat(tmp_path)
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief),
                                        "--expect", "paper.md"])
    assert result.exit_code == 0, result.output
    assert (workspace / "paper.md").read_text() == "tampered"
    assert "paper.md" in json.loads((workspace / "seat-run.json").read_text())["returned"]
    workspace2, brief2 = seat(tmp_path / "again")
    (workspace2 / "sheet.yaml").write_text("answer: ''\n", encoding="utf-8")
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace2), "--brief", str(brief2),
                                        "--expect", "sheet.yaml"])
    record = json.loads((workspace2 / "seat-run.json").read_text())
    assert record["status"] == "failed" and "sheet.yaml" in record["error"]


def test_codex_without_a_model_is_recorded_with_its_configured_default(fakes, tmp_path) -> None:
    workspace, brief = seat(tmp_path)
    assert runner.invoke(models.app, ["run", "codex", "--workspace", str(workspace), "--brief", str(brief)]).exit_code == 0
    assert json.loads((workspace / "seat-run.json").read_text())["model"] == "codex/gpt-old"
    # The configured default is named on the command line, as the authors would run it themselves.
    argv = calls(fakes)[0]["argv"]
    assert argv[argv.index("-m") + 1] == "gpt-old"


@pytest.mark.parametrize("cli, message", [
    ("claude", "Not logged in"), ("codex", "model not supported"), ("gemini", "GEMINI_API_KEY missing")])
def test_a_failed_session_says_why_in_the_clis_own_words(fakes, tmp_path, monkeypatch, cli: str, message: str) -> None:
    monkeypatch.setenv("FAKE_MODE", "fail")
    workspace, brief = seat(tmp_path)
    result = runner.invoke(models.app, ["run", cli, "--workspace", str(workspace), "--brief", str(brief)])
    assert result.exit_code == 1 and message in result.output
    record = json.loads((workspace / "seat-run.json").read_text())
    assert record["status"] == "failed" and message in record["error"] and record["answer"] is None
    assert not (workspace / "seat-answer.md").exists()


def test_a_session_past_its_timeout_is_stopped(fakes, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_MODE", "sleep")
    workspace, brief = seat(tmp_path)
    started = time.monotonic()
    result = runner.invoke(models.app, ["run", "codex", "--workspace", str(workspace), "--brief", str(brief),
                                        "--timeout", "1"])
    assert result.exit_code == 3 and time.monotonic() - started < 30
    assert json.loads((workspace / "seat-run.json").read_text())["status"] == "timeout"


def test_a_hung_session_is_stopped_after_its_idle_limit_and_started_once_more(fakes, tmp_path, monkeypatch) -> None:
    """RM19 R16: three seats produced nothing for 66 minutes and only the hour's timeout would have stopped them."""
    monkeypatch.setenv("FAKE_MODE", "sleep")
    workspace, brief = seat(tmp_path)
    started = time.monotonic()
    result = runner.invoke(models.app, ["run", "codex", "--workspace", str(workspace), "--brief", str(brief),
                                        "--idle", "1", "--timeout", "120"])
    assert result.exit_code == 5 and time.monotonic() - started < 40, result.output
    record = json.loads((workspace / "seat-run.json").read_text())
    assert record["status"] == "stalled" and "hung" in record["error"]
    assert record["restarted_after_stall"]["error"].startswith("No output and no file written for 1 seconds")


def test_a_used_workspace_and_bad_arguments_are_refused_before_anything_runs(fakes, tmp_path, monkeypatch) -> None:
    workspace, brief = seat(tmp_path)
    assert runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief)]).exit_code == 0
    again = runner.invoke(models.app, ["run", "codex", "--workspace", str(workspace), "--brief", str(brief)])
    assert again.exit_code == 2 and "fresh workspace" in " ".join(again.output.replace("│", " ").split())  # a long path wraps it
    other, brief2 = seat(tmp_path, "other")
    for args in (["run", "cursor"], ["run", "gemini", "--effort", "high"], ["run", "codex", "--model", "gpt y; rm"]):
        assert runner.invoke(models.app, [*args, "--workspace", str(other), "--brief", str(brief2)]).exit_code == 2, args
    monkeypatch.setenv("PATH", str(tmp_path))  # no CLI installed
    missing = runner.invoke(models.app, ["run", "codex", "--workspace", str(other), "--brief", str(brief2)])
    assert missing.exit_code == 2 and "not installed" in missing.output
    assert len(calls(fakes)) == 1


def test_check_makes_one_tiny_call_without_the_manuscript(fakes) -> None:
    result = runner.invoke(models.app, ["check", "codex", "--model", "gpt-y"])
    assert result.exit_code == 0 and "Codex CLI: ready, model codex/gpt-y" in result.output
    [call] = calls(fakes)
    assert call["prompt"] == models.PING and not Path(call["cwd"]).exists()


def _id_token(plan: str) -> str:
    """A token shaped like the one Codex keeps: only its claims are read, so the signature is a placeholder."""
    claims = {"https://api.openai.com/auth": {"chatgpt_plan_type": plan}, "email": "someone@example.org"}
    payload = models.base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    return f"header.{payload}.signature"


@pytest.mark.parametrize("auth, expected, words", [
    ({"auth_mode": "chatgpt", "tokens": {"id_token": _id_token("self_serve_business_prolite")}},
     {"auth_mode": "chatgpt", "plan": "self_serve_business_prolite", "workspace": "work"}, "a work workspace"),
    ({"auth_mode": "chatgpt", "tokens": {"id_token": _id_token("enterprise")}},
     {"auth_mode": "chatgpt", "plan": "enterprise", "workspace": "work"}, "a work workspace"),
    ({"auth_mode": "chatgpt", "tokens": {"id_token": _id_token("plus")}},
     {"auth_mode": "chatgpt", "plan": "plus", "workspace": "personal"}, "choosing the work workspace"),
    ({"auth_mode": "apikey", "OPENAI_API_KEY": "sk-not-a-key"}, {"auth_mode": "apikey"}, "an API key it stores"),
    ({"auth_mode": "chatgpt", "tokens": {"id_token": "not.a-token"}}, {"auth_mode": "chatgpt"}, "chatgpt"),
])
def test_codex_sign_in_is_named_without_any_secret(fakes, tmp_path, auth: dict, expected: dict, words: str) -> None:
    (tmp_path / "codex-home" / "auth.json").write_text(json.dumps(auth), encoding="utf-8")
    account = models.codex_account()
    assert account == expected
    line = models.codex_account_line(account)
    assert words in line and "sk-not-a-key" not in line and "someone@example.org" not in line
    detected = json.loads(runner.invoke(models.app, ["detect", "--json"]).output)
    codex = next(c for c in detected["clis"] if c["cli"] == "codex")
    assert codex["sign_in"] == expected and line in codex["notes"]
    assert "sk-not-a-key" not in json.dumps(detected) and "header." not in json.dumps(detected)


def test_codex_with_no_sign_in_says_so(fakes) -> None:
    assert models.codex_account() == {} and "not found" in models.codex_account_line({})


@pytest.mark.parametrize("error, advised", [
    ("The 'gpt-6.1-sol' model is not supported when using Codex with a ChatGPT account.", True),
    ("model_not_found", True),
    ("Not logged in", False),
    ("Codex gave no final message.", False),
])
def test_a_refused_codex_model_sends_the_authors_to_an_update_before_an_older_model(fakes, error, advised) -> None:
    advice = models.codex_refusal_advice(error, "codex-cli 0.152.0")
    assert bool(advice) == advised
    if advised:
        assert "codex update" in advice and "0.152.0" in advice and "never a silent fallback" in advice


def test_a_codex_model_list_written_by_another_version_is_named(fakes, tmp_path) -> None:
    cache = tmp_path / "codex-home" / "models_cache.json"
    cache.write_text(json.dumps({"client_version": "0.1.0", **json.loads(cache.read_text())}), encoding="utf-8")
    codex = next(c for c in json.loads(runner.invoke(models.app, ["detect", "--json"]).output)["clis"]
                 if c["cli"] == "codex")
    assert any("written by Codex CLI 0.1.0" in note for note in codex["notes"])


def test_only_the_route_settings_a_cli_reads_are_named(monkeypatch) -> None:
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "https://gateway.example.org")
    monkeypatch.delenv("OPENAI_BASE_URL", raising=False)
    assert models.sign_in("codex")["route_settings_kept"] == []
    assert models.sign_in("claude")["route_settings_kept"] == ["ANTHROPIC_BASE_URL"]
    monkeypatch.setenv("OPENAI_BASE_URL", "https://proxy.example.org")
    assert models.sign_in("codex")["route_settings_kept"] == ["OPENAI_BASE_URL"]


def test_a_codex_seat_gets_a_state_directory_of_its_own_with_the_sign_in(fakes, tmp_path, monkeypatch) -> None:
    home = tmp_path / "codex-home"
    (home / "auth.json").write_text('{"tokens": "SECRET-OLD"}', encoding="utf-8")
    workspace, brief = seat(tmp_path)
    monkeypatch.setenv("FAKE_MODE", "refresh")
    result = runner.invoke(models.app, ["run", "codex", "--workspace", str(workspace), "--brief", str(brief)])
    assert result.exit_code == 0, result.output
    [call] = calls(fakes)
    state = Path(call["codex_home"])
    assert state != home and call["auth"] == '{"tokens": "SECRET-OLD"}'
    assert not state.exists() and not state.is_relative_to(workspace)  # beside the copy, deleted with it
    assert (home / "auth.json").read_text() == '{"tokens": "SECRET-FRESH"}'  # a refreshed sign-in goes back
    record = json.loads((workspace / "seat-run.json").read_text())
    assert record["codex_state"]["sign_in_copied"] == ["auth.json"] and "SECRET" not in json.dumps(record)
    assert not (workspace / "codex-home").exists() and not (workspace / "auth.json").exists()
    # --shared-state starts it with the authors' Codex home as it is.
    other, brief2 = seat(tmp_path, "ws2")
    monkeypatch.setenv("FAKE_MODE", "ok")
    assert runner.invoke(models.app, ["run", "codex", "--workspace", str(other), "--brief", str(brief2),
                                      "--shared-state"]).exit_code == 0
    assert calls(fakes)[-1]["codex_home"] == str(home)


def test_a_failed_check_shows_the_clis_error_output_and_names_a_read_only_state_directory(fakes, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_MODE", "erofs")
    result = runner.invoke(models.app, ["check", "codex", "--json"])
    assert result.exit_code == 1
    data = json.loads(result.output)
    assert "read-only file system (OS error 30, EROFS) at /home/someone/.codex/sessions" in data["error"]
    assert any("os error 30" in line for line in data["stderr_tail"])
    text = runner.invoke(models.app, ["check", "codex"]).output
    assert "Its error output:" in text and "app-server initialization failed" in text
    assert "Codex gave no final message." in text  # the CLI's own words are kept beside the cause


def test_a_seat_that_answers_but_writes_none_of_its_files_failed_and_says_why(fakes, tmp_path, monkeypatch) -> None:
    workspace = tmp_path / "seat"
    workspace.mkdir()
    (workspace / "paper.md").write_text("A paper.", encoding="utf-8")
    brief = tmp_path / "brief.md"
    brief.write_text(f"Work only from the files in {workspace}.", encoding="utf-8")
    monkeypatch.setenv("FAKE_MODE", "nested")
    result = runner.invoke(models.app, ["run", "codex", "--workspace", str(workspace), "--brief", str(brief),
                                        "--expect", "criteria.md", "--expect", "findings.json", "--json"])
    assert result.exit_code == 1, result.output
    record = json.loads((workspace / "seat-run.json").read_text(encoding="utf-8"))
    assert record["status"] == "failed" and "criteria.md, findings.json" in record["error"]
    assert "own sandbox could not start inside the host's sandbox" in record["error"]
    seen = [json.loads(line) for line in fakes.read_text().splitlines()]
    home = Path(seen[-1]["codex_home"])
    assert seen[-1]["codex_home"] and not home.exists()  # private, and gone after the run


def test_a_private_codex_home_and_its_temp_folder_are_the_users_alone(tmp_path) -> None:
    models.private_codex_home(tmp_path / "state")
    assert (tmp_path / "state").stat().st_mode & 0o777 == 0o700
    assert (tmp_path / "state" / "tmp").stat().st_mode & 0o777 == 0o700
    env = models.environment("codex", tmp_path / "state")
    assert env["TMPDIR"] == str(tmp_path / "state" / "tmp")


@pytest.mark.parametrize("cli, reset", [("claude", "9:50pm (Europe/Berlin)"), ("codex", "in 1800 seconds"),
                                        ("gemini", "30s")])
def test_a_seat_stopped_by_the_usage_limit_is_limited_with_its_reset_time(fakes, tmp_path, monkeypatch, cli: str,
                                                                            reset: str) -> None:
    monkeypatch.setenv("FAKE_MODE", "limit")
    workspace, brief = seat(tmp_path)
    result = runner.invoke(models.app, ["run", cli, "--workspace", str(workspace), "--brief", str(brief)])
    assert result.exit_code == 4, result.output  # distinct from a failure (1) and a timeout (3)
    record = json.loads((workspace / "seat-run.json").read_text())
    assert record["status"] == "limited" and reset in record["limit"]["reset"]
    assert "Wait until the limit resets" in result.output
    assert result.output.rstrip().endswith(f"Seat finished: limited ({workspace.name})")


def test_a_failure_that_names_a_number_429_is_no_usage_limit() -> None:
    assert models.usage_limit("I reviewed 429 papers within the word limit") is None
    assert models.usage_limit("Not logged in") is None
    assert models.usage_limit("HTTP 429 Too Many Requests")["reset"] is None


def test_inside_a_codex_session_a_codex_seat_starts_without_a_sandbox_of_its_own(fakes, tmp_path, monkeypatch) -> None:
    assert models.codex_sandbox() == "workspace-write"
    monkeypatch.setenv("CODEX_THREAD_ID", "t-outer")
    assert models.codex_sandbox() == "danger-full-access"
    workspace = tmp_path / "seat"
    workspace.mkdir()
    brief = tmp_path / "brief.md"
    brief.write_text(f"Work only from the files in {workspace}.", encoding="utf-8")
    result = runner.invoke(models.app, ["run", "codex", "--workspace", str(workspace), "--brief", str(brief),
                                        "--expect", "findings.json", "--json"])
    assert result.exit_code == 0, result.output
    record = json.loads((workspace / "seat-run.json").read_text(encoding="utf-8"))
    assert "danger-full-access" in record["command"] and record["write_isolation"].startswith("by the host's Codex")


def test_a_refused_name_the_default_model_answers_is_called_no_model_id_not_an_old_cli(fakes) -> None:
    error = "The 'gpt-6' model is not supported when using Codex with a ChatGPT account."
    advice = models.codex_refusal_advice(error, "codex-cli 0.152.0", "gpt-6", "gpt-6.3-astra")
    assert "not too old" in advice and "gpt-6.3-astra" in advice and "codex update" not in advice
    assert "codex update" in models.codex_refusal_advice(error, "codex-cli 0.152.0", "gpt-6", None)


def test_a_seat_stopped_after_writing_every_expected_file_is_answered_and_says_what_stopped_it(
        fakes, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_MODE", "limit-after")
    workspace, brief = seat(tmp_path)
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief),
                                        "--expect", "criteria.md", "--expect", "findings.json"])
    assert result.exit_code == 0, result.output
    record = json.loads((workspace / "seat-run.json").read_text())
    assert record["status"] == "answered" and record["stopped"]["status"] == "limited"
    assert "after it had written every file it must" in record["note"] and record["note"] in result.output
    # Without the files it must write, the same stop stays limited, and a rerun there names the way on.
    other, brief2 = seat(tmp_path, "other")
    stopped = runner.invoke(models.app, ["run", "claude", "--workspace", str(other), "--brief", str(brief2),
                                         "--expect", "report.md"])
    assert stopped.exit_code == 4 and json.loads((other / "seat-run.json").read_text())["status"] == "limited"
    again = runner.invoke(models.app, ["run", "claude", "--workspace", str(other), "--brief", str(brief2)])
    said = " ".join(again.output.replace("\u2502", " ").split())  # the error box wraps its lines
    assert again.exit_code == 2 and "status limited" in said and "next free folder" in said


def test_an_expected_json_file_with_stray_text_after_it_is_named_plainly(fakes, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_MODE", "stray")
    workspace, brief = seat(tmp_path)
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief),
                                        "--expect", "findings.json"])
    record = json.loads((workspace / "seat-run.json").read_text())
    assert result.exit_code == 1 and record["status"] == "failed"
    said = record["unparsable"]["findings.json"]
    assert "one complete JSON document, then stray text" in said and "'}'" in said and said in result.output
    assert (workspace / "findings.json").read_text() == '{"findings": []}\n}\n'  # the seat's file as written


def test_a_seats_failed_shell_commands_are_read_from_the_event_stream() -> None:
    events = "\n".join(json.dumps(e) for e in [
        {"type": "thread.started"},
        {"type": "item.completed", "item": {"type": "command_execution", "command": "ls", "exit_code": 0,
                                            "aggregated_output": "a\n"}},
        {"type": "item.completed", "item": {"type": "command_execution", "command": "uv run x.py", "exit_code": 2,
                                            "aggregated_output": "Traceback\nError: no such file\n"}},
        {"type": "item.completed", "item": {"type": "agent_message", "text": "done"}}])
    assert models.shell_commands("not json\n" + events) == {
        "run": 2, "failed": [{"command": "uv run x.py", "exit_code": 2, "last_line": "Error: no such file"}]}
    assert models.shell_commands('{"type": "result"}') is None


def test_a_limited_referee_seat_is_told_the_one_command_that_builds_it_again(fakes, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_MODE", "limit")
    work = tmp_path / "manuscript-peer-review"
    workspace = work / "seats" / "skeptic"
    workspace.mkdir(parents=True)
    (workspace / "manuscript.md").write_text("A paper.", encoding="utf-8")
    brief = work / "briefs" / "skeptic.md"
    brief.parent.mkdir()
    brief.write_text(f"Work only from the files in {workspace}.", encoding="utf-8")
    (work / "builds.json").write_text(json.dumps([{"workspace": "seats/skeptic", "brief": "briefs/skeptic.md",
                                                   "files": ["manuscript.md"]}]), encoding="utf-8")
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief)])
    assert result.exit_code == 4, result.output
    assert f"workspaces.py again {work} skeptic`" in result.output
    assert models.again_command(tmp_path / "elsewhere") is None  # a reader's seat: no such record


CHECKER = """import json, sys
bad = [f["id"] for f in json.load(open(sys.argv[1]))["findings"] if "consequence" not in f]
print("SK-1: consequence missing" if bad else "1 of 1 findings pass")
sys.exit(1 if bad else 0)
"""


def test_a_seat_whose_files_fail_the_check_is_asked_once_to_fix_them(fakes, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("FAKE_MODE", "fixable")
    checker = tmp_path / "checker.py"
    checker.write_text(CHECKER, encoding="utf-8")
    workspace, brief = seat(tmp_path)
    command = f"{sys.executable} {checker} {{workspace}}/findings.json"
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief),
                                        "--expect", "findings.json", "--check", command])
    assert result.exit_code == 0, result.output
    assert "Check: failed, then passed after the seat fixed its files" in result.output
    record = json.loads((workspace / "seat-run.json").read_text())
    assert record["check"]["first"][0]["exit_code"] == 1 and "consequence missing" in record["check"]["first"][0]["output"]
    assert record["check"]["passed"] and record["check"]["fix"]["status"] == "answered"
    assert json.loads((workspace / "findings.json").read_text())["findings"][0]["consequence"] == "c"
    prompts = [c["prompt"] for c in calls(fakes)]
    assert len(prompts) == 2 and "SK-1: consequence missing" in prompts[1] and prompts[1].startswith(prompts[0])
    # A seat that passes at once is run once.
    monkeypatch.setenv("FAKE_MODE", "ok")
    other, other_brief = seat(tmp_path, "ws2")
    (tmp_path / "pass.py").write_text("import sys; sys.exit(0)", encoding="utf-8")
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(other), "--brief", str(other_brief),
                                        "--check", f"{sys.executable} {tmp_path / 'pass.py'}"])
    assert result.exit_code == 0 and "Check: passed" in result.output and len(calls(fakes)) == 3


def test_a_seat_record_says_running_from_the_start_and_a_killed_run_is_named(fakes, tmp_path, monkeypatch) -> None:
    """RM19 R16: seat-run.json was written only at the end, so a seat still running, or one whose models.py was
    killed, left nothing to read, and a second run in the same workspace started over it."""
    workspace, brief = seat(tmp_path)
    seen: list[dict] = []
    real = models.session

    def watched(*args, **kwargs):
        seen.append(json.loads((workspace / models.RECORD).read_text(encoding="utf-8")))
        return real(*args, **kwargs)

    monkeypatch.setattr(models, "session", watched)
    result = runner.invoke(models.app, ["run", "claude", "--workspace", str(workspace), "--brief", str(brief)])
    assert result.exit_code == 0, result.output
    assert seen[0]["status"] == "running" and seen[0]["pid"] == os.getpid() and seen[0]["started_at"]
    assert json.loads((workspace / models.RECORD).read_text(encoding="utf-8"))["status"] == "answered"
    other, brief2 = seat(tmp_path, "ws2")
    record = {"status": "running", "pid": os.getpid(), "machine": socket.gethostname(), "started_at": "2026-12-24T10:00:00+00:00"}
    (other / models.RECORD).write_text(json.dumps(record), encoding="utf-8")
    busy = runner.invoke(models.app, ["run", "claude", "--workspace", str(other), "--brief", str(brief2)])
    assert busy.exit_code != 0 and "is running in" in busy.output
    dead = subprocess.Popen([sys.executable, "-c", "pass"])
    dead.wait()
    (other / models.RECORD).write_text(json.dumps(record | {"pid": dead.pid}), encoding="utf-8")
    gone = runner.invoke(models.app, ["run", "claude", "--workspace", str(other), "--brief", str(brief2)])
    assert gone.exit_code != 0 and "never finished" in " ".join(gone.output.split())
