# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "pyyaml>=6"]
# ///
"""Draw the plugin paper's figures and tables from its results files, never from numbers typed here.

    uv run --script docs/paper/figures/draw.py   # figure-1 ... figure-4 (.png and .pdf), table-1.md ... table-3.md

Sources: docs/paper/measures.json (the plugin's size), docs/paper/findings.yaml (each number traced to its results
file by manuscript-write), docs/coauthor-gaps-2026-11.md (the co-authors' misses by the skill they point at),
docs/paper/benchmark/sound-points.md (each open-review run's score, on every referee point and on the sound ones,
written by sound_points.py) and the retracted papers' score.md tables. Figures 1, 2 and 4 print across the page
(178 mm), Figure 3 in one column (85 mm); each is saved as PNG and as PDF, whose text size can be measured.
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
PAGE = 178 / 25.4    # inches: a figure across the page
COLUMN = 85 / 25.4   # inches: a one-column figure
DPI = 300
SMALL = 6.5          # pt: the smallest text on any figure, as printed
COLOURS = {"full": "#2a6f97", "partly": "#90c2e7", "missed": "#d9d9d9", "run-written": "#f4a259"}
plt.rcParams.update({"font.size": 7, "font.family": "DejaVu Sans", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.labelsize": 7, "xtick.labelsize": SMALL,
                     "ytick.labelsize": SMALL, "legend.fontsize": SMALL, "pdf.fonttype": 42})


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
    """Save at the size drawn (no tight crop, which would change the printed size), as PNG and PDF."""
    for suffix in (".png", ".pdf"):
        fig.savefig(HERE / (name + suffix), dpi=DPI)
        print(f"wrote {HERE / (name + suffix)}")
    plt.close(fig)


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
            ax.barh(i, share, left=left, color=COLOURS[k], edgecolor="white" if k != "run-written" else "black",
                    hatch="////" if k == "run-written" else None, linewidth=0.5, height=0.7)
            if share > 0.045:
                ax.text(left + share / 2, i, str(v), ha="center", va="center", fontsize=SMALL,
                        color="white" if k == "full" else "black")
            left += share
        if total_label:
            ax.text(1.01, i, f"{total}", va="center", fontsize=SMALL, color="#555555")
    ax.set_yticks(range(len(labels)), labels)
    if invert:
        ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))


def legend(fig, keys=("full", "partly", "missed"), names=None, ncol=None) -> None:
    names = names or {"full": "raised in full", "partly": "raised in part", "missed": "missed",
                      "run-written": "on passages the run wrote"}
    handles = [plt.Rectangle((0, 0), 1, 1, fc=COLOURS[k], hatch="////" if k == "run-written" else None,
                             ec="black" if k == "run-written" else COLOURS[k], lw=0.5) for k in keys]
    fig.legend(handles, [names[k] for k in keys], loc="upper center", ncol=ncol or len(keys), frameon=False,
               bbox_to_anchor=(0.5, 1.0))


# ---------- Figure 1: the skills ----------

GROUPS = [  # what each skill does, from the README's task table
    ("Write", ["manuscript-write"]),
    ("Check", ["manuscript-integrity-check", "manuscript-reference-check", "manuscript-reporting-check",
               "manuscript-figures", "manuscript-policy-fit"]),
    ("Review", ["manuscript-peer-review", "manuscript-story", "manuscript-argument-map", "manuscript-other-models"]),
    ("Edit", ["manuscript-prose-edit", "manuscript-deslop", "manuscript-revision-marks", "manuscript-mark-people"]),
    ("Venue", ["manuscript-journal-select", "manuscript-journal-adapt"]),
    ("Deliver, answer", ["manuscript-dashboard", "manuscript-coauthors", "manuscript-reviewer-response"]),
    ("Maintain", ["manuscript-retro"]),
]


def box(ax, x, y, w, h, text, fc="#e8f1f8", ec="#90c2e7", size=SMALL, **kw) -> None:
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=0.6))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, **kw)


def figure_1() -> None:
    m = json.loads((PAPER / "measures.json").read_text(encoding="utf-8"))
    names = set(m["skill_names"])
    grouped = {s for _, g in GROUPS for s in g}
    if grouped | {"manuscript-improve"} != names:
        raise SystemExit(f"measures.json's skills differ from the groups: {sorted(names ^ (grouped | {'manuscript-improve'}))}")
    n = len(GROUPS)
    fig = plt.figure(figsize=(PAGE, 2.75))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.axis("off")
    ax.set_xlim(0, n)
    ax.set_ylim(-0.5, 6.2)
    ax.add_patch(FancyBboxPatch((0.05, 5.35), n - 0.1, 0.7, boxstyle="round,pad=0.02", fc="#2a6f97", ec="none"))
    box(ax, 0.15, 5.47, 0.8, 0.46, "improve", fc="white", ec="white", size=7, weight="bold", color="#2a6f97")
    ax.text(n / 2 + 0.45, 5.7, "runs the skills below as stages, from a draft to the submission", ha="center",
            va="center", color="white", fontsize=7.5, weight="bold")
    for i, (title, skills) in enumerate(GROUPS):
        ax.text(i + 0.5, 4.8, title, ha="center", va="center", weight="bold", fontsize=7)
        for j, skill in enumerate(skills):
            y = 4.2 - j * 0.78
            box(ax, i + 0.04, y - 0.3, 0.92, 0.6, skill.replace("manuscript-", ""))
    ax.text(n / 2, -0.05,
            f"{m['skills']} skills, {m['scripts']} scripts of {m['script_lines']:,} lines, "
            f"{m['reference_documents']} reference documents; {m['tests_collected']:,} tests in {m['test_files']} files, "
            f"none of which calls a model (version {m['version']})", ha="center", va="center", fontsize=SMALL,
            color="#333333")
    save(fig, "figure-1")


# ---------- Figure 2: a run's record ----------

def figure_2() -> None:
    edits = int(number("F49", "recorded edits"))
    fig = plt.figure(figsize=(PAGE, 2.2))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 3.2)
    files = [("draft.md", "the authors' file,\nnever overwritten"),
             ("run.json", "the run and the\nplugin's version"),
             ("stage logs", "each command, its\noutput, its exit code"),
             ("findings.json", "each finding quotes\nthe paper, checked"),
             ("edit list", "text before and after;\nraised claims flagged"),
             ("corrected\nversion", "rebuilt from the\ndraft and the edits")]
    writers = ["runs.py start", "each stage", "the stage's\nfindings", "edits\nrecorded", "revise.py"]
    w = 12 / len(files)
    for i, (name, what) in enumerate(files):
        x = i * w
        ax.add_patch(FancyBboxPatch((x + 0.05, 1.3), w - 0.4, 1.45, boxstyle="round,pad=0.02", fc="#e8f1f8",
                                    ec="#2a6f97", lw=0.8))
        ax.text(x + w / 2 - 0.15, 2.4, name, ha="center", va="center", weight="bold", fontsize=7)
        ax.text(x + w / 2 - 0.15, 1.75, what, ha="center", va="center", fontsize=SMALL)
        if i < len(writers):
            ax.annotate("", xy=(x + w + 0.05, 2.02), xytext=(x + w - 0.33, 2.02),
                        arrowprops={"arrowstyle": "-|>", "color": "#2a6f97", "lw": 0.9})
            ax.text(x + w - 0.14, 2.95, writers[i], ha="center", va="center", fontsize=SMALL, color="#2a6f97")
    # the replay: from the draft and the edit list back to the corrected version
    ax.annotate("", xy=(5 * w + w / 2 - 0.15, 1.3), xytext=(w / 2 - 0.15, 1.3),
                arrowprops={"arrowstyle": "-|>", "color": "#f4a259", "lw": 1.2,
                            "connectionstyle": "arc3,rad=0.18"})
    ax.annotate("", xy=(5 * w + w / 2 - 0.15, 1.3), xytext=(4 * w + w / 2 - 0.15, 1.3),
                arrowprops={"arrowstyle": "-|>", "color": "#f4a259", "lw": 1.2, "connectionstyle": "arc3,rad=0.5"})
    ax.text(6, 0.42, f"replay: the draft and all {edits} recorded edits of Paper 1's v0.6 run give the corrected "
                     "version again, byte for byte", ha="center", va="center", fontsize=7, color="#b5651d")
    ax.text(6, 0.1, "runs.py validate --final: every stage's record is complete", ha="center", va="center",
            fontsize=SMALL, color="#555555")
    save(fig, "figure-2")


# ---------- Figure 3: one draft, against what people raised ----------

MISSES = re.compile(r"^\d+\. \*\*manuscript-([a-z-]+)(?::[^(]*)? \((\d+)")


def misses_by_skill() -> list[tuple[str, int]]:
    """The co-authors' comments the run did not catch in full, by the skill they point at (the gap note's list)."""
    text = (PAPER.parent / "coauthor-gaps-2026-11.md").read_text(encoding="utf-8")
    return [(m.group(1), int(m.group(2))) for line in text.splitlines() if (m := MISSES.match(line))]


def figure_3() -> None:
    reviewer = row_numbers("F22", "reviewer comments")  # items, matched, partly, missed
    both = row_numbers("F40", "judged / caught")         # judged, full, partly, missed, run-written
    rows = [
        {"full": int(number("F20", "in full")), "partly": int(number("F20", "in part")),
         "missed": int(number("F20", "not caught"))},
        {"full": reviewer[1], "partly": reviewer[2], "missed": reviewer[3]},
        {"full": both[1], "partly": both[2], "missed": both[3], "run-written": both[4]},
    ]
    labels = ["v0.3, all problems", "  of which, the\n  human reviewer's", "v0.7, co-authors"]
    misses = misses_by_skill()
    not_full = both[2] + both[3] + both[4]  # in part, missed, on passages the run wrote
    pointed = sum(v for _, v in misses)
    misses = misses + [("no skill (wording, the authors' call)", not_full - pointed)]
    fig = plt.figure(figsize=(COLUMN, 4.3))
    top = fig.add_axes((0.36, 0.67, 0.56, 0.21))
    stacked(top, labels, rows, keys=("full", "partly", "missed", "run-written"))
    top.set_yticks([0, 1, 2.25], labels)
    for bar in top.patches:  # a wider gap before the later version
        if bar.get_y() > 1.5:
            bar.set_y(bar.get_y() + 0.25)
    for t in top.texts:
        if t.get_position()[1] > 1.5:
            t.set_y(t.get_position()[1] + 0.25)
    top.set_ylim(2.75, -0.5)
    top.set_xlabel("share of the items (count at the right)", fontsize=SMALL)
    top.set_title("a  What the run caught", loc="left", fontsize=7, weight="bold", x=-0.55)
    legend(fig, keys=("full", "partly", "missed", "run-written"), ncol=2)
    low = fig.add_axes((0.36, 0.1, 0.56, 0.4))
    names = [n.replace("-", " ") if "(" not in n else "no skill (wording,\nthe authors' call)" for n, _ in misses]
    low.barh(range(len(misses)), [v for _, v in misses], color=[COLOURS["missed"]] * (len(misses) - 1) + ["white"],
             edgecolor="#777777", lw=0.5, hatch=[None] * (len(misses) - 1) + ["...."])
    for i, (_, v) in enumerate(misses):
        low.text(v + 0.4, i, str(v), va="center", fontsize=SMALL)
    low.set_yticks(range(len(misses)), names)
    low.invert_yaxis()
    low.set_xlabel("co-authors' comments not caught in full", fontsize=SMALL)
    low.set_title(f"b  The skill each points at: {pointed} of the {not_full}", loc="left", fontsize=7,
                  weight="bold", x=-0.55)
    save(fig, "figure-3")


# ---------- Figure 4: open peer review ----------

OPEN_REVIEW = [  # (label, score file, run column as sound-points.md names it)
    ("A1 worm males, Opus (stopped)", "A1/score.md", "Run"),
    ("A1 worm males, Fable", "A1-fable/score.md", "Fable run"),
    ("A3 3D segmentation, Claude", "A3/score.md", "Run"),
    ("A3 3D segmentation, Codex, one agent", "A3-086/score.md", "Codex, one agent (`../A3-codex/`)"),
    ("A3 3D segmentation, Codex, own referees", "A3-086/score.md", "Codex-4 (`../A3-codex-4/`)"),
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
    fig = plt.figure(figsize=(PAGE, 3.0))
    axes = [fig.add_axes((0.3, 0.15, 0.31, 0.71)), fig.add_axes((0.66, 0.15, 0.31, 0.71))]
    for ax, k, title in ((axes[0], 0, "a  Every referee point"), (axes[1], 1, "b  Sound referee points only")):
        stacked(ax, [p[0] for p in picked], [p[1][k] for p in picked])
        ax.set_title(title, fontsize=7, loc="left", weight="bold")
        ax.set_xlabel("share of the points (count at the right)", fontsize=SMALL)
    axes[1].set_yticklabels([])
    legend(fig)
    save(fig, "figure-4")


# ---------- Figure 5: retracted papers ----------

RETRACTED = [("B1 language test (statistics)", "B1/score.md"), ("B21 (ethics and consent)", "B21-codex/score.md"),
             ("B22 case report, Codex (consent)", "B22-codex/score.md"),
             ("B22 case report, Fable (consent)", "B22-fable/score.md"),
             ("B23 (ethics approval)", "B23-codex/score.md")]
MODELS = {"B1/score.md": "Claude", "B21-codex/score.md": "Codex", "B23-codex/score.md": "Codex"}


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


def table_3() -> None:
    out = ["**Table 3. Retracted papers: the reasons each notice gives, and how many the run raised.**", "",
           "| Paper (why retracted) | Model | Reasons | Raised in full | Raised in part | Missed |", "|---|---|---|---|---|---|"]
    for label, path in RETRACTED:
        t = first_table_outcomes(BENCH / path)
        paper, model = (label.split(", ") + [""])[:2] if ", " in label else (label, "")
        model, why = (model.split(" (") + [""])[:2] if model else ("", label.split(" (")[1] if " (" in label else "")
        paper = paper.split(" (")[0]
        out.append(f"| {paper} ({why.rstrip(')')}) | {model or MODELS[path]} | {sum(t.values())} | {t['full']} | "
                   f"{t['partly']} | {t['missed']} |")
    out += ["", "B22's first run, on Claude Opus, was stopped by the model's safeguards for biology research before "
                "it finished; the two rows for B22 are its reruns."]
    (HERE / "table-3.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {HERE / 'table-3.md'}")


# ---------- Tables ----------

def table_1() -> None:
    two = lambda fid, key, i=0: f"{number(fid, key, i):.2f}"  # noqa: E731
    printed = ", ".join(two("F10", "printed", i) if i == 0 else "1.00" for i in range(3))
    scorer = f"{two('F10', 'reproduced by the scorer')}, 1.00, {two('F10', 'reproduced by the scorer')}"
    rows = [
        ("Evaluation numbers", "Paper 2's evaluation table",
         f"pair recall printed as {printed}; a fresh scorer gave {scorer}",
         "the table came from later runs whose raw archive is missing; the claim of a contradiction was withdrawn"),
        ("Stale journal facts", "Paper 2's submission strategy",
         f"Database's impact factor given as {number('F13', 'stale'):g}",
         f"{number('F13', 'read live'):g} on the journal's page, {number('F13', 'first decision'):g}-day first decision; "
         "Database dropped"),
        ("Detail in the wrong section", "Paper 1 v0.6",
         f"{number('F58', 'before'):g} misplaced passages, the ones the authors had moved by hand",
         "none after the authors' repair"),
        ("The section-roles check", "a seeded evaluation case",
         f"{number('F59', 'new skill'):g} of {number('F59', 'new skill'):g} rubric items (earlier skill and no skill: "
         f"{number('F59', 'earlier skill'):g})",
         "its clean control's false passages cleared in 0.48.1"),
    ]
    out = ["**Table 1. What the checks found on the maintainers' own drafts, and on one seeded case.**", "",
           "| Problem | Where | Found | After |", "|---|---|---|---|"]
    out += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows]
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
           f"| Called major | {claude_major} ({claude_major / claude_all:.0%}) | {codex_major} ({codex_major / codex_all:.0%}) |",
           f"| Major after adjudication | {claude_kept} of {claude_major} | {codex_kept} of {codex_major} |",
           f"| Distinct problems raised | {claude_raised} | {codex_raised} |",
           f"| Raised by both | {shared} | {shared} |",
           "", f"{distinct} distinct problems in all."]
    (HERE / "table-2.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {HERE / 'table-2.md'}")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    for draw in (figure_1, figure_2, figure_3, figure_4, table_1, table_2, table_3):
        draw()
