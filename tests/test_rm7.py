"""RM7: the A3 benchmark pilot's defects 0.78.0 left open (docs/paper/benchmark/A3/retro/retro.yaml, R6 R7 R9 R10 R13
R14). Each test is one place the pilot's agent struggled or wrote a script of its own."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from types import ModuleType

import yaml
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "docs/paper/benchmark/A3/reviews/20261208T094205Z-a189b73b"
runner = CliRunner()


def _load(name: str, path: Path) -> ModuleType:
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


guard = _load("guard_rm7", ROOT / "skills/manuscript-prose-edit/scripts/guard.py")
check = _load("check_findings_rm7", ROOT / "skills/manuscript-peer-review/scripts/check_findings.py")
workspaces = _load("workspaces_rm7", ROOT / "skills/manuscript-peer-review/scripts/workspaces.py")
support = _load("support_rm7", ROOT / "skills/manuscript-reference-check/scripts/support.py")
stage_findings = _load("stage_findings_rm7", ROOT / "skills/manuscript-dashboard/scripts/stage_findings.py")


def test_r6_an_abstract_claim_is_paired_with_no_unrelated_body_sentence():
    result = guard.summary_check((RUN / "inputs/01-paper.md").read_text(encoding="utf-8"))
    sota = [f for f in result["findings"] if "state-of-the-art" in f["sentence"]]
    assert sota and sota[0]["body_sentence"] is None
    assert "The body: no sentence about the same thing states it" in guard.summary_markdown(result)


def test_r10_the_check_names_the_words_it_read_as_a_prior_work_claim(tmp_path: Path):
    paper = tmp_path / "paper.md"
    paper.write_text("# T\n\n## Results\n\nOur tool is the first method to match the gold standard on Parhyale.\n",
                     encoding="utf-8")
    sources = check.Sources(manuscript=check.Document.load(paper), supplements=[], unreadable={})
    finding = {"id": "SK-1", "seat": "skeptic", "location": "Results", "kind": "quote",
               "quote": "the first method to match the gold standard", "concern": "This is not the first method to do so.",
               "claim": "c", "consequence": "k", "change_my_mind": "m", "severity_proposed": "minor",
               "criterion": "novelty"}
    result = check._check_finding(finding, 1, sources, False)
    said = [p for p in result["problems"] if "prior work" in p]
    assert len(said) == 1 and '(read from "is not the first")' in said[0] and "external_claim: false" in said[0]


def test_r14_sources_are_read_before_any_passage_is_written(tmp_path: Path):
    source = tmp_path / "smith.txt"
    source.write_text("We measured 12 samples.", encoding="utf-8")
    claims = tmp_path / "claims.yaml"
    claims.write_text(yaml.safe_dump({"claims": [
        {"id": "C1", "location": "Intro", "claim": "Smith measured 12 samples", "reference": "[1]", "source": "smith.txt"},
        {"id": "C2", "location": "Intro", "claim": "Smith again", "reference": "[1]", "source": "smith.txt"},
        {"id": "C3", "location": "Intro", "claim": "Jones", "reference": "[2]", "source": "doi:10.1234/none"}]}),
        encoding="utf-8")
    out = tmp_path / "sources.json"
    result = runner.invoke(support.app, [str(claims), "--fetch-only", "--cache-dir", str(tmp_path / "cache"),
                                         "--no-shared-cache", "--json", str(out)])
    assert result.exit_code == 3, result.output  # the identifier stays unread offline
    sources = json.loads(out.read_text(encoding="utf-8"))["sources"]
    assert sources[0]["claims"] == ["C1", "C2"] and sources[0]["text"].endswith("smith.txt")
    assert sources[1]["text"] is None and "online" in sources[1]["reason"]


def _defence(tmp_path: Path) -> Path:
    work = tmp_path / "manuscript-peer-review"
    (work / "defender").mkdir(parents=True)
    (work / "findings.merged.json").write_text(json.dumps({"findings": [
        {"id": "SK-1", "concern": "The split leaks.", "change_my_mind": "A disjoint split."},
        {"id": "EV-2", "concern": "No baseline."}, {"id": "CH-3", "concern": "Tables missing."}], "reports": []}),
        encoding="utf-8")
    (work / "defence-ids.json").write_text(json.dumps({"map": {"D1": "EV-2", "D2": "SK-1"},
                                                       "findings": "findings.merged.json",
                                                       "dropped_before_defence": {"CH-3": "only the copy lacked them"}}),
                                           encoding="utf-8")
    (work / "defender/defence.json").write_text(json.dumps({"answers": [
        {"id": "D1", "outcome": "not answered", "looked_in": ["Methods", "Table 2"], "note": "No baseline is given."},
        {"id": "D2", "outcome": "partly answered", "quote": "folds were held out", "location": "Methods",
         "open_part": "Tuning used the test folds.", "note": "The split is stated."}]}), encoding="utf-8")
    return work


def test_r9_the_defence_goes_onto_the_findings_and_the_decisions_apply(tmp_path: Path):
    work = _defence(tmp_path)
    first = runner.invoke(workspaces.app, ["adjudicate", str(work)])
    assert first.exit_code == 0, first.output
    left = json.loads(first.output)
    assert left["to_judge"] == ["SK-1", "EV-2"] and left["defence"]["partly answered"] == 1
    found = {f["id"]: f for f in json.loads((work / "findings.adjudicated.json").read_text(encoding="utf-8"))["findings"]}
    assert found["SK-1"]["defence_outcome"] == "partly answered" and found["SK-1"]["defence_quote"] == "folds were held out"
    assert found["SK-1"]["verdict_evidence"].startswith("Partly answered:") and "Open part: Tuning" in found["SK-1"]["verdict_evidence"]
    assert "Methods; Table 2" in found["EV-2"]["verdict_evidence"] and found["CH-3"]["route"] == "dropped"
    assert "verdict" not in found["CH-3"]
    decisions = tmp_path / "decisions.yaml"
    decisions.write_text(yaml.safe_dump({
        "groups": {"split": {"findings": ["SK-1"], "severity": "major", "stage": "now", "route": "author-required"}},
        "findings": {"SK-1": {"verdict": "confirmed", "concern": "Tuning used the test folds."},
                     "EV-2": {"verdict": "confirmed"}}}), encoding="utf-8")
    assert runner.invoke(workspaces.app, ["adjudicate", str(work), "--decisions", str(decisions)]).exit_code != 0
    second = runner.invoke(workspaces.app, ["adjudicate", str(work), "--decisions", str(decisions), "--replace"])
    assert second.exit_code == 0, second.output
    left = json.loads(second.output)
    assert left["to_judge"] == [] and left["to_narrow"] == [] and left["ungrouped"] == ["EV-2"]
    found = {f["id"]: f for f in json.loads((work / "findings.adjudicated.json").read_text(encoding="utf-8"))["findings"]}
    assert found["SK-1"]["narrowed"] is True and found["SK-1"]["original_concern"] == "The split leaks."
    assert found["SK-1"]["group"] == "split" and found["SK-1"]["route"] == "author-required"


def test_r9_an_answer_to_an_id_the_map_lacks_is_refused(tmp_path: Path):
    work = _defence(tmp_path)
    (work / "defender/defence.json").write_text(json.dumps({"answers": [{"id": "D9", "outcome": "answered"}]}),
                                                encoding="utf-8")
    result = runner.invoke(workspaces.app, ["adjudicate", str(work)])
    assert result.exit_code != 0 and "D9" in result.output


def _items(quote: str) -> dict:
    return {"findings": [
        {"id": "PR-1", "summary": "The split is described two ways.", "detail": "Results and Methods disagree.",
         "action": "Say which folds.", "quote": quote, "severity": "major", "stage": "now", "merges": ["SK-1", "EV-6"],
         "decision": True, "options": ["Fix the text.", "Rerun on a disjoint split."],
         "option_texts": [{"option": 1, "section": "Methods", "before": quote, "after": "We use separate folds."},
                          {"option": 2, "section": "Results", "now": "one shared split", "instead": "a disjoint split"}],
         "category": "Methods and reproducibility"},
        {"id": "PR-2", "summary": "The code has no archive.", "detail": "No release.", "action": "Tag it.",
         "quote": None, "looked_in": ["Code availability"], "severity": "info", "stage": "final"},
        {"id": "PR-3", "summary": "The dataset count disagrees.", "detail": "Six or seven.", "action": "Give one count.",
         "quote": None, "looked_in": ["Data availability"], "severity": "major", "stage": "now",
         "owner": "manuscript-integrity-check"}],
        "dismissed": [{"summary": "Tables missing", "why": "only this copy lacked them"}],
        "not_checked": [{"check": "The code", "why": "not run", "leaves_open": "whether it matches"}]}


def test_r7_r13_the_report_and_the_records_come_from_one_list(tmp_path: Path):
    paper = RUN / "inputs/01-paper.md"
    quote = "We explicitly hold out the same folds for validation and testing"
    items = tmp_path / "items.yaml"
    items.write_text(yaml.safe_dump(_items(quote)), encoding="utf-8")
    run = tmp_path / "run"
    head = tmp_path / "head.md"
    head.write_text("# Peer review\n\n## Part 1\n\nThe referees' reports.\n", encoding="utf-8")
    args = [str(items), "--run", str(run), "--skill", "manuscript-peer-review", "--paper", str(paper),
            "--head", str(head), "--heading", "## Part 2: what to fix, in order"]
    assert stage_findings.main(args) == 0
    folder = run / "manuscript-peer-review"
    report = (folder / "stage-report.md").read_text(encoding="utf-8")
    headings = [line for line in report.splitlines() if line.startswith("##")]
    assert headings == ["## Part 1", "## Part 2: what to fix, in order", "### Fix now: the science and the evidence",
                        "### Also found, belongs to other checks", "### Before submission, once the code is final",
                        "### Looked at and set aside", "### Not checked"]
    assert "(SK-1, EV-6)" in report and "   2. Rerun on a disjoint split." in report
    assert f"      - Methods, now: “{quote}”; it would read: “We use separate folds.”" in report
    assert "      - Results, shown now: one shared split; instead: a disjoint split" in report
    doc = json.loads((folder / "findings.json").read_text(encoding="utf-8"))
    for record in doc["findings"]:
        assert record["evidence"][0]["quote"] in report
    assert doc["findings"][0]["detail"].endswith("(SK-1, EV-6)") and doc["findings"][2]["owner"] == "manuscript-integrity-check"
    check_module = stage_findings.stage_check()
    assert check_module.fatal(doc) == []
    assert stage_findings.main(args) == 0 and (folder / "findings.2.json").is_file()  # never over a registered file


def test_r7_r13_a_quote_the_manuscript_lacks_is_refused_before_writing(tmp_path: Path, capsys):
    items = tmp_path / "items.yaml"
    bad = _items("words the paper never says")
    bad["findings"][1]["options"] = ["one", "two"]
    items.write_text(yaml.safe_dump(bad), encoding="utf-8")
    code = stage_findings.main([str(items), "--run", str(tmp_path / "run"), "--skill", "manuscript-peer-review",
                                "--paper", str(RUN / "inputs/01-paper.md")])
    said = capsys.readouterr().out
    assert code == 1 and "the quote is not in the manuscript" in said and "options belong only to a decision" in said
    assert not (tmp_path / "run").exists()


def test_several_items_files_are_joined_in_order(tmp_path: Path):
    whole = _items("We explicitly hold out the same folds for validation and testing")
    first = {"findings": whole["findings"][:1], "dismissed": whole["dismissed"]}
    second = {"findings": whole["findings"][1:], "not_checked": whole["not_checked"]}
    paths = []
    for i, part in enumerate((first, second), 1):
        paths.append(tmp_path / f"items-{i}.yaml")
        paths[-1].write_text(yaml.safe_dump(part), encoding="utf-8")
    args = [*map(str, paths), "--run", str(tmp_path / "run"), "--skill", "manuscript-peer-review",
            "--paper", str(RUN / "inputs/01-paper.md")]
    assert stage_findings.main(args) == 0
    doc = json.loads((tmp_path / "run/manuscript-peer-review/findings.json").read_text(encoding="utf-8"))
    assert [f["id"] for f in doc["findings"]] == ["PR-1", "PR-2", "PR-3"]


def test_a_stage_object_reaches_findings_json_from_the_items_file_or_a_file_of_its_own(tmp_path: Path, capsys):
    items = _items("We explicitly hold out the same folds for validation and testing")
    items["story"] = {"tests": [{"name": "The stake", "result": "pass"}]}
    path = tmp_path / "items.yaml"
    path.write_text(yaml.safe_dump(items), encoding="utf-8")
    figures = tmp_path / "figures.json"
    figures.write_text(json.dumps({"items": [{"id": "figure-1", "verdict": "keep"}]}), encoding="utf-8")
    base = [str(path), "--run", str(tmp_path / "run"), "--skill", "manuscript-peer-review",
            "--paper", str(RUN / "inputs/01-paper.md")]
    assert stage_findings.main([*base, "--object", f"figures={figures}"]) == 0
    doc = json.loads((tmp_path / "run/manuscript-peer-review/findings.json").read_text(encoding="utf-8"))
    assert doc["story"] == items["story"] and doc["figures"] == {"items": [{"id": "figure-1", "verdict": "keep"}]}
    assert stage_findings.main([*base, "--object", f"story={figures}"]) == 2  # given twice
    assert stage_findings.main([*base, "--object", f"verdicts={figures}"]) == 2  # no such object
    assert "given twice" in capsys.readouterr().err


def test_a_summary_mostly_uncompared_is_said_so_with_its_strong_words(tmp_path: Path):
    paper = ("# Worms\n\n## Abstract\n\nWe demonstrate an unprecedented and extreme extension of male survival. "
             "These findings establish sex as a primary determinant of longevity.\n\n## Results\n\n"
             "Mutant males lived longer than wild-type males in three replicate assays.\n\n"
             "## Discussion\n\nThe effect needs a second allele.\n")
    result = guard.summary_check(paper)
    said = guard.summary_markdown(result)
    assert said.count("Only 0 of the three summary sentences share") == 1
    assert "Strong words: demonstrate, unprecedented, extreme" in said
