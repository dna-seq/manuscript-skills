"""manuscript-argument-map's argmap.py on a small hand-made map: the refusals, each structural flag, the loose
comparisons of groups and quantities, the findings it writes for the run, and the drawings."""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests/fixtures/argmap"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


argmap = _load("argmap", ROOT / "skills/manuscript-argument-map/scripts/argmap.py")
PAPER = (FIX / "paper.md").read_text(encoding="utf-8")


def _map() -> dict:
    return yaml.safe_load((FIX / "map.yaml").read_text(encoding="utf-8"))


def _kinds(doc: dict) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for f in argmap.check(doc):
        out.setdefault(f["kind"], []).append(f)
    return out


def test_the_map_is_refused_when_a_quote_is_not_the_papers():
    doc = _map()
    doc["nodes"][0]["quote"] = "words the paper never says"
    assert any("not in the paper" in p for p in argmap.refusals(doc, PAPER))


def test_a_design_belongs_on_a_supports_link_only():
    doc = _map()
    doc["links"][-1]["design"] = "observation"  # an attack
    assert any("on a supports link only" in p for p in argmap.refusals(doc, PAPER))


def test_each_structural_flag_fires_on_its_case():
    doc = _map()
    assert argmap.refusals(doc, PAPER) == []
    kinds = _kinds(doc)
    one_sided = kinds["comparison-one-sided"][0]["why"]
    assert one_sided.endswith("measured hermaphrodite mutant.")  # "Male mutants" is the measured "male mutant"
    assert kinds["general-from-one-system"][0]["nodes"][0] == "sex-determines-longevity"
    assert set(kinds["shallow"][0]["nodes"]) == {"lipids-drive-longevity", "sex-determines-longevity"}
    assert [f["nodes"] for f in kinds["unlinked"]] == [["ceiling-110-days"]]  # K4 answers an attack, so it is tied
    assert kinds["unlinked"][0]["severity"] == "info"
    assert "single-support" not in kinds  # C1 rests on the Results finding C4: a headline on its finding is no flag
    doc["nodes"][3]["section"] = "Discussion"
    assert "single-support" not in _kinds(doc)  # the headline in other words, in any section, is its own finding
    doc["nodes"][3]["quote"] = "Lipid stores set the pace of ageing"
    assert [f["nodes"] for f in _kinds(doc)["single-support"]] == [["males-live-fourfold-longer", "males-live-twice-as-long"]]  # never a root on one evidence


def test_the_design_on_the_link_decides_a_causal_claim():
    doc = _map()
    flag = _kinds(doc)["causal-from-observation"][0]
    assert flag["nodes"] == ["lipids-drive-longevity", "males-hold-more-lipid"] and flag["severity"] == "major"  # E2 is an intervention, not for C2
    doc["links"][2].pop("design")
    assert "causal-from-observation" not in _kinds(doc)


def test_quantities_compare_as_numbers_with_units():
    m = argmap.measure
    assert argmap.agree(m("fourfold", None), m("408", "%"))
    assert argmap.agree(m("4-fold", None), m("408%", None))
    assert argmap.agree(m("38", "%"), m("38.1", "%"))
    assert not argmap.agree(m("twofold", None), m("153", "%"))
    assert not argmap.agree(m("18", "days"), m("19", "days"))
    assert argmap.agree(m("6", "volumes"), m("6", "days")) is None  # two families: compared as written
    flag = _kinds(_map())["conflicting-quantity"][0]
    assert flag["severity"] == "major" and 'fourfold (the headline claim (Abstract): "Mutant males' in flag["why"]
    assert '2 fold (the claim (Results): "Mutant males live twice' in flag["why"]
    doc = _map()
    doc["nodes"][3]["quantity"] = {"name": "male extension", "value": "408", "unit": "%"}
    assert "conflicting-quantity" not in _kinds(doc)


def test_several_statements_against_one_claim_are_one_flag():
    flags = _kinds(_map())["unanswered-attack"]
    assert len(flags) == 1 and flags[0]["nodes"] == ["males-live-fourfold-longer", "double-mutant-late-survival", "double-mutant-hazard-ratio"] and flags[0]["node"] == "males-live-fourfold-longer"
    assert "Late survival was lower" in flags[0]["why"] and "hazard ratio" in flags[0]["why"]


def test_caveats_are_not_read_as_claims():
    kinds = _kinds(_map())
    flagged = {x for group in kinds.values() for f in group for x in f["nodes"] if f["kind"] != "unanswered-attack"}
    assert not flagged & {"housing-density", "double-mutant-late-survival", "double-mutant-hazard-ratio", "same-housing"}


def test_evidence_reported_but_never_shown_is_flagged():
    assert [f["nodes"] for f in _kinds(_map())["not-shown"]] == [["males-groom-less"]]


def test_a_step_that_carries_claims_with_nothing_under_it_is_flagged():
    flag = _kinds(_map())["unsupported-intermediate"][0]
    assert flag["nodes"] == ["male-lifespan-limit", "sex-determines-longevity"]


@pytest.mark.parametrize("a, b, same", [("Male mutants", "male mutant", True), ("daf-2 males", "male daf-2 mutants", True),
                                        ("Cellpose", "Cellpose-SAM", True), ("hermaphrodite mutant", "male mutant", False)])
def test_group_names_match_loosely(a: str, b: str, same: bool):
    assert argmap.same_group(a, b) is same


