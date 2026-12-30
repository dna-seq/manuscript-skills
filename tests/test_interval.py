"""An estimate printed outside its own confidence interval (number_check.py, `interval`)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "skills/manuscript-integrity-check/scripts/number_check.py"
spec = importlib.util.spec_from_file_location("interval_numbers", SCRIPT)
numbers = importlib.util.module_from_spec(spec)
sys.modules["interval_numbers"] = numbers
spec.loader.exec_module(numbers)


def report(tmp_path: Path, text: str, name: str = "p.md"):
    path = tmp_path / name
    path.write_text(f"# T\n\n## Results\n\n{text}\n", encoding="utf-8")
    return numbers.run(path)


def found(tmp_path: Path, text: str) -> list:
    return [f for f in report(tmp_path, text).findings if f.check == "interval"]


@pytest.mark.parametrize("text", [
    "The allele raised the risk (OR 1.20, 95% CI 0.78 to 0.88).",
    "The allele raised the risk (OR = 1.20 [95% CI: 0.78–0.88]).",
    "The hazard ratio was 1.20 (95% confidence interval, 0.78-0.88) in women.",
    "Weight fell by 5.1 kg (95% CI 1.2, 3.4) in a year.",
    "The slope was -0.40 (95% CI -0.35 to -0.10).",
    "Sensitivity was 90% (95% CI 92% to 97%).",
    "The odds ratio was 2.4 (0.9 to 1.6; 95% CI).",
    "The posterior mean was 3.1 (95% credible interval 3.4 to 4.0).",
])
def test_an_estimate_outside_its_interval_is_listed(tmp_path: Path, text: str) -> None:
    (finding,) = found(tmp_path, text)
    assert finding.severity == numbers.Severity.major and "outside its own" in finding.message


@pytest.mark.parametrize("text", [
    "The odds ratio was 0.84 (95% CI 0.79 to 0.89).",
    "The slope was -0.20 (95% CI -0.35 to -0.10).",
    "The ratio was 1.2 (95% CI 1.21 to 1.40).",                          # rounding explains it
    "The risk fell by 20% (95% CI 0.70 to 0.92).",                       # a percentage beside a ratio
    "The share was 12% (95% CI 0.10 to 0.14).",
    "The score fell by 2.3 (95% CI -3.1 to -1.5).",                      # the words carry the sign
    "The mean rose from 2.1 to 3.4 (95% CI 0.9 to 1.7).",                # the interval is the difference's
    "The mean was 2.1 versus 3.4 (95% CI 0.9 to 1.7).",
    "Survival differed, p = 0.03 (95% CI 1.1 to 1.9).",
    "We enrolled n = 120 (95% CI 1.1 to 1.9).",
    "In adults over 65 years (95% CI 1.1 to 1.9) the risk rose.",        # an age, not the estimate
    "Complex I (CI) fell to 1.20 (CI activity 0.78 to 0.88 before).",    # CI is no interval here
    "The cost was 1,234 (95% CI 1,100 to 1,400).",
    "The effect was 3.2 × 10^-5 (95% CI 1.1 to 1.9).",
    "Figure 3 (95% CI 1.1 to 1.9) shows the ratio.",
])
def test_an_estimate_inside_or_another_number_is_not(tmp_path: Path, text: str) -> None:
    assert not found(tmp_path, text)


def test_tables_are_read_in_one_cell_and_in_two(tmp_path: Path) -> None:
    one = "| Variant | OR (95% CI) |\n|---|---|\n| rs1 | 1.20 (0.78 to 0.88) |\n| rs2 | 0.84 (0.79 to 0.89) |"
    two = ("| Variant | OR | 95% CI | p |\n|---|---|---|---|\n| rs1 | 1.20 | 0.78–0.88 | 0.01 |\n"
           "| rs2 | 0.84 | 0.79–0.89 | 0.01 |")
    after_p = "| Variant | OR | p | 95% CI |\n|---|---|---|---|\n| rs1 | 0.84 | 0.01 | 0.79–0.89 |"
    for table in (one, two):
        (finding,) = found(tmp_path, table)
        assert "1.20" in finding.quote and "rs1" in finding.quote
    assert not found(tmp_path, after_p)
    assert report(tmp_path, one).checks["interval"].assessed == 2


def test_latex_is_read_and_the_report_names_the_check(tmp_path: Path) -> None:
    path = tmp_path / "p.tex"
    path.write_text("\\begin{document}\n\\section{Results}\nThe OR was 1.20 (95\\% CI 0.78--0.88).\n\\end{document}\n",
                    encoding="utf-8")
    result = numbers.run(path)
    assert [f.check for f in result.findings] == ["interval"]
    assert "An estimate against its own interval" in numbers.to_markdown(result)
