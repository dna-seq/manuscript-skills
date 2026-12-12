# Availability check: paper.md

This report checks where the data, code and software of paper.md can be found, against the rules recorded for eLife. Identifiers were looked up in their public archives (malformed identifiers and anonymised review links never are). 2 findings concern the current draft, 2 of them major. 1 item for the end, once the code, data and results are final, is listed last and does not count against the draft. What could not be checked is listed after the findings; none of it counts as passed.

## Fix now

1. **The “Data availability” statement names nothing a reader could find.** Major. In the section “Data availability” (line 139), the manuscript says “6 annotated images of confocal h2bgcamp neurons in zebrafish.” It gives no accession, DOI, link or other location, so a reader cannot find the data or code it describes. The Abstract already presents it as released (“hand-labeled confocal dataset”), so this is missing now, not at the end. Name where each dataset or the code is (accession, DOI or URL), or state why it cannot be shared and how to apply for access.

## Then the writing

2. **Data the paper produced itself have no repository or accession.** Major. In the section “Evaluation on challenging 3D microscopy datasets” (line 41), the manuscript says “Furthermore, we benchmarked our model on the Parhyale-Nuclei-IGFL dataset [[44]] and **our own** dataset of confocal Zebrafish neurons.” The paper says it produced data of its own, but no availability statement names a repository, accession, DOI or link for them. Accessions given for public datasets the paper reused do not cover these. It says so also in “In addition, we incorporate our own dataset of seven labeled image cubes from zebrafish neurons (N = 1,543) imaged with confocal microscopy, which pose [...]” (in the section “Data preprocessing” (line 95)); “[...] modest attention; however, both the results reported in their paper and our own experiments confirm that it consistently yields a measurable improvement [...]” (in the section “Core Architecture” (line 127)). Deposit the new data in a public or controlled-access archive and give each dataset's accession in the statement; if they cannot be shared, say why and how a reader can apply for access.

## Before submission, once the code is final

None of these is a problem with the current draft. They are done once the code, data and results are final, and they do not count against the draft.

3. **The repository postnubilaphoebus/Penumbria is cited without a release, tag or commit.** Optional. In the section “Code availability” (line 151), the manuscript says “Code is available at [**https://github.com/postnubilaphoebus/Penumbria](https://github.com/postnubilaphoebus/Penumbria**) under a non-commercial license.” The GitHub repository https://github.com/postnubilaphoebus/Penumbria is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

## What this run could not check

These identifiers could not be looked up, so none of them is counted as found:

- GitHub postnubilaphoebus/Penumbria (https://github.com/postnubilaphoebus/Penumbria), in the section “Code availability” (line 151), could not be checked (the server could not be reached (ConnectError)).

## The journal's recorded rules

These availability rules for eLife were recorded on 2026-10-15 from https://reviewer.elifesciences.org/author-guide/journal-policies. Check them on the journal's own page before treating any of them as binding.

- No availability rule is recorded; read the journal's page.

Read together, they ask for none of these: an archived copy of the code, an open-source licence, the software's location in the abstract and a reporting checklist.

## Availability statements found

| Statement | Where | Covers | What it names | Links | Notes |
|---|---|---|---|---|---|
| “Data availability” | In the section “Data availability” (lines 139 to 142) | data | nothing | none | none |
| “Code availability” | In the section “Code availability” (lines 149 to 152) | code | postnubilaphoebus/Penumbria | https://github.com/postnubilaphoebus/Penumbria | none |

## Identifiers found

Each identifier outside the reference list, where it first appears and what the lookup found. Licences, releases and versions are checked only for the authors' own code; an identifier cited as context (a tool in a comparison table, software the paper only cites, an identifier the text excludes) is checked only for existence.

| Identifier | Link | First appears | Whose | Version cited | Result |
|---|---|---|---|---|---|
| GitHub postnubilaphoebus/Penumbria | https://github.com/postnubilaphoebus/Penumbria | in the section “Code availability” (line 151) | named in an availability statement | none | not checked (the server could not be reached (ConnectError)) |
