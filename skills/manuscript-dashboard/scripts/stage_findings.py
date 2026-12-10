# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""A stage's findings written once: its report's list of findings and its findings.json from one items file.

    uv run --script stage_findings.py ITEMS.yaml [MORE.yaml ...] --run RUN --skill SKILL --paper PAPER.md \\
        [--head HEAD.md] [--tail TAIL.md] [--heading "## Part 2: what to fix, in order"]

Write a long list as several files of about ten findings each (items-1.yaml, items-2.yaml, ...): one file written
in a single tool call can run past what an agent may write at once. The files are read in order and joined: their
findings, dismissed and not_checked lists one after another, and the first file's intro.

The stage-findings contract (../references/stage-findings.md) asks for every finding twice, in the report's prose
and in findings.json, with each record's evidence quoted verbatim from that prose. Here the stage writes
ITEMS.yaml once, so no coordinator writes a generator of its own to keep the two in step:

    intro: "One paragraph under the heading (optional)."
    findings:
      - id: PR-1                        # the stage's prefix
        summary: "The problem, at most fifteen words."
        detail: "What is wrong and why it matters."
        action: "The smallest change that fixes it."
        quote: "verbatim from the manuscript"      # or null with looked_in
        category: Claims and evidence
        section: Results
        severity: major                  # blocker | major | minor | info | unknown
        stage: now                       # now | writing | journal | final
        confidence: confirmed            # default
        decision: true
        options: ["one instruction", "another"]
        merges: [EV-1, SK-9]             # peer review: the referee concerns it joins, appended to detail
        owner: manuscript-integrity-check  # handed to another stage: listed under "Also found, belongs to other checks"
    dismissed: [{summary: ..., why: ...}]
    not_checked: [{check: ..., why: ..., leaves_open: ...}]
    changes: []                          # proposals, as the contract writes them

It writes RUN/SKILL/stage-report.md (HEAD, the heading, the findings by stage: the science and the evidence, then
the writing, then what waits on the journal, then those another check takes, then what waits until submission; what
was set aside and what was not checked; TAIL) and RUN/SKILL/findings.json, each record's evidence the report's line that
states it. When either file exists the next attempt is written (stage-report.2.md with findings.2.json), never over
a registered file. Before writing it refuses an id without the stage's prefix or twice, a quote not in the
manuscript (revision marks stripped), options on no decision, a stage or severity outside the scale.

Exit codes: 0 written; 1 refused (each problem printed); 2 usage error.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import yaml

STAGE_CHECK = Path(__file__).resolve().parent / "stage_check.py"
STAGES = {"now": "Fix now: the science and the evidence", "writing": "Then the writing",
          "journal": "Once you have chosen the journal", "final": "Before submission, once the code is final"}
SEVERITY = {"blocker": "Blocker", "major": "Major", "minor": "Minor", "info": "Optional", "unknown": "Could not be checked"}
RECORD_FIELDS = ("id", "category", "section", "quote", "looked_in", "summary", "detail", "action", "severity", "stage",
                 "confidence", "decision", "options", "owner")


def stage_check() -> Any:
    spec = importlib.util.spec_from_file_location("stage_findings_check", STAGE_CHECK)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["stage_findings_check"] = module
    spec.loader.exec_module(module)
    return module


def problems_of(items: dict[str, Any], skill: str, paper_text: str) -> list[str]:
    check = stage_check()
    prefix = check.PREFIX.get(skill)
    out: list[str] = []
    if prefix is None:
        return [f"{skill} writes no findings, or is no skill of the plugin."]
    findings = items.get("findings")
    if not isinstance(findings, list):
        return ["The items file needs a `findings` list (an empty list is valid)."]
    seen: set[str] = set()
    for n, f in enumerate(findings, 1):
        if not isinstance(f, dict):
            out.append(f"finding {n} is not a mapping")
            continue
        fid = str(f.get("id") or "")
        where = f"finding {fid or n}"
        if not fid.startswith(f"{prefix}-"):
            out.append(f"{where}: its id needs the prefix {prefix}-")
        if fid in seen:
            out.append(f"{where}: the id is used twice")
        seen.add(fid)
        for field in ("summary", "detail", "action"):
            if not str(f.get(field) or "").strip():
                out.append(f"{where}: no {field}")
        if f.get("severity") not in SEVERITY:
            out.append(f"{where}: severity is one of {', '.join(SEVERITY)}")
        if f.get("stage", "now") not in STAGES:
            out.append(f"{where}: stage is one of {', '.join(STAGES)}")
        quote = f.get("quote")
        if quote is None:
            if not f.get("looked_in"):
                out.append(f"{where}: an absence (quote: null) says in looked_in where the stage searched")
        elif " ".join(str(quote).split()) not in " ".join(paper_text.split()):
            out.append(f"{where}: the quote is not in the manuscript: “{str(quote)[:80]}”")
        if f.get("options") and not f.get("decision"):
            out.append(f"{where}: options belong only to a decision (decision: true)")
        if f.get("options") is not None and (not isinstance(f["options"], list) or not 2 <= len(f["options"]) <= 6):
            out.append(f"{where}: options are two to six alternatives")
    return out


def _detail(f: dict[str, Any]) -> str:
    detail = str(f.get("detail") or "").strip()
    merges = [str(m) for m in f.get("merges") or []]
    return f"{detail} ({', '.join(merges)})" if merges else detail


