# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "pyyaml>=6"]
# ///
"""Draw the plugin paper's figures and tables from its results files, never from numbers typed here.

    uv run --script docs/paper/figures/draw.py            # writes figure-1.png ... figure-5.png, table-1.md, table-2.md

Sources: docs/paper/measures.json (the plugin's size), docs/paper/findings.yaml (each number traced to its results
file by manuscript-write), docs/paper/benchmark/sound-points.md (each open-review run's score, on every referee point
and on the sound ones, written by sound_points.py) and the retracted papers' score.md tables.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import yaml  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
BENCH = PAPER / "benchmark"
WIDTH = 7.2  # inches: a two-column figure
DPI = 300
COLOURS = {"full": "#2a6f97", "partly": "#90c2e7", "missed": "#d9d9d9", "run-written": "#f4a259"}
plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans", "axes.spines.top": False,
                     "axes.spines.right": False})


def findings() -> dict[str, dict]:
    data = yaml.safe_load((PAPER / "findings.yaml").read_text(encoding="utf-8"))
    return {f["id"]: f for f in (data["findings"] if isinstance(data, dict) else data)}


def number(fid: str, key_part: str, index: int = 0) -> float:
    """The traced number of finding FID whose key holds KEY_PART (the INDEX-th such entry), as a float."""
    hits = [n for n in findings()[fid]["numbers"] if key_part in str(n.get("key", ""))]
    if len(hits) <= index:
        raise SystemExit(f"{fid} has no number whose key holds {key_part!r}")
    return float(str(hits[index]["value"]).replace(",", ""))


def row_numbers(fid: str, key_part: str) -> list[int]:
    """The cells of the table row a finding's key quotes, '(| Both | 104 | 12 | 14 | 75 | 3 |)'."""
    key = next(str(n["key"]) for n in findings()[fid]["numbers"] if key_part in str(n.get("key", "")))
    row = re.search(r"\|([^()]*)\|", key)
    return [int(c) for c in re.findall(r"\b\d+\b", row.group(1))] if row else []


def save(fig, name: str) -> None:
    fig.savefig(HERE / name, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {HERE / name}")


def stacked(ax, labels: list[str], rows: list[dict], keys=("full", "partly", "missed"), total_label=True,
            invert=True) -> None:
    for i, (label, row) in enumerate(zip(labels, rows)):
        left = 0
        total = sum(row.get(k, 0) for k in keys)
        for k in keys:
            v = row.get(k, 0)
            if not v:
                continue
            share = v / total
            ax.barh(i, share, left=left, color=COLOURS[k], edgecolor="white", height=0.7)
            if share > 0.06:
                ax.text(left + share / 2, i, str(v), ha="center", va="center", fontsize=7,
                        color="white" if k == "full" else "black")
            left += share
        if total_label:
            ax.text(1.01, i, f"{total}", va="center", fontsize=7, color="#555555")
    ax.set_yticks(range(len(labels)), labels)
    if invert:
        ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))


def legend(fig, keys=("full", "partly", "missed"), names=None) -> None:
    names = names or {"full": "raised in full", "partly": "raised in part", "missed": "missed",
                      "run-written": "on passages the run wrote"}
    handles = [plt.Rectangle((0, 0), 1, 1, color=COLOURS[k]) for k in keys]
    fig.legend(handles, [names[k] for k in keys], loc="lower center", ncol=len(keys), frameon=False,
               bbox_to_anchor=(0.5, 1.0))


# ---------- Figure 1: the skills ----------

GROUPS = [  # what each skill does, from the README's task table
    ("Write", ["manuscript-write"]),
    ("Check", ["manuscript-integrity-check", "manuscript-reference-check", "manuscript-reporting-check",
               "manuscript-figures", "manuscript-policy-fit"]),
    ("Review", ["manuscript-peer-review", "manuscript-story", "manuscript-other-models"]),
    ("Edit", ["manuscript-prose-edit", "manuscript-deslop", "manuscript-revision-marks", "manuscript-mark-people"]),
    ("Venue", ["manuscript-journal-select", "manuscript-journal-adapt"]),
    ("Deliver and answer", ["manuscript-dashboard", "manuscript-coauthors", "manuscript-reviewer-response"]),
]


