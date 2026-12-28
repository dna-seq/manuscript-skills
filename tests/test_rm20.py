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


# ---------- what cost the agents time ----------

style = _load("rm20_style", "manuscript-deslop/scripts/style_profile.py")
stage_check = _load("rm20_stage_check", "manuscript-dashboard/scripts/stage_check.py")
stage_findings = _load("rm20_stage_findings", "manuscript-dashboard/scripts/stage_findings.py")
workspaces = _load("rm20_workspaces", "manuscript-peer-review/scripts/workspaces.py")
sample = _load("rm20_sample", "manuscript-reference-check/scripts/sample_claims.py")
support = _load("rm20_support", "manuscript-reference-check/scripts/support.py")
argmap = _load("rm20_argmap", "manuscript-argument-map/scripts/argmap.py")


def test_a_sentence_of_numbers_is_as_long_as_it_reads() -> None:
    sums = ["The table gives 12, 15, 18 and 21, which sum to 66, not 70.",
            "The text gives 0.42 (0.31 to 0.55) at n = 14 and 0.61 at n = 18.",
            "The two groups of 24 and 31 plants give 55, against 58 in Methods.",
            "The rate of 3.5 per 100 at 12 h becomes 7.1 per 100 at 24 h."]
    assert style.declarative_chain(sums) is None
    assert style.declarative_chain(["Maps matter.", "Data talk.", "Speed wins.", "Trust grows slowly."])


def test_a_decision_is_said_in_the_label_and_adds_no_sentence() -> None:
    line = "\n".join(stage_findings._line({"id": "IC-1", "severity": "major", "summary": "The sample is unclear.",
                                           "action": "State it.", "decision": True}, "-"))
    assert "(Major; your choice)" in line and "This choice is yours" not in line


def test_a_report_quotation_no_source_holds_is_listed_with_the_nearest_passage(tmp_path: Path) -> None:
    source = "We grew the plants for twelve days under *constant* light. Roots were weighed at harvest."
    report = ("The paper says “We grew the plants for twelve days under constant light,” as it should.\n"
              "It also says “grew the plants for twenty days under constant light”.\n"
              "Replace it with “plants were grown for twelve days”.\n")
    found = stage_check.quotes_missing(report, source)
    assert len(found) == 2
    assert found[0].startswith("line 2") and "Nearest passage" in found[0] and "twelve days" in found[0]
    assert "suggested wording" in found[1]
    (tmp_path / "r.md").write_text(report, encoding="utf-8")
    (tmp_path / "s.md").write_text(source, encoding="utf-8")
    assert stage_check.main(["quotes", str(tmp_path / "r.md"), "--source", str(tmp_path / "s.md")]) == 1
    (tmp_path / "r.md").write_text(report.splitlines()[0], encoding="utf-8")
    assert stage_check.main(["quotes", str(tmp_path / "r.md"), "--source", str(tmp_path / "s.md")]) == 0


def test_an_ask_names_no_specific_by_the_papers_vocabulary_or_a_cited_author() -> None:
    paper = ("# T\n\n## Results\n\n" + "The WT plants grew. " * 12 + "We used Cellfinder once.\n\n"
             "## References\n\n1. Marlow J, Quist P. (2019). Roots. J Bot.\n")
    items = [{"id": "PR-1", "merges": ["SK-1"], "summary": "Controls unclear", "action": "Describe each control."}]
    ask = "Compare with WT as Marlow did, run Cellfinder on the raw images and add a ResNet-50 baseline."
    left = workspaces.asks_left_out(items, {"SK-1": {"change_my_mind": ask}}, paper)
    assert len(left) == 1
    named = left[0].split("which the item")[0]
    assert "ResNet-50" in named and "Cellfinder" in named and "WT" not in named and "Marlow" not in named
    # Singular and plural are one name.
    items[0]["action"] = "Add the GPU timing."
    assert workspaces.asks_left_out(items, {"SK-1": {"change_my_mind": "Report all GPUs used."}}, paper) == []


