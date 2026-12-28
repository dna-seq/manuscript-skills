"""The defects of the first two 0.102.0 benchmark runs (docs/paper/benchmark/A7/retro, A8/retro), on invented text."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from types import ModuleType

import pytest
from typer.testing import CliRunner

SKILLS = Path(__file__).resolve().parents[1] / "skills"


def _load(name: str, path: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, SKILLS / path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


rm = _load("rm20_reader_metrics", "manuscript-story/scripts/reader_metrics.py")
collect = _load("rm20_collect", "manuscript-dashboard/scripts/collect.py")
scan = _load("rm20_scan", "manuscript-integrity-check/scripts/scan.py")
runs = _load("rm20_runs", "manuscript-integrity-check/scripts/runs.py")
roles = _load("rm20_roles", "manuscript-integrity-check/scripts/section_roles.py")


# ---------- a back-matter word inside a body heading ----------

HEADINGS = """# A paper

## Abstract

We measured growth.

## Introduction

Growth matters.

## Results

### Establishment of reference curves for growth

We drew the curves here.

### Data availability of old maps drives use

Maps that were easy to find were used more.

### Competing species share one niche

They do.

## Discussion

It holds.

## Methods

### Ethics approval

The board agreed.

### Data availability

Files are in the archive.

## Funding of the work and other notes

A grant.

## References