def test_the_stage_writes_its_findings_and_the_map_for_the_dashboard(tmp_path: Path):
    paper = tmp_path / "paper.md"
    shutil.copy(FIX / "paper.md", paper)
    run = tmp_path / "RUN"
    assert argmap.main(["findings", str(FIX / "map.yaml"), "--paper", str(paper), "--run", str(run)]) == 0
    folder = run / "manuscript-argument-map"
    doc = json.loads((folder / "findings.json").read_text(encoding="utf-8"))
    findings = doc["findings"]
    assert doc["skill"] == "manuscript-argument-map" and all(f["id"].startswith("AM-") for f in findings)
    assert {f["category"] for f in findings} == {"Claims and evidence"}
    assert {f["stage"] for f in findings} == {"writing"} and not any(f["decision"] for f in findings)
    by_summary = {f["summary"]: f for f in findings}
    causal = by_summary[argmap.SUMMARY["causal-from-observation"]]
    assert causal["severity"] == "major" and causal["quote"] == "Lipid accumulation drives this longevity"
    assert by_summary[argmap.SUMMARY["unlinked"]]["severity"] == "info"
    assert by_summary[argmap.SUMMARY["not-shown"]]["severity"] == "minor"
    check = _load("stage_check_argmap", ROOT / "skills/manuscript-dashboard/scripts/stage_check.py")
    inputs = [{"name": paper.name, "original": paper.as_posix(), "copy": paper.name, "marked": [PAPER],
               "clean": [PAPER]}]
    assert check.problems(doc, "manuscript-argument-map", folder, inputs) == []
    drawn = json.loads((folder / "argument-map.json").read_text(encoding="utf-8"))
    assert len(drawn["nodes"]) == 13 and drawn["links"][0] == {"source": "males-live-twice-as-long", "target": "males-live-fourfold-longer", "type": "supports"}
    assert {fid for f in drawn["flags"] for fid in f["finding_ids"]} == {f["id"] for f in findings}
    assert drawn["shape"]["max_depth"] == 2


def test_a_quote_is_given_back_in_the_papers_own_words():
    assert argmap.verbatim("mutant males LIVE fourfold longer", PAPER) == "Mutant males live fourfold longer"
    assert argmap.verbatim("two words", PAPER) is None


def test_the_graph_draws_every_node_and_marks_attacks():
    doc = _map()
    diagram = argmap.mermaid(doc, {"lipids-drive-longevity"})
    assert diagram.startswith("flowchart BT") and "n10 --> n0" in diagram and "linkStyle 7 stroke:#c0392b" in diagram
    assert "class n1 flagged" in diagram and 'n9>"Caveat: Housing density' in diagram
    assert 'n0["Headline claim: Mutant males live fourfold longer"]' in diagram


# --- the dashboard's Argument map tab ------------------------------------------------------------------------

DASH = ROOT / "skills/manuscript-dashboard"


def _run_with_map(tmp_path: Path) -> tuple[Path, Path]:
    paper = tmp_path / "paper.md"
    shutil.copy(FIX / "paper.md", paper)
    run = tmp_path / "RUN"
    assert argmap.main(["findings", str(FIX / "map.yaml"), "--paper", str(paper), "--run", str(run)]) == 0
    return run, paper


def _inventory(run: Path, collect) -> dict:
    """An inventory as collect writes one, from the stage's findings.json and its argument-map.json."""
    stage = json.loads((run / "manuscript-argument-map" / "findings.json").read_text(encoding="utf-8"))
    findings = [{**{k: f[k] for k in ("id", "category", "section", "summary", "severity", "stage", "quote", "detail",
                                       "action", "decision") if f.get(k) is not None},
                 "assessment": "candidate", "resolution": "open", "skills": ["manuscript-argument-map"],
                 "sources": [{"skill": "manuscript-argument-map", "id": f["id"]}],
                 "evidence": [{"path": f"manuscript-argument-map/{e['path']}", "quote": e["quote"]} for e in f["evidence"]]}
                for f in stage["findings"]]
    inventory = {"schema_version": 2, "title": "Worms live long", "run_id": "argmap-test", "scope": "The argument map.",
                 "coverage": [{"skill": "manuscript-argument-map", "status": "completed", "note": "The whole paper.",
                               "evidence": findings[0]["evidence"]}],
                 "findings": findings, "changes": [], "argument_map": collect.argument_map(run)}
    collect.link_argument_map(inventory)
    return inventory


def test_collect_reads_the_map_and_the_inventory_validates_it(tmp_path: Path):
    run, _ = _run_with_map(tmp_path)
    collect = _load("collect_argmap", DASH / "scripts/collect.py")
    viz = sys.modules["dashboard"]
    inventory = _inventory(run, collect)
    data = viz.Inventory.model_validate(inventory)
    assert data.argument_map and len(data.argument_map.nodes) == 13
    assert all(flag.finding_ids for flag in data.argument_map.flags)
    inventory["findings"] = inventory["findings"][1:]  # a flag whose finding was merged away keeps no link
    collect.link_argument_map(inventory)
    assert viz.Inventory.model_validate(inventory).argument_map.flags[0].finding_ids == []
    bad = json.loads((run / "manuscript-argument-map" / "argument-map.json").read_text(encoding="utf-8"))
    bad["links"].append({"source": "C1", "target": "NOPE", "type": "supports"})
    (run / "manuscript-argument-map" / "argument-map.json").write_text(json.dumps(bad), encoding="utf-8")
    assert collect.argument_map(run) is None
    assert collect.argument_map(tmp_path / "nowhere") is None


def test_the_dashboard_draws_the_map_offline(tmp_path: Path):
    run, _ = _run_with_map(tmp_path)
    collect = _load("collect_argmap_render", DASH / "scripts/collect.py")
    viz = sys.modules["dashboard"]
    source = run / "inventory.json"
    source.write_text(json.dumps(_inventory(run, collect)), encoding="utf-8")
    viz.render(source, tmp_path / "out")
    page = next((tmp_path / "out").glob("*.html")).read_text(encoding="utf-8")
    assert "['argmap', 'Argument map'" in page and '"argument_map"' in page
    assert "cdn." not in page.split('<script type="application/json"')[1].split("</script>", 2)[1]  # no network


def test_the_tab_script_compiles():
    quickjs = pytest.importorskip("quickjs")  # uv run --with quickjs pytest tests/test_argmap.py
    html = (DASH / "assets/dashboard.html").read_text(encoding="utf-8")
    script = html.split("<script>", 1)[1].split("</script>", 1)[0]
    assert "function argmapTab()" in script
    quickjs.Context().eval("(function () {" + script + "\n})")  # compiled, not run: there is no document here