def test_an_items_quote_is_checked_at_the_adjudication() -> None:
    paper = "Growth was higher in shade."
    said = workspaces.quote_problems([{"id": "PR-1", "quote": "in shade"}, {"id": "PR-2", "quote": "growth fell in shade"},
                                      {"id": "PR-3", "quote": "higher in shade"}, {"id": "PR-4"}], paper)
    assert len(said) == 2 and "PR-1" in said[0] and "three words" in said[0] and "PR-2" in said[1]


CITING = """# T

## Introduction

Roots grow toward water [1]. Shoots grow toward light in many species [1, 2].

## References

1. Marlow J (2019). Roots. J Bot. https://doi.org/10.1000/roots
2. Quist P (2020). Shoots. J Bot. https://doi.org/10.1000/shoots
"""


def test_the_sampled_claims_carry_their_sources(tmp_path: Path) -> None:
    import yaml
    paper, out = tmp_path / "paper.md", tmp_path / "claims.yaml"
    paper.write_text(CITING, encoding="utf-8")
    result = CliRunner().invoke(sample.app, [str(paper), "--all", "--out", str(out)])
    assert result.exit_code == 0, result.output
    one, two = yaml.safe_load(out.read_text(encoding="utf-8"))["claims"]
    assert one["source"] == "doi:10.1000/roots" and "sources" not in one
    assert two["sources"] == {"[1]": "doi:10.1000/roots", "[2]": "doi:10.1000/shoots"} and "source" not in two
    two["source"] = "[2]"  # the marker whose passage is quoted
    out.write_text(yaml.safe_dump({"claims": [one, two]}), encoding="utf-8")
    claims, _ = support.load_claims(out)
    assert [c.source for c in claims] == ["doi:10.1000/roots", "doi:10.1000/shoots"]


@pytest.mark.parametrize("claim, quote", [
    ("Similar outcomes have been observed in offspring of aged mothers [8].", "Defects rose with maternal age."),
    ("We observed similar increases in height [2].", "Height increased in every line."),
    ("Fertiliser reduces root growth [3].", "Whether fertiliser increases root growth is controversial."),
    ("Early shading is sufficient to increase height [4].",
     "Early shading extended height, while late shading failed to increase height."),
])
def test_wording_that_states_no_opposite_direction_is_not_flagged(claim: str, quote: str) -> None:
    assert support.polarity_mismatch(claim, quote) == []


def test_a_real_opposite_direction_still_is() -> None:
    assert support.polarity_mismatch("Shading increases height [4].", "Shading decreased height.")
    assert support.polarity_mismatch("Height was similar in both groups [4].", "Height increased with shade.")


def test_the_summary_counts_every_flag_and_the_exit_says_which(tmp_path: Path) -> None:
    (tmp_path / "s.txt").write_text("Shading decreased height in 14 plants of the second trial that year.", encoding="utf-8")
    claims = tmp_path / "claims.json"
    claims.write_text(json.dumps([{"id": "C1", "location": "l", "reference": "[1]", "source": "s.txt",
                                   "claim": "Shading increases height by 40% [1].",
                                   "quote": "Shading decreased height in 14 plants of the second trial"}]), encoding="utf-8")
    result = CliRunner().invoke(support.app, [str(claims), "--json", str(tmp_path / "o.json"),
                                              "--cache-dir", str(tmp_path / "c")])
    summary = json.loads((tmp_path / "o.json").read_text(encoding="utf-8"))["summary"]
    assert summary["numbers_missing"] == 1 and summary["polarity_mismatch"] == 1
    assert result.exit_code == 1 and "Exit 1 because of: C1" in result.output


