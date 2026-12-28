# Mechanical scan of paper.md

This scan checks what editors and screening tools can check mechanically: text left over from chat interfaces, placeholders, required statements, numbers that disagree with their counts, citations and references, length limits, and wording that screeners count. It reports and never rewrites. Whether a claim is calibrated, or a denominator reported, is left to the full review.

**Readiness:** not ready yet. 3 findings would draw an objection from an editor or referee, but none would by itself get the paper returned without review.

## What needs action

- Fix now: the science and the evidence: 2 findings (2 to look at).
- Then the writing: 4 findings (1 minor and 3 to look at).
- Once you have chosen the journal: 21 findings (1 important, 1 minor and 19 to look at); 19 of them are about single reference entries, listed in scan.references.md.
- Before submission, once the code is final: 3 findings (2 important and 1 minor).
- 6 reference details the registries settle, counted under “Corrected, or ready to apply”, each listed in scan.references.md.

You are about to submit, so the items under “Before submission, once the code is final” count in the readiness too.

The body has about 9,683 words and the Abstract 298. Per 1,000 words, the body uses 0.41 of the words whose use in papers rose most after chat assistants appeared (Kobak et al. 2025) and 0.31 of the words to watch in Wikipedia's “Signs of AI writing”. The most frequent are enhance (3), utilizing (1), highlighting (1), insights (1) and enhances (1). These rates describe the text; they are not evidence of how it was written.

Within each group the most serious findings come first: “Serious” marks what could get the paper returned without review, “Important” what an editor or referee would object to, “Minor” style and calibration, and “To look at” what needs a human eye and may be fine.

## Fix now: the science and the evidence

- **To look at.** The reference list shortens author lists the same way: 20 of the 40 entries whose record has more authors names at most 3 authors, without 'et al.'. That is read as the list's style, so those entries are offered no author repair. A journal's reference style decides how many authors to list; it is not an error per entry. Check the chosen journal's reference style once; most styles that shorten a list write 'et al.' after the names kept.
- **To look at.** The text gives the link http://www.bioinformatics.babraham.ac.uk/projects/fastqc/, which could not be checked (no answer). In the Materials and Methods, Read mapping and expression level estimation (line 147), the manuscript reads “All samples were analyzed with an RNA-seq workflow provided by the bcbio-nextgen framework [...]”. Open it by hand to confirm that it works.

## Then the writing

- **Minor.** 'Overall, this' is a stock phrase. In the Discussion, Conclusions (line 125), the manuscript reads “[...] genes can affect both lifespan and stress resistance individually. **Overall, this** work demonstrates that there are both shared and unique pathways [...]”. Such phrases say little, and readers and screeners associate them with text written by a language model. Say the specific thing instead, or cut the phrase.
- **To look at.** Words that claim more than many results can show appear in 3 places. Editors and referees read such words as hype unless the paper's own evidence supports them. Keep such a word only where the evidence in this paper supports it. Prefer 'rediscovery' for known answers, and drop 'first' or 'novel' unless a literature search shows it.
  - In the Abstract (line 5): “[...] insight into the aging process, that knowledge can be applied to identify **novel** therapeutic targets for neurodegenerative disease. To advance our [...]”
  - In the Results, Overexpression of individual upregulated genes can increase stress [...] (line 91): “[...] of these genes could increase longevity. Accordingly, we generated **novel** strains that ubiquitously overexpress C08F11.7, ugt-62, and K05C4.9 under [...]”
  - In the Discussion (line 103): “[...] gene expression by RNA-seq in the same strain with the same experimental **paradigm** but at different times, we observed that there were significant [...]”

## Once you have chosen the journal