SHIM = r"""
function El(tag) { this.tag = tag; this.children = []; this.attrs = {}; this.listeners = {}; this.style = {}; this.text = ''; }
El.prototype.append = function (...kids) { this.children.push(...kids); };
El.prototype.replaceChildren = function (...kids) { this.children = kids; };
El.prototype.setAttribute = function (k, v) { this.attrs[k] = String(v); };
El.prototype.addEventListener = function (t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); };
El.prototype.scrollIntoView = function () {};
El.prototype.focus = function () {};
El.prototype.fire = function (t) { for (const f of this.listeners[t] || []) f({key: 'Enter', preventDefault() {}}); };
var Node = El;
function walk(e, f) { f(e); for (const k of e.children || []) walk(k, f); }
const root = new El('section');
var document = {createElement: t => new El(t), createElementNS: (ns, t) => new El(t),
  createTextNode: t => { const e = new El('#text'); e.text = t; return e; },
  getElementById: id => { let hit = null; walk(root, e => { if (e.attrs && e.attrs.id === id) hit = e; }); return hit; }};
function h(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) { if (v == null || v === false) continue;
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v); }
  for (const kid of kids.flat(Infinity)) { if (kid == null || kid === false) continue; e.append(kid instanceof Node ? kid : document.createTextNode(String(kid))); }
  return e;
}
const plural = (n, one) => `${n} ${n === 1 ? one : one + 's'}`;
const link = (text, onclick) => h('button', {onclick}, text);
const sevBadge = s => h('span', null, s);
const motion = () => 'auto';
let tab = null, opened = null;
const selectTab = k => { tab = k; };
const openFinding = id => { opened = id; };
let openMapNode = null;
const panels = {argmap: root};
const inv = {argument_map: MAP};
"""


def test_the_tab_draws_folds_and_opens_nodes():
    """The tab's own code run with a small stand-in for the page: every node or its fold drawn, a fold unfolds, a
    node opens with its flags and their findings."""
    quickjs = pytest.importorskip("quickjs")
    html = (DASH / "assets/dashboard.html").read_text(encoding="utf-8")
    tab = html.split("  // ---------- argument map ----------", 1)[1].split("  // ---------- coverage ----------", 1)[0]
    nodes = [{"id": "R1", "kind": "claim", "root": True, "quote": "the headline", "section": "Abstract"},
             {"id": "C1", "kind": "claim", "quote": "a finding", "section": "Results"},
             {"id": "K1", "kind": "caveat", "quote": "a caveat"}, {"id": "U1", "kind": "evidence", "quote": "loose"}]
    nodes += [{"id": f"E{i}", "kind": "evidence", "quote": f"measure {i}", "shown_in": "none" if i == 3 else "Figure 1"}
              for i in range(150)]
    links = [{"source": "C1", "target": "R1", "type": "supports", "answered_by": []},
             {"source": "K1", "target": "C1", "type": "attacks", "answered_by": []}]
    links += [{"source": f"E{i}", "target": "C1", "type": "supports", "answered_by": []} for i in range(150)]
    flags = [{"kind": "not-shown", "nodes": ["E3"], "node": "E3", "why": "never shown", "severity": "minor",
              "finding_ids": ["AM-1"]}]
    data = {"paper": "p.md", "nodes": nodes, "links": links, "flags": flags,
            "shape": {"roots": [{"id": "R1", "depth": 2, "evidence": 150}], "median_depth": 2, "max_depth": 2}}
    ctx = quickjs.Context()
    ctx.eval(SHIM.replace("MAP", json.dumps(data)) + tab + r"""
      var ids = () => { const out = []; walk(root, e => { if (e.attrs && e.attrs.id && e.attrs.id.startsWith('am-node-')) out.push(e.attrs.id.slice(8)); }); return out; };
      var before = ids();
      var fold = before.find(i => i.startsWith('+'));
      document.getElementById('am-node-' + fold).fire('click');
      var after = ids();
      openMapNode('E3');
      var text = []; walk(root, e => { if (e.tag === '#text') text.push(e.text); });
      var found = null; walk(root, e => { if (e.tag === 'button' && e.children.some(k => k.text === 'AM-1')) found = e; });
      found.fire('click');
    """)
    before, after = ctx.eval("JSON.stringify(before)"), ctx.eval("JSON.stringify(after)")
    assert ctx.eval("fold") == "+C1@2" and "E5" not in json.loads(before) and "U1" in json.loads(before)
    assert "E5" in json.loads(after) and len(json.loads(after)) == 154
    assert ctx.eval("tab") == "argmap" and ctx.eval("opened") == "AM-1"
    assert "never shown" in ctx.eval("text.join(' ')")


# --- RM11: what the eight benchmark maps taught -----------------------------------------------------------------

def _node(nid: str, kind: str, quote: str, **extra) -> dict:
    return {"id": nid, "kind": kind, "quote": quote, "section": extra.pop("section", "Results"), **extra}


def _flags(nodes: list[dict], links: list[dict], paper: str | None = None) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for f in argmap.check({"nodes": nodes, "links": links}, paper):
        out.setdefault(f["kind"], []).append(f)
    return out


def test_background_the_paper_takes_as_known_asks_nothing_and_a_cited_root_is_minor():
    nodes = [_node("B0", "claim", "Ageing is universal", section="Abstract", background=True),
             _node("C1", "claim", "IIS inhibition extends life", root=True, section="Abstract"),
             _node("T1", "citation", "Kenyon 1993 showed it", section="Introduction")]
    links = [{"from": "T1", "to": "B0", "type": "supports"}, {"from": "T1", "to": "C1", "type": "supports"}]
    kinds = _flags(nodes, links)
    assert "unsupported" not in kinds  # a root on cited work alone is citation-only, minor, not unsupported
    assert [f["nodes"][0] for f in kinds["citation-only"]] == ["C1"] and kinds["citation-only"][0]["severity"] == "minor"
    nodes[0]["root"] = True
    assert any("background" in p for p in argmap.refusals({"nodes": nodes, "links": links}, "Ageing is universal"))


