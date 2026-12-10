My recommendation for eLife is **major revision**, which under eLife's model would mean "useful to valuable" significance with **incomplete** evidence. The resource fills a real gap: GIST has no dedicated cohort in TCGA or ICGC. Testing within each cohort, rather than pooling, is also a sound design. But the evidence that the resource works is weaker than the paper's framing. I wrote 16 findings (SK-1 to SK-16), 4 strengths and a report to `findings.json`, and the criteria to `criteria.md`. I didn't run the schema checker, since the brief rules out running the panel's scripts. The report's summary runs to six sentences, one more than the schema's five; I left it at that.

**What a hostile referee would lead with**
- **Proliferation explains the case study (SK-1, SK-4, SK-7, SK-9, SK-11, SK-12, grouped).** MCM7 is a standard proliferation gene, and NIH risk is partly defined by mitotic count. Every MCM7 result follows from that alone: risk, mitotic index, metastasis, survival, "resistance", predicted C6-ceramide response, the "MEP" immune signal and the knockdown phenotype. The paper never compares MCM7 with MKI67 or adjusts for proliferation, though it shows the MCM7–MKI67 correlation itself (Fig. 7A).
- **The sentence most likely to be quoted back:** "These experiments provide biological support for the dbGIST-derived prioritization of MCM7…". Knocking down part of the replication machinery slows growth in any dividing cell, so this tests a much easier claim than the one stated.
- **The weakest link (SK-2):** the paper never says how MCM7 was chosen, so calling it a "resource-derived candidate" can't be checked.

**Selective reporting and possible artefacts**
- **SK-3:** Figs. 3C and 3E each show four cohorts, but the text reports p-values for only three, with no correction for the many tests.
- **SK-4:** the AUC of 0.87 compares resistant with untreated tumours, not resistant with sensitive ones, in the same dataset where metastatic tumours have higher MCM7.
- **SK-5:** the AUC of 1.0 in macrophages comes with no group sizes and no batch check.
- **SK-6:** the survival cutpoint appears to be optimised, and the cohort, n and number of events aren't given.
- **SK-10 and SK-16 (questions for the authors):** whether the single-cell tests treat cells or patients as the unit, and whether any samples are shared across cohorts. The paper reports no check for either.

**Claims that go beyond the evidence**
- **SK-13:** the LLM layer is in the title, but it is never evaluated, and the model used isn't named.
- **SK-14:** "Cross-dataset validation" is promised, but there is no test that the resource recovers known GIST biology.

**eLife policy gaps**
- **SK-15:** the in-house data have no repository accessions, and only "key code components" are released.
- **SK-8:** the cell lines' source, authentication and mycoplasma testing aren't reported, nor are replicate counts or the number of siRNAs.

No novelty or priority wording ("first", "only") was found, and the introduction explains why the resource is needed, so criteria C5 and C6 have coverage lines instead of findings. The figures came only as legends with no images, and the supplementary files weren't in the workspace. So I couldn't check the figure panels against the text or confirm the cohort lists in Supplementary Tables S1–S3, and `criteria.md` notes this.
