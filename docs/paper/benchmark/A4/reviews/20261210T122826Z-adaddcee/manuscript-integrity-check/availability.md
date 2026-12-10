# Availability check: paper.md

This report checks where the data, code and software of paper.md can be found. Identifiers were looked up in their public archives (malformed identifiers and anonymised review links never are). Nothing in the current draft needs to change for availability. 7 items for the end, once the code, data and results are final, are listed last and do not count against the draft.

## Before submission, once the code is final

None of these is a problem with the current draft. They are done once the code, data and results are final, and they do not count against the draft.

1. **Material is offered only on request, with no reason given.** Major. In the section “Initial processing of external sequencing data” (line 135), the manuscript says “Access to protected datasets (Decruyenaere) was granted **upon request** by corresponding authors; the corresponding FASTQ files were downloaded from the European [...]”. Readers cannot obtain material that is only available from the authors, and the text does not say why it cannot be deposited. Deposit it and give the accession or DOI; if it cannot be public, say why and route requests through a controlled-access archive or a data access committee.

2. **Version 2.1.2 of Flomics/fl-kraken2 does not exist.** Major. In the section “Primary and secondary bioinformatics analysis” (line 186), the manuscript says “[...] a Nextflow pipeline developed in house ([**https://github.com/Flomics/fl-kraken2](https://github.com/Flomics/fl-kraken2**)).” GitHub has Flomics/fl-kraken2 (https://github.com/Flomics/fl-kraken2), but no version, tag or revision named 2.1.2, so readers cannot get the version the paper cites. Once the code is final, publish that version (a tag or a release) or cite one that exists.

3. **The repository Flomics/fl-cfRNAmeta is cited without a release, tag or commit.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 182), the manuscript says “[...] in the project’s GitHub repository ([**https://github.com/Flomics/fl-cfRNAmeta](https://github.com/Flomics/fl-cfRNAmeta**)), under the nextflow/ subdirectory.” The GitHub repository https://github.com/Flomics/fl-cfRNAmeta is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. The repository has no release or tag at all. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

4. **The repository Flomics/fl-KrakenBAM is cited without a release, tag or commit.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 186), the manuscript says “[...] profiles, we used fl-KrakenBAM ([**https://github.com/Flomics/fl-KrakenBAM](https://github.com/Flomics/fl-KrakenBAM**)), a Nextflow pipeline developed in [...]”. The GitHub repository https://github.com/Flomics/fl-KrakenBAM is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. The repository has no release or tag at all. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

5. **The repository Flomics/fl-kraken2 is cited without a release, tag or commit.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 186), the manuscript says “[...] developed in house ([**https://github.com/Flomics/fl-kraken2**](https://github.com/Flomics/fl-kraken2)).” The GitHub repository https://github.com/Flomics/fl-kraken2 is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. The repository has no release or tag at all. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

6. **The repository Flomics/fl-KrakenBAM has no licence.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 186), the manuscript says “[...] profiles, we used fl-KrakenBAM ([**https://github.com/Flomics/fl-KrakenBAM](https://github.com/Flomics/fl-KrakenBAM**)), a Nextflow pipeline developed in [...]”. GitHub reports no licence file for Flomics/fl-KrakenBAM (https://github.com/Flomics/fl-KrakenBAM). Without one, nobody else may legally reuse or redistribute the code. Add a LICENSE file with an open-source licence (for example MIT, BSD-3-Clause, Apache-2.0 or GPL-3.0) before submission.

7. **The repository Flomics/fl-kraken2 has no licence.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 186), the manuscript says “[...] a Nextflow pipeline developed in house ([**https://github.com/Flomics/fl-kraken2](https://github.com/Flomics/fl-kraken2**)).” GitHub reports no licence file for Flomics/fl-kraken2 (https://github.com/Flomics/fl-kraken2). Without one, nobody else may legally reuse or redistribute the code. Add a LICENSE file with an open-source licence (for example MIT, BSD-3-Clause, Apache-2.0 or GPL-3.0) before submission.

## Availability statements found

| Statement | Where | Covers | What it names | Links | Notes |
|---|---|---|---|---|---|
| “Data availability” | In the section “Data availability” (lines 234 to 237) | data | PRJEB90290 | none | none |
| “Code availability” | In the section “Code availability” (lines 244 to 247) | code | Flomics/fl-KrakenBAM, Flomics/fl-cfRNAmeta, Flomics/fl-kraken2 | https://github.com/Flomics/fl-cfRNAmeta, https://github.com/Flomics/fl-kraken2, https://github.com/Flomics/fl-KrakenBAM | none |

## Identifiers found

Each identifier outside the reference list, where it first appears and what the lookup found. Licences, releases and versions are checked only for the authors' own code; an identifier cited as context (a tool in a comparison table, software the paper only cites, an identifier the text excludes) is checked only for existence.

| Identifier | Link | First appears | Whose | Version cited | Result |
|---|---|---|---|---|---|
| GitHub Flomics/fl-cfRNAmeta | https://github.com/Flomics/fl-cfRNAmeta | in the section “Primary and secondary bioinformatics analysis” (line 182) | named in an availability statement | none | found (public repository; titled “Comparative cfRNA-Seq meta-analysis”; licence MIT) |
| GitHub Flomics/fl-KrakenBAM | https://github.com/Flomics/fl-KrakenBAM | in the section “Primary and secondary bioinformatics analysis” (line 186) | named in an availability statement | none | found (public repository; titled “A Nextflow pipeline to extract human reads from BAM files ba”) |
| GitHub Flomics/fl-kraken2 | https://github.com/Flomics/fl-kraken2 | in the section “Primary and secondary bioinformatics analysis” (line 186) | the authors' own | 2.1.2 | found (public repository; titled “A nextflow pipeline to run Kraken2 on a set of FASTQ files”) |
| GitHub Flomics/fl-kraken2 | https://github.com/Flomics/fl-kraken2 | in the section “Primary and secondary bioinformatics analysis” (line 186) | named in an availability statement | none | found (public repository; titled “A nextflow pipeline to run Kraken2 on a set of FASTQ files”) |
| SRA/ENA/DDBJ PRJEB90290 | https://www.ebi.ac.uk/ena/browser/view/PRJEB90290 | in the section “Data availability” (line 236) | named in an availability statement | none | found (public at ENA; titled “Systematic assessment of RNA-Seq experimental workflows for ”) |