def test_number_words_above_twelve_and_unreadable_values_raise_no_conflict():
    m = argmap.measure
    assert argmap.agree(m("Eighteen", None), m("18", None))
    assert argmap.agree(m("twenty-five", "cohorts"), m("25", "cohorts"))
    assert argmap.agree(m("nearly fourfold", None), m("408", "%"))
    assert argmap.agree(m("95–97", "%"), m("97", "%")) and argmap.agree(m("95-97%", None), m("96", "%"))
    nodes = [_node("A7", "evidence", "Eighteen detransitioned", quantity={"name": "n", "value": "a dozen and a half"}),
             _node("E18", "evidence", "18 detransitioned", quantity={"name": "n", "value": "18"})]
    assert "conflicting-quantity" not in _flags(nodes, [])  # one side reads as no number: nothing claimed
    assert argmap.written({"value": "doubled", "unit": "fold"}) == "doubled"
    assert argmap.written({"value": "fourfold", "unit": "fold"}) == "fourfold"


def test_parts_that_do_not_add_up_to_their_total_are_flagged():
    nodes = [_node("E1", "evidence", "PC1 captured 42.89%", quantity={"name": "pc1", "value": "42.89", "unit": "%"}),
             _node("E2", "evidence", "PC2 captured 22.46%", quantity={"name": "pc2", "value": "22.46", "unit": "%"}),
             _node("E3", "evidence", "the first two captured 68.35%",
                   quantity={"name": "pc1 and pc2", "value": "68.35", "unit": "%", "parts": ["pc1", "pc2"]})]
    flag = _flags(nodes, [])["arithmetic"][0]
    assert flag["severity"] == "major" and flag["nodes"] == ["E3", "E1", "E2"] and "65.35" in flag["why"]
    nodes[2]["quantity"]["value"] = "65.35"
    assert "arithmetic" not in _flags(nodes, [])
    counts = [_node(f"N{i}", "evidence", f"group {i} counted", quantity={"name": f"g{i}", "value": v})
              for i, v in enumerate(["979", "739", "572"])]
    counts.append(_node("T", "evidence", "all samples counted", quantity={"name": "all", "value": "2,356",
                                                                         "parts": ["g0", "g1", "g2"]}))
    assert "2290" in _flags(counts, [])["arithmetic"][0]["why"]
    nodes[2]["quantity"]["parts"] = ["pc1"]
    assert any("two or more" in p for p in argmap.refusals({"nodes": nodes, "links": []}, ""))


def test_an_answer_at_a_looser_threshold_is_no_answer():
    nodes = [_node("C1", "claim", "the SES gap closes at seven"),
             _node("K5", "caveat", "no significant interaction at a 95% confidence level"),
             _node("E23", "evidence", "the interaction was significant at a 90% confidence level")]
    links = [{"from": "K5", "to": "C1", "type": "attacks", "answered_by": ["E23"]}]
    flag = _flags(nodes, links)["unanswered-attack"][0]
    assert flag["nodes"] == ["C1", "K5", "E23"] and "looser threshold" in flag["why"]
    nodes[2]["quote"] = "a mixed model with the child as a random effect gave p = 0.01"
    assert "unanswered-attack" not in _flags(nodes, links)


def test_a_headline_list_item_the_results_never_report_is_flagged():
    paper = ("# Variants in a patient with microcephaly and brittle hair\n\n## Abstract\n\n### Results\n\n"
             "We present a patient with short stature, microcephaly, brittle hair, and ataxia.\n\n## Results\n\n"
             "He has short stature (-3 SD). Brittle hair is shown in Figure 1. Gait was unsteady with ataxia.\n\n"
             "## Discussion\n\nMicrocephaly is known in other synthetase diseases.\n")
    nodes = [_node("RP", "claim", "a patient with short stature, microcephaly, brittle hair, and ataxia", root=True,
                   section="Abstract")]
    flag = _flags(nodes, [], paper)["absent-from-results"][0]
    assert flag["why"].startswith("The claim names microcephaly;") and flag["severity"] == "major"
    assert "absent-from-results" not in _flags(nodes, [])  # without the paper's text it is not checked
    assert "absent-from-results" not in _flags(nodes, [], paper.replace("## Results", "## Findings"))


def test_an_observational_step_above_an_intervention_decides_the_causal_claim():
    nodes = [_node("RD", "claim", "depleted function leads to the disease", root=True, type="causal",
                   section="Discussion"),
             _node("CF", "claim", "the variant abolishes function", type="causal"),
             _node("E15", "evidence", "the variant did not rescue yeast growth", design="intervention")]
    links = [{"from": "E15", "to": "CF", "type": "supports"}, {"from": "CF", "to": "RD", "type": "supports"}]
    assert "causal-from-observation" not in _flags(nodes, links)  # the yeast changed the variant
    links[1]["design"] = "observation"  # nothing changed the patient's function and watched the disease follow
    flag = _flags(nodes, links)["causal-from-observation"][0]
    assert flag["nodes"] == ["RD", "E15"] and flag["severity"] == "major"


def test_a_negated_group_is_not_the_group_and_a_cited_side_is_measured():
    assert not argmap.same_group("DNase treatment", "no DNase treatment")
    assert not argmap.same_group("treated", "untreated")
    nodes = [_node("D1", "claim", "lower than the 63% of a Dutch study", type="comparative", compares=["NCGI", "Dutch"]),
             _node("E3", "evidence", "GnRHa in 135 of 1258", about=["NCGI cohort"]),
             _node("T9", "citation", "a Dutch study reported 63%", about=["Dutch cohort"])]
    links = [{"from": "E3", "to": "D1", "type": "supports"}, {"from": "T9", "to": "D1", "type": "supports"}]
    assert "comparison-one-sided" not in _flags(nodes, links)
    nodes[2]["about"] = []
    assert "comparison-one-sided" in _flags(nodes, links)


def test_a_hedged_guess_is_not_read_as_a_causal_claim_from_observation():
    nodes = [_node("D9", "claim", "it could be related to earlier puberty", type="causal", strength="hedged",
                   section="Discussion"),
             _node("E11", "evidence", "the difference was significant", design="observation")]
    links = [{"from": "E11", "to": "D9", "type": "supports"}]
    assert "causal-from-observation" not in _flags(nodes, links)
    nodes[0]["strength"] = "plain"
    assert "causal-from-observation" not in _flags(nodes, links)  # "could" in the quote is a guess, whatever the field
    nodes[0]["quote"] = "it is related to earlier puberty"
    assert "causal-from-observation" in _flags(nodes, links)
    root = [_node("R", "claim", "Lipid loss can extend lifespan", type="causal", strength="plain", root=True,
                  section="Abstract"), nodes[1]]
    assert "causal-from-observation" not in _flags(root, [{"from": "E11", "to": "R", "type": "supports"}])