def _line(f: dict[str, Any], bullet: str) -> list[str]:
    text = f"{bullet} **{f['summary'].strip()}** ({SEVERITY[f['severity']]}) {_detail(f)} {str(f['action']).strip()}"
    if f.get("owner"):
        text += f" ({f['owner']} takes it.)"
    if f.get("decision"):
        text += " This choice is yours."
    lines = [text]
    for k, option in enumerate(f.get("options") or [], 1):
        lines.append(f"   {k}. {option}")
    return lines


def report(items: dict[str, Any], head: str, tail: str, heading: str) -> str:
    findings = items.get("findings") or []
    own = [f for f in findings if not f.get("owner")]
    out = [head.rstrip(), ""] if head.strip() else []
    out += [heading, ""]
    if items.get("intro"):
        out += [str(items["intro"]).strip(), ""]
    if not findings:
        out += ["Nothing found that needs a change.", ""]
    n = 0
    others = [f for f in findings if f.get("owner")]
    # The order of the author priorities and of the peer review's Part 2: the end stage after the other checks.
    for stage in ("now", "writing", "journal", "others", "final"):
        if stage == "others":
            if others:
                out += ["### Also found, belongs to other checks", ""]
                for f in others:
                    out += _line(f, "-")
                out.append("")
            continue
        group = [f for f in own if f.get("stage", "now") == stage]
        if not group:
            continue
        out += [f"### {STAGES[stage]}", ""]
        for f in group:
            n += 1
            out += _line(f, f"{n}.")
        out.append("")
    if items.get("dismissed"):
        out += ["### Looked at and set aside", ""]
        out += [f"- {d['summary']}: {d.get('why', '')}".rstrip(": ") for d in items["dismissed"]]
        out.append("")
    if items.get("not_checked"):
        out += ["### Not checked", ""]
        for c in items["not_checked"]:
            leaves = f" It leaves open: {c['leaves_open']}" if c.get("leaves_open") else ""
            why = str(c["why"]).rstrip()
            out.append(f"- {c['check']}: {why}{'' if why.endswith(('.', '!', '?')) else '.'}{leaves}")
        out.append("")
    if tail.strip():
        out += [tail.strip(), ""]
    return "\n".join(out).rstrip("\n") + "\n"


def records(items: dict[str, Any], skill: str, report_name: str) -> dict[str, Any]:
    doc: dict[str, Any] = {"skill": skill, "findings": []}
    for f in items.get("findings") or []:
        record = {k: f[k] for k in RECORD_FIELDS if f.get(k) is not None}
        record.setdefault("quote", None)
        record.setdefault("stage", "now")
        record.setdefault("confidence", "confirmed")
        record.setdefault("decision", False)
        record["detail"] = _detail(f)
        record["evidence"] = [{"path": report_name, "quote": f["summary"].strip()}, *(f.get("evidence") or [])]
        doc["findings"].append(record)
    for key in ("changes", "dismissed", "not_checked", "answers"):
        if items.get(key) is not None:
            doc[key] = items[key]
    doc.setdefault("changes", [])
    return doc


def free_attempt(folder: Path) -> str:
    """'' for the first attempt, '.2', '.3' ... while either file of that attempt exists."""
    n = 1
    while True:
        suffix = "" if n == 1 else f".{n}"
        if not (folder / f"stage-report{suffix}.md").exists() and not (folder / f"findings{suffix}.json").exists():
            return suffix
        n += 1


def joined(parts: list[dict]) -> dict:
    """Several items files as one: the lists one after another, the first intro given."""
    out: dict = {}
    for part in parts:
        for key, value in part.items():
            if isinstance(value, list):
                out.setdefault(key, []).extend(value)
            else:
                out.setdefault(key, value)
    return out


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):  # UTF-8 on every platform, a Windows console included
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("items", type=Path, nargs="+")
    ap.add_argument("--run", type=Path, required=True)
    ap.add_argument("--skill", required=True)
    ap.add_argument("--paper", type=Path, required=True, help="The manuscript the quotes come from")
    ap.add_argument("--head", type=Path, help="The report's text before the findings")
    ap.add_argument("--tail", type=Path, help="The report's text after them")
    ap.add_argument("--heading", default="## What to fix, in order")
    args = ap.parse_args(argv)
    try:
        items = joined([yaml.safe_load(path.read_text(encoding="utf-8")) or {} for path in args.items])
        paper = args.paper.read_text(encoding="utf-8")
        head = args.head.read_text(encoding="utf-8") if args.head else ""
        tail = args.tail.read_text(encoding="utf-8") if args.tail else ""
    except (OSError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 2
    paper = stage_check().clean(paper, args.paper)
    if found := problems_of(items, args.skill, paper):
        print("\n".join(found))
        return 1
    folder = args.run / args.skill
    folder.mkdir(parents=True, exist_ok=True)
    suffix = free_attempt(folder)
    report_path, findings_path = folder / f"stage-report{suffix}.md", folder / f"findings{suffix}.json"
    report_path.write_text(report(items, head, tail, args.heading), encoding="utf-8")
    doc = records(items, args.skill, report_path.name)
    findings_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"report": str(report_path), "findings": str(findings_path), "records": len(doc["findings"]),
                      "check": f"uv run --script {STAGE_CHECK} {args.run} --skill {args.skill} --file {findings_path}"},
                     indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
