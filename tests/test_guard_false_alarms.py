"""guard.py false alarms found in the blind v0.3 run: a storage device read as a cause, a negated proof word read as
proof, and the title of a cited work read as the authors' claim."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


guard = _load("guard_false_alarms", ROOT / "skills" / "manuscript-prose-edit" / "scripts" / "guard.py")

PAPER = """# A local annotator

## Abstract

The tool annotates one genome in 39 seconds. These timings do not establish accuracy across individuals.

## Results

The tool annotated one genome in 39 seconds on a workstation with a solid-state drive.

## Discussion

Timing one genome does not show accuracy across individuals.

## References

Smith, J. (2020). A fast annotator. *Bioinformatics*, 36, 1–2.
"""


def _widened(after: str) -> list[dict[str, object]]:
    return guard.unrequested(guard.compare(PAPER, after, revision=True, authorised=[]))


def test_a_storage_drive_is_not_a_cause() -> None:
    assert not [f for f in guard._ladder("HDD, hard disk drive; SSD, solid-state drive.", guard.CAUSAL)]
    assert guard._ladder("Loss of Foo drives tumour growth.", guard.CAUSAL)[0][1] == "causation"
    after = PAPER.replace("## References", "## Abbreviations\n\nHDD, hard disk drive; SSD, solid-state drive.\n\n"
                                           "## References")
    assert not _widened(after)


def test_a_negated_proof_word_states_a_limit() -> None:
    for sentence in ("They do not establish accuracy.", "It does not provide diagnoses or establish clinical validity.",
                     "This cannot be confirmed from one genome."):
        assert not [r for r in guard._ladder(sentence, guard.EVIDENTIAL) if r[1] == "proof"], sentence
    assert [r for r in guard._ladder("These timings establish accuracy.", guard.EVIDENTIAL) if r[1] == "proof"]
    assert not [f for f in guard.summary_check(PAPER)["findings"] if f["kind"] == "evidential"]


def test_the_title_of_a_cited_work_is_not_the_authors_claim() -> None:
    after = PAPER.replace("*Bioinformatics*, 36, 1–2.", "*Bioinformatics*, 36, 1–2.\n\nPoplin, R. (2018). A universal "
                                                        "SNP and small-indel variant caller. *Nat Biotechnol*, 36, 983.")
    assert not _widened(after)
    claimed = PAPER.replace("on a workstation", "on a workstation, and it works universally")
    assert _widened(claimed)  # the same word in the body still counts


def _proof(text: str) -> list:
    return [r for r in guard._ladder(text, guard.EVIDENTIAL) if r[1] == "proof"]


def test_unrealised_proof_word_states_what_is_open() -> None:
    for open_ in ("Further work remains necessary to establish the broader reliability of the tool.",
                  "A second cohort is needed to confirm the effect.",
                  "The mechanism has yet to be established.",
                  "Future studies should prove the link in patients."):
        assert not _proof(open_), open_
    assert _proof("These results establish the broader reliability of the tool.")
    assert _proof("A second cohort confirmed the effect.")


SUMMARY_PAPER = """# A local annotator

## Abstract

The annotator reports every variant of a genome with its evidence grade.

## Results

In this paper, a variant's evidence grade means the strongest study type behind its annotation, and the annotator reports every variant of a genome with that grade.

## Conclusions

The annotator reports every variant of a genome with its evidence grade, and it remains necessary to establish its broader reliability.
"""


def test_summary_ignores_this_paper_framing_and_open_proof() -> None:
    report = guard.summary_check(SUMMARY_PAPER)
    kinds = [(f["kind"], f["change"]) for f in report["findings"]]
    assert not [k for k in kinds if k[0] in ("scope", "evidential")], kinds


def test_a_renaming_to_the_paragraphs_own_term_is_to_confirm_not_to_revert() -> None:
    before = "# T\n\n## Results\n\nTraining took 120 GPU-hours on one node. Table 2 lists the A100-hours of each model.\n"
    after = before.replace("120 GPU-hours", "120 A100-hours")
    report = guard.compare(before, after)
    assert report["renamed"] == [{"from": "GPU-hours", "to": "A100-hours", "count": 1}]
    assert guard.exit_code(report) == 0
    lost = guard.compare(before, before.replace("120 GPU-hours on one node", "a day on one node"))
    assert lost["renamed"] == [] and guard.exit_code(lost) == 1


MARKDOWN_WITH_MATHS = """# A model of growth

## Results

The model fits 92% of the series (95% CI 88% to 95%), and the residual is small.

$$
\\begin{aligned}
y_t &= \\alpha + \\beta x_t \\\\
\\epsilon_t &\\sim N(0, \\sigma^2)
\\end{aligned}
$$

Growth slowed by 12% after the change, and 40% of the firms reported it.
"""


def test_markdown_with_a_latex_environment_in_its_maths_is_read_as_markdown(tmp_path: Path) -> None:
    from typer.testing import CliRunner
    assert not guard._is_latex(MARKDOWN_WITH_MATHS)
    assert guard._is_latex("\\documentclass{article}\n\\begin{document}\n50% here\n\\end{document}\n")
    assert guard._is_latex("\\section{Results}\nWe found 12\\% more, as in \\cite{smith}.\n")  # a LaTeX section file
    before, after = tmp_path / "a.md", tmp_path / "b.md"
    before.write_text(MARKDOWN_WITH_MATHS, encoding="utf-8")
    after.write_text(MARKDOWN_WITH_MATHS.replace("small", "modest"), encoding="utf-8")
    result = CliRunner().invoke(guard.app, [str(before), str(after)])
    assert result.output.startswith("Read as Markdown.") and result.exit_code == 0, result.output
    assert "40%" not in result.output and "12%" not in result.output  # no percentage reads as removed
    forced = CliRunner().invoke(guard.app, [str(before), str(after), "--format", "latex"])
    assert forced.output.startswith("Read as LaTeX.")


def test_a_number_written_another_way_is_the_same_number(tmp_path: Path) -> None:
    """RM19 R24: a count written out in place of its thousands suffix, a hyphen for a space before a unit, a space
    before a percent sign: the guard exited 1 on each, run after run."""
    from typer.testing import CliRunner
    before = "# T\n\n## Results\n\nWe sequenced 20k reads of 50-kb fragments, and 5 % failed.\n"
    after = "# T\n\n## Results\n\nWe sequenced 20,000 reads of 50 kb fragments, and 5% failed.\n"
    a, b = tmp_path / "a.md", tmp_path / "b.md"
    a.write_text(before, encoding="utf-8")
    b.write_text(after, encoding="utf-8")
    report = guard.compare(before, after)
    assert not report["protected"].get("numbers")
    assert CliRunner().invoke(guard.app, [str(a), str(b)]).exit_code == 0
    changed = guard.compare(before, after.replace("20,000", "21,000"))
    assert changed["protected"]["numbers"]["added"] == {"21,000": 1}