def test_many_flags_of_one_kind_under_one_root_are_one_finding():
    nodes = [_node("R", "claim", "technical factors drive the profiles", root=True, section="Abstract",
                   type="descriptive")]
    links = []
    for i in range(5):
        nodes += [_node(f"C{i}", "claim", f"factor {i} drives variation", type="causal"),
                  _node(f"E{i}", "evidence", f"factor {i} correlated with PC{i}", design="observation")]
        links += [{"from": f"E{i}", "to": f"C{i}", "type": "supports"}, {"from": f"C{i}", "to": "R", "type": "supports"}]
    doc = {"nodes": nodes, "links": links}
    paper = " ".join(n["quote"] for n in nodes)
    flags = argmap.check(doc)
    assert len([f for f in flags if f["kind"] == "causal-from-observation"]) == 5
    items = argmap.finding_items(doc, flags, paper)["findings"]
    grouped = [i for i in items if i["summary"].startswith("5 causal claims")]
    detail = grouped[0]["detail"]
    assert len(grouped) == 1 and "factor 0 drives variation" in detail and "factor 4 drives variation" in detail
    assert "C0" not in detail and 'under the headline claim "technical factors' in detail
    assert all(f["finding_ids"] == [grouped[0]["id"]] for f in flags if f["kind"] == "causal-from-observation")
    assert grouped[0]["quote"] == "factor 0 drives variation"


def test_an_am_finding_on_another_stages_passage_folds_into_it(tmp_path: Path):
    run, _ = _run_with_map(tmp_path)
    collect = _load("collect_argmap_fold", DASH / "scripts/collect.py")
    viz = sys.modules["dashboard"]
    inventory = _inventory(run, collect)
    causal = next(f for f in inventory["findings"] if f["quote"] == "Lipid accumulation drives this longevity")
    ic = {**{k: causal[k] for k in ("category", "section", "stage", "evidence")}, "id": "IC-7", "severity": "minor",
          "summary": "Lipid accumulation is written as the cause; the data show it alongside.",
          "quote": "Lipid accumulation drives this longevity", "detail": "Only stains were compared.",
          "action": "Word it as an association.", "decision": False, "assessment": "candidate", "resolution": "open",
          "skills": ["manuscript-integrity-check"], "sources": [{"skill": "manuscript-integrity-check", "id": "IC-7"}]}
    other = {**ic, "id": "IC-8", "quote": "We identify a ceiling", "summary": "Another point.",
             "sources": [{"skill": "manuscript-integrity-check", "id": "IC-8"}]}
    inventory["findings"] += [ic, other]
    inventory["coverage"].append({**inventory["coverage"][0], "skill": "manuscript-integrity-check"})
    inventory["decisions"] = [{"id": "D1", "summary": "Reword the lipid claim", "finding_ids": [causal["id"]]}]
    before = len(inventory["findings"])
    folded = collect.fold_argument_map(inventory)
    assert {"finding": causal["id"], "into": "IC-7", "words": 5} in folded
    assert {f["into"] for f in folded} == {"IC-7"}  # every AM point on that passage, none on IC-8's
    assert len(inventory["findings"]) == before - len(folded)
    kept = next(f for f in inventory["findings"] if f["id"] == "IC-7")
    assert kept["skills"] == ["manuscript-argument-map", "manuscript-integrity-check"]
    assert kept["severity"] == "minor" and kept["summary"].startswith("Lipid accumulation is written")
    assert f"The argument map raises this passage too ({causal['id']})" in kept["detail"]
    assert {"skill": "manuscript-argument-map", "id": causal["id"]} in kept["sources"]
    assert inventory["decisions"][0]["finding_ids"] == ["IC-7"]
    collect.link_argument_map(inventory)
    flag = next(f for f in inventory["argument_map"]["flags"] if f["kind"] == "causal-from-observation")
    assert flag["finding_ids"] == ["IC-7"]  # the map's flag now opens the finding it was folded into
    viz.Inventory.model_validate(inventory)
    assert collect.same_passage("a b c d e f g h i", "x a b c d e f g h i y") == 9
    assert collect.same_passage("could help select the right patients for immunotherapy",
                                "may help select the right patients for dasatinib treatment") == 0


def test_a_large_map_opens_on_one_headline_claim_and_shows_the_whole_on_request():
    """A map over 40 nodes with several roots opens on the root with the largest part (read one headline at a time);
    "Whole map" shows every node; opening a node of another part moves there. Evidence sits one row under its claim."""
    quickjs = pytest.importorskip("quickjs")
    html = (DASH / "assets/dashboard.html").read_text(encoding="utf-8")
    tab = html.split("  // ---------- argument map ----------", 1)[1].split("  // ---------- coverage ----------", 1)[0]
    nodes = [{"id": "R1", "kind": "claim", "root": True, "quote": "the first headline"},
             {"id": "R2", "kind": "claim", "root": True, "quote": "the second headline"},
             {"id": "C1", "kind": "claim", "quote": "a finding"}, {"id": "C2", "kind": "claim", "quote": "another"},
             {"id": "C3", "kind": "claim", "quote": "a deeper step"}]
    nodes += [{"id": f"E{i}", "kind": "evidence", "quote": f"measure {i}"} for i in range(40)]
    links = [{"source": "C1", "target": "R1", "type": "supports"}, {"source": "C2", "target": "R2", "type": "supports"},
             {"source": "C3", "target": "C2", "type": "supports"}, {"source": "E39", "target": "R2", "type": "supports"}]
    links += [{"source": f"E{i}", "target": "C1" if i < 30 else "C3", "type": "supports"} for i in range(39)]
    data = {"paper": "p.md", "nodes": nodes, "links": [{**l, "answered_by": []} for l in links], "flags": [],
            "shape": {"roots": [{"id": "R1", "depth": 2, "evidence": 30}, {"id": "R2", "depth": 3, "evidence": 10}],
                      "median_depth": 2, "max_depth": 3}}
    ctx = quickjs.Context()
    ctx.eval(SHIM.replace("MAP", json.dumps(data)) + tab + r"""
      var ids = () => { const out = []; walk(root, e => { if (e.attrs && e.attrs.id && e.attrs.id.startsWith('am-node-')) out.push(e.attrs.id.slice(8)); }); return out; };
      var ys = () => { const out = {}; walk(root, e => { if (e.attrs && e.attrs.id && e.attrs.id.startsWith('am-node-')) out[e.attrs.id.slice(8)] = +e.attrs.transform.split(',')[1].replace(')', ''); }); return out; };
      var first = ids();
      var whole = null; walk(root, e => { if (e.tag === 'button' && e.children.some(k => k.text === 'Whole map')) whole = e; });
      whole.fire('click');
      var all = ids(), rows = ys();
      var r1 = null; walk(root, e => { if (e.tag === 'button' && e.amScope === 'R1') r1 = e; });
      r1.fire('click');
      openMapNode('C3');
      var moved = ids();
    """)
    first, all_, moved = (json.loads(ctx.eval(f"JSON.stringify({v})")) for v in ("first", "all", "moved"))
    assert "R1" in first and "R2" not in first and "C3" not in first  # R1 holds the larger part
    assert {"R1", "R2", "C1", "C2", "C3", "E39"} <= set(all_)
    rows = json.loads(ctx.eval("JSON.stringify(rows)"))
    assert rows["E39"] == rows["C2"] and rows["E39"] > rows["R2"]  # one row under the root it carries, not the bottom
    assert "C3" in moved and "R2" in moved and "R1" not in moved  # opening C3 moved to R2's part


