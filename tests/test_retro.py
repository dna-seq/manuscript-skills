"""manuscript-retro (RM6): where a run of the plugin made its agent struggle.

On the A3 benchmark pilot (docs/paper/benchmark/A3): the signals its run folder and its agent's log hold, the
worked retro.yaml that accounts for each, and the checks that refuse a defect with no evidence. A transcript is
tested on a small one written here: a real session's stays on the machine that ran it.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import yaml
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
A3 = ROOT / "docs/paper/benchmark/A3"
RUN = A3 / "reviews/20261208T094205Z-a189b73b"
spec = importlib.util.spec_from_file_location("retro", ROOT / "skills/manuscript-retro/scripts/retro.py")
assert spec and spec.loader
retro = importlib.util.module_from_spec(spec)
sys.modules["retro"] = retro
spec.loader.exec_module(retro)
runner = CliRunner()


def _collect(tmp_path: Path, *extra: str) -> dict:
    out = tmp_path / "signals.json"
    result = runner.invoke(retro.app, ["collect", str(RUN), "--out", str(out), *extra])
    assert result.exit_code == 0, result.output
    return json.loads(out.read_text(encoding="utf-8"))


def test_the_pilot_run_folder_shows_its_struggles(tmp_path: Path):
    signals = _collect(tmp_path, "--log", str(A3 / "run-log.md"))
    kinds = [s["kind"] for s in signals["signals"]]
    assert signals["plugin"]["version"] == "0.77.1"
    assert kinds.count("failed_command") == 2 and kinds.count("helper_script") == 4
    assert kinds.count("dismissed") == 7 and kinds.count("repeated_check") == 2
    assert any("Run is busy" in s["evidence"] for s in signals["signals"] if s["kind"] == "log_line")
    assert any("DOI" in s["evidence"] and "dismissed" in s["evidence"] for s in signals["signals"])
    assert not any("/home/" in json.dumps(s) for s in signals["signals"])


def test_the_worked_retro_accounts_for_every_signal(tmp_path: Path):
    signals = json.loads((A3 / "retro/signals.json").read_text(encoding="utf-8"))["signals"]
    data = yaml.safe_load((A3 / "retro/retro.yaml").read_text(encoding="utf-8"))
    assert retro.problems_of(data, signals, ROOT) == []
    issue = tmp_path / "issue.md"
    result = runner.invoke(retro.app, ["issue", str(A3 / "retro/retro.yaml"), "--signals", str(A3 / "retro/signals.json"),
                                       "--out", str(issue), "--root", str(ROOT)])
    assert result.exit_code == 0, result.output
    text = issue.read_text(encoding="utf-8")
    assert text.startswith("Where a run of manuscript-skills 0.77.1") and "## skills/manuscript-integrity-check/scripts/runs.py" in text
    assert "/home/" not in text and "/tmp/" not in text


def test_a_defect_needs_evidence_an_owner_and_every_signal_a_place():
    signals = [{"id": "G1", "kind": "failed_command", "where": "x", "evidence": "y"},
               {"id": "G2", "kind": "dismissed", "where": "x", "evidence": "y"},
               {"id": "G3", "kind": "stage_time", "where": "x", "evidence": "y"}]
    bad = {"defects": [{"id": "R1", "kind": "failed", "cost": "time", "owner": "manuscript-nonexistent",
                        "what": "w", "fix": "f", "evidence": ["G9"]},
                       {"id": "R2", "kind": "oops", "cost": "time", "owner": "manuscript-peer-review", "what": "w",
                        "fix": "", "evidence": []}]}
    problems = " | ".join(retro.problems_of(bad, signals, ROOT))
    assert "owner 'manuscript-nonexistent'" in problems and "cites G9, which is no signal" in problems
    assert "R2: kind is one of" in problems and "R2: needs `fix`" in problems and "R2: needs evidence" in problems
    assert "G1 (failed_command" in problems and "G2 (dismissed" in problems and "G3" not in problems.replace("G3,", "")
    good = {"defects": [{"id": "R1", "kind": "failed", "cost": "time", "owner": "skills/manuscript-integrity-check/scripts/runs.py",
                         "what": "w", "fix": "f", "evidence": ["G1"]}],
            "not_defects": [{"signal": "G2", "why": "the dismissal was right"}]}
    assert retro.problems_of(good, signals, ROOT) == []


def test_a_quote_must_be_in_its_file(tmp_path: Path):
    log = tmp_path / "log.md"
    log.write_text("the scan took nine minutes\n", encoding="utf-8")
    signals = [{"id": "G1", "kind": "log_line", "where": "x", "evidence": "y"}]
    data = {"defects": [{"id": "R1", "kind": "slow", "cost": "time", "owner": "manuscript-integrity-check",
                         "what": "w", "fix": "f", "evidence": ["G1", {"quote": "took ten minutes", "file": str(log)}]}]}
    assert any("the quote is not in" in p for p in retro.problems_of(data, signals, ROOT))


def test_a_transcript_gives_busy_refusals_tool_errors_and_scripts_the_agent_wrote(tmp_path: Path):
    lines = [
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "a", "name": "Bash",
                                                       "input": {"command": "uv run --script scripts/runs.py exec RUN"}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "a", "is_error": True,
                                                  "content": "Run is busy: /home/someone/x. Another writer held it"}]}},
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "b", "name": "Write",
                                                       "input": {"file_path": "/home/someone/scratch/merge.py"}}]}},
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "c", "name": "Bash",
                                                       "input": {"command": "check_findings.py F"}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "c", "is_error": "True",
                                                  "content": [{"type": "text", "text": "Exit code 1\nEV-14 not yet a finding"}]}]}},
    ]
    transcript = tmp_path / "session.jsonl"
    transcript.write_text("\n".join(json.dumps(l) for l in lines) + "\nnot json\n", encoding="utf-8")
    signals = _collect(tmp_path, "--transcript", str(transcript))["signals"]
    busy = [s for s in signals if s["kind"] == "busy"]
    errors = [s for s in signals if s["kind"] == "tool_error"]
    wrote = [s for s in signals if s["kind"] == "helper_script" and "merge.py" in s["evidence"]]
    assert len(busy) == 1 and "/home/someone" not in busy[0]["evidence"]
    assert len(errors) == 1 and "EV-14 not yet a finding" in errors[0]["evidence"]
    assert len(wrote) == 1 and wrote[0]["file"] == "~/scratch/merge.py"


def test_a_misleading_instruction_quotes_the_text_the_agent_followed():
    signals = [{"id": "G1", "kind": "dismissed", "where": "x", "evidence": "y"}]
    base = {"id": "R1", "kind": "misleading-instruction", "cost": "wrong result", "owner": "manuscript-argument-map",
            "what": "w", "fix": "f", "evidence": ["G1"]}
    assert any("needs `instruction" in p for p in retro.problems_of({"defects": [base]}, signals, ROOT))
    wrong = {**base, "instruction": {"file": "skills/manuscript-argument-map/references/method.md",
                                     "quote": "map every sentence of the Methods"}}
    assert any("instruction quote is not in" in p for p in retro.problems_of({"defects": [wrong]}, signals, ROOT))
    outside = {**base, "instruction": {"file": "README.md", "quote": "manuscript"}}
    assert any("no file under skills/" in p for p in retro.problems_of({"defects": [outside]}, signals, ROOT))
    right = {**base, "instruction": {"file": "skills/manuscript-argument-map/references/method.md",
                                     "quote": "leave out nothing the paper offers"}}
    assert retro.problems_of({"defects": [right]}, signals, ROOT) == []


def test_a_findings_attempt_that_only_adds_hand_off_answers_is_no_retried_workspace(tmp_path: Path):
    stage = tmp_path / "manuscript-integrity-check"
    stage.mkdir()
    first = {"findings": [{"id": "IC-1"}], "answers": []}
    (stage / "findings.json").write_text(json.dumps(first), encoding="utf-8")
    (stage / "findings.2.json").write_text(json.dumps({**first, "answers": [{"id": "PR-8", "answer": "done"}]}),
                                           encoding="utf-8")
    (stage / "findings.3.json").write_text(json.dumps({"findings": [{"id": "IC-1"}, {"id": "IC-2"}]}), encoding="utf-8")
    seen = {p.name: retro._only_adds_answers(p, retro.NUMBERED.match(p.name)) for p in stage.glob("findings.*.json")}
    assert seen == {"findings.2.json": True, "findings.3.json": False}  # .3 adds a finding: built again


def test_codex_exec_events_give_the_same_signals_as_a_claude_transcript(tmp_path: Path):
    def done(n, command, output, code, status="completed"):
        return {"type": "item.completed", "item": {"id": f"item_{n}", "type": "command_execution", "command": command,
                                                   "aggregated_output": output, "exit_code": code, "status": status}}
    wrap = "/usr/bin/bash -lc '{}'"
    lines = [
        {"type": "thread.started", "thread_id": "t"}, {"type": "turn.started"},
        {"type": "item.started", "item": {"id": "item_0", "type": "command_execution", "command": wrap.format("ls"),
                                          "aggregated_output": "", "exit_code": None, "status": "in_progress"}},
        done(0, wrap.format("ls"), "a\n", 0),
        done(1, wrap.format("uv run --script scripts/runs.py exec RUN"), "Run is busy: /home/someone/x.", 1, "failed"),
        done(2, wrap.format("K=/opt/kit; S=$K/skills\ncheck_findings.py F"),
             "{\n\"ok\": false\n}\nls: cannot access '/data/someone/run/x'\nEV-14 not yet a finding", 1, "failed"),
        done(3, wrap.format("cat >$T/decide.py <<PY\nimport yaml\nPY\npython $T/decide.py"), "", 0),
        done(4, wrap.format("cat > /home/someone/plugin/skills/x/scripts/y.py <<PY\nPY"), "", 0),
        {"type": "item.completed", "item": {"id": "item_5", "type": "file_change", "status": "completed",
                                            "changes": [{"path": "/home/someone/scratch/link.py", "kind": "add"}]}},
        {"type": "item.started", "item": {"id": "item_6", "type": "command_execution",
                                          "command": wrap.format("uv run --script support.py long"),
                                          "aggregated_output": "", "exit_code": None, "status": "in_progress"}},
        {"type": "error", "message": "stream disconnected before completion"},
        {"type": "item.completed", "item": {"id": "item_7", "type": "agent_message", "text": "Done."}},
    ]
    events = tmp_path / "events.jsonl"
    events.write_text("\n".join(json.dumps(l) for l in lines) + "\nnot json\n", encoding="utf-8")
    signals = _collect(tmp_path, "--transcript", str(events))["signals"]
    busy = [s for s in signals if s["kind"] == "busy"]
    errors = [s["evidence"] for s in signals if s["kind"] == "tool_error"]
    wrote = sorted(s["evidence"] for s in signals if s["kind"] == "helper_script" and "events.jsonl" in s["where"])
    assert len(busy) == 1 and "/home/someone" not in busy[0]["evidence"]
    # The step the script ended on and the end of its output, where the error is; no account's data folder.
    failed = next(e for e in errors if "EV-14" in e)
    assert failed.startswith("… check_findings.py F") and "K=/opt/kit" not in failed and "bash -lc" not in failed
    assert "<data>/run/x" in failed and "someone" not in failed
    assert any("support.py long" in e and "never finished" in e for e in errors)
    assert any("stream disconnected" in e for e in errors)
    assert len(errors) == 3, errors
    # A script the agent wrote by a shell redirect or a patch, never one under the plugin's skills/.
    assert wrote == ["the agent wrote decide.py (1 line)", "the agent wrote link.py"]


def test_a_busy_refusal_is_the_line_runs_py_prints_not_its_words_in_source():
    assert retro.BUSY.search("Run is busy: RUN. Another writer held it for 30 s; retry once it finishes.")
    assert not retro.BUSY.search('195:            typer.echo(f"Run is busy: {self.run}. Another writer held it')


def test_private_hides_other_mounts_and_the_account_name(monkeypatch) -> None:
    monkeypatch.setattr(retro, "_account", lambda: "ab1234")
    text = retro.private("cd /scratch/ab1234/run && ls /mnt/lab/paper/run; ssh ab1234@host; /var/folders/x/y/T/z")
    assert "ab1234" not in text and "/scratch/" not in text and "/mnt/lab" not in text and "/var/folders" not in text
    assert retro.private("uses the abc tool") == "uses the abc tool"


def test_an_issue_prints_what_raised_a_signal_never_the_run_text_it_quoted(tmp_path: Path):
    """RM19 R6: a dismissed flag's reason, a command's output and a log line may hold the paper's sentences."""
    signals = [{"id": "G1", "kind": "dismissed", "where": "manuscript-deslop: style_profile.py",
                "evidence": "In mice, loss of Foo halved tumour growth — dismissed: the authors' note says so"},
               {"id": "G2", "kind": "failed_command", "where": "manuscript-prose-edit command 3 (exit 1)",
                "evidence": "uv run --script <data>/secret-project/skills/guard.py before.md after.md"},
               {"id": "G3", "kind": "helper_script", "where": "manuscript-figures/work/renumber.py",
                "evidence": "132 lines in the run folder"},
               {"id": "G4", "kind": "log_line", "where": "notes.md:12", "evidence": "Foo drives growth in 412 mice"}]
    (tmp_path / "signals.json").write_text(json.dumps({"run": {"version": "0.99.0"}, "signals": signals}),
                                           encoding="utf-8")
    data = {"summary": "A run.", "defects": [
        {"id": "R1", "kind": "false-alarm", "cost": "time", "owner": "manuscript-deslop", "what": "A false count.",
         "fix": "Count less.", "evidence": ["G1", "G2", "G3", {"signal": "G4", "say": "the agent noted a busy run"}]}]}
    (tmp_path / "retro.yaml").write_text(yaml.safe_dump(data), encoding="utf-8")
    assert retro.problems_of(data, signals, ROOT) == []
    out = tmp_path / "issue.md"
    result = runner.invoke(retro.app, ["issue", str(tmp_path / "retro.yaml"), "--signals", str(tmp_path / "signals.json"),
                                       "--out", str(out), "--root", str(ROOT)])
    assert result.exit_code == 0, result.output
    text = out.read_text(encoding="utf-8")
    assert "Foo" not in text and "secret-project" not in text and "412" not in text
    assert "manuscript-deslop: style_profile.py: a flag the stage dismissed" in text
    assert "a command that failed (guard.py)" in text and "132 lines in the run folder" in text
    assert "notes.md:12: the agent noted a busy run" in text


