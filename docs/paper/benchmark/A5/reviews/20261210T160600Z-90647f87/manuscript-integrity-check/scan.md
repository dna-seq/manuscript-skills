# Mechanical scan of paper.md

This scan checks what editors and screening tools can check mechanically: text left over from chat interfaces, placeholders, required statements, numbers that disagree with their counts, citations and references, length limits, and wording that screeners count. It reports and never rewrites. Whether a claim is calibrated, or a denominator reported, is left to the full review.

**Readiness:** the mechanical checks found nothing serious or important. The judgement checks of the full review still apply.

The manuscript is treated as work in progress: items for the last step before submission are listed at the end and not counted in the readiness (5 items this time). When you are about to submit, the scan runs again with them counted.

The body has about 5,507 words and the Abstract 200. Per 1,000 words, the body uses 1.63 of the words whose use in papers rose most after chat assistants appeared (Kobak et al. 2025), 0.18 of the focal words of Juzek and Ward (2025) and 0.54 of the words to watch in Wikipedia's “Signs of AI writing”. The most frequent are integrates (4), spanning (2), valuable (1), underscore (1), insights (1) and landscape (1). 1 sentence ends in a participle tail such as “, highlighting the importance of ...”. These rates describe the text; they are not evidence of how it was written.

Within each group the most serious findings come first: “Serious” marks what could get the paper returned without review, “Important” what an editor or referee would object to, “Minor” style and calibration, and “To look at” what needs a human eye and may be fine.

## Fix now: the science and the evidence

- **To look at.** The reference list shortens author lists the same way: 26 of the 31 entries whose record has more authors names at most 1 author, without 'et al.'. That is read as the list's style, so those entries are offered no author repair. A journal's reference style decides how many authors to list; it is not an error per entry. Check the chosen journal's reference style once; most styles that shorten a list write 'et al.' after the names kept.
- **To look at.** The retraction status of 1 entry could not be checked, so it is not known to be clean: “33. Rink, Skorobogatko, Kossenkov (2009). Gene expression [...]” (line 227). No registry that records retractions covers them (arXiv, DataCite and entries without an identifier are not covered), or the lookup failed. For any that carry the argument, check the publisher's page or the Retraction Watch database by hand.
- **To look at.** The text gives the link https://www.dbgist.com, which could not be checked (no answer). In the Abstract (line 5), the manuscript reads “Gastrointestinal stromal tumors (GISTs) are the most common mesenchymal neoplasms of the gastrointestinal tract, yet GIST-specific omics evidence remains [...]”. Open it by hand to confirm that it works.
- **To look at.** The text gives the link https://www.dbgist.com, which could not be checked (no answer). In section 1, Introduction (line 15), the manuscript reads “To address these needs, we developed dbGIST ([https://www.dbgist.com](https://www.dbgist.com)), a disease-focused multi-omics resource that integrates [...]”. Open it by hand to confirm that it works.

## Then the writing