def test_the_graph_page_draws_one_diagram_per_root_claim(tmp_path: Path):
    out = tmp_path / "graph.html"
    assert argmap.main(["graph", str(FIX / "map.yaml"), "--html", str(out)]) == 0
    page = out.read_text(encoding="utf-8")
    assert page.count("<pre class='mermaid'>") == 4  # the three headline claims, and the nodes under no root
    assert "<h2>Headline claim: Mutant males live fourfold longer</h2>" in page and "Under no root claim" in page
    part = argmap.mermaid(_map(), set(), argmap.part_of(_map(), "lipids-drive-longevity"))
    assert "n6(" in part and "n5(" not in part and "class n1 claim" in part


def test_a_node_is_named_in_words_and_shown_by_its_words():
    doc = _map()
    doc["nodes"][0]["id"] = "C1"
    doc["links"] = [{**link, "to": "C1"} if link["to"] == "males-live-fourfold-longer" else link for link in doc["links"]]
    assert any("name the node in words" in p for p in argmap.refusals(doc, PAPER))
    for code in ("E5", "CT1", "K-3", "R", "pc"):
        assert not argmap.word_id(code)
    assert argmap.word_id("bin-width-causes-swap") and argmap.word_id("male-median-lifespan-408")
    items = argmap.finding_items(_map(), argmap.check(_map(), PAPER), PAPER)["findings"]
    texts = " ".join(f"{i['detail']} {' '.join(i.get('looked_in') or [])}" for i in items)
    ids = {n["id"] for n in _map()["nodes"]}
    assert not [x for x in ids if x in texts]  # a reader meets the node's kind, section and words, never its id
    assert "the headline claim (Abstract)" in texts


def test_the_procedure_and_the_scene_raise_no_structural_flags():
    """A Methods step carries what was done (no unsupported step under it), and Introduction, Abstract, case history
    and Methods prose tied to nothing is not flagged; a future-work sentence supports nothing."""
    nodes = [_node("R", "claim", "the segmentation is accurate in three dimensions", root=True, section="Abstract",
                   type="descriptive", strength="plain"),
             _node("M1", "claim", "models were trained on the full stack", section="Methods",
                   type="descriptive", strength="plain"),
             _node("E1", "evidence", "accuracy was 0.91 on held-out stacks", section="Results"),
             _node("I1", "claim", "segmentation underlies most imaging studies", section="Introduction"),
             _node("H1", "claim", "the patient presented at age four", section="Case presentation"),
             _node("F1", "claim", "future studies will test other tissues", section="Discussion")]
    links = [{"from": "M1", "to": "R", "type": "supports"}, {"from": "E1", "to": "R", "type": "supports"},
             {"from": "F1", "to": "R", "type": "supports"}]
    flags = _flags(nodes, links)
    assert "unsupported-intermediate" not in flags and "unlinked" not in flags
    nodes[1]["section"] = "Results"
    assert "unsupported-intermediate" in _flags(nodes, links)
    assert argmap.supporters_of({"nodes": nodes, "links": links})["R"] == ["M1", "E1"]  # F1 left out


def test_a_root_of_the_introduction_is_background_not_an_unsupported_headline():
    nodes = [_node("I", "claim", "loss of autophagy shortens life", root=True, section="Introduction", type="causal")]
    assert "unsupported" not in _flags(nodes, [])
    nodes[0]["section"] = "Abstract"
    assert "unsupported" in _flags(nodes, [])


def test_ranges_word_forms_and_quotes_kept_whole():
    assert argmap.agree(argmap.measure("between 0.1 and 0.9", None), argmap.measure("0.1 - 0.9", None))
    assert argmap.agree(argmap.measure("from 10 to 20", "mg"), argmap.measure("15", "mg"))
    assert not argmap.absent_from("ataxia", "Gait was ataxic in two patients.")
    assert not argmap.absent_from("epilepsy", "Both had epileptic seizures.")
    assert argmap.absent_from("hypotonia", "Gait was ataxic in two patients.")
    paper = "Of the cohort, most responded (37%) within a week."
    assert argmap.verbatim("most responded (37%)", paper) == "most responded (37%)"
    assert argmap.verbatim("most responded (37", paper) == "most responded (37%)"
    assert argmap.clip("word " * 50, 30).endswith("word [...]") and len(argmap.clip("word " * 50, 30)) <= 36


