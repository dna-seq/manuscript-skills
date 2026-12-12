# Availability check: paper.md

This report checks where the data, code and software of paper.md can be found, against the rules recorded for eLife. This was an offline run, so nothing was looked up and no identifier is counted as found. Nothing in the current draft needs to change for availability. The authors are about to submit, so the 4 items for the end count as well; none is major. What could not be checked is listed after the findings; none of it counts as passed.

## Before submission, once the code is final

1. **Data under controlled access are named without their accession.** Optional. In the section “Initial processing of external sequencing data” (line 135), the manuscript says “Access to protected datasets (Decruyenaere) was granted **upon request** by corresponding authors; the corresponding FASTQ files were downloaded from the European [...]”. The data are in a controlled-access archive (European Genome-phenome Archive), whose access committee grants them on application: a valid route, not material offered only by the authors. The sentence gives no accession, so a reader cannot find the study to apply for. Give the archive's study or dataset accession (EGAS/EGAD, phs, JGAS/JGAD) where the data are named.

2. **The repository Flomics/fl-cfRNAmeta is cited without a release, tag or commit.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 182), the manuscript says “[...] in the project’s GitHub repository ([**https://github.com/Flomics/fl-cfRNAmeta](https://github.com/Flomics/fl-cfRNAmeta**)), under the nextflow/ subdirectory.” The GitHub repository https://github.com/Flomics/fl-cfRNAmeta is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

3. **The repository Flomics/fl-KrakenBAM is cited without a release, tag or commit.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 186), the manuscript says “[...] profiles, we used fl-KrakenBAM ([**https://github.com/Flomics/fl-KrakenBAM](https://github.com/Flomics/fl-KrakenBAM**)), a Nextflow pipeline developed in [...]”. The GitHub repository https://github.com/Flomics/fl-KrakenBAM is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

4. **The repository Flomics/fl-kraken2 is cited without a release, tag or commit.** Optional. In the section “Primary and secondary bioinformatics analysis” (line 186), the manuscript says “[...] a Nextflow pipeline developed in house ([**https://github.com/Flomics/fl-kraken2](https://github.com/Flomics/fl-kraken2**)).” The GitHub repository https://github.com/Flomics/fl-kraken2 is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

## What this run could not check

This was an offline run, so none of the identifiers listed at the end was looked up. Whether each one exists, and the licences and releases of the authors' code, are not assessed; a run with the online lookups checks them.

## The journal's recorded rules

These availability rules for eLife were recorded on 2026-10-15 from https://reviewer.elifesciences.org/author-guide/journal-policies. Check them on the journal's own page before treating any of them as binding.

- No availability rule is recorded; read the journal's page.

Read together, they ask for none of these: an archived copy of the code, an open-source licence, the software's location in the abstract and a reporting checklist.

## Availability statements found

| Statement | Where | Covers | What it names | Links | Notes |
|---|---|---|---|---|---|
| “Data availability” | In the section “Data availability” (lines 234 to 237) | data | PRJEB90290 | none | none |
| “Code availability” | In the section “Code availability” (lines 244 to 247) | code | Flomics/fl-KrakenBAM, Flomics/fl-cfRNAmeta, Flomics/fl-kraken2 | https://github.com/Flomics/fl-cfRNAmeta, https://github.com/Flomics/fl-kraken2, https://github.com/Flomics/fl-KrakenBAM | none |

## Identifiers found

Each identifier outside the reference list, where it first appears and what the lookup found. Licences, releases and versions are checked only for the authors' own code; an identifier cited as context (a tool in a comparison table, software the paper only cites, an identifier the text excludes) is checked only for existence.

| Identifier | Link | First appears | Whose | Version cited | Result |
|---|---|---|---|---|---|
| GitHub Flomics/fl-cfRNAmeta | https://github.com/Flomics/fl-cfRNAmeta | in the section “Primary and secondary bioinformatics analysis” (line 182) | named in an availability statement | none | not checked (not looked up in this offline run) |
| GitHub Flomics/fl-KrakenBAM | https://github.com/Flomics/fl-KrakenBAM | in the section “Primary and secondary bioinformatics analysis” (line 186) | named in an availability statement | none | not checked (not looked up in this offline run) |
| GitHub Flomics/fl-kraken2 | https://github.com/Flomics/fl-kraken2 | in the section “Primary and secondary bioinformatics analysis” (line 186) | named in an availability statement | none | not checked (not looked up in this offline run) |
| SRA/ENA/DDBJ PRJEB90290 | https://www.ebi.ac.uk/ena/browser/view/PRJEB90290 | in the section “Data availability” (line 236) | named in an availability statement | none | not checked (not looked up in this offline run) |
