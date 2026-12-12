# Mechanical scan of paper.md

This scan checks what editors and screening tools can check mechanically: text left over from chat interfaces, placeholders, required statements, numbers that disagree with their counts, citations and references, length limits, and wording that screeners count. It reports and never rewrites. Whether a claim is calibrated, or a denominator reported, is left to the full review.

**Readiness:** not ready yet. 2 findings would draw an objection from an editor or referee, but none would by itself get the paper returned without review.

## What needs action

- Fix now: the science and the evidence: 2 findings (2 to look at).
- Then the writing: 11 findings (4 minor and 7 to look at).
- Once you have chosen the journal: 7 findings (1 important, 1 minor and 5 to look at); 5 of them are about single reference entries, listed in scan.references.md.
- Before submission, once the code is final: 1 finding (1 important).
- 3 reference details the registries settle, counted under “Corrected, or ready to apply”, each listed in scan.references.md.

You are about to submit, so the items under “Before submission, once the code is final” count in the readiness too.

The body has about 8,814 words and the Abstract 202. Per 1,000 words, the body uses 2.72 of the words whose use in papers rose most after chat assistants appeared (Kobak et al. 2025), 0.23 of the focal words of Juzek and Ward (2025) and 1.47 of the words to watch in Wikipedia's “Signs of AI writing”. The most frequent are robust (6), offers (4), landscape (4), notably (2), holds (2), conversely (2), highlight (2) and highlighting (1). 6 sentences end in a participle tail such as “, highlighting the importance of ...”. These rates describe the text; they are not evidence of how it was written.

Within each group the most serious findings come first: “Serious” marks what could get the paper returned without review, “Important” what an editor or referee would object to, “Minor” style and calibration, and “To look at” what needs a human eye and may be fine.

## Fix now: the science and the evidence