def test_a_flag_becomes_a_finding_only_after_a_second_reading_holds_it(tmp_path: Path):
    paper = tmp_path / "paper.md"
    shutil.copy(FIX / "paper.md", paper)
    run = tmp_path / "RUN"
    sheet = tmp_path / "reading.yaml"
    assert argmap.main(["reading", str(FIX / "map.yaml"), "--paper", str(paper), "--out", str(sheet)]) == 0
    reading = yaml.safe_load(sheet.read_text(encoding="utf-8"))
    ids = list(reading["readings"])
    assert ids and all(i.startswith("AM-") for i in ids)
    entry = reading["readings"][ids[0]]
    assert set(entry) >= {"claim", "undermined_by", "answered", "change"} and entry["claim"] is None
    # Every item read: the causal one held (its claim and what undermines it quoted, no answer, a change); one answered
    # elsewhere; the rest with no undermining passage. Only the first becomes a finding.
    doc = yaml.safe_load((FIX / "map.yaml").read_text(encoding="utf-8"))
    items = argmap.finding_items(doc, argmap.check(doc, PAPER), PAPER)["findings"]
    causal = next(i["id"] for i in items if i["summary"] == argmap.SUMMARY["causal-from-observation"])
    answered = next(i["id"] for i in items if i["id"] != causal)
    for iid in ids:
        reading["readings"][iid] = {"claim": None, "undermined_by": None, "answered": None, "change": None}
    reading["readings"][causal] = {"claim": "Lipid accumulation drives this longevity",
                                   "undermined_by": "Lipid accumulation drives this longevity",
                                   "answered": None, "change": "Say the data show an association."}
    reading["readings"][answered] = {"claim": "Lipid accumulation drives this longevity",
                                     "undermined_by": "Lipid accumulation drives this longevity",
                                     "answered": "Lipid accumulation drives this longevity", "change": None}
    sheet.write_text(yaml.safe_dump(reading), encoding="utf-8")
    assert argmap.main(["findings", str(FIX / "map.yaml"), "--paper", str(paper), "--run", str(run),
                        "--reading", str(sheet)]) == 0
    folder = run / "manuscript-argument-map"
    findings = json.loads((folder / "findings.json").read_text(encoding="utf-8"))["findings"]
    assert [f["id"] for f in findings] == [causal]
    assert findings[0]["action"] == "Say the data show an association."
    record = json.loads((folder / "argument-map.json").read_text(encoding="utf-8"))
    held = [f for f in record["flags"] if f.get("graph_only")]
    assert held and all(not f.get("finding_ids") for f in held)  # still drawn on the graph, linked to no finding
    assert any("answered" in f["graph_only"] for f in held)
    collect = _load("collect_argmap_gate", DASH / "scripts/collect.py")
    viz = sys.modules["dashboard"]
    data = viz.Inventory.model_validate(_inventory(run, collect))  # the dashboard takes a flag kept on the graph
    assert any(flag.graph_only for flag in data.argument_map.flags)


def test_an_answer_beside_a_change_is_partial_and_the_item_is_kept():
    doc = yaml.safe_load((FIX / "map.yaml").read_text(encoding="utf-8"))
    items = argmap.finding_items(doc, argmap.check(doc, PAPER), PAPER)["findings"]
    claim = "Lipid accumulation drives this longevity"
    readings = {i["id"]: {"claim": None} for i in items}
    readings[items[0]["id"]] = {"claim": claim, "undermined_by": claim, "answered": claim,
                                "change": "Name what the answer leaves open."}
    kept, held, problems = argmap.gate(items, readings, PAPER)
    assert not problems and [k["id"] for k in kept] == [items[0]["id"]]
    assert kept[0]["action"] == "Name what the answer leaves open." and "answers it in part" in kept[0]["detail"]


def test_a_second_reading_with_an_item_missing_or_a_quote_the_paper_lacks_is_refused(tmp_path: Path):
    paper = tmp_path / "paper.md"
    shutil.copy(FIX / "paper.md", paper)
    sheet = tmp_path / "reading.yaml"
    assert argmap.main(["reading", str(FIX / "map.yaml"), "--paper", str(paper), "--out", str(sheet)]) == 0
    reading = yaml.safe_load(sheet.read_text(encoding="utf-8"))
    first, *rest = list(reading["readings"])
    reading["readings"] = {first: {"claim": "words the paper never had at all", "undermined_by": None,
                                   "answered": None, "change": None}}
    sheet.write_text(yaml.safe_dump(reading), encoding="utf-8")
    run = tmp_path / "RUN"
    assert argmap.main(["findings", str(FIX / "map.yaml"), "--paper", str(paper), "--run", str(run),
                        "--reading", str(sheet)]) == 2
    assert not (run / "manuscript-argument-map" / "findings.json").exists()


def test_a_kept_item_quotes_the_claim_its_reading_is_about():
    doc = yaml.safe_load((FIX / "map.yaml").read_text(encoding="utf-8"))
    items = argmap.finding_items(doc, argmap.check(doc, PAPER), PAPER)["findings"]
    claim = "Lipid accumulation drives this longevity"
    item = {**items[0], "quote": "a headline node's words"}
    kept, _, problems = argmap.gate([item], {item["id"]: {"claim": claim, "undermined_by": claim, "change": "Say so."}},
                                    PAPER)
    assert not problems and claim in kept[0]["quote"]


def test_a_finding_that_absorbed_a_map_finding_takes_the_next_on_its_passage(tmp_path: Path):
    """An explicit merge put one AM finding into a referee's concern; a second AM finding on the same passage folds
    into that concern too, rather than staying apart."""
    run, _ = _run_with_map(tmp_path)
    collect = _load("collect_argmap_fold_merged", DASH / "scripts/collect.py")
    inventory = _inventory(run, collect)
    causal = next(f for f in inventory["findings"] if f["quote"] == "Lipid accumulation drives this longevity")
    merged = {**causal, "id": "PR-22", "summary": "A referee's concern on the lipid claim.",
              "skills": ["manuscript-argument-map", "manuscript-peer-review"],
              "sources": [{"skill": "manuscript-peer-review", "id": "PR-22"}, {"skill": "manuscript-argument-map", "id": "AM-19"}]}
    inventory["findings"].append(merged)
    folded = collect.fold_argument_map(inventory)
    assert {"finding": causal["id"], "into": "PR-22", "words": 5} in folded