- **Important.** The Abstract has 298 words, and eLife recommends at most 200. The count includes everything between the Abstract heading and the next heading, labels included. Cut it to the recommended length, after checking in the author guidelines (https://reviewer.elifesciences.org/author-guide/journal-policies) which parts of a structured abstract count.
- **Minor.** The body has about 9683 words, over the length of about 5000 words eLife recommends. The count runs from the start of the file to the reference list and includes the title, headings, tables and back matter, so it is approximate. Trim it, or check the page count in the journal's template (https://reviewer.elifesciences.org/author-guide/journal-policies).

## Before submission, once the code is final

These are done once the code, data and results are final. They are not problems with the current draft.

- **Important.** No 'Code or software availability' statement was found in the manuscript. Most journals require one. Add the 'Code or software availability' statement in the form the chosen journal asks for, once the code, data and results are final.
- **Important.** No 'Competing interests' statement was found in the manuscript. Most journals require one. Add the 'Competing interests' statement in the form the chosen journal asks for, once the code, data and results are final.
- **Minor.** The manuscript has 2 'Funding' sections. Two statements of one kind can disagree (different grants, different accessions), and a reader cannot tell which is current. Keep one 'Funding' section, with everything the others said that still holds.

## Corrected, or ready to apply

6 reference details differ from the registry records and have one right answer, so they are counted here rather than listed as problems: 6 author lists. 3 are confirmed by two sources and can be applied and 3 rest on one registry record, so the entry keeps its text until a second source (PubMed, Europe PMC or the publisher's page) gives the same.

Each correction is listed in scan.references.md.


## Identifiers and links in the text

Each identifier or link written in the text was looked up. Read each title against the sentence that gives it: nothing here was matched automatically.

| Identifier or link | Where | What it answered | Title |
|---|---|---|---|
| https://vanraamsdonk.shinyapps.io/mutant_comparison_viewer/ | Discussion (line 121) | resolves (HTTP 202) |  |
| https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE179825 | Materials and Methods, RNA sequencing and Bioinformatic Analysis (line 143) | resolves (HTTP 200) |  |
| https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE93724 | Materials and Methods, RNA sequencing and Bioinformatic Analysis (line 143) | resolves (HTTP 200) |  |
| https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110984 | Materials and Methods, RNA sequencing and Bioinformatic Analysis (line 143) | resolves (HTTP 200) |  |
| https://bcbio-nextgen.readthedocs.org/en/latest/ | Materials and Methods, Read mapping and expression level estimation (line 147) | resolves (HTTP 200) |  |
| http://www.bioinformatics.babraham.ac.uk/projects/fastqc/ | Materials and Methods, Read mapping and expression level estimation (line 147) | did not answer (no answer) |  |
| http://code.google.com/p/cutadapt/ | Materials and Methods, Read mapping and expression level estimation (line 147) | resolves (HTTP 200) |  |
| https://www.biovenn.nl/ | Materials and Methods, Weighted Venn diagrams (line 163) | resolves (HTTP 200) |  |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC5870712/ | Materials and Methods, UpSetR plots (line 167) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Materials and Methods, Gene Ontology (line 171) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 225) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 227) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 229) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 231) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 233) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 235) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 237) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 239) | resolves (HTTP 200) |  |
| https://bioinformatics.sdstate.edu/go/ | Supplemental Figures (line 241) | resolves (HTTP 200) |  |
| https://doi.org/10.1371/journal.pgen.1000450 | Supplemental Figures (line 243) | resolves | “A Regulated Response to Impaired Respiration Slows Behavioral Rates and Increases Lifespan in Caenorhabditis elegans” |
| https://doi.org/10.1371/journal.pbio.3003504 | Supplemental Figures (line 243) | resolves | “The efficacy of longevity interventions in Caenorhabditis elegans is determined by the early life activity of RNA splicing factors” |
| https://doi.org/10.1371/journal.pgen.1000450 | Supplemental Figures (line 245) | resolves | “A Regulated Response to Impaired Respiration Slows Behavioral Rates and Increases Lifespan in Caenorhabditis elegans” |
| https://doi.org/10.1016/j.cell.2014.02.055 | Supplemental Figures (line 245) | resolves | “The Intrinsic Apoptosis Pathway Mediates the Pro-Longevity Response to Mitochondrial ROS in C. elegans” |
| https://doi.org/10.1016/j.cell.2014.02.055 | Supplemental Figures (line 247) | resolves | “The Intrinsic Apoptosis Pathway Mediates the Pro-Longevity Response to Mitochondrial ROS in C. elegans” |
| https://doi.org/10.1038/s41467-022-33850-4 | Supplemental Figures (line 249) | resolves | “Intestine-specific removal of DAF-2 nearly doubles lifespan in Caenorhabditis elegans with little fitness cost” |
| https://doi.org/10.1038/s41467-025-64341-x | Supplemental Figures (line 251) | resolves | “Different gametogenesis states uniquely impact longevity in Caenorhabditis elegans” |
| https://doi.org/10.7554/eLife.07836 | Supplemental Figures (line 251) | resolves | “Lipid-mediated regulation of SKN-1/Nrf in response to germ cell absence” |
| https://doi.org/10.1371/journal.pbio.3003504 | Supplemental Figures (line 253) | resolves | “The efficacy of longevity interventions in Caenorhabditis elegans is determined by the early life activity of RNA splicing factors” |
| https://doi.org/10.1038/s41514-020-0044-8 | Supplemental Figures (line 253) | resolves | “Lifespan and healthspan benefits of exogenous H2S in C. elegans are independent from effects downstream of eat-2 mutation” |
| https://doi.org/10.1073/pnas.2321228121 | Supplemental Figures (line 255) | resolves | “Inhibition of a cyclic nucleotide-gated channel on neuronal cilia activates unfolded protein response in intestinal cells to promote longevity” |
| http://www.cihr-irsc.gc.ca/ | Additional information, Funding (line 299) | resolves (HTTP 200) |  |
| https://www.nserc-crsng.gc.ca/index_eng.asp | Additional information, Funding (line 299) | resolves (HTTP 200) |  |
