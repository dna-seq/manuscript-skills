# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""A second judge's scores of the benchmark runs, made blind, against the first judge's.

    uv run --script second_judge.py packets DIR --reviews REVIEWS_DIR
    uv run --script second_judge.py score [--out second-judge.md]
    uv run --script second_judge.py score --judge codex

`packets` writes one folder per paper under DIR: the paper, its public reviews (REVIEWS_DIR/<PAPER>.md, from
epp_to_md.py), the referee points of `<PAPER>/score.md` (id and short text, no score), and each run's findings as
`report-<letter>.yaml` (the summary, passage, detail and action of every final finding, numbered anew) and
`report-<letter>.md` (its stage reports, the referees' own prose among them), with the finding codes and the names of
models and versions taken out. Both are given because the first judge counted a point made in either. Which letter is which run is drawn from a seed per paper and written to
`second-judge/key.yaml`, never into a folder. The judge fills `verdicts.yaml`.

`score` reads `second-judge/<PAPER>.yaml` (the filled verdicts) and the first judge's own table of each run, and gives
both counts and their agreement: the share of points given the same verdict, and Cohen's kappa with linear weights.
`--judge codex` reads `second-judge/codex/<PAPER>.yaml`, the same packets judged by another model family, and adds how
far the two blind judges agree with each other.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import shutil
import sys
from pathlib import Path

import yaml

from sound_points import HERE, OUTCOMES, count, item_id, judgements, table

PAPERS = {"A1": ["A1", "A1-fable"], "A3": ["A3", "A3-codex", "A3-codex-4", "A3-086", "A3-088"],
          "A4": ["A4", "A4-086", "A4-088"], "A5": ["A5"]}
KEPT = HERE / "second-judge"
CODE = r"(?:PR|IC|RF|RP|AM|JS|JA|PE|DS|ST|FG|MP|SK|SKX|EV|CH|FP|SW|RE|CN|DF)X?-\d+[a-z]?"
CODES = re.compile(rf"\s*\((?:see )?{CODE}(?:\s*(?:,|;|and|to)\s*{CODE})*\)|\b{CODE}\b")
NAMES = re.compile(r"\b(?:Claude(?: Code)?|Codex(?: CLI)?|Opus(?: [\d.]+)?|Fable(?: [\d.]+)?|gpt-[\w.-]+|0\.\d\d\.\d)\b")
BRIEF = """You are judging how well automated reviews of one paper anticipated its real referees.

Your folder holds `paper.md` (the paper), `reviews.md` (the public reviews), `points.yaml` (the referees' points, each
an id and a short text; read the reviews for the point's full meaning) and {n} automated reviews, `report-*.yaml`, each
a list of numbered findings, each with `report-*.md`, the same review's reports in prose. The reviews were made without sight of the referees. You are not told how they were made;
do not guess. Judge each report on its own, never against another.

For each report and each point give one verdict:
- full: some finding, or a passage of the prose, raises the same point: a reader who acts on it would answer the referee.
- partly: a related point, or a part of it, that would leave the referee's point partly unanswered.
- missed: neither raises it. A finding or passage on the same passage or topic with a different concern is missed.

Read every finding of a report and its whole prose before you judge it. Give the numbers of the findings the verdict
rests on, and "prose" in that list when it rests on the prose (an empty list for missed), and a reason in one sentence. When two verdicts seem equally fair, take the lower one.

Fill `verdicts.yaml` in this folder: it already lists every report and point. Change nothing else, use no network, and
read nothing outside this folder.
"""


def run_folder(run: Path) -> Path:
    return next(p for p in sorted((run / "reviews").iterdir()) if (p / "run.json").is_file())


def last(stage: Path, stem: str, suffix: str) -> Path | None:
    """The newest attempt: stage-report.2.md over stage-report.md."""
    files = {int(m.group(1) or 1): p for p in stage.glob(f"{stem}*{suffix}")
             if (m := re.fullmatch(rf"{re.escape(stem)}(?:\.(\d+))?{re.escape(suffix)}", p.name))}
    return files[max(files)] if files else None


def stages(folder: Path) -> list[Path]:
    return sorted(p for p in folder.iterdir() if p.is_dir() and p.name != "manuscript-dashboard")


def prose(run: Path) -> str:
    texts = [p.read_text(encoding="utf-8") for s in stages(run_folder(run)) if (p := last(s, "stage-report", ".md"))]
    return NAMES.sub("[name]", CODES.sub("", "\n\n".join(texts))) or "(This review has no reports in prose.)\n"


def final_findings(run: Path) -> list[dict]:
    """Every stage's last findings.json; a run stopped before its stages closed has its referees' own files."""
    folder = run_folder(run)
    found: list[dict] = []
    for stage in stages(folder):
        if path := last(stage, "findings", ".json"):
            found += json.loads(path.read_text(encoding="utf-8"))["findings"]
    if not found:
        for path in sorted(folder.glob("manuscript-peer-review/seats/*/findings.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            found += data["findings"] if isinstance(data, dict) else data
    return found


def plain(finding: dict) -> dict:
    keep = {"summary": finding.get("summary") or finding.get("concern"), "passage": finding.get("quote"),
            "detail": finding.get("detail") or finding.get("why"),
            "action": finding.get("action") or finding.get("change_my_mind")}
    return {k: re.sub(r"\s+", " ", CODES.sub("", str(v))).strip() for k, v in keep.items() if v}


def packets(into: Path, reviews: Path) -> int:
    KEPT.mkdir(exist_ok=True)
    key = {}
    for paper, runs in PAPERS.items():
        folder = into / paper
        folder.mkdir(parents=True)
        shutil.copy(HERE / paper / "paper.md", folder / "paper.md")
        shutil.copy(reviews / f"{paper}.md", folder / "reviews.md")
        points = {item_id(r[0]): r[1] for r in table(HERE / paper / "score.md")[1]}
        (folder / "points.yaml").write_text(yaml.safe_dump(points, allow_unicode=True, sort_keys=False), "utf-8")
        drawn = runs[:]
        random.Random(f"second judge {paper}").shuffle(drawn)
        blank = {}
        for letter, run in zip("ABCDE", drawn):
            found = [plain(f) for f in final_findings(HERE / run)]
            (folder / f"report-{letter}.yaml").write_text(
                yaml.safe_dump({i: f for i, f in enumerate(found, 1)}, allow_unicode=True, sort_keys=False,
                               width=1000), "utf-8")
            (folder / f"report-{letter}.md").write_text(prose(HERE / run), "utf-8")
            blank[letter] = {p: {"verdict": "", "findings": [], "reason": ""} for p in points}
            key[f"{paper}/{letter}"] = {"run": run, "findings": len(found)}
        (folder / "verdicts.yaml").write_text(yaml.safe_dump(blank, sort_keys=False), "utf-8")
        (into / f"{paper}.brief.md").write_text(BRIEF.format(n=len(drawn)), "utf-8")
    (KEPT / "key.yaml").write_text(yaml.safe_dump(key, sort_keys=False), "utf-8")
    for name, value in key.items():
        print(name.split("/")[0], value["findings"], "findings")
    return 0


NOTES = {"": """The judge was a fresh Claude Opus 5.6 session per paper (2026-12-25), with no network and nothing but its folder. It is
not of another model family: Codex, the first choice, had no credits. The first judge, the lead agent, was Claude too.

It was run twice. The first packets held the findings only and gave the same verdict on 122 of 206 points (59 %), with
73 raised in full and 138 in full or in part (`second-judge/findings-only/`). Those scores showed that the first judge
had also counted points made only in the reports' prose, so the packets were built again with the prose, and the table
above is that second run. The two runs of the judge read the same findings, so they are not independent.

The brief tells the judge to take the lower of two equally fair verdicts; the first judge had no such rule, which can
account for part of the difference. A report's length and headings may still tell a careful reader that two reports
came from different versions; the judge was told not to guess.""",
         "codex": """The judge was a fresh Codex session per paper (gpt-6.2-sol, high reasoning effort, 2026-12-27), of another model family
than the first judge and the first blind judge, both Claude. It was given the same packets as the Claude judge's second
run and the same brief, so it too was told to take the lower of two equally fair verdicts. Its sandbox let it write only
in its folder and gave its commands no network; its event log shows no command that read a file outside that folder.
Six of the eleven runs were made in Codex, its own family (A3-codex, A3-codex-4, A3-086, A3-088, A4-086, A4-088), and
the packets did not say which. On those six the Codex judge counts 75 points as raised in full or in part and the Claude
judge 72; on the five runs made in Claude, 70 and 72. In full it is the lower of the two on both groups: 19 against 26,
and 39 against 49. Neither judge clearly favours its own family.

The two blind judges were given the same points, split by the first judge, and neither saw the other's verdicts."""}


def kappa(pairs: list[tuple[str, str]]) -> float:
    n, at = len(pairs), {o: i for i, o in enumerate(OUTCOMES)}
    observed = sum(abs(at[a] - at[b]) for a, b in pairs) / n
    expected = sum(abs(at[a] - at[b]) for a, _ in pairs for _, b in pairs) / n ** 2
    return 1 - observed / expected if expected else 1.0


def first_judge(run: str) -> dict[str, str]:
    """The run's own table; its first run column is the run itself."""
    return dict(count(HERE / run / "score.md")[0]["cells"])


def verdict(cell: dict | None) -> str | None:
    return (cell or {}).get("verdict")


def score(out: Path, judge: str = "") -> int:
    kept = KEPT / judge
    between: list[tuple[str, str]] = []
    key = yaml.safe_load((KEPT / "key.yaml").read_text(encoding="utf-8"))
    rows, every, sound, problems = [], [], [], []
    for name, value in key.items():
        paper, letter = name.split("/")
        verdicts = yaml.safe_load((kept / f"{paper}.yaml").read_text(encoding="utf-8"))[letter]
        claude = yaml.safe_load((KEPT / f"{paper}.yaml").read_text(encoding="utf-8"))[letter]
        first, judged = first_judge(value["run"]), judgements(paper)
        pairs = []
        for point, was in first.items():
            now = (verdicts.get(point) or {}).get("verdict")
            if was not in OUTCOMES or now not in OUTCOMES:
                problems.append(f"{name} {point}: first {was!r}, second {now!r}")
                continue
            cited = verdicts[point].get("findings") or []
            if (now == "missed") == bool(cited) or any(
                    c != "prose" and not 1 <= int(c) <= value["findings"] for c in cited):
                problems.append(f"{name} {point}: {now} on findings {cited}")
            pairs.append((was, now))
            if judge:
                between.append((verdict(claude.get(point)), now))
            if (judged.get(point) or {}).get("judgement") == "sound":
                sound.append((was, now))
        every += pairs
        tally = [" / ".join(str(sum(p[side] == o for p in pairs)) for o in OUTCOMES) for side in (0, 1)]
        rows.append((value["run"], tally[0], tally[1], sum(a == b for a, b in pairs), len(pairs)))
    at = {o: i for i, o in enumerate(OUTCOMES)}
    lines = [f"# {'A blind judge of another model family' if judge else 'A second, blind judge of the benchmark scores'}", "",
             "Full / partly / missed per run. Written by `second_judge.py`; the packets, the brief and which report was "
             "which run are described there and in `second-judge/`.", "",
             "| Run | First judge | Second judge | Same verdict |", "|---|---|---|---|"]
    lines += [f"| {r} | {a} | {b} | {same} of {n} |" for r, a, b, same, n in rows]
    lines.append("")
    for label, pairs in (("All points", every), ("Sound points", sound)):
        same = sum(a == b for a, b in pairs)
        lower = sum(at[b] > at[a] for a, b in pairs)
        lines.append(f"- {label}: the same verdict on {same} of {len(pairs)} ({100 * same / len(pairs):.0f} %), the "
                     f"second judge lower on {lower} and higher on {len(pairs) - same - lower}; weighted kappa "
                     f"{kappa(pairs):.2f}. Raised in full or in part: {sum(a != 'missed' for a, _ in pairs)} by the "
                     f"first judge, {sum(b != 'missed' for _, b in pairs)} by the second; in full: "
                     f"{sum(a == 'full' for a, _ in pairs)} and {sum(b == 'full' for _, b in pairs)}.")
    if judge:
        same = sum(a == b for a, b in between)
        lower = sum(at[b] > at[a] for a, b in between)
        lines.append(f"- The two blind judges, Claude and {judge.capitalize()}: the same verdict on {same} of "
                     f"{len(between)} ({100 * same / len(between):.0f} %), {judge.capitalize()} lower on {lower} and "
                     f"higher on {len(between) - same - lower}; weighted kappa {kappa(between):.2f}.")
    lines += ["", NOTES[judge]]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines + [""] + [f"PROBLEM {p}" for p in problems]))
    return 1 if problems else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("packets")
    p.add_argument("into", type=Path)
    p.add_argument("--reviews", type=Path, required=True)
    s = commands.add_parser("score")
    s.add_argument("--out", type=Path, help="default: second-judge.md, or second-judge-JUDGE.md")
    s.add_argument("--judge", default="", choices=[n for n in NOTES if n], help="another judge's verdicts")
    args = parser.parse_args()
    return packets(args.into, args.reviews) if args.command == "packets" else score(
        args.out or HERE / f"second-judge{'-' * bool(args.judge)}{args.judge}.md", args.judge)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    raise SystemExit(main())
