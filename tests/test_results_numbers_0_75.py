"""0.75.0: numbers in their place in the Results (from the entropy-age paper, relayed for Anton on 2026-12-02).

A Results paragraph of many claims, each with its interval list, passed the story stage: nothing measured it, and the
guard made the fix (intervals to the supplement, a pointer left behind) a protected change. reader_metrics now lists
the dense paragraphs and fails `--check` on one with three numbered claims; the guard reads a pointer to an item that
exists as no new number, and a number that went to a `--moved-to` file as there, not as still in its paragraph.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


guard = _load("guard_numbers_0_75", ROOT / "skills" / "manuscript-prose-edit" / "scripts" / "guard.py")
rm = _load("reader_metrics_0_75", ROOT / "skills" / "manuscript-story" / "scripts" / "reader_metrics.py")

INTRO = "# Introduction\n\nWe built a clock that reads tissue age from entropy (Figure 1, Figure 2).\n\n"

DENSE = INTRO + """# Results

## The clock tracks age

Entropy rose with age in every tissue (r = 0.62, 95% CI 0.55–0.68, n = 412), and the slope was steeper in blood \
than in skin (0.031 vs 0.018 per year, p = 0.004). The association held after excluding smokers (r = 0.60, 95% CI \
0.52–0.67) and after adjusting for batch (r = 0.61, 95% CI 0.53–0.68). In the replication cohort the correlation \
was weaker (r = 0.48, 95% CI 0.37–0.58, n = 203), possibly because that cohort was younger.

# Methods

## Samples

We used 412 samples at 37 °C with 5 mM buffer, 12 h incubation, 3 replicates, 2 batches and 96-well plates.
"""

SPLIT = INTRO + """# Results

## The clock tracks age

Entropy rose with age in every tissue (r = 0.62, n = 412; Supplementary Table S4). The slope was steeper in blood \
than in skin (Figure 2).

In the replication cohort the correlation was weaker (r = 0.48, n = 203), possibly because that cohort was younger.

# Methods

## Samples

We used 412 samples at 37 °C with 5 mM buffer, 12 h incubation, 3 replicates, 2 batches and 96-well plates.
"""

SUPPLEMENT = """# Supplementary Information

## Supplementary Table S4

