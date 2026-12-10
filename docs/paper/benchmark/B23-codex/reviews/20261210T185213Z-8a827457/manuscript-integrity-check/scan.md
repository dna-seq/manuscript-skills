# Mechanical scan of paper.md

This scan checks what editors and screening tools can check mechanically: text left over from chat interfaces, placeholders, required statements, numbers that disagree with their counts, citations and references, length limits, and wording that screeners count. It reports and never rewrites. Whether a claim is calibrated, or a denominator reported, is left to the full review.

**Readiness:** not ready yet. 1 finding would draw an objection from an editor or referee, but none would by itself get the paper returned without review.

## What needs action

- Fix now: the science and the evidence: 2 findings (1 important and 1 to look at).
- Then the writing: 7 findings (4 minor and 3 to look at).
- Before submission, once the code is final: 6 findings (5 important and 1 to look at).

The manuscript is treated as work in progress: items for the last step before submission are listed at the end and not counted in the readiness (6 items this time). When you are about to submit, the scan runs again with them counted.

The body has about 7,091 words and the Abstract 233. Per 1,000 words, the body uses 0.71 of the words whose use in papers rose most after chat assistants appeared (Kobak et al. 2025) and 0.85 of the words to watch in Wikipedia's “Signs of AI writing”. The most frequent are robust (4), notably (2), valuable (2) and insights (1). 1 sentence ends in a participle tail such as “, highlighting the importance of ...”. These rates describe the text; they are not evidence of how it was written.

Within each group the most serious findings come first: “Serious” marks what could get the paper returned without review, “Important” what an editor or referee would object to, “Minor” style and calibration, and “To look at” what needs a human eye and may be fine.

## Fix now: the science and the evidence

- **Important.** No bibliography entries could be read, so the references were not checked. Check how the bibliography is written, and read the entries by hand.
- **To look at.** The text gives the link http://tide.dfci.harvard.edu, which could not be checked (HTTP 403). In the Methods, Prediction of immunotherapy response (line 109), the manuscript reads “The TIDE algorithm was used to predict immunotherapy responses of BC patients. The TIDE score, T cell dysfunction score, T cell exclusion score, MSI score, [...]”. Open it by hand to confirm that it works.

## Then the writing

- **Minor.** Stock phrases appear in 4 places. Such phrases say little, and readers and screeners associate them with text written by a language model. Say the specific thing instead, or cut the phrase.
  - In the Discussion (line 63): “[...] the screened nine genes are associated **not only with tumor-infiltrating immune cells but also** with the activation of the EMT pathway [...]”
  - In the Discussion (line 67): “[...] of cell migration^[57]^. Secondly, SFKs are expressed **not only in hematological cells but also** in solid cancer tissues^[58]^. Notably, Src is expressed [...]”
  - In the Discussion (line 69): “[...] in immunotherapy cohorts to confirm its associations **not only with survival outcomes but also** with immunotherapy responses. Third, we proposed using SFK [...]”
  - In the Discussion (line 71): “**In summary,** SRPI is a promising biomarker for predicting prognosis and therapeutic opportunities in BC. SRPI may help in distinguishing clinical, genomic, [...]”
- **To look at.** Words that claim more than many results can show appear in 3 places. Editors and referees read such words as hype unless the paper's own evidence supports them. Keep such a word only where the evidence in this paper supports it. Prefer 'rediscovery' for known answers, and drop 'first' or 'novel' unless a literature search shows it.
  - In the Introduction (line 9): “[...] in understanding the pathogenesis of BC have led to the development of **novel** therapies, including immunotherapy^[1]^. There is some evidence that [...]”
  - In the Introduction (line 13): “[...] annotations, genomic variations and immune profiles. We also constructed a **novel** stemness-related prognostic index (SRPI) that was highly prognostic in [...]”
  - In the Discussion (line 59): “In this study, **we discovered** that mRNAsi, instead of DNA methylation-based stemness index or epigenomic-based stemness index, was significantly related to the [...]”

## Before submission, once the code is final

These are done once the code, data and results are final. They are not problems with the current draft.

- **Important.** No 'Data availability' statement was found in the manuscript. Most journals require one. Add the 'Data availability' statement in the form the chosen journal asks for, once the code, data and results are final.
- **Important.** No 'Code or software availability' statement was found in the manuscript. Most journals require one. Add the 'Code or software availability' statement in the form the chosen journal asks for, once the code, data and results are final.
- **Important.** No 'Competing interests' statement was found in the manuscript. Most journals require one. Add the 'Competing interests' statement in the form the chosen journal asks for, once the code, data and results are final.
- **Important.** No 'Funding' statement was found in the manuscript. Most journals require one. Add the 'Funding' statement in the form the chosen journal asks for, once the code, data and results are final.
- **Important.** No 'Author contributions' statement was found in the manuscript. Most journals require one. Add the 'Author contributions' statement in the form the chosen journal asks for, once the code, data and results are final.
- **To look at.** No archived copy of the software or data is cited (for example on Zenodo, Software Heritage, figshare, Bioconductor or CRAN). An archive and its DOI come once the code is final. Whether the journal or the paper's reproducibility needs an archive is checked with the availability statement (manuscript-reporting-check).


## Identifiers and links in the text

Each identifier or link written in the text was looked up. Read each title against the sentence that gives it: nothing here was matched automatically.

| Identifier or link | Where | What it answered | Title |
|---|---|---|---|
| https://portal.gdc.cancer.gov/ | Methods, Data acquisition and processing (line 77) | resolves (HTTP 200) |  |
| http://tide.dfci.harvard.edu | Methods, Prediction of immunotherapy response (line 109) | refuses automated access (HTTP 403) |  |
