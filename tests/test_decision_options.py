"""A decision's options (0.61.0): the alternatives a stage lists on a `decision: true` finding, or the adjudication on
its decision, carried by collect into the inventory and the To-do items, refused by stage_check and the inventory
when they are not two to six different alternatives on a decision, and named one by one in the Word review and the
Google Doc comments, so the authors answer by naming one (the Decisions pane in Claude Code makes each a button)."""
from __future__ import annotations

import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from test_dashboard_todo import collect, inventory, runner, synthetic_run, viz  # noqa: F401  (collect loads stage_check)

import stage_check  # noqa: E402  (beside collect, on the path test_dashboard_todo set)

OPTIONS = ["Keep the paragraph with the bridge (ST-C1)",
           "Cut it to one sentence beside the downloads, the rest to the supplement",
           "Leave the MCP server out until it has users"]
TEXTS = [{"option": 1, "section": "Results", "before": "It is the fastest annotator.", "unchanged": True},
         {"option": 2, "section": "Results", "before": "It is the fastest annotator.", "after": "It was the faster of two."},
         {"option": 3, "section": "Figure 4", "now": "a bar chart", "instead": "a screenshot"}]
INPUTS = [{"name": "p.md", "marked": ["Text. It is the\nfastest annotator. More."], "clean": []}]


def test_collect_carries_a_stage_s_options_into_the_inventory_and_the_to_do_items(tmp_path: Path) -> None:
    run = synthetic_run(tmp_path)
    stage = run / "manuscript-integrity-check/findings.json"
    doc = json.loads(stage.read_text(encoding="utf-8"))
    doc["findings"][0] |= {"decision": True, "options": OPTIONS, "option_texts": TEXTS, "action": "Choose one; the first keeps the link."}
    stage.write_text(json.dumps(doc), encoding="utf-8")
    out = run / "manuscript-dashboard/findings.json"
    result = runner.invoke(collect.app, [str(run), "--output", str(out)])
    assert result.exit_code == 0, result.output
    data = viz.Inventory.model_validate_json(out.read_text(encoding="utf-8"))
    assert data.findings[0].options == OPTIONS
    item = next(i for i in viz.todo_items(data) if i["kind"] == "decision")
    assert (item["id"], item["options"]) == ("IC-1", OPTIONS)
    assert [(t["option"], t["before"], t["after"]) for t in item["option_texts"]] == [
        (1, "It is the fastest annotator.", None), (2, "It is the fastest annotator.", "It was the faster of two."), (3, None, None)]
    # every other item has none
    assert all(i["options"] == [] for i in viz.todo_items(data) if i["kind"] != "decision")


def test_an_adjudicated_decision_s_own_options_come_before_a_linked_finding_s(tmp_path: Path) -> None:
    raw = inventory(tmp_path)
    by_id = {f["id"]: f for f in raw["findings"]}
    by_id["F1"] |= {"decision": True, "options": ["Narrow it", "Rerun it"]}
    by_id["F5"] |= {"options": OPTIONS}
    items = {i["id"]: i for i in viz.todo_items(viz.Inventory.model_validate(raw))}
    # D1 links F1 and has none of its own: F1's; F5, a stage's own decision: its own
    assert items["D1"]["options"] == ["Narrow it", "Rerun it"] and items["F5"]["options"] == OPTIONS
    raw["decisions"][0]["options"] = ["Narrow the claim to one machine", "Rerun the benchmark on three"]
    items = {i["id"]: i for i in viz.todo_items(viz.Inventory.model_validate(raw))}
    assert items["D1"]["options"] == ["Narrow the claim to one machine", "Rerun the benchmark on three"]


@pytest.mark.parametrize("options, decision, refused", [
    (["Only one"], True, "lists 1 options"),
    ([f"Option {n}" for n in range(7)], True, "lists 7 options"),
    (["Keep it", "keep  it"], True, "the same option twice"),
    (["Keep it", "Cut it"], False, "is no decision"),
])
def test_the_inventory_refuses_options_that_are_not_a_choice(tmp_path: Path, options: list[str], decision: bool,
                                                            refused: str) -> None:
    raw = inventory(tmp_path)
    raw["findings"][0] |= {"decision": decision, "options": options}
    with pytest.raises(ValidationError, match=refused):
        viz.Inventory.model_validate(raw)
    raw = inventory(tmp_path)
    raw["decisions"][0]["options"] = options
    if decision:
        with pytest.raises(ValidationError, match=refused):
            viz.Inventory.model_validate(raw)


def test_stage_check_names_each_finding_whose_options_are_no_choice() -> None:
    def record(fid: str, **more) -> dict:
        return {"id": fid, "summary": "s", "decision": True, **more}

    doc = {"findings": [record("ST-1", options=OPTIONS, option_texts=TEXTS),  # fine
                        record("ST-2"),  # no options: fine, the action is its way forward
                        record("ST-3", options=["Only one"]),
                        record("ST-4", options="Keep it, or cut it"),
                        record("ST-5", options=["Keep it", ""]),
                        record("ST-6", options=["Keep it", "Cut it"], decision=False),
                        record("ST-7", options=["Keep it", "Keep  it"])]}
    said = stage_check.option_problems(doc)
    assert [line.split(":")[0] for line in said] == [f"finding ST-{n}" for n in (3, 4, 5, 6, 7)]
    assert "give 2 to 6 alternatives" in said[0] and "belong to a decision" in said[3] and "twice" in said[4]