def figure_1() -> None:
    m = json.loads((PAPER / "measures.json").read_text(encoding="utf-8"))
    names = set(m["skill_names"])
    grouped = {s for _, g in GROUPS for s in g}
    if grouped | {"manuscript-improve"} != names:
        raise SystemExit(f"measures.json's skills differ from the groups: {sorted(names ^ (grouped | {'manuscript-improve'}))}")
    fig, ax = plt.subplots(figsize=(WIDTH, 2.9))
    ax.axis("off")
    ax.set_xlim(0, len(GROUPS))
    ax.set_ylim(-0.4, 6.2)
    ax.add_patch(FancyBboxPatch((0.05, 5.35), len(GROUPS) - 0.1, 0.7, boxstyle="round,pad=0.02",
                                fc="#2a6f97", ec="none"))
    ax.text(len(GROUPS) / 2, 5.7, "manuscript-improve: runs the others as stages, draft to submission",
            ha="center", va="center", color="white", fontsize=8.5, weight="bold")
    for i, (title, skills) in enumerate(GROUPS):
        ax.text(i + 0.5, 4.75, title, ha="center", va="center", weight="bold", fontsize=7.5)
        for j, skill in enumerate(skills):
            y = 4.2 - j * 0.78
            ax.add_patch(FancyBboxPatch((i + 0.06, y - 0.3), 0.88, 0.6, boxstyle="round,pad=0.02",
                                        fc="#e8f1f8", ec="#90c2e7"))
            ax.text(i + 0.5, y, skill.replace("manuscript-", ""), ha="center", va="center", fontsize=6.3)
    ax.text(len(GROUPS) / 2, 0.15,
            f"{m['skills']} skills · {m['scripts']} scripts of {m['script_lines']:,} lines · "
            f"{m['reference_documents']} reference documents · {m['tests_collected']:,} tests in {m['test_files']} files, "
            f"run without a model (version {m['version']})", ha="center", va="center", fontsize=7.5, color="#333333")
    save(fig, "figure-1.png")


# ---------- Figure 2: a run's record ----------

def figure_2() -> None:
    edits = int(number("F49", "recorded edits"))
    fig, ax = plt.subplots(figsize=(WIDTH, 2.3))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    steps = [("Draft", "the authors' file,\nnever written\nover"),
             ("runs.py start", "a run folder\nwith the plugin's\nversion"),
             ("Stages", "each command,\nits output and\nexit code kept"),
             ("findings.json", "each finding\nquotes the paper;\nstage_check\nrefuses a quote\nit lacks"),
             ("Edits", "text before\nand after; guard.py\nflags a raised\nclaim or number"),
             ("revise.py", "the corrected\nversion, rebuilt\nfrom the edits")]
    w = 10 / len(steps)
    for i, (title, what) in enumerate(steps):
        x = i * w
        ax.add_patch(FancyBboxPatch((x + 0.08, 1.45), w - 0.16, 1.3, boxstyle="round,pad=0.02",
                                    fc="#e8f1f8", ec="#2a6f97"))
        ax.text(x + w / 2, 2.5, title, ha="center", va="center", weight="bold", fontsize=8)
        ax.text(x + w / 2, 1.9, what, ha="center", va="center", fontsize=6)
        if i:
            ax.annotate("", xy=(x + 0.08, 2.1), xytext=(x - 0.08, 2.1),
                        arrowprops={"arrowstyle": "->", "color": "#2a6f97"})
    ax.text(5, 0.85, f"Replayed from its record: all {edits} recorded edits of Paper 1's v0.6 run applied again, and "
                     "the corrected version rebuilt byte for byte as handed over.", ha="center", fontsize=7.5)
    ax.text(5, 0.4, "runs.py validate --final checks that every stage's record is complete.", ha="center",
            fontsize=7.5, color="#555555")
    save(fig, "figure-2.png")


# ---------- Figure 3: one draft, against what people raised ----------

def figure_3() -> None:
    reviewer = row_numbers("F22", "reviewer comments")  # items, matched, partly, missed
    both = row_numbers("F40", "judged / caught")         # judged, full, partly, missed, run-written
    rows = [
        {"full": int(number("F20", "in full")), "partly": int(number("F20", "in part")),
         "missed": int(number("F20", "not caught"))},
        {"full": reviewer[1], "partly": reviewer[2], "missed": reviewer[3]},
        {"full": both[1], "partly": both[2], "missed": both[3], "run-written": both[4]},
    ]
    labels = ["v0.3: every problem\npeople raised later", "v0.3: the human\nreviewer's comments",
              "v0.7: co-authors' comments\nafter a full run"]
    fig, ax = plt.subplots(figsize=(WIDTH, 2.0))
    stacked(ax, labels, rows, keys=("full", "partly", "missed", "run-written"))
    ax.set_xlabel("share of the items (count at the right)")
    legend(fig, keys=("full", "partly", "missed", "run-written"))
    save(fig, "figure-3.png")


# ---------- Figure 4: open peer review ----------