def test_background_on_a_citation_is_read_past_and_refused_on_a_root() -> None:
    paper = "Roots grow. Marlow found it."
    doc = {"nodes": [{"id": "marlow-found-it", "kind": "citation", "quote": "Marlow found it", "background": True},
                     {"id": "roots-grow", "kind": "claim", "quote": "Roots grow", "root": True}], "links": []}
    said = [p for p in argmap.refusals(doc, paper) if "background" in p]
    assert said == []
    doc["nodes"][1]["background"] = True
    assert [p for p in argmap.refusals(doc, paper) if "background" in p]


@pytest.mark.parametrize("title, check", [("Roots grow toward water in shade", "same"),
                                          ("Roots grow toward water in light", "close")])
def test_a_plain_entrys_title_is_compared(monkeypatch: pytest.MonkeyPatch, title: str, check: str) -> None:
    ref = scan.Reference(line=1, text=f"1. Marlow J (2019). {title}. J Bot. https://doi.org/10.1000/roots",
                         doi="10.1000/roots")

    def resolve(_client: object, r: object) -> None:
        r.status, r.resolved_title, r.resolved_first_author = "resolved", "Roots grow toward water in shade", "Marlow"

    monkeypatch.setattr(scan, "_resolve_doi", resolve)
    monkeypatch.setattr(scan, "_check_retraction", lambda *a: None)
    scan._resolve_one(None, ref, False)
    assert ref.title_check == check


def test_the_scan_says_which_service_it_waited_for() -> None:
    class Client:
        def get(self, url: str, **_kw: object) -> object:
            import httpx
            return httpx.Response(200, json={})

    scan._ASKED.clear()
    scan._WAITED.clear()
    scan._get(Client(), "https://api.crossref.org/works/x")
    scan._get(Client(), "https://api.crossref.org/works/x")  # answered from the run's own cache
    times = scan.service_times()
    assert times[0]["service"] == "api.crossref.org" and times[0]["requests"] == 1


# ---------- the smaller defects ----------

guard = _load("rm20_guard", "manuscript-prose-edit/scripts/guard.py")
availability = _load("rm20_availability", "manuscript-reporting-check/scripts/check_availability.py")
retro = _load("rm20_retro", "manuscript-retro/scripts/retro.py")
guidelines = _load("rm20_guidelines", "manuscript-reporting-check/scripts/guidelines.py")


@pytest.mark.parametrize("doi", ["10.1002/(SICI)1000-0001(19960229)15:4<361::AID-ABC168>3.0.CO;2-4",
                                 "10.1016/(ABC)1000-0001", "10.1016/s0031-8914(34)80259-5"])
def test_an_old_style_doi_is_read_whole(doi: str) -> None:
    assert scan.DOI_RE.search(f"Roots. J Bot. https://doi.org/{doi}.").group(1).rstrip(".") == doi


def test_no_code_statement_is_asked_for_only_of_a_paper_with_code() -> None:
    def code(text: str) -> list:
        return [f.severity.value for f in scan._declaration_findings(text) if "Code or software" in f.message]
    assert code("we grew plants and weighed roots.") == ["info"]
    assert code("images were read with custom python scripts.") == ["major"]


def test_a_range_of_figure_links_is_no_citation() -> None:
    line = "Growth rose ([Figures S1](#figs1)-[9](#figs9)), as before [[3]](#ref3) and [4]."
    assert set(scan.numbered_citations([(1, line)])) == {3, 4}
    assert set(guard.sentence_tokens(line)["citation"]) == {"[3]", "[4]"}


def test_no_links_opens_no_link_of_the_text(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                            capsys: pytest.CaptureFixture[str]) -> None:
    paper = tmp_path / "p.md"
    paper.write_text(CITING.replace("water [1].", "water [1] (https://example.org/private)."), encoding="utf-8")
    asked: list = []
    monkeypatch.setattr(scan, "resolve_references", lambda refs, s: None)
    monkeypatch.setattr(scan, "resolve_inline", asked.extend)
    report = scan.check_references(paper, True, False, open_links=False)
    assert asked == [] and report.unanswered == [] and "2 references" in capsys.readouterr().err
    scan.check_references(paper, True, False)
    assert [i.id for i in asked] == ["https://example.org/private"] and "--no-links" in capsys.readouterr().err


