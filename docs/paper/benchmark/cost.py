# /// script
# requires-python = ">=3.11"
# ///
"""The time and tokens of the benchmark runs, read from their records; writes cost.md beside it.

Time: each stage's start to finish in run.json, and the run's span from its first stage's start to its last stage's
finish; stages overlap, so their times do not add up to the span. Sessions: the referees, critics and readers that
models.py started (seat-run.json), failed ones included. Codex records their tokens, Claude their price in US dollars
at the API's rates.

Leading agent: the tokens of the agent that led the run, with the helper agents it started, from its client's own log
(exact counts in lead-usage.json, written by lead_usage.py). They are apart from the sessions' tokens. Nearly all of the input is the
same context read again from the cache at each step. No log gives a price for them.

`--also NAME=RUN` adds a run kept elsewhere, such as an improve run whose folder is not committed.
"""
import argparse
import json
import statistics
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent


def minutes(start, end):
    if not start or not end:
        return None
    return (datetime.fromisoformat(end) - datetime.fromisoformat(start)).total_seconds() / 60


def runs(also):
    found = [(p.relative_to(HERE).parts[0], p) for p in sorted(HERE.glob("*/reviews/*/run.json"))]
    found += [(name, Path(run) / "run.json") for name, run in (a.split("=", 1) for a in also)]
    for label, path in found:
        run = json.loads(path.read_text(encoding="utf-8"))
        stages = {}
        for name, stage in run["skills"].items():
            took = minutes(stage.get("started_at"), stage.get("finished_at"))
            if took is not None:
                stages[name] = (took, stage["started_at"], stage["finished_at"])
        seats = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(path.parent.rglob("seat-run.json"))]
        yield label, stages, seats


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--also", action="append", default=[], metavar="NAME=RUN")
    also = parser.parse_args().also
    leads = json.loads((HERE / "lead-usage.json").read_text(encoding="utf-8"))
    rows, by_stage = [], {}
    for name, stages, seats in runs(also):
        span = None
        if stages:
            span = minutes(min(s[1] for s in stages.values()), max(s[2] for s in stages.values()))
        for stage, (took, _, _) in stages.items():
            by_stage.setdefault(stage, []).append(took)
        used = [s["usage"] for s in seats if (s.get("usage") or {}).get("output_tokens")]
        price = sum((s.get("usage") or {}).get("total_cost_usd") or 0 for s in seats)
        rows.append((name, len(stages), span, len(seats),
                     sum(s.get("status") == "answered" for s in seats),
                     sum(u.get("input_tokens", 0) for u in used),
                     sum(u.get("cached_input_tokens", u.get("cache_read_input_tokens", 0)) for u in used),
                     sum(u["output_tokens"] for u in used), price))
    out = ["# Time and tokens of the benchmark runs", "", __doc__.split("\n\n", 1)[1].strip(), "",
           "| Run | Stages timed | Span, min | Sessions | Answered | Input tokens | of them cached | Output tokens | Claude sessions, USD |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r[0]} | {r[1]} | {'' if r[2] is None else round(r[2])} | {r[3]} | {r[4]} | "
                   + " | ".join(f"{n:,}" if n else "" for n in r[5:8]) + f" | {r[8]:.2f} |" if r[8] else
                   f"| {r[0]} | {r[1]} | {'' if r[2] is None else round(r[2])} | {r[3]} | {r[4]} | "
                   + " | ".join(f"{n:,}" if n else "" for n in r[5:8]) + " | |")
    out += ["", "| Run | Leading agent's client | Agents | Input tokens, million | of them cached, % | Output tokens, thousand |",
            "|---|---|---|---|---|---|"]
    for name, *_ in rows:
        lead = leads.get(name)
        out.append(f"| {name} | {lead['client']} | {lead['agents']} | {lead['input_tokens'] / 1e6:.1f} | "
                   f"{100 * lead['cached_input_tokens'] / lead['input_tokens']:.0f} | "
                   f"{lead['output_tokens'] / 1e3:.0f} |" if lead else
                   f"| {name} | not recorded | | | | |")
    out += ["", "| Stage | Runs | Median, min | Range, min |", "|---|---|---|---|"]
    for stage, took in sorted(by_stage.items()):
        out.append(f"| {stage} | {len(took)} | {statistics.median(took):.1f} | {min(took):.1f} to {max(took):.1f} |")
    (HERE / "cost.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    main()