OPEN_REVIEW = [  # (label, score file, run column as sound-points.md names it)
    ("A1 worm males, Opus (stopped)", "A1/score.md", "Run"),
    ("A1 worm males, Fable", "A1-fable/score.md", "Fable run"),
    ("A3 3D segmentation, Claude", "A3/score.md", "Run"),
    ("A3 3D segmentation, Codex 0.86.0", "A3-086/score.md", "0.86.0 (this run)"),
    ("A3 3D segmentation, Codex 0.88.0", "A3-088/score.md", "0.88.0 (this run)"),
    ("A4 plasma cfRNA, Claude", "A4/score.md", "Run"),
    ("A4 plasma cfRNA, Codex 0.88.0", "A4-088/score.md", "0.88.0 (this run)"),
    ("A5 tumour database, Claude", "A5/score.md", "Run"),
]


def sound_rows() -> dict[tuple[str, str], tuple[dict, dict]]:
    out = {}
    for line in (BENCH / "sound-points.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0].endswith("score.md"):
            parse = lambda c: dict(zip(("full", "partly", "missed"), (int(x) for x in c.split("/"))))  # noqa: E731
            out[(cells[0], cells[1])] = (parse(cells[2]), parse(cells[3]))
    return out


def figure_4() -> None:
    rows = sound_rows()
    picked = [(label, rows[(score, run)]) for label, score, run in OPEN_REVIEW]
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 3.0), sharey=True)
    for ax, k, title in ((axes[0], 0, "Every referee point"), (axes[1], 1, "Sound referee points only")):
        stacked(ax, [p[0] for p in picked], [p[1][k] for p in picked], invert=k == 0)  # the axes are shared
        ax.set_title(title, fontsize=8.5)
    legend(fig)
    fig.tight_layout()
    save(fig, "figure-4.png")


# ---------- Figure 5: retracted papers ----------

RETRACTED = [("B1 language test (statistics)", "B1/score.md"), ("B21 (ethics and consent)", "B21-codex/score.md"),
             ("B22 case report, Codex (consent)", "B22-codex/score.md"),
             ("B22 case report, Fable (consent)", "B22-fable/score.md"),
             ("B23 (ethics approval)", "B23-codex/score.md")]


def first_table_outcomes(path: Path) -> dict:
    """full / partly / missed counted over the first table's Run column (the reasons the notice gives)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("|"))
    header = [c.strip().lower() for c in lines[start].strip("|").split("|")]
    cols = [i for i, h in enumerate(header) if re.search(r"\brun\b", h)]  # "Run", "Fable run": the first is this run's
    tally = dict.fromkeys(("full", "partly", "missed"), 0)
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        cells = [c.strip().lower() for c in line.strip().strip("|").split("|")]
        for c in cols[:1]:
            m = re.match(r"\**(full|partly|missed)", cells[c]) if c < len(cells) else None
            if m:
                tally[m.group(1)] += 1
    return tally


def figure_5() -> None:
    rows = [first_table_outcomes(BENCH / path) for _, path in RETRACTED]
    fig, ax = plt.subplots(figsize=(WIDTH, 2.0))
    stacked(ax, [label for label, _ in RETRACTED], rows)
    ax.set_xlabel("share of the reasons the retraction notice gives (count at the right)")
    legend(fig)
    save(fig, "figure-5.png")


# ---------- Tables ----------

def table_1() -> None:
    f = findings()
    rows = [("Evaluation numbers not reproduced", "Paper 2's evaluation table", f["F10"]["statement"]),
            ("Stale journal facts", "Paper 2's submission strategy", f["F13"]["statement"]),
            ("Detail in the wrong section", "Paper 1 v0.6", f["F58"]["statement"]),
            ("The section-roles check on a seeded case", "an evaluation case", f["F59"]["statement"])]
    out = ["**Table 1. What the checks found on the maintainers' own drafts.**", "",
           "| Problem | Where | What the check found |", "|---|---|---|"]
    out += [f"| {a} | {b} | {' '.join(c.split())} |" for a, b, c in rows]
    (HERE / "table-1.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {HERE / 'table-1.md'}")


def table_2() -> None:
    claude_raised, codex_raised = int(number("F26", "Claude referees")), int(number("F26", "Codex referees"))
    distinct, shared = int(number("F26", "distinct problems")), int(number("F26", "shared"))
    codex_major, codex_all, codex_kept = (int(number("F27", "Codex severity", i)) for i in range(3))
    claude_major, claude_all, claude_kept = (int(number("F27", "Claude severity", i)) for i in range(3))
    out = ["**Table 2. One referee panel run on two model families (Paper 1 v0.5).**", "",
           "| | Claude referees | Codex referees |", "|---|---|---|",
           f"| Concerns raised | {claude_all} | {codex_all} |",
           f"| Called major | {claude_major} | {codex_major} |",
           f"| Major after adjudication | {claude_kept} | {codex_kept} |",
           f"| Distinct problems raised (of {distinct}; {shared} by both) | {claude_raised} | {codex_raised} |"]
    (HERE / "table-2.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {HERE / 'table-2.md'}")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    for draw in (figure_1, figure_2, figure_3, figure_4, figure_5, table_1, table_2):
        draw()
