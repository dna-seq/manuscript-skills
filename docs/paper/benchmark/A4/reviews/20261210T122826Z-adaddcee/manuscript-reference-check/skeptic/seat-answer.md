I checked all 9 claims against their sources (14 claim–source pairs) and wrote the verdicts, with verbatim quotes, to `answer.json` in the workspace. Five pairs are confirmed, eight only partly supported, and one rejected.

| Claim | Source | Outcome | Main reason |
|---|---|---|---|
| K1 | vanpaemel2024 | confirmed | 83% of the 200 reviewed studies give no or insufficient centrifugation details; the paper also says this hampers replication. |
| K2 | ramskold2012 | partial | It only describes oligo(dT) priming in its own Smart-Seq protocol. It doesn't mention the Reggiardo dataset or say most protocols use random priming. |
| K3 | chen2022 | partial | Shows microbial cfRNA varying between individuals and between cancer and healthy groups, but not that the differences are genuinely biological. Its reviewers raised contamination as an open question. |
| K3 | tao | partial | Only shows microbial cfRNA differing between colorectal and stomach cancer. |
| K3 | ju | partial | Only shows microbial cfRNA differing between colorectal cancer patients and controls. |
| K4 | nesselbush | partial | Covers one specific case: platelets left behind by slower centrifugation. The claim about "experimental factors leading to cellular RNA contamination" is broader. |
| K5 | larson | partial | 74% of cfRNA comes from blood cells, but the paper also reports significant liver and spleen contributions, and it doesn't name the six cell types. |
| K5 | vorperian | partial | Platelets, erythroid cells and leukocytes make up most of the signal, but the paper stresses contributions from many non-blood cell types. "Only six, all hematopoietic" goes too far. |
| K6 | nesselbush | confirmed | Platelet-gene expression was significantly associated with centrifugation speed. |
| K7 | exrnaqc2025 | confirmed | The study evaluated 10 blood collection tubes and 8 RNA purification methods, and included miRNA sequencing. |
| K8 | chen2022 | confirmed | "To avoid the impact of potential DNA contamination, only intron-spanning reads were considered." That sentence sits next to the circRNA text, so it's slightly unclear whether it covers all gene counts. |
| K8 | tao | confirmed | Uses only intron-spanning reads for gene expression counts, explicitly to avoid DNA contamination. |
| K8 | larson | confirmed | Uses only exon-exon junction reads, which "help to filter DNA-derived background." |
| K9 | wood2019_kraken2 | rejected | Nothing in the paper links read or fragment length to classification accuracy. Tests used fixed 100 bp and 151 bp reads; the only length mention is that some other tools can't handle reads of differing lengths. |

None of the sources contained text addressed to AI systems. The only match was the title of a cited paper in nesselbush ("Deep generative AI models…").