def test_the_reviews_name_each_option_in_one_sentence() -> None:
    assert viz.options_text(["Keep it.", "Cut it;"]) == "Options: (1) Keep it; (2) Cut it."
    assert viz.options_text([]) == ""


def test_the_page_lists_a_decision_s_options_numbered() -> None:
    page = (Path(__file__).resolve().parents[1] / "skills/manuscript-dashboard/assets/dashboard.html").read_text(encoding="utf-8")
    assert "function optionList(options, texts)" in page and page.count("passageText") == 3
    # in the To-do tab, the problem's detail and its comment beside the passage
    assert page.count("optionList(") == 4


def test_the_google_doc_comment_on_a_decision_names_its_options(tmp_path: Path) -> None:
    from test_export_gdoc import gdoc

    raw = inventory(tmp_path)
    next(f for f in raw["findings"] if f["id"] == "F5")["options"] = OPTIONS
    data = viz.Inventory.model_validate(raw)
    items = {i["id"]: i for i in viz.todo_items(data)}
    said = gdoc.comment_text(items["F5"], data)
    assert said.startswith("A decision only you can make: Problem F5.")
    assert "Options: (1) Keep the paragraph with the bridge (ST-C1); (2) Cut it to one sentence beside the downloads, " \
           "the rest to the supplement; (3) Leave the MCP server out until it has users." in said and said.endswith("(F5)")
    # a decision without options says none
    assert "Options:" not in gdoc.comment_text(items["D1"], data)


@pytest.mark.parametrize("change, said", [
    (lambda t: t.pop(2), "option 3 has no option_texts record"),
    (lambda t: t[1].update(before="Words the paper never says."), "its before is not word for word"),
    (lambda t: t[1].update(after="It is the fastest annotator."), "the same text"),
    (lambda t: t[1].update(after="It was the faster ..."), "cut short"),
    (lambda t: t[1].update(after="[AUTHORS: the count]"), "stand-in"),
    (lambda t: t[1].update(before=None), "names its anchor"),
    (lambda t: t[0].update(after="Other words."), "changes no text"),
    (lambda t: t[2].pop("instead"), "go together"),
    (lambda t: t[2].update(option=4), "the option's number, 1 to 3"),
    (lambda t: t[2].pop("section"), "no section"),
    (lambda t: t[2].update(wording="x"), "unknown field wording"),
])
def test_stage_check_refuses_an_option_whose_text_the_authors_cannot_read(change, said: str) -> None:
    finding = {"id": "ST-1", "summary": "s", "decision": True, "options": OPTIONS, "option_texts": json.loads(json.dumps(TEXTS))}
    assert stage_check.option_problems({"findings": [finding]}, INPUTS) == []
    change(finding["option_texts"])
    found = stage_check.option_problems({"findings": [finding]}, INPUTS)
    assert any(said in line for line in found), found


def test_options_without_texts_or_hidden_in_the_action_are_refused() -> None:
    def said(**fields) -> list[str]:
        return stage_check.option_problems({"findings": [{"id": "ST-1", "decision": True, **fields}]}, INPUTS)

    assert "option_texts lists" in said(options=OPTIONS)[0]
    assert "offers alternatives" in said(action="Choose: keep it, or cut it.")[0]
    assert "offers alternatives" in said(action="The lead moved. Either restore it, or record the new one.")[0]
    assert said(action="Choose a licence for the code.") == [] == said(action="Confirm either way with her.")
    story = {"findings": [], "story": {"options": [{"title": "Privacy leads"}]}}
    assert "story option 1" in stage_check.option_problems(story, INPUTS)[0]
    story["story"]["options"][0]["option_texts"] = [{k: v for k, v in TEXTS[1].items() if k != "option"}]
    assert stage_check.option_problems(story, INPUTS) == []


def test_options_the_adjudication_words_need_their_texts_and_replace_the_old_ones() -> None:
    merges = {"decisions": [{"id": "D1", "summary": "s", "finding_ids": [], "options": OPTIONS}]}
    assert "decisions 1" in collect.merge_problems(merges, set(), set(), INPUTS)[0]
    merges["decisions"][0]["option_texts"] = TEXTS
    assert collect.merge_problems(merges, set(), set(), INPUTS) == []


def test_the_reviews_show_each_option_s_text_now_and_as_it_would_read() -> None:
    said = viz.options_text(["Keep it.", "Cut it.", "Show the page."], TEXTS)
    assert said == ("Options: (1) Keep it. [Results, no text changes: “It is the fastest annotator.”] (2) Cut it. [Results, "
                    "now: “It is the fastest annotator.” It would read: “It was the faster of two.”] (3) Show the page. "
                    "[Figure 4, shown now: a bar chart; instead: a screenshot.]")
