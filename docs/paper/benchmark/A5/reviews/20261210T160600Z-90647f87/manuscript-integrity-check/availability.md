# Availability check: paper.md

This report checks where the data, code and software of paper.md can be found, against the rules recorded for eLife. Identifiers were looked up in their public archives (malformed identifiers and anonymised review links never are). Nothing in the current draft needs to change for availability. 2 items for the end, once the code, data and results are final, are listed last and do not count against the draft. What could not be checked is listed after the findings; none of it counts as passed.

## Before submission, once the code is final

None of these is a problem with the current draft. They are done once the code, data and results are final, and they do not count against the draft.

1. **The repository FuLab-ZhaoSun/dbGIST is cited without a release, tag or commit.** Optional. In the section “3. Discussion” (line 95), the manuscript says “[...] domain-specific research platforms ([**https://github.com/FuLab-ZhaoSun/dbGIST](https://github.com/FuLab-ZhaoSun/dbGIST**)).” The GitHub repository https://github.com/FuLab-ZhaoSun/dbGIST is cited without a release, tag or commit and without an archived copy, so the code behind the results can change after publication. The repository has no release or tag at all. Once the code is final, tag a release for the version used, archive it (Zenodo or Software Heritage) and cite the tag and the DOI.

2. **The repository FuLab-ZhaoSun/dbGIST has no licence.** Optional. In the section “3. Discussion” (line 95), the manuscript says “[...] domain-specific research platforms ([**https://github.com/FuLab-ZhaoSun/dbGIST](https://github.com/FuLab-ZhaoSun/dbGIST**)).” GitHub reports no licence file for FuLab-ZhaoSun/dbGIST (https://github.com/FuLab-ZhaoSun/dbGIST). Without one, nobody else may legally reuse or redistribute the code. Add a LICENSE file with an open-source licence (for example MIT, BSD-3-Clause, Apache-2.0 or GPL-3.0) before submission.

## What this run could not check

These identifiers could not be looked up, so none of them is counted as found:

- the link https://www.dbgist.com, in the section “Data availability” (line 159), could not be checked (the server answered with an error (HTTP 530) on 3 attempts).

## The journal's recorded rules

These availability rules for eLife were recorded on 2026-10-15 from https://reviewer.elifesciences.org/author-guide/journal-policies. Check them on the journal's own page before treating any of them as binding.

- No availability rule is recorded; read the journal's page.

Read together, they ask for none of these: an archived copy of the code, an open-source licence, the software's location in the abstract and a reporting checklist.

## Availability statements found

| Statement | Where | Covers | What it names | Links | Notes |
|---|---|---|---|---|---|
| “Data availability” | In the section “Data availability” (lines 157 to 160) | data | FuLab-ZhaoSun/dbGIST, ngdc.cncb.ac.cn/gsa-human, www.cbioportal.org, www.dbgist.com, www.ebi.ac.uk/biostudies/arrayexpress, www.iprox.cn, www.ncbi.nlm.nih.gov/geo | https://www.dbgist.com, https://www.ncbi.nlm.nih.gov/geo, https://www.ebi.ac.uk/biostudies/arrayexpress, https://ngdc.cncb.ac.cn/gsa-human/, https://www.iprox.cn, https://www.cbioportal.org/, https://github.com/FuLab-ZhaoSun/dbGIST | points only to the article and its supplement |

## Identifiers found

Each identifier outside the reference list, where it first appears and what the lookup found. Licences, releases and versions are checked only for the authors' own code; an identifier cited as context (a tool in a comparison table, software the paper only cites, an identifier the text excludes) is checked only for existence.

| Identifier | Link | First appears | Whose | Version cited | Result |
|---|---|---|---|---|---|
| GEO GSE132542 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE132542 | in the section “2.2.1 Clinical associations” (line 49) | mentioned in the text | none | found (Public on Jun 12 2019; titled “Molecular comparison of imatinib-naïve and resistant gastroi”) |
| GEO GSE51697 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE51697 | in the section “2.2.1 Clinical associations” (line 49) | mentioned in the text | none | found (Public on Nov 20 2013; titled “The effect of imatinib therapy on tumor associated macrophag”) |
| ArrayExpress E-MTAB-373 | https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-373 | in the section “2.2.1 Clinical associations” (line 51) | mentioned in the text | none | found (public at BioStudies; titled “Transcription profiling by array of human gastro-intestinal ”) |
| GEO GSE136755 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE136755 | in the section “2.2.1 Clinical associations” (line 51) | mentioned in the text | none | found (Public on Dec 04 2019; titled “Driver gene alterations and activated signaling pathways tow”) |
| GEO GSE21315 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE21315 | in the section “2.2.1 Clinical associations” (line 51) | mentioned in the text | none | found (Public on Apr 13 2010; titled “Genes differentially expressed in primary and metastatic liv”) |
| GEO GSE47911 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE47911 | in the section “2.2.1 Clinical associations” (line 51) | mentioned in the text | none | found (Public on Jun 14 2013; titled “Gene expression signatures in gastric gastrointestinal strom”) |
| GEO GSE162115 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE162115 | in the section “2.2.2 Cell type distributions” (line 55) | mentioned in the text | none | found (Public on Jan 11 2021; titled “Single-Cell transcriptome analysis revealed the heterogeneit”) |
| GEO GSE254762 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE254762 | in the section “2.2.2 Cell type distributions” (line 55) | mentioned in the text | none | found (Public on Mar 13 2024; titled “Deciphering the Tumor Immune Microenvironment of Imatinib-Re”) |
| GEO GSE15966 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE15966 | in the section “2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75) | mentioned in the text | none | found (Public on Nov 24 2009; titled “Gene expression signature predictive of rapid response to im”) |
| GEO GSE225819 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE225819 | in the section “2.2.4 Immune infiltration, immunomodulators, and candidate compounds” (line 75) | mentioned in the text | none | found (Public on Mar 31 2023; titled “Expression Profiling Identifies Key Genes in GIST Patients w”) |
| GitHub FuLab-ZhaoSun/dbGIST | https://github.com/FuLab-ZhaoSun/dbGIST | in the section “3. Discussion” (line 95) | named in an availability statement | none | found (public repository) |
| web address ngdc.cncb.ac.cn/gsa-human | https://ngdc.cncb.ac.cn/gsa-human | in the section “Data availability” (line 159) | named in an availability statement | none | found (the address redirects to http://ngdc.cncb.ac.cn/gsa-human/) |
| web address www.cbioportal.org | https://www.cbioportal.org | in the section “Data availability” (line 159) | named in an availability statement | none | found (the page answers) |
| web address www.dbgist.com | https://www.dbgist.com | in the section “Data availability” (line 159) | named in an availability statement | none | not checked (the server answered with an error (HTTP 530) on 3 attempts) |
| web address www.ebi.ac.uk/biostudies/arrayexpress | https://www.ebi.ac.uk/biostudies/arrayexpress | in the section “Data availability” (line 159) | named in an availability statement | none | found (the page answers) |
| web address www.iprox.cn | https://www.iprox.cn | in the section “Data availability” (line 159) | named in an availability statement | none | found (the page answers) |
| web address www.ncbi.nlm.nih.gov/geo | https://www.ncbi.nlm.nih.gov/geo | in the section “Data availability” (line 159) | named in an availability statement | none | found (the address redirects to http://www.ncbi.nlm.nih.gov/geo/) |