def test_a_late_result_with_a_figure_the_results_never_cite_is_listed() -> None:
    paper = """# T

## Abstract

We grew roots.

## Results

Roots grew in shade (Figure 1).

## Discussion

Removing the shade restored growth (Supplementary Figure 4). Roots grew in shade (Figure 1b).
We propose a model of growth (Figure 5).
"""
    late = [c for c in roles.check(paper).candidates if c.direction == "result-only-late"]
    assert len(late) == 1 and "Removing the shade" in late[0].quote


def test_values_a_statement_locates_in_a_table_are_located(tmp_path: Path) -> None:
    text = """# T

## Results

We provide reference curves for root length by age.

## Data availability

{}
"""

    def unlocated(statement: str) -> bool:
        paper = tmp_path / "p.md"
        paper.write_text(text.format(statement), encoding="utf-8")
        out = tmp_path / "o.json"
        CliRunner().invoke(availability.app, [str(paper), "--json", str(out)])
        return "own-data-unlocated" in out.read_text(encoding="utf-8")

    assert not unlocated("The reference curves are given in Supplementary Table S1.")
    assert unlocated("Images are given in Supplementary Table S1.")


def test_cited_background_in_the_abstract_is_no_overclaim() -> None:
    paper = """# Shade and roots

## Abstract

Chronic shade causes root loss in adult barley plants. We measured root length in wheat.

## Introduction

Chronic shade causes root loss in adult barley plants [4]. Wheat was never tested.

## Results

Root length in wheat was associated with shade in adult plants. Root loss in wheat plants was correlated with shade.
"""
    report = guard.summary_check(paper)
    assert [b["sentence"] for b in report["background"]] == ["Chronic shade causes root loss in adult barley plants."]
    assert not [f for f in report["findings"] if "barley" in f["sentence"]]
    uncited = guard.summary_check(paper.replace(" [4]", ""))
    assert uncited["background"] == [] and [f for f in uncited["findings"] if "barley" in f["sentence"]]


def test_a_failed_seat_is_a_signal_and_a_numbered_log_is_none(tmp_path: Path) -> None:
    stage = tmp_path / "manuscript-argument-map"
    (stage / "mapper").mkdir(parents=True)
    (stage / "mapper" / "seat-run.json").write_text(json.dumps(
        {"status": "failed", "seconds": 156.3, "error": "It wrote none of its files."}), encoding="utf-8")
    (stage / "reader").mkdir()
    (stage / "reader" / "seat-run.json").write_text('{"status": "answered"}', encoding="utf-8")
    for name in ("render.log", "render.1.log"):
        (stage / name).write_text("x", encoding="utf-8")
    (tmp_path / "run.json").write_text(json.dumps({"skills": {"manuscript-argument-map": {"status": "completed"}}}),
                                       encoding="utf-8")
    out = retro.Signals()
    retro.from_run(tmp_path, out)
    kinds = [(s["kind"], s["where"]) for s in out.items]
    assert ("seat_failed", "manuscript-argument-map/mapper") in kinds
    assert [k for k, _ in kinds].count("seat_failed") == 1 and "retried_workspace" not in [k for k, _ in kinds]


def test_elife_has_its_referee_questions_and_the_items_its_checklist_rests_on() -> None:
    import yaml
    venues = yaml.safe_load((SKILLS / "manuscript-integrity-check/references/venues.yaml").read_text(encoding="utf-8"))
    form = venues["venues"]["elife"]["reviewer_form"]
    assert len(form["questions"]) == 5 and "recommendations" not in form
    assert len(guidelines.audit_rows("elife-mdar-checklist")) > 10