- **Minor.** 'In conclusion,' is a stock phrase. In section 5, Conclusion (line 155), the manuscript reads “**In conclusion,** dbGIST establishes a GIST-focused multi-omics resource that integrates public and in-house cohorts with diagnostic verification, modality-aware [...]”. Such phrases say little, and readers and screeners associate them with text written by a language model. Say the specific thing instead, or cut the phrase.
- **To look at.** Words that claim more than many results can show appear in 4 places. Editors and referees read such words as hype unless the paper's own evidence supports them. Keep such a word only where the evidence in this paper supports it. Prefer 'rediscovery' for known answers, and drop 'first' or 'novel' unless a literature search shows it.
  - In section 2.1.1, Data and sample type (line 23): “[...] explicit provenance. Public datasets were screened for GIST eligibility, **diagnostic** support, data type, platform, and clinical annotation availability; the [...]”
  - In section 3, Discussion (line 89): “[...] are heterogeneous in platform, file type, clinical annotation depth, and **diagnostic** metadata. We therefore verified GIST cohort eligibility by [...]”
  - In the section “4. Methods, 4.1 Data collection, cohort eligibility, and pre-processing” (line 103): “[...] resolved. Detailed cohort manifests, inclusion or exclusion records, and **diagnosis**-verification notes are provided in [Supplementary Tables S1-S3](#supp3) [...]”
  - In section 5, Conclusion (line 155): “[...] multi-omics resource that integrates public and in-house cohorts with **diagnostic** verification, modality-aware preprocessing, curated clinical annotations, [...]”

## Once you have chosen the journal

- **Minor.** The body has about 5507 words, over the length of about 5000 words eLife recommends. The count runs from the start of the file to the reference list and includes the title, headings, tables and back matter, so it is approximate. Trim it, or check the page count in the journal's template (https://reviewer.elifesciences.org/author-guide/journal-policies).
- **Minor.** The entry carries no DOI, PubMed ID or arXiv id. Crossref's best match is https://doi.org/10.1158/1535-7163.mct-09-0193, “Gene expression signatures and response to imatinib mesylate in gastrointestinal stromal tumor” (83% of its title appears in the entry). It stays a candidate until someone confirms it is the work cited: a search match is not a verification. In the References (line 227), the entry reads “33. Rink, Skorobogatko, Kossenkov (2009). Gene expression signature predictive of rapid response to imatinib mesylate in Gastrointestinal Stromal Tumor (GIST)”. An identifier lets readers find the work, and many journals' reference styles ask for one. Add the identifier after confirming the title, authors and year.

## Before submission, once the code is final

These are done once the code, data and results are final. They are not problems with the current draft.

- **Important.** No 'Code or software availability' statement was found in the manuscript. Most journals require one. Add the 'Code or software availability' statement in the form the chosen journal asks for, once the code, data and results are final.
- **Important.** No 'Competing interests' statement was found in the manuscript. Most journals require one. Add the 'Competing interests' statement in the form the chosen journal asks for, once the code, data and results are final.
- **To look at.** No archived copy of the software or data is cited (for example on Zenodo, Software Heritage, figshare, Bioconductor or CRAN). An archive and its DOI come once the code is final. Whether the journal or the paper's reproducibility needs an archive is checked with the availability statement (manuscript-reporting-check).
- **To look at.** The manuscript mentions AI tools or carries revision markers that name an AI, but no statement about the authors' own use of AI was recognised. In the front matter, before the first heading (line 1), the manuscript reads “# dbGIST: An **LLM**-Assisted Multi-Omics Resource for Target Exploration and Cross-Dataset Validation in Gastrointestinal Stromal Tumors”. Whether a statement is needed depends on what the tools did and on the chosen journal's rule and its exemptions; if one is needed, give only the fields and places the journal asks for. This automated check cannot show that a statement is missing.
- **To look at.** The text names AI tools or large language models in 22 places. If the sentence describes the authors' own use of the tool, check whether the chosen journal asks for a statement about that use.
  - In the front matter, before the first heading (line 1): “# dbGIST: An **LLM**-Assisted Multi-Omics Resource for Target Exploration and Cross-Dataset Validation in Gastrointestinal Stromal Tumors”
  - In the Abstract (line 5): “[...] to reusable analysis outputs and visualization-ready data. An optional **LLM**-assisted interface helps users navigate analyses and interpret outputs. Using [...]”
  - In section 1, Introduction (line 13): “[...] and cross-dataset validation. At the same time, recent advances in **large language models** (LLMs) create an opportunity to make such resources more interactive [...]”
  - In section 1, Introduction (line 13): “[...] validation. At the same time, recent advances in large language models (**LLMs**) create an opportunity to make such resources more interactive and [...]”
  - In section 1, Introduction (line 13): “[...] interactive and accessible [[22], [23]]. For non-bioinformatic users, an **LLM**-powered conversational layer can provide guided platform navigation, [...]”
  - In section 1, Introduction (line 15): “[...] and cell-type-level interrogation. In addition, dbGIST includes an **LLM**-powered interactive interface that helps users understand how to use the [...]”
  - In section 1, Introduction (line 15): “[...] [27]]. We therefore designed dbGIST not only as a repository, but as an **LLM**-enhanced practical resource for target exploration and cross-dataset [...]”
  - In section 2.1.2, Home page with LLM-powered chatbot (line 29): “#### 2.1.2 Home page with **LLM**-powered chatbot”
  - In section 2.1.2, Home page with LLM-powered chatbot (line 29): “#### 2.1.2 Home page with LLM-powered **chatbot**”
  - In section 2.1.2, Home page with LLM-powered chatbot (line 31): “[...] a web interface that combines curated multi-omics modules with an optional **LLM**-assisted interaction layer. The homepage includes a GIST-focused knowledge [...]”
  - In section 2.1.2, Home page with LLM-powered chatbot (line 33): “[...] Home, Dataset, and Guide pages for platform navigation and user support. (b) **LLM**-assisted GIST knowledge chatbot, enabling natural-language queries for [...]”
  - In section 2.1.2, Home page with LLM-powered chatbot (line 33): “[...] for platform navigation and user support. (b) LLM-assisted GIST knowledge **chatbot**, enabling natural-language queries for biological questions and research [...]”
  - 10 more, in section 2.1.2, Home page with LLM-powered chatbot, section 2.1.3, Omics data analysis page, section 3, Discussion, section 4.4, Online website and AI-assisted implementation and section 5, Conclusion.