- **To look at.** The reference list shortens author lists the same way: 28 of the 40 entries whose record has more authors names at most 1 author, without 'et al.'. That is read as the list's style, so those entries are offered no author repair. A journal's reference style decides how many authors to list; it is not an error per entry. Check the chosen journal's reference style once; most styles that shorten a list write 'et al.' after the names kept.
- **To look at.** 1 software or data record was left out of the retraction check (https://doi.org/10.5281/zenodo.14537300): retraction registries cover papers, not DataCite's software and data records (Zenodo, figshare, Dryad). Nothing to fix; said once so the entries do not read as unchecked. Nothing to do, unless one of them is a paper deposited there.

## Then the writing

- **Minor.** Stock phrases appear in 4 places. Such phrases say little, and readers and screeners associate them with text written by a language model. Say the specific thing instead, or cut the phrase.
  - In the Abstract (line 5): “[...] jeopardizing the validity of biomarker discovery efforts. Our work **serves as a** comprehensive benchmark of current cfRNA-Seq methodologies and provides [...]”
  - In the Introduction (line 9): “[...] throughout the body. The rich mosaic of cfRNA biotypes **holds significant potential** for diverse clinical applications, including the early detection [...]”
  - In the Results, Impact of protocol on cfRNA library diversity (line 65): “[...] transcriptome’s landscape. In this context, library diversity (LD) **serves as a** critical quality metric, providing a faithful proxy to a library’s [...]”
  - In the Results, Recommendations for cfRNA-Seq studies (line 109): “[...] is often impractical. This approach **not only leads to a considerable loss of sequence data, but also** systematically discards all genuine [...]”
- **To look at.** Words that claim more than many results can show appear in 7 places. Editors and referees read such words as hype unless the paper's own evidence supports them. Keep such a word only where the evidence in this paper supports it. Prefer 'rediscovery' for known answers, and drop 'first' or 'novel' unless a literature search shows it.
  - In the Introduction (line 9): “[...] diverse clinical applications, including the early detection of diseases, **diagnostic** assessment, prognostic stratification, and the monitoring of therapeutic [...]”
  - In the Introduction (line 11): “[...] (RNA-Seq) is the method of choice for this purpose, as it enables the discovery of **novel** biomarkers and offers a holistic view of gene expression changes.”
  - In the Introduction (line 11): “The **diagnostic** potential of the plasma cell-free transcriptome extends far beyond the identification and profiling of individual biomarkers. Instead, the whole [...]”
  - In the Results, The cellular origin of cfRNA is mainly hematopoietic and shaped by [...] (line 77): “[...] contributions from all blood-irrigated tissues and thus holds great **diagnostic** potential, its composition can be biased by experimental factors leading [...]”
  - In the Discussion (line 119): “[...] using a controlled, uniform bioinformatics pipeline, leading to several **novel** findings. Because this uniform analytical approach is optimized for mRNA and [...]”
  - In the Discussion (line 119): “[...] highlighted the importance of technical factors^[1],[11],[12]^, ours is the **first** to systematically investigate this issue at such a comprehensive scale using [...]”
  - In the Discussion (line 121): “[...] their impact on data interpretation differs dramatically. We show for the **first** time on a large scale that human gDNA contamination of cfRNA creates strong [...]”

## Once you have chosen the journal

- **Important.** The Abstract has 202 words, and eLife recommends at most 200. The count includes everything between the Abstract heading and the next heading, labels included. Cut it to the recommended length, after checking in the author guidelines (https://reviewer.elifesciences.org/author-guide/journal-policies) which parts of a structured abstract count.
- **Minor.** The body has about 8814 words, over the length of about 5000 words eLife recommends. The count runs from the start of the file to the reference list and includes the title, headings, tables and back matter, so it is approximate. Trim it, or check the page count in the journal's template (https://reviewer.elifesciences.org/author-guide/journal-policies).

## Before submission, once the code is final

These are done once the code, data and results are final. They are not problems with the current draft.

- **Important.** No 'Competing interests' statement was found in the manuscript. Most journals require one. Add the 'Competing interests' statement in the form the chosen journal asks for, once the code, data and results are final.

## Corrected, or ready to apply

3 reference details differ from the registry records and have one right answer, so they are counted here rather than listed as problems: 3 author lists. 1 is confirmed by two sources and can be applied, 1 rests on one registry record, so the entry keeps its text until a second source (PubMed, Europe PMC or the publisher's page) gives the same and for 1 the registries disagree, so the entry stays as it is, counted as unverified.

Each correction is listed in scan.references.md.


## Identifiers and links in the text

Each identifier or link written in the text was looked up. Read each title against the sentence that gives it: nothing here was matched automatically.

| Identifier or link | Where | What it answered | Title |
|---|---|---|---|
| https://github.com/Flomics/fl-cfRNAmeta | Methods, Primary and secondary bioinformatics analysis (line 182) | resolves (HTTP 200) |  |
| https://github.com/Flomics/fl-kraken2 | Methods, Primary and secondary bioinformatics analysis (line 186) | resolves (HTTP 200) |  |
| https://benlangmead.github.io/aws-indexes/k2 | Methods, Primary and secondary bioinformatics analysis (line 186) | resolves (HTTP 200) |  |
| https://github.com/Flomics/fl-KrakenBAM | Methods, Primary and secondary bioinformatics analysis (line 186) | resolves (HTTP 200) |  |
| https://github.com/Flomics/fl-kraken2 | Methods, Microbial reads cross-mapping analysis (line 200) | resolves (HTTP 200) |  |
| https://github.com/Flomics/fl-KrakenBAM | Methods, Microbial reads cross-mapping analysis (line 200) | resolves (HTTP 200) |  |
| https://github.com/Flomics/fl-cfRNAmeta/blob/dev/src/correlation_analysis.R | Methods, Microbial reads cross-mapping analysis (line 202) | resolves (HTTP 200) |  |
| https://github.com/Flomics/fl-cfRNAmeta/blob/dev/src/ng80.R | Methods, RNA library diversity analysis (line 206) | resolves (HTTP 200) |  |