Entropy rose with age in every tissue (r = 0.62, 95% CI 0.55–0.68, n = 412). The slope was steeper in blood than \
in skin (0.031 vs 0.018 per year, p = 0.004). The association held after excluding smokers (r = 0.60, 95% CI \
0.52–0.67) and after adjusting for batch (r = 0.61, 95% CI 0.53–0.68). In the replication cohort the 95% CI was \
0.37–0.58.
"""


# --- reader_metrics -------------------------------------------------------------------------------------------------

def test_numbers_and_intervals_per_sentence():
    assert rm.sentence_numbers("Entropy rose (r = 0.62, 95% CI 0.55–0.68, n = 412).") == (5, 1)
    assert rm.sentence_numbers("It held after excluding smokers (r = 0.60, [0.52, 0.67]) and batch (r = 0.61 ± 0.04).")[1] == 2
    assert rm.crowded("Entropy rose (r = 0.62, 95% CI 0.55–0.68, n = 412).")  # five numbers
    assert not rm.crowded("Entropy rose with age (r = 0.62, n = 412).")


def test_a_dense_results_paragraph_is_listed_and_fails_the_check(tmp_path: Path):
    paper = tmp_path / "paper.md"
    paper.write_text(DENSE, encoding="utf-8")
    dense = rm.profile(paper)["dense_paragraphs"]
    assert len(dense) == 1  # the Methods paragraph is as dense, and is not judged
    d = dense[0]
    assert d["section"] == "The clock tracks age" and d["paragraph"] == 1
    assert d["claims_with_numbers"] == 3 and {"numbers", "claims", "crowded"} <= set(d["reasons"])
    result = CliRunner().invoke(rm.app, [str(paper), "--check"])
    assert result.exit_code == 1, result.output
    assert "Results paragraphs dense with numbers" in result.output and "The clock tracks age" in result.output


def test_the_split_version_passes_and_reads_easier(tmp_path: Path):
    before, after = tmp_path / "before.md", tmp_path / "after.md"
    before.write_text(DENSE, encoding="utf-8")
    after.write_text(SPLIT, encoding="utf-8")
    assert all("claims" not in d["reasons"] for d in rm.profile(after)["dense_paragraphs"])
    result = CliRunner().invoke(rm.app, [str(after), "--before", str(before), "--check"])
    assert result.exit_code == 0, result.output
    moved = rm.changes(rm.profile(before), rm.profile(after))
    numbers = [c for c in moved if c["measure"] == "numbers_per_100"]
    assert numbers and all(c["scope"] == "results" and c["reads"] == "easier" for c in numbers)


def test_more_numbers_in_results_read_harder_but_not_in_methods_or_the_body(tmp_path: Path):
    lean = SPLIT
    heavy_methods = SPLIT.replace("96-well plates.", "96-well plates, 4 lanes, 8 µl, 250 ng and 30 cycles.")
    a, b, c = tmp_path / "a.md", tmp_path / "b.md", tmp_path / "c.md"
    a.write_text(lean, encoding="utf-8")
    b.write_text(heavy_methods, encoding="utf-8")
    c.write_text(DENSE, encoding="utf-8")
    assert not [x for x in rm.changes(rm.profile(a), rm.profile(b)) if x["measure"] in rm.NUMBER_MEASURES]
    harder = [x for x in rm.changes(rm.profile(a), rm.profile(c)) if x["measure"] in rm.NUMBER_MEASURES]
    assert harder and all(x["reads"] == "harder" and x["scope"] == "results" for x in harder)


# --- guard ----------------------------------------------------------------------------------------------------------

def test_pointer_keys_join_the_spellings_of_one_item():
    keys = guard.pointer_keys("See Supplementary Table 4, Table S5, Fig. 2b and Extended Data Fig. 1. "
                              "## Supplementary Note 3")
    assert {"table s4", "table s5", "figure 2", "ed figure 1", "note s3"} <= keys


def test_intervals_moved_to_the_supplement_with_a_pointer_pass():
    report = guard.compare(DENSE, SPLIT, moved=[("supplement.md", SUPPLEMENT)], relocated=True)
    assert guard.exit_code(report) == 0, report["protected"]
    tokens = [c for c in report["sentence_changes"] if c["kind"] == "number"]
    assert {c["token_status"] for c in tokens if c["change"] == "removed"} == {"in_other_file"}
    assert all(c["token_file"] == "supplement.md" for c in tokens if c["change"] == "removed")
    pointer = [c for c in tokens if c["token_status"] == "pointer"]
    assert [c["token"] for c in pointer] == ["2"] and pointer[0]["severity"] == "warning"
    assert report["pointers_added"]["terms"] == {"S4": 1}


def test_without_the_supplement_the_same_edit_fails():
    report = guard.compare(DENSE, SPLIT)
    assert guard.exit_code(report) == 1


def test_a_pointer_to_an_item_nothing_holds_stays_protected():
    report = guard.compare(DENSE, SPLIT.replace("(Figure 2)", "(Figure 7)"),
                           moved=[("supplement.md", SUPPLEMENT)], relocated=True)
    assert guard.exit_code(report) == 1
    assert report["protected"]["numbers"]["added"] == {"7": 1}
    assert any(c["token"] == "7" and c["severity"] == "protected" for c in report["sentence_changes"])


def test_a_pointer_changed_to_another_existing_item_still_fails():
    before = DENSE.replace("than in skin (0.031", "than in skin (Figure 1; 0.031")
    report = guard.compare(before, SPLIT, moved=[("supplement.md", SUPPLEMENT)], relocated=True)
    assert guard.exit_code(report) == 1  # Figure 1 became Figure 2: the 1 was removed
    assert any(c["token"] == "1" and c["change"] == "removed" and c["severity"] == "protected"
               for c in report["sentence_changes"])


def test_an_interval_dropped_with_no_supplement_holding_it_fails():
    thin = SUPPLEMENT.replace("95% CI 0.55–0.68, ", "")
    report = guard.compare(DENSE, SPLIT, moved=[("supplement.md", thin)], relocated=True)
    assert guard.exit_code(report) == 1
    assert {"0.55", "0.68"} <= set(report["protected"]["numbers"]["removed"])


def test_a_methods_subsection_named_like_a_result_stays_methods(tmp_path: Path):
    # entropy-age: "Matched comparison" under Methods was read as Results, so --check failed on Methods text.
    paper = tmp_path / "paper.md"
    paper.write_text(SPLIT.replace("## Samples", "## Matched comparison") + "\n# Results 2\n\n## Pipeline design\n\n"
                     "The pipeline ran in 3 h.\n", encoding="utf-8")
    kinds = {s.heading: s.kind for s in rm.parse(paper.read_text(encoding="utf-8"))}
    assert kinds["Matched comparison"] == "methods"
    assert kinds["Pipeline design"] == "results"
    assert all(d["section"] != "Matched comparison" for d in rm.profile(paper)["dense_paragraphs"])


def test_with_versions_the_gate_fails_only_when_an_edit_puts_more_words_in_dense_paragraphs(tmp_path: Path):
    """RM19 R33: a split that leaves each half dense raised the count the gate read, though splitting is its fix."""
    original, same, worse = tmp_path / "o.md", tmp_path / "s.md", tmp_path / "w.md"
    original.write_text(DENSE, encoding="utf-8")
    same.write_text(DENSE, encoding="utf-8")
    worse.write_text(DENSE.replace("possibly because that cohort was younger.",
                                   "possibly because that cohort was younger and was sampled in a different season "
                                   "by a different team."), encoding="utf-8")
    assert rm.crowded_words(rm.profile(worse)) > rm.crowded_words(rm.profile(original))
    assert CliRunner().invoke(rm.app, [str(original), str(same), "--check"]).exit_code == 0
    assert CliRunner().invoke(rm.app, [str(original), str(worse), "--check"]).exit_code == 1
    assert CliRunner().invoke(rm.app, [str(original), "--check"]).exit_code == 1  # one file: the old rule