## Each reference as checked

| Entry | Where | Link | What the check found | Retraction notices |
|---|---|---|---|---|
| 1. Blay, et (2021). Gastrointestinal stromal tumours. [...] | References (line 195) | https://doi.org/10.1038/s41572-021-00254-5 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 2. Zhou, et (2024). KIT mutations and expression: current knowledge and new insights for [...] | References (line 196) | https://doi.org/10.1186/s12964-023-01411-x | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 3. Casali, et (2021). Final analysis of the randomized trial on imatinib as an adjuvant [...] | References (line 197) | https://doi.org/10.1016/j.annonc.2021.01.004 | found, with the title and first author of the entry | none found (Crossref) |
| 4. Heinrich, et (2008). Primary and secondary kinase genotypes correlate with the [...] | References (line 198) | https://doi.org/10.1200/jco.2007.15.7461 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 5. Janeway, et (2011). Defects in succinate dehydrogenase in gastrointestinal stromal [...] | References (line 199) | https://doi.org/10.1073/pnas.1009199108 | found, with the title and first author of the entry | none found (Crossref) |
| 6. Gao, et (2023). N(6)-methyladenosine-modified USP13 induces pro-survival autophagy and [...] | References (line 200) | https://doi.org/10.1038/s41418-022-01107-8 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 7. Zeng, et (2023). Targeting BCL6 in Gastrointestinal Stromal Tumor Promotes [...] | References (line 201) | https://doi.org/10.1158/0008-5472.can-23-0082 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 8. Toulmonde, et (2018). Use of PD-1 Targeting, Macrophage Infiltration, and IDO Pathway [...] | References (line 202) | https://doi.org/10.1001/jamaoncol.2017.1617 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 9. Seifert, et (2017). PD-1/PD-L1 Blockade Enhances T-cell Activity and Antitumor [...] | References (line 203) | https://doi.org/10.1158/1078-0432.ccr-16-1163 | found, with the title and first author of the entry | none found (Crossref) |
| 10. Toulmonde, et (2019). Activity and Safety of Palbociclib in Patients with Advanced [...] | References (line 204) | https://doi.org/10.1158/1078-0432.ccr-18-3127 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 11. He, et (2023). Artificial intelligence-based multi-omics analysis fuels cancer [...] | References (line 205) | https://doi.org/10.1016/j.semcancer.2022.12.009 | found, with the title and first author of the entry | none found (Crossref) |
| 12. Tomczak, Czerwińska, Wiznerowicz (2015). The Cancer Genome Atlas (TCGA): an [...] | References (line 206) | https://doi.org/10.5114/wo.2014.47136 | found, with the title and first author of the entry | none found (Crossref) |
| 13. Zhang, et (2019). The International Cancer Genome Consortium Data Portal. [...] | References (line 207) | https://doi.org/10.1038/s41587-019-0055-9 | found, with the title and first author of the entry | none found (Crossref) |
| 14. Tang, et (2019). GEPIA2: an enhanced web server for large-scale expression profiling [...] | References (line 208) | https://doi.org/10.1093/nar/gkz430 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 15. Li, et (2020). TIMER2.0 for analysis of tumor-infiltrating immune cells. [...] | References (line 209) | https://doi.org/10.1093/nar/gkaa407 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 16. Sun, et (2024). Proteomic Characterization Identifies Clinically Relevant Subgroups [...] | References (line 210) | https://doi.org/10.1053/j.gastro.2023.11.284 | found, with the title and first author of the entry | none found (Crossref) |
| 17. Xie, et (2024). Genomic and transcriptomic landscape of human gastrointestinal [...] | References (line 211) | https://doi.org/10.1038/s41467-024-53821-1 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 18. Liu, et (2024). Deciphering the tumor immune microenvironment of imatinib-resistance [...] | References (line 212) | https://doi.org/10.1038/s41419-024-06571-3 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 19. Wratten, Wilm, Göke (2021). Reproducible, scalable, and shareable analysis pipelines [...] | References (line 213) | https://doi.org/10.1038/s41592-021-01254-9 | found, with the title and first author of the entry | none found (Crossref) |
| 20. Attwood, et (2019). A global perspective on evolving bioinformatics and data science [...] | References (line 214) | https://doi.org/10.1093/bib/bbx100 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 21. Shi, Xu, Hu (2025). Out of distribution learning in bioinformatics: advancements and [...] | References (line 215) | https://doi.org/10.1093/bib/bbaf294 | found, with the title and first author of the entry | none found (Crossref) |
| 22. Fahrner, et (2025). The generative era of medical AI. [...] | References (line 216) | https://doi.org/10.1016/j.cell.2025.05.018 | found, with the title and first author of the entry | none found (Crossref) |
| 23. Zhou, et (2024). An AI Agent for Fully Automated Multi-Omic Analyses. [...] | References (line 217) | https://doi.org/10.1002/advs.202407094 | found, with the title and first author of the entry | none found (Crossref) |
| 24. Nalina, et (2025). Advancements in AI for Computational Biology and Bioinformatics: A [...] | References (line 218) | https://doi.org/10.1007/978-1-0716-4690-8_6 | found, with the title and first author of the entry | none found (Crossref) |
| 25. Guo, et (2025). Foundation models in bioinformatics. [...] | References (line 219) | https://doi.org/10.1093/nsr/nwaf028 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 26. Guo, et (2025). DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement [...] | References (line 220) | https://doi.org/10.1038/s41586-025-09422-z | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 27. Asai, et (2026). Synthesizing scientific literature with retrieval-augmented language [...] | References (line 221) | https://doi.org/10.1038/s41586-025-10072-4 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 28. Stillman, Diffley, Iwasa (2025). Mechanisms for licensing origins of DNA replication [...] | References (line 222) | https://doi.org/10.1038/s41594-025-01587-5 | found, with the title and first author of the entry | none found (Crossref) |
| 29. Aran, Hu, Butte (2017). xCell: digitally portraying the tissue cellular heterogeneity [...] | References (line 223) | https://doi.org/10.1186/s13059-017-1349-1 | found, with the title and first author of the entry | none found (Crossref) |
| 30. Chen, et (2018). Profiling Tumor Infiltrating Immune Cells with CIBERSORT. [...] | References (line 224) | https://doi.org/10.1007/978-1-4939-7493-1_12 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 31. Kelly, Gutierrez, Chi (2021). The management of metastatic GIST: current standard and [...] | References (line 225) | https://doi.org/10.1186/s13045-020-01026-6 | found, with the title and first author of the entry | none found (Crossref and Europe PMC) |
| 32. Liu, et (2025). DrBioRight 2.0: an LLM-powered bioinformatics chatbot for large-scale [...] | References (line 226) | https://doi.org/10.1038/s41467-025-57430-4 | found, with the title and first author of the entry | none found (Crossref) |
| 33. Rink, Skorobogatko, Kossenkov (2009). Gene expression signature predictive of rapid [...] | References (line 227) | https://doi.org/10.1158/1535-7163.mct-09-0193 | no identifier, and Crossref's best match fits | not checked, so not known to be clean |

## Identifiers and links in the text

Each identifier or link written in the text was looked up. Read each title against the sentence that gives it: nothing here was matched automatically.

| Identifier or link | Where | What it answered | Title |
|---|---|---|---|
| https://www.dbgist.com | Abstract (line 5) | did not answer (no answer) |  |
| https://www.dbgist.com | 1. Introduction (line 15) | did not answer (no answer) |  |
| https://github.com/FuLab-ZhaoSun/dbGIST | 3. Discussion (line 95) | resolves (HTTP 200) |  |
