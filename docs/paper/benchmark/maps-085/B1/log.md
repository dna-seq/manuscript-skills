# B1 argument map: log

- Model: Claude Opus 5.5 (claude-opus-5-5), plugin checkout at release 0.85.0.
- Time: `date` read 2026-12-11T04:17:56+01:00 at start, 2026-12-11T04:21:41+01:00 after findings and graph.
- Read only SKILL.md, references/method.md and B1/paper.md (Abstract to Supporting information).
- Result: 99 nodes, 90 links, 17 roots, median depth 2, deepest 4; check exit 0 on the first full run; 16 findings (6 major, 10 minor).

## Unclear in the method, and what I decided

- **Sample sizes as quantities.** The method's `quantity` is for "a number for something the paper states elsewhere
  too". I gave the test-retest sample (122 in the Abstract/Table 1, 129 in Results) and the TROG-2 sample (131 vs
  129) quantities on evidence nodes that state them; these are descriptions of the sample, not measurements, but
  `evidence` was the closest kind. Same for the census target 11.6 % low SES (on a Methods claim) against Table 1's
  13.50 % disadvantaged; I treated "low SES" and the "Dis-advantaged" band as one quantity, since the paper says the
  sample was reduced to match that figure. A reader could argue the bands differ.
- **Table cells as quotes.** A quote must be at least three words; I quoted Markdown table text with its pipes
  ("226 | 37.67 | 81 | 13.50", "Total CC with ‘thinks’ Items Correct | 67.5%"). The check accepted them; the method
  does not say whether table text is allowed.
- **One evidence node for a table of sub-type means.** For each clause family I used one Table 3 row as the quote and
  listed all sub-types under `about`, rather than one node per row, so the comparative check sees every group measured.
- **A caveat the paper answers with a weaker standard.** The age x SES interaction is "no significant ... at a 95%
  confidence level" (K5), and the paper answers it with "significant at a 90% confidence level" (E23). The method
  says to record the paper's answer in `answered_by`, so I did, and the check does not flag "gone after 7 years"
  (C33/C4/C11) as unanswered. The structure cannot show that the answer lowers the paper's own threshold.
- **Repeated measures as independent.** The ANOVA's error df (1728) with 600 children suggests the three
  construction scores were treated as independent; the paper states no assumption about it, so by the method's
  rule it is not in the map.
- **Group names.** The paper says girls/females and boys/males, disadvantaged/low SES and affluent/high SES. I used
  one head word per group (girls, boys, disadvantaged children, affluent children) in every `compares` and `about`,
  as the method asks.
- **"Abstract's" sections.** The Abstract's What-this-paper-adds box and Conclusion claims (first study, reference
  dataset, clinical use) were taken as roots; Conclusion claims repeating the Abstract got one node each.
- **Process deviation.** The links' second half was appended with a shell heredoc rather than an Edit call, and a
  duplicated link was removed with a short script; no content was otherwise changed.