def test_collect_proposes_merges_for_two_stages_on_one_passage(tmp_path: Path):
    collect = _load("collect_merge_candidates", DASH / "scripts/collect.py")
    base = {"severity": "minor", "summary": "s", "decision": False}
    findings = [
        {**base, "id": "IC-3", "quote": "Lipid accumulation drives this longevity in worms", "skills": ["manuscript-integrity-check"]},
        {**base, "id": "PR-3", "severity": "major", "quote": "Lipid accumulation drives this longevity in worms",
         "skills": ["manuscript-peer-review"]},
        {**base, "id": "IC-4", "quote": "Lipid accumulation drives this longevity in worms", "skills": ["manuscript-integrity-check"]},
        {**base, "id": "AM-1", "quote": "Lipid accumulation drives this longevity in worms", "skills": ["manuscript-argument-map"]},
        {**base, "id": "RF-9", "quote": "An unrelated sentence about the reference list here", "skills": ["manuscript-reference-check"]},
    ]
    (group,) = collect.merge_candidates(findings)
    assert (group["keep"], group["ids"]) == ("PR-3", ["IC-3", "IC-4"])
    assert "manuscript-integrity-check and manuscript-peer-review" in group["why"]


def test_collect_says_when_an_option_differs_from_the_last_collection(tmp_path: Path):
    collect = _load("collect_changed_options", DASH / "scripts/collect.py")
    (tmp_path / "findings.json").write_text(json.dumps({"title": "T", "manuscript": {"version": ""}}), encoding="utf-8")
    now = {"title": "T", "manuscript": {"version": "v0.3"}}
    (warning,) = collect.changed_options(tmp_path / "findings.2.json", now)
    assert "--version 'v0.3'" in warning and "findings.json with ''" in warning
    assert collect.changed_options(tmp_path / "findings.2.json", {"title": "T", "manuscript": {"version": ""}}) == []


def test_the_mapper_and_the_second_reader_get_a_folder_and_a_brief(tmp_path: Path, capsys):
    """Neither agent can be asked to run a command: each folder holds what it reads, a brief and the file it fills;
    the reader never sees the map; a folder that holds anything is never written into."""
    paper = tmp_path / "draft.md"
    shutil.copy(FIX / "paper.md", paper)
    mapper = tmp_path / "mapper"
    assert argmap.main(["workspace", "mapper", "--paper", str(paper), "--into", str(mapper)]) == 0
    told = json.loads(capsys.readouterr().out)
    assert sorted(p.name for p in mapper.iterdir()) == ["brief.md", "method.md", "paper.md"]
    assert told["expect"] == "argument.yaml" and "--expect argument.yaml" in told["run_with"]
    brief = (mapper / "brief.md").read_text(encoding="utf-8")
    assert "paper: paper.md" in brief
    # A CLI that opens files only through a shell (Codex) must not be told to run no command: it then reads nothing.
    for text in (argmap.MAPPER_BRIEF, argmap.READER_BRIEF):
        assert "Run no command" not in text and "shell commands such as `cat`" in " ".join(text.split())
    assert (mapper / "paper.md").read_text(encoding="utf-8") == PAPER
    with pytest.raises(SystemExit):
        argmap.main(["workspace", "mapper", "--paper", str(paper), "--into", str(mapper)])
    reader = tmp_path / "reader"
    assert argmap.main(["workspace", "reader", "--map", str(FIX / "map.yaml"), "--paper", str(paper),
                        "--into", str(reader)]) == 0
    told = json.loads(capsys.readouterr().out)
    assert sorted(p.name for p in reader.iterdir()) == ["brief.md", "paper.md", "reading.yaml"]
    assert told["expect"] == "reading.yaml" and "--reading" in told["then"]
    assert yaml.safe_load((reader / "reading.yaml").read_text(encoding="utf-8"))["readings"]
    with pytest.raises(SystemExit):
        argmap.main(["workspace", "reader", "--paper", str(paper), "--into", str(tmp_path / "r2")])


def test_the_dashboard_names_the_runs_paper_whatever_the_maps_paper_field_says(tmp_path: Path, capsys):
    """A map written in a seat's folder says `paper: paper.md`; the run's record names the paper it was checked on."""
    doc = _map()
    doc["paper"] = "paper.md"
    mapped = tmp_path / "argument.yaml"
    mapped.write_text(yaml.safe_dump(doc), encoding="utf-8")
    paper = tmp_path / "draft.md"
    shutil.copy(FIX / "paper.md", paper)
    run = tmp_path / "RUN"
    assert argmap.main(["findings", str(mapped), "--paper", str(paper), "--run", str(run)]) == 0
    drawn = json.loads((run / "manuscript-argument-map" / "argument-map.json").read_text(encoding="utf-8"))
    assert drawn["paper"] == "draft.md"
    capsys.readouterr()
    assert argmap.main(["check", str(mapped), "--paper", str(paper), "--md", str(tmp_path / "flags.md")]) == 0
    assert "flag(s) written to" in capsys.readouterr().out


def test_evidence_that_spans_many_systems_or_names_none_is_no_one_system_flag():
    """A consortium's dataset across many tissues is one node but many systems; evidence naming no system is unknown."""
    def general_flags(edit) -> list:
        doc = _map()
        for n in doc["nodes"]:
            if n["id"] in ("male-median-lifespan-408", "males-hold-more-lipid", "males-groom-less"):
                edit(n)
        return _kinds(doc).get("general-from-one-system", [])

    assert general_flags(lambda n: None)  # every line in e1370: one system
    assert not general_flags(lambda n: n.update(spans="34 tissue groups"))
    assert not general_flags(lambda n: n.update(system=["e1370", "e1368"]))
    assert not general_flags(lambda n: n.pop("system"))  # nothing named: not known to be one
    assert general_flags(lambda n: n.update(spans="one tissue"))  # a span of one is still one


def test_systems_and_spans_reach_the_dashboard_as_one_line():
    n = {"system": ["GTEx", "TCGA"], "spans": "34 tissue groups"}
    assert argmap.shown_system(n) == "GTEx, TCGA (34 tissue groups)"
    assert argmap.shown_system({"spans": "twelve cohorts"}) == "twelve cohorts"
    assert argmap.span_count({"spans": "twelve cohorts"}) == 12 and argmap.span_count({"spans": "1,200 donors"}) == 1200
