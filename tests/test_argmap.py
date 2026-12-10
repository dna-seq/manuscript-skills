"""The experimental argument map's checker on a small hand-made map (branch experiment/argument-trees)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests/fixtures/argmap"
spec = importlib.util.spec_from_file_location("argmap", ROOT / "skills/manuscript-argument-map/scripts/argmap.py")
argmap = importlib.util.module_from_spec(spec)
sys.modules["argmap"] = argmap
spec.loader.exec_module(argmap)


def _map() -> dict:
    return yaml.safe_load((FIX / "map.yaml").read_text(encoding="utf-8"))


def test_the_map_is_refused_when_a_quote_is_not_the_papers():
    doc = _map()
    doc["nodes"][0]["quote"] = "words the paper never says"
    assert any("not in the paper" in p for p in argmap.refusals(doc, (FIX / "paper.md").read_text(encoding="utf-8")))


def test_each_structural_flag_fires_on_its_case():
    doc = _map()
    assert argmap.refusals(doc, (FIX / "paper.md").read_text(encoding="utf-8")) == []
    kinds = {f["kind"]: f for f in argmap.check(doc)}
    assert "hermaphrodite mutant" in kinds["comparison-one-sided"]["why"]
    assert kinds["causal-from-observation"]["nodes"][0] == "C2"
    assert kinds["general-from-one-system"]["nodes"][0] == "C3"
    assert "4 fold" in kinds["conflicting-quantity"]["why"] and "2 fold" in kinds["conflicting-quantity"]["why"]
    assert kinds["unanswered-attack"]["nodes"] == ["A1", "C1"]
    assert kinds["unlinked"]["nodes"] == ["E3"]
    assert set(kinds["shallow"]["nodes"]) == {"C2", "C3"}


def test_the_graph_draws_every_node_and_marks_attacks():
    doc = _map()
    diagram = argmap.mermaid(doc, {"C2"})
    assert diagram.startswith("flowchart BT") and "A1 --> C1" in diagram and "linkStyle 4 stroke:#c0392b" in diagram
    assert "class C2 flagged" in diagram