def test_scripts_a_claude_code_agent_wrote_through_the_shell_are_counted_with_their_length(tmp_path: Path):
    """RM19 R13: `cat > x.py <<EOF` in a Bash call is a helper script, as a Write is."""
    body = "\n".join(f"print({n})" for n in range(12))
    calls = [{"type": "tool_use", "id": "a", "name": "Bash",
              "input": {"command": f"cat > work/build_items.py <<'PY'\n{body}\nPY\nuv run python work/build_items.py"}},
             {"type": "tool_use", "id": "b", "name": "Write",
              "input": {"file_path": "work/fix1.py", "content": "a = 1\nb = 2\n"}},
             {"type": "tool_use", "id": "c", "name": "Bash", "input": {"command": "cat > work/build_items.py <<'PY'\nx\nPY"}}]
    transcript = tmp_path / "agent.jsonl"
    transcript.write_text(json.dumps({"type": "assistant", "message": {"content": calls}}) + "\n", encoding="utf-8")
    out = retro.Signals()
    retro.from_transcript(transcript, out)
    scripts = {s["evidence"] for s in out.items if s["kind"] == "helper_script"}
    assert scripts == {"the agent wrote build_items.py (12 lines)", "the agent wrote fix1.py (2 lines)"}


def test_any_plugin_file_may_own_a_defect_and_one_reason_may_set_several_signals_aside():
    """RM19 R39: a fault of the progress pane (under hooks/) had no owner, and every signal needed its own entry."""
    signals = [{"id": f"G{n}", "kind": "retried_workspace", "where": "x", "evidence": "y"} for n in (1, 2, 3)]
    data = {"defects": [{"id": "R1", "kind": "failed", "cost": "time", "owner": "hooks/progress/model.ts",
                         "what": "w", "fix": "f", "evidence": ["G1"]}],
            "not_defects": [{"signals": ["G2", "G3"], "why": "Attempts the skill asks for."}]}
    assert retro.problems_of(data, signals, ROOT) == []
    data["defects"][0]["owner"] = "../outside.py"
    assert any("owner" in p for p in retro.problems_of(data, signals, ROOT))