1. A work.
"""


def test_a_results_heading_that_holds_a_back_matter_word_stays_in_the_results() -> None:
    kinds = {s.heading: s.kind for s in rm.parse(HEADINGS)}
    for heading in ("Establishment of reference curves for growth", "Data availability of old maps drives use",
                    "Competing species share one niche"):
        assert kinds[heading] == "results", heading
    assert kinds["Ethics approval"] == kinds["Data availability"] == kinds["References"] == "back"
    assert kinds["Funding of the work and other notes"] == "back"  # a top-level section, not the body's subsection


@pytest.mark.parametrize("heading", [
    "References", "Literature references", "Data and code availability", "Availability of data and materials",
    "CRediT authorship contribution statement", "Author contributions", "Declaration of competing interest",
    "Conflicts of interest", "Ethics approval and consent to participate", "Funding", "Acknowledgements",
    "Supplementary information", "Appendix A. Proof of the bound", "Use of AI tools", "List of abbreviations"])
def test_a_back_matter_title_is_back_matter_under_any_section(heading: str) -> None:
    kinds = {s.heading: s.kind for s in rm.parse(f"## Introduction\n\nText.\n\n## Results\n\n### {heading}\n\nText.\n")}
    assert kinds[heading] == "back"


def test_section_roles_reads_those_headings_the_same_way() -> None:
    kinds = {s["heading"]: s["kind"] for s in roles.blocks(HEADINGS)[1]}
    assert kinds["Establishment of reference curves for growth"] == "results"
    assert kinds["Data availability"] == "back"


# ---------- the body's length, as the venue counts it ----------

def _paper(tmp_path: Path) -> Path:
    path = tmp_path / "paper.md"
    path.write_text("# Title\n\n## Abstract\n\nShort summary here.\n\n## Introduction\n\n" + "word " * 60
                    + "\n\n## Results\n\n" + "word " * 60 + "\n\n## Methods\n\n" + "word " * 200
                    + "\n\n## Data availability\n\n" + "word " * 50 + "\n\n## References\n\n1. A work.\n", encoding="utf-8")
    return path


@pytest.mark.parametrize("limits, over", [
    ({"body_words": 150, "body_words_excludes": ["methods"]}, None),   # 120 words count
    ({"body_words": 100, "body_words_excludes": ["methods"]}, "120"),
    ({"body_words": 150}, "320"),                                      # no recorded rule: the whole body, and said
    ({"body_words": 150, "body_words_counts": "everything but the references"}, "320"),
])
def test_scan_counts_the_body_as_the_venue_does(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, limits: dict,
                                                over: str | None) -> None:
    monkeypatch.setattr(scan, "load_venue_limits", lambda: {"synthetic": limits})
    monkeypatch.setattr(scan, "venue_name_and_url", lambda venue: ("Synthetic", None))
    found = [f.message for f in scan.scan(_paper(tmp_path), False, False, venue="synthetic").findings
             if f.check == "venue" and "body has" in f.message]
    if over is None:
        assert not found
        return
    (message,) = found
    assert f"about {over} words" in message
    assert ("methods not counted" in message) == bool(limits.get("body_words_excludes"))
    if limits.get("body_words_counts"):
        assert "everything but the references" in message


def test_words_gives_the_count_a_venue_uses(tmp_path: Path) -> None:
    got = CliRunner().invoke(runs.app, ["words", str(_paper(tmp_path)), "--venue", "elife", "--json"])
    assert got.exit_code == 0, got.output
    (row,) = [r for r in json.loads(got.output)["counts"] if r["count"] == "venue"]
    assert row["words"] == 120 and "methods not counted" in row["rule"] and "eLife" in row["rule"]
    bad = CliRunner().invoke(runs.app, ["words", str(_paper(tmp_path)), "--venue", "no-such-venue"])
    assert bad.exit_code == 2 and "no-such-venue" in bad.output


# ---------- a merge keeps the passages it absorbed ----------

def _finding(fid: str, skill: str, quote: str, **more: object) -> dict:
    return {"id": fid, "category": "c", "section": "Results", "summary": f"{fid} says", "severity": "minor",
            "assessment": "confirmed", "resolution": "open", "skills": [skill], "stage": "writing", "quote": quote,
            "detail": "", "action": "", "decision": False, "options": [], "evidence": [{"path": "p.md", "quote": fid}],
            "sources": [{"skill": skill, "id": fid}], **more}


FIRST = "the warm plots lost more water than the shaded plots in every year"
OTHER = "irrigation removed the difference between the two kinds of plot entirely"


def _inventory() -> dict:
    return {"findings": [_finding("IC-1", "manuscript-integrity-check", OTHER),
                         _finding("PR-1", "manuscript-peer-review", FIRST),
                         _finding("AM-1", "manuscript-argument-map", FIRST)], "changes": [], "dismissed": []}


def test_a_map_finding_follows_the_passage_a_merge_absorbed(tmp_path: Path) -> None:
    inventory = _inventory()
    collect.apply_merges(inventory, {"merge": [{"keep": "IC-1", "ids": ["PR-1"]}]}, tmp_path, tmp_path)
    assert [f["absorbed_quotes"] for f in inventory["findings"] if f["id"] == "IC-1"] == [[FIRST]]
    (folded,) = collect.fold_argument_map(inventory)
    assert (folded["finding"], folded["into"]) == ("AM-1", "IC-1")


def test_a_merge_that_rewrites_the_quote_keeps_the_one_it_replaced(tmp_path: Path) -> None:
    inventory = _inventory()
    merges = {"merge": [{"keep": "PR-1", "ids": ["IC-1"], "quote": OTHER}]}
    collect.apply_merges(inventory, merges, tmp_path, tmp_path)
    kept = next(f for f in inventory["findings"] if f["id"] == "PR-1")
    assert kept["quote"] == OTHER and kept["absorbed_quotes"] == [FIRST]
    assert collect.fold_argument_map(inventory)[0]["into"] == "PR-1"


def test_a_fold_the_adjudication_undoes_is_said(tmp_path: Path) -> None:
    before = collect.fold_targets(_inventory())
    inventory = _inventory()
    collect.apply_merges(inventory, {"dismiss": [{"id": "PR-1", "why": "answered"}]}, tmp_path, tmp_path)
    collect.fold_argument_map(inventory)
    (warning,) = collect.lost_folds(before, inventory)
    assert "AM-1" in warning and "PR-1" in warning
    assert collect.lost_folds(before, {"findings": [_finding("PR-1", "manuscript-peer-review", FIRST)]}) == []


# ---------- numbers in words, parts of a total, and p-values beside R² or group counts ----------

numbers = _load("rm20_numbers", "manuscript-integrity-check/scripts/number_check.py")


def _numbers(tmp_path: Path, results: str, methods: str = "", discussion: str = "") -> list:
    path = tmp_path / "p.md"
    path.write_text(f"# T\n\n## Results\n\n{results}\n\n## Methods\n\n{methods}\n\n## Discussion\n\n{discussion}\n",
                    encoding="utf-8")
    return numbers.run(path).findings


@pytest.mark.parametrize("results, methods", [
    ("The seven donors carried distinct types.", "Samples of eight selected donors were stored."),
    ("We followed nine maize lines.", "The 10 maize lines were sown in May."),
    ("The twelve lakes froze late.", "We visited eleven lakes twice a year."),
])
def test_a_group_counted_two_ways_is_listed(tmp_path: Path, results: str, methods: str) -> None:
    (finding,) = [f for f in _numbers(tmp_path, results, methods) if f.check == "group-size"]
    assert finding.severity == numbers.Severity.minor and "counted two ways" in finding.message


@pytest.mark.parametrize("results, methods", [
    ("The seven donors carried distinct types.", "Seven donors gave blood."),
    ("The seven donors carried distinct types.", "Two of the eight donors were excluded, and six other donors came later."),
    ("The seven donors carried distinct types.", "We screened forty donors."),                  # two groups, not a miscount
    ("Seven coastal sites were dry.", "Eight inland sites were wet."),                          # the words tell them apart
    ("The remaining seven patients went home.", "Eight patients enrolled."),
    ("Seven patients relapsed, eight patients died and nine patients moved.", "We enrolled ten patients."),
])
def test_two_groups_are_no_miscount(tmp_path: Path, results: str, methods: str) -> None:
    assert not [f for f in _numbers(tmp_path, results, methods) if f.check == "group-size"]


@pytest.mark.parametrize("text, short", [
    ("This left 116 plots. 52 of these plots were burned and 63 were mown.", "1 is not accounted for"),
    ("Of 116 plots, 40 improved and 75 did not.", "1 is not accounted for"),
    ("We found 33 genes. Of those 33 genes, 25 are induced in both, while only 5 are repressed.", "3 are not accounted for"),
    ("Of the 20 patients, 12 improved and 10 worsened.", "2 more than the total"),
])
def test_parts_that_miss_their_total_are_listed(tmp_path: Path, text: str, short: str) -> None:
    (finding,) = [f for f in _numbers(tmp_path, text) if f.check == "parts"]
    assert short in finding.message


@pytest.mark.parametrize("text", [
    "Of 116 plots, 41 improved and 75 did not.",
    "Of 116 plots, 40 improved, 70 did not and the remaining plots were lost.",
    "Of the 100 patients, 12 relapsed and 3 died.",                       # the rest plainly had neither
    "We used 40 mice. Of these, 5 (12%) were lost in 2019 and 35 were kept.",
])
def test_parts_that_add_up_or_leave_a_rest_are_not(tmp_path: Path, text: str) -> None:
    assert not [f for f in _numbers(tmp_path, text) if f.check == "parts"]


def test_an_r_squared_whose_p_fits_r_is_a_possible_label_error(tmp_path: Path) -> None:
    text = "Single sites reached R-squared values as high as 0.901 (p=0.0004) for rain or 0.833 (p=0.0028) for frost."
    (finding,) = [f for f in _numbers(tmp_path, text) if f.check == "statcheck"]
    assert "may be r" in finding.message and "n = 10" in finding.message
    (finding,) = [f for f in _numbers(tmp_path, "Yield followed rain (n = 10, R² = 0.901, p = 0.0004).")
                  if f.check == "statcheck"]
    assert "n = 10" in finding.message


@pytest.mark.parametrize("text", [
    "Yield followed rain (n = 10, R² = 0.812, p = 0.0004).",               # right as R²
    "The full model explained most of it (n = 40, R² = 0.31, p = 0.02).",  # several predictors may explain it
    "Yield followed rain (R² = 0.81, p < 0.001).",
])
def test_an_r_squared_that_fits_or_cannot_be_told_is_no_finding(tmp_path: Path, text: str) -> None:
    assert not [f for f in _numbers(tmp_path, text) if f.check == "statcheck"]


def test_a_p_that_fits_pooled_groups_only_says_which(tmp_path: Path) -> None:
    text = "The mark was seen in 1 of 11 low plots, 2 of 26 middle plots and 3 of 13 high plots (p = 0.153)."
    found = [f for f in _numbers(tmp_path, text) if f.check == "statcheck"]
    assert len(found) == 1 and "3 of 37 against 3 of 13" in found[0].message, found
    tests = numbers.group_tests([(1, 9), (11, 3 + 11)])
    assert tests["Fisher exact, two-sided"] == pytest.approx(0.002759, abs=2e-5)  # scipy.stats.fisher_exact
    fits = numbers._fmt_p(numbers.group_tests([(12, 40), (5, 38)])["Pearson chi-square"])
    assert not [f for f in _numbers(tmp_path, f"It was seen in 12 of 40 wet and 5 of 38 dry plots (p = {fits}).")
                if f.check == "statcheck"]


def test_the_calculators_are_commands() -> None:
    got = CliRunner().invoke(numbers.calculators, ["p-r", "0.901", "--n", "10", "--p", "0.0004"])
    assert got.exit_code == 0 and "df = 8" in got.output and "read as R²: no n" in got.output, got.output
    got = CliRunner().invoke(numbers.calculators, ["p-table", "1/11", "2/26", "3/13", "--p", "0.153"])
    assert got.exit_code == 0 and "<- fits the printed p" in got.output
    assert CliRunner().invoke(numbers.calculators, ["p-table", "5/3", "1/2"]).exit_code == 2
