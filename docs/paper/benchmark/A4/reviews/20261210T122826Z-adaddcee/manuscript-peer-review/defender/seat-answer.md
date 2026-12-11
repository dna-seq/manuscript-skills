I've written `defence.json` in the workspace with one entry for each of the 49 concerns (D1–D49). I couldn't run a JSON parser here, so the file hasn't been machine-validated, though I built it to be well-formed.

| Outcome | Count | Concerns |
|---|---|---|
| Premise not supported | 1 | D15 |
| Partly answered | 20 | D4, D5, D9, D11, D16, D17, D18, D24, D25, D26, D29, D30, D33, D35, D36, D37, D42, D43, D46 |
| Not answered | 28 | the rest |

**The one rejected premise.** D15 says reads Kraken2 leaves unclassified stay in both quantifications. The Recommendations section says filtering removes genuine human reads that are "either unclassified or misclassified as non-human", and the Code availability section describes the filter as extracting human reads. One Results sentence ("removing every read classified as non-human") is looser, so the paper isn't fully consistent; I say so in the entry. D15's other point, that a genome-wide Pearson r is weak evidence, still stands and is covered by D20 and D34.

**Where the paper already says part of what reviewers ask:**
- **Batch correction (D4, D35, D43):** the Discussion admits that more advanced batch-correction methods weren't evaluated. It still calls standardization "the only reliable path".
- **Toden DNase status (D17, D33):** the Fig. 1A legend and the Results both call it speculation. The Recommendations still state the DNase-not-capture attribution as a finding.
- **EB results come from one shared workflow (D24, D29, D46):** the Recommendations say so explicitly. Neither these nor the double-DNase recommendation name which datasets or labs are behind each protocol.
- **Confounding (D42):** the Results word it as a possibility ("raises the concern that…"). The Abstract says "demonstrate".

**Problems the reviewers flagged that the manuscript confirms:**
- **Pipeline version:** the Methods give nf-core/rnaseq 3.8.1, but reference 31 cites v3.18.0 (D22, D37).
- **Fragment length:** the Recommendations claim robustness "regardless of fragment length". The Results report median r = 0.61 below 100 bp (D2).
- **NG80 and deduplication:** NG80 is defined on "deduplicated reads" but computed from Salmon raw counts. The text never says whether those counts were deduplicated (D3, D13).

**Small factual errors in otherwise valid concerns** (noted in each entry, not counted against them):
- D8: the 261 median NG80 is for WRO and WRR together, not WRR alone.
- D30: NG80 uses raw counts, not TPM.
- D39 and D47: the paper itself shows fewer than 11 or 15 independent labs.
- D26: the paper does report rRNA depletion among the included datasets.

**Duplicate concerns:** several are near-duplicates, so their answers repeat on purpose: D3/D13, D6/D7/D12, D10/D19/D46, D22/D37, D31/D39/D47 and D20/D34.

The supplementary figures weren't provided, so where an answer may sit there (for example per-dataset FSR and strandedness for the EB datasets, D11), I mark it as unverifiable rather than answered.
