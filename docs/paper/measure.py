# /// script
# requires-python = ">=3.11"
# ///
"""Measure the repository for the paper about it: skills, scripts, tests, releases, commits, span.

Run from the repository root: uv run --script docs/paper/measure.py > docs/paper/measures.json
Counts tests by collecting them (pytest --collect-only), never by running the suite.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def main() -> None:
    skills = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
    scripts = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "skills").glob("*/scripts/*.py"))
    script_lines = sum(len(Path(ROOT / s).read_text(encoding="utf-8").splitlines()) for s in scripts)
    references = list((ROOT / "skills").glob("*/references/*.md"))
    test_files = list((ROOT / "tests").glob("test_*.py"))
    collected = subprocess.run(["uv", "run", "pytest", "--collect-only", "-q"], cwd=ROOT, capture_output=True,
                               text=True).stdout
    m = re.search(r"(\d+) tests? collected", collected)
    subjects = git("log", "--format=%s").splitlines()
    releases = [s for s in subjects if re.match(r"Release \d+\.\d+\.\d+", s)]
    dates = git("log", "--format=%ad", "--date=short").splitlines()
    evals = list((ROOT / "evals").glob("*.yaml"))
    version = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    out = {
        "commit": git("rev-parse", "--short", "HEAD").strip(),
        "version": version,
        "skills": len(skills),
        "skill_names": skills,
        "scripts": len(scripts),
        "script_lines": script_lines,
        "reference_documents": len(references),
        "test_files": len(test_files),
        "tests_collected": int(m.group(1)) if m else None,
        "eval_cases_files": len(evals),
        "commits": len(subjects),
        "release_commits": len(releases),
        "first_commit": dates[-1],
        "last_commit": dates[0],
    }
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
