"""The claim guard reads a claim word with its grammar (RM19 R25): sentences from several fields that it read as
claims, an attribution a data provider prescribes, and a false reading recorded as reviewed, not as a request."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("guard_r25", ROOT / "skills/manuscript-prose-edit/scripts/guard.py")
guard = importlib.util.module_from_spec(spec)
sys.modules["guard_r25"] = guard
spec.loader.exec_module(guard)


def names(text: str, rungs) -> list[str]:
    return [name for _, name, _ in guard._ladder(text, rungs)]


@pytest.mark.parametrize("sentence", [
    "We plotted the shown samples against age.",                      # a participle before its noun
    "The demonstrated pathway is drawn in grey.",
    "Expression was not shown to change with dose.",                 # under negation
])
def test_no_demonstration_claim(sentence: str):
    assert "demonstration" not in names(sentence, guard.EVIDENTIAL)


@pytest.mark.parametrize("sentence", [
    "The predicted value is defined as the mean of the ten runs.",   # inside a definition
    "We subtract the predicted age from the chronological age.",     # a participle before its noun
])
def test_no_prediction_claim(sentence: str):
    assert "prediction" not in names(sentence, guard.CAUSAL)


@pytest.mark.parametrize("sentence", [
    "Stroke is the second cause of death in this region.",
    "Falls are a leading cause of disability among older adults.",
])
def test_a_ranked_cause_is_no_causation(sentence: str):
    assert "causation" not in names(sentence, guard.CAUSAL)


def test_claims_still_read_where_the_grammar_makes_one():
    assert "demonstration" in names("These results show that the effect persists.", guard.EVIDENTIAL)
    assert "demonstration" in names("We have shown that age predicts loss.", guard.EVIDENTIAL)
    assert "prediction" in names("Methylation predicted survival in both cohorts.", guard.CAUSAL)
    assert "causation" in names("Smoking causes lung cancer.", guard.CAUSAL)


def test_a_count_with_all_is_no_generality():
    text = "The marker rose in all 34 tissue groups and across all 12 cohorts."
    assert not [n for n, rx in guard.GENERALITY if n == "generality" and rx.search(text)]
    assert any(n == "generality" and rx.search("The marker rose in all tissues.") for n, rx in guard.GENERALITY)


def _sentence(text: str, section: str = "Acknowledgements"):
    return next(s for s in guard.segment(f"# P\n\n## {section}\n\n{text}\n") if text.split()[0] in s.text)


def test_a_provider_attribution_is_no_declaration_and_this_work_funding_still_is():
    assert not guard._declares(_sentence("Data were obtained from the Atlas Project, which is funded by the Fund."))
    assert not guard._declares(_sentence("The Example Biobank is supported by the Council.", "Data availability"))
    assert guard._declares(_sentence("This work was funded by the Fund (grant 12)."))
    assert guard._declares(_sentence("Data were obtained from the Atlas Project, funded by the Fund.", "Funding"))


def test_reviewed_entries_record_a_false_reading_and_are_not_requests():
    entries = guard.parse_authorisations([{"passage": "samples rise with age", "reviewed": "not a claim change",
                                           "reason": "a description of the plot"}])
    assert entries[0]["reviewed"] == "a description of the plot" and entries[0]["findings"] == []
    with pytest.raises(ValueError, match="reason"):
        guard.parse_authorisations([{"passage": "samples rise with age", "reviewed": "not a claim change"}])
    change = {"token": None, "kind": "evidential", "severity": "protected", "authorised": False,
              "before": "We plotted samples against age.", "after": "These results show that samples rise with age."}
    assert guard.authorise([change], entries) == []
    assert change["authorised"] is True and change["authorised_by"] == [] and change["reviewed"]
    assert guard._action(change, True).startswith("Reviewed: not a claim change")
