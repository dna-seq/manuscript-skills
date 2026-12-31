# /// script
# requires-python = ">=3.11"
# ///
"""The tokens of the agent that led each benchmark run, from its client's own log; writes lead-usage.json beside it.

    uv run --script lead_usage.py --codex A3-088=EVENTS.jsonl --claude A4=TRANSCRIPT.jsonl

Codex: the usage of the last `turn.completed` in the events of `codex exec --json`, which covers the whole session.
Claude Code: each message of the agent's transcript counted once (one message is logged on several lines), up to its
hand-back, and the same for every helper agent it started, found by the parent its meta file names. Input counts what
was read from and written to the cache, as Codex counts it. The referees models.py started are sessions of their own
and are in neither. Runs already in lead-usage.json and not named again are kept.
"""
import argparse
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / "lead-usage.json"
FIELDS = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens")


def codex(path):
    turns = [json.loads(line)["usage"] for line in path.read_text(encoding="utf-8").splitlines()
             if '"type":"turn.completed"' in line]
    if not turns:
        sys.exit(f"{path}: no turn.completed event, so the session's use is unknown")
    last = turns[-1]
    return {"client": "codex", "agents": 1, "input_tokens": last["input_tokens"],
            "cached_input_tokens": last["cached_input_tokens"], "output_tokens": last["output_tokens"]}


def messages(path):
    """{message id: usage} of one transcript, up to and with the message that hands the work back."""
    found, handed_back = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        entry = json.loads(line)
        message = entry.get("message") or {}
        if entry.get("type") != "assistant" or not message.get("usage"):
            continue
        if handed_back and message["id"] != handed_back:
            break
        seen = found.setdefault(message["id"], dict.fromkeys(FIELDS, 0))
        for field in FIELDS:
            seen[field] = max(seen[field], message["usage"].get(field) or 0)
        if any(block.get("type") == "tool_use" and block.get("name") == "SubagentHandback"
               for block in message.get("content") or []):
            handed_back = message["id"]
    return found


def claude(path):
    parents = {}
    for meta in path.parent.glob("agent-*.meta.json"):
        parents[meta.name.removesuffix(".meta.json").removeprefix("agent-")] = json.loads(
            meta.read_text(encoding="utf-8")).get("parentAgentId")
    family = [path.stem.removeprefix("agent-")]
    for agent in family:
        family += [child for child, parent in parents.items() if parent == agent]
    used = [usage for agent in family for usage in messages(path.parent / f"agent-{agent}.jsonl").values()]
    total = {field: sum(usage[field] for usage in used) for field in FIELDS}
    return {"client": "claude", "agents": len(family),
            "input_tokens": total["input_tokens"] + total["cache_read_input_tokens"]
            + total["cache_creation_input_tokens"],
            "cached_input_tokens": total["cache_read_input_tokens"], "output_tokens": total["output_tokens"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--codex", action="append", default=[], metavar="RUN=EVENTS")
    parser.add_argument("--claude", action="append", default=[], metavar="RUN=TRANSCRIPT")
    args = parser.parse_args()
    leads = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    for read, given in ((codex, args.codex), (claude, args.claude)):
        for item in given:
            name, path = item.split("=", 1)
            leads[name] = read(Path(path))
    OUT.write_text(json.dumps(dict(sorted(leads.items())), indent=1) + "\n", encoding="utf-8")
    for name, lead in sorted(leads.items()):
        print(name, *lead.values())


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    main()
