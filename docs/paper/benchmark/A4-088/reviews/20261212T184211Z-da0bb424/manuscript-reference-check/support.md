# Do the cited sources contain the quoted passages?

This report covers the 35 claims in claims.yaml. For each claim it looks for the quoted passage in the source's text, then compares the claim's numbers and direction of effect with the passage. It is a mechanical check: a passage that was found still has to be read to decide whether it supports the claim.

For 27 claims, the quoted passage was found in the source and nothing was flagged. For 3 claims, the passage was found, but a number in the claim is not in it. For 1 claim, the passage was found, but it points in a different direction from the claim. For 1 claim, the quoted passage was not found in the source text. For 3 claims, no source text was available, so the check could not run.

## The reading's outcomes

Of the 35 claims read, 16 supported, 10 partly supported, 1 not supported, 8 could not be checked.

The check ran offline, so sources given only as an identifier were read from the local cache. A run with the online lookups fetches their open-access text.

## The quoted passage was not found in the source (claim A11)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 43): “Notably, a stark divergence was observed even within the same protocol, with the Roskams-Hieter “pilot” and “validation” cohorts showing markedly different median mapping rates of 31% and 87%, respectively, despite an identical processing workflow^[3]^.”

It cites reference 3 (https://doi.org/10.1038/s41698-022-00270-y). The full text was read from Europe PMC.

The quoted passage, “All samples with various diagnoses within the same sample set were collected and processed using a uniform protocol by the same staff at Oregon Health and Science University. ... The validation set and the pilot set were collected and processed independently by two groups of staff. ... For all cohorts, whole blood samples were collected in EDTA-anticoagulated vacutainers.”, was not found in the source text.
The closest passage in the source, about 78% alike, reads “samples with various diagnoses within the same sample set were collected and processed using a uniform protocol by the same staff at oregon health and science university. the validation set and the pilot set were collected and processed independently by two groups of staff. the clinical information regarding study participants are given in the supplementaty table s1. the pilot set includes 10”. The quote may be misquoted, or it may sit in a figure, a table or a supplement that the text lacks.

## The passage points in a different direction from the claim (claim A2)

The manuscript says, under Introduction (paper.md, line 9): “For example, studies have demonstrated significant disruptions in cfRNA profiles in patients with various cancers^[2]–[4],[7],[8]^, and cfRNAs detected in maternal plasma can predict gestational age and risks of preterm birth or preeclampsia^[9],[10]^.”

It cites reference 9 (https://doi.org/10.1126/science.aar3819). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “In a pilot study of 31 healthy pregnant women, we found that measurement of nine cell-free RNA (cfRNA) transcripts in maternal blood predicted gestational age with comparable accuracy to ultrasound but at substantially lower cost. ... In a related study of 38 women (23 full-term and 15 preterm deliveries), all at elevated risk of delivering preterm, we identified seven cfRNA transcripts that accurately classified women who delivered preterm up to 2 months in advance of labor.” Its parts were found in order, with the omissions marked.

The passage states no difference or association, but the claim states an association. A word list cannot read every sentence, so read both and decide.
Located in the abstract; the full text was not available.

## A number in the claim is not in the passage (claim A6)

The manuscript says, under Results, Lack of standardization in pre-analytical and library preparation protocols (paper.md, line 23): “We curated a diverse collection of cfRNA-Seq data from 15 published studies^[2]–[4],[7]–[9],[18]–[26]^, supplemented by an in-house dataset (Flomics, unpublished) and, for reference, samples from bulk tissue RNA-Seq (ENCODE/EN-TEx^[27]^) and cell-free DNA-Seq (cfDNA, Wei^[28]^) ([Fig. 1A](#fig1), see Methods).”

It cites reference 23 (https://doi.org/10.1093/nsr/nwae022). The full text was read from Europe PMC.

The quoted passage was found in the source: “The whole transcriptome mapping characteristics of cfRNA in serum from patients with liver cancer was described and a cfRNA signature with six cfRNAs was identified to diagnose liver cancer with high diagnostic efficiency (area under curve = 0.905 in the independent validation cohort) using this MOF method.”

The claim gives 15, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.

## A number in the claim is not in the passage (claim A31)

The manuscript says, under Methods, Primary and secondary bioinformatics analysis (paper.md, line 186): “Kraken2^[35]^ (version 2.1.2) was run separately from the nf-core/rnaseq pipeline to infer the taxonomic composition of samples using fl-kraken2, a Nextflow pipeline developed in house ([https://github.com/Flomics/fl-kraken2](https://github.com/Flomics/fl-kraken2)).”

It cites reference 35 (https://doi.org/10.1186/s13059-019-1891-0). The full text was read from Europe PMC.

The quoted passage was found in the source: “Here, we introduce Kraken 2, which provides a major reduction in memory usage as well as faster classification, a spaced seed searching scheme, a translated search mode for matching in amino acid space, and continued compatibility with the Bracken [14] species-level sequence abundance estimation algorithm.”

The claim gives 2.1, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.
The passage around the quote cites or reports other work (“[14]”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## A number in the claim is not in the passage (claim A35)

The manuscript says, under Methods, Cell type of origin deconvolution (paper.md, line 212): “We used Tabula Sapiens^[44]^ 1.0, as provided in the Vorperian *et al.* paper, as the cell type basis matrix for nu-SVR.”

It cites reference 44 (https://doi.org/10.1126/science.abl4896). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “We created a human reference atlas comprising nearly 500,000 cells from 24 different tissues and organs, many from the same donor.”

The claim gives 1.0, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.
Located in the abstract; the full text was not available.

## This claim could not be checked: no source text was available (claim A9)

The manuscript says, under Results, A best-practice, uniform data processing pipeline (paper.md, line 39): “To ensure a standardized analysis of all datasets, we processed all samples with a single, uniform bioinformatics pipeline, nf-core/rnaseq^[31]^ ([Fig. 1D](#fig1)).”

It cites reference 31 (https://doi.org/10.5281/zenodo.14537300).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A15)

The manuscript says, under Results, Genomic DNA contamination: a major pitfall in cell-free RNA profiling (paper.md, line 53): “Prior studies have highlighted genomic DNA (gDNA) contamination as a significant challenge in cfRNA analysis^[12]^.”

It cites reference 12 (https://doi.org/10.1073/pnas.2001675117).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim A28)

The manuscript says, under Methods, Primary and secondary bioinformatics analysis (paper.md, line 182): “All RNA-Seq datasets were processed using the nf-core/rnaseq^[31]^ Nextflow^[32]^ pipeline (version 3.8.1, [Fig. 1D](#fig1)) from raw data (FASTQ files), using STAR^[33]^ as the read mapping software and Salmon^[34]^ to quantify annotated genes.”

It cites reference 31 (https://doi.org/10.5281/zenodo.14537300).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## The quoted passage was found in the source (claim A1)

The manuscript says, under Introduction (paper.md, line 9): “Plasma cell-free RNA (cfRNA) has recently emerged as a non-invasive analyte of considerable promise, offering a dynamic and systemic view into human physiological and pathological states^[1]–[6]^.”

It cites reference 2 (https://doi.org/10.7554/eLife.75181). The full text was read from Europe PMC.

The quoted passage was found in the source: “To obtain a better understanding of plasma cell-free RNAs (cfRNAs) in cancer patients, we profiled cfRNAs in ~300 plasma samples of 5 cancer types (colorectal cancer, stomach cancer, liver cancer, lung cancer, and esophageal cancer) and healthy donors (HDs) with RNA-seq. ... Moreover, human and microbial cfRNAs both have cancer type specificity, and combining two types of features could distinguish tumors of five different primary locations with an average recall of 60.4%.” Its parts were found in order, with the omissions marked.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A3)

The manuscript says, under Introduction (paper.md, line 13): “A primary hurdle is the biochemical instability of RNA in solution, which leads to exceedingly low concentrations of cfRNA in plasma, combined with high levels of molecular fragmentation^[11]^. cfRNA is susceptible to degradation by ubiquitous ribonucleases (RNases) present in blood and surfaces, necessitating meticulous sample handling and processing.”

It cites reference 11 (https://doi.org/10.1038/s41467-025-58607-7). The full text was read from Europe PMC.

The quoted passage was found in the source: “Femto Pulse analyzes also demonstrated that blood-derived exRNA was highly fragmented (Supplementary Fig.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A4)

The manuscript says, under Introduction (paper.md, line 13): “Each step of the cfRNA-Seq workflow (from blood extraction to bioinformatics analysis) represents a critical control point where variability, bias and error can be introduced, potentially compromising the integrity and interpretation of the final results^[11]–[13]^.”

It cites reference 13 (https://doi.org/10.1186/s40364-022-00409-w). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “One of the main drawbacks in the field of RNA-based liquid biopsies is the low reproducibility of the results, often caused by technical and biological variability, a lack of standardized protocols and insufficient cohorts. ... In this review, we will identify the main challenges and biases introduced during the different stages of biomarker discovery in liquid biopsies with cfRNA and propose solutions to minimize them.” Its parts were found in order, with the omissions marked.

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A5)

The manuscript says, under Introduction (paper.md, line 15): “Most studies examining the influence of pre-analytical variables have either been limited to miRNAs, or confined to targeted mRNA analysis using PCR-based methods on a small number of genes^[14]–[17]^.”

It cites reference 14 (https://doi.org/10.1016/j.cell.2019.03.024). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “A systematic comparison of 10 exRNA isolation methods across 5 biofluids revealed marked differences in the complexity and reproducibility of the resulting small RNA-seq profiles.”

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A7)

The manuscript says, under Results, Lack of standardization in pre-analytical and library preparation protocols (paper.md, line 27): “Furthermore, these critical parameters were often insufficiently reported, as described previously^[29]^, hindering reproducibility.”

It cites reference 29 (https://doi.org/10.1002/1878-0261.13647). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “The percentage of variables reported ranged from 4.6% to 54.6% (mean 24.84%) in 2023 and from 4.6% to 57.1% (mean 28.60%) in 2018. ... In conclusion, our results highlight the lack of reporting pre-analytical variables in exRNA studies and advocate for a consistent use of available standards, endorsed by funders and journals.” Its parts were found in order, with the omissions marked.

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A8)

The manuscript says, under Results, Lack of standardization in pre-analytical and library preparation protocols (paper.md, line 29): “In contrast to the random priming used by most protocols, the Reggiardo dataset employed an oligo-dT-based strategy^[30]^.”

It cites reference 30 (https://doi.org/10.1038/nbt.2282). The full text was read from Europe PMC.

The quoted passage was found in the source: “For Smart-Seq, first we lysed each cell in hypotonic solution and converted poly(A)+ RNA to full-length cDNA using oligo(dT) priming and SMART template switching technology, followed by 12‐18 cycles of PCR preamplification of cDNA.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A10)

The manuscript says, under Results, A best-practice, uniform data processing pipeline (paper.md, line 39): “Implemented in the Nextflow^[32]^ language, the pipeline encapsulates best-practice methodologies for NGS analysis of long RNAs, including extensive data quality assessment, mapping of reads with STAR^[33]^, and subsequent gene quantification using Salmon^[34]^.”

It cites reference 34 (https://doi.org/10.1038/nmeth.4197). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “We introduce Salmon, a lightweight method for quantifying transcript abundance from RNA-seq reads.”

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A12)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 47): “To test this, we performed taxonomic classification of raw sequencing data for all samples using the Kraken2 software^[35]^.”

It cites reference 35 (https://doi.org/10.1186/s13059-019-1891-0). The full text was read from Europe PMC.

The quoted passage was found in the source: “Here, we introduce Kraken 2, which provides a major reduction in memory usage as well as faster classification, a spaced seed searching scheme, a translated search mode for matching in amino acid space, and continued compatibility with the Bracken [14] species-level sequence abundance estimation algorithm.”

The passage around the quote cites or reports other work (“[14]”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## The quoted passage was found in the source (claim A13)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 47): “This is possibly attributable to the shorter effective fragment length (EFL, which depends on both cDNA fragment size and sequencing fragment length) of these libraries ([Supplementary fig. 1B](#supp4)), a factor known to impair the software’s classification accuracy^[35]^.”

It cites reference 35 (https://doi.org/10.1186/s13059-019-1891-0). The full text was read from Europe PMC.

The quoted passage was found in the source: “We used Mason 2 [35] to simulate 100-bp paired-end Illumina sequence data from our strains of origin, with 500,000 fragments being simulated from each strain.”

The passage around the quote cites or reports other work (“[35]”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## The quoted passage was found in the source (claim A14)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 49): “The observed differences in microbial sequence enrichment could stem from several sources: the experimental protocol, laboratory contaminations, or genuine biological differences in the cell-free sequence composition of the donors, as reported elsewhere^[2],[24],[36]^.”

It cites reference 2 (https://doi.org/10.7554/eLife.75181). The full text was read from Europe PMC.

The quoted passage was found in the source: “Clinically relevant signals were identified from human and microbial reads, and enriched Kyoto Encyclopedia of Genes and Genomes pathways of downregulated human genes and higher prevalence torque teno viruses both suggest that a fraction of cancer patients were immunosuppressed.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A16)

The manuscript says, under Results, Genomic DNA contamination: a major pitfall in cell-free RNA profiling (paper.md, line 53): “As gDNA fragments lack distinctive features to differentiate them from most RNA-derived reads, they can skew transcriptome profiles and gene quantification^[37],[38]^.”

It cites reference 37 (https://doi.org/10.1186/s12864-022-08785-1). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “Results We found that the contaminating gDNA altered the quantification of transcripts at relatively high concentrations.”

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A17)

The manuscript says, under Results, The cellular origin of cfRNA is mainly hematopoietic and shaped by pre-analytical variables (paper.md, line 77): “While plasma cfRNA reflects contributions from all blood-irrigated tissues and thus holds great diagnostic potential, its composition can be biased by experimental factors leading to cellular RNA contamination, as reported previously^[1],[11]^.”

It cites reference 11 (https://doi.org/10.1038/s41467-025-58607-7). The full text was read from Europe PMC.

The quoted passage was found in the source: “Given the labile nature of RNA and the release of exRNA and cellular RNA by cells under stress8,9, standardized quantification is a necessity.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A18)

The manuscript says, under Results, The cellular origin of cfRNA is mainly hematopoietic and shaped by pre-analytical variables (paper.md, line 77): “Across all studies, the cfRNA landscape was dominated by only six major cell types (MCTs, see Methods) (platelets, monocytes, erythrocytes, B cells, macrophages and neutrophils), all of them hematopoietic, consistent with previous findings^[5],[39]^.”

It cites reference 5 (https://doi.org/10.1038/s41467-021-22444-1). The full text was read from Europe PMC.

The quoted passage was found in the source: “The majority of circulating transcripts (74 ± 10%, median ± SD) are derived from blood cells (Fig.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A19)

The manuscript says, under Results, The cellular origin of cfRNA is mainly hematopoietic and shaped by pre-analytical variables (paper.md, line 81): “This finding is consistent with recent studies linking platelet RNA contamination with centrifugation settings in cfRNA-Seq data^[1]^.”

It cites reference 1 (https://doi.org/10.1038/s41586-025-08834-1). The full text was read from NCBI's PMC service.

The quoted passage was found in the source: “To test this, we compared cfRNA concentrations using three different centrifugation speeds to isolate plasma (n=32). ... Furthermore, average expression of platelet-specific genes (n=130)12 was significantly associated with centrifugation speed (Fig.” Its parts were found in order, with the omissions marked.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A20)

The manuscript says, under Results, Determinants of cfRNA profile variation are predominantly technical (paper.md, line 87): “A primary goal of cfRNA-Seq is the discovery of disease-related gene signatures^[1]–[6]^.”

It cites reference 3 (https://doi.org/10.1038/s41698-022-00270-y). The full text was read from Europe PMC.

The quoted passage was found in the source: “We identified potential cfRNA biomarkers using plasma cfRNA-sequencing of a pilot sample set and validated potential cfRNA biomarkers in an independent sample set.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A21)

The manuscript says, under Results, Determinants of cfRNA profile variation are predominantly technical (paper.md, line 99): “To provide a more quantitative assessment of these drivers, we performed a variance partition analysis (VPA)^[40]^ across the entire cohort ([Fig. 5G](#fig5)).”

It cites reference 40 (https://doi.org/10.1186/s12859-016-1323-z). The full text was read from Europe PMC.

The quoted passage was found in the source: “We describe a statistical and visualization framework, variancePartition, to prioritize drivers of variation based on a genome-wide summary, and identify genes that deviate from the genome-wide trend. ... Using a linear mixed model, variancePartition quantifies variation in each expression trait attributable to differences in disease status, sex, cell or tissue type, ancestry, genetic background, experimental stimulus, or technical variables.” Its parts were found in order, with the omissions marked.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A22)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 105): “We do not cover topics that have already been extensively evaluated by the exRNAQC consortium^[11]^, such as blood collection tubes,RNA extraction kits, or small RNA profiling.”

It cites reference 11 (https://doi.org/10.1038/s41467-025-58607-7). The full text was read from Europe PMC.

The quoted passage was found in the source: “By evaluating their impact on deep transcriptome profiling of microRNAs and mRNAs in blood plasma or serum, we compared ten blood collection tubes, three blood processing time intervals, and eight RNA purification methods. ... We provide 11 analytical performance metrics for exRNA quantification methods and put forward recommendations for both users and manufacturers of RNA purification methods and blood collection tubes, collectively, essential groundwork for exRNA-based precision medicine applications.” Its parts were found in order, with the omissions marked.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A23)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 107): “To foster maximum interpretability and reproducibility, we strongly advise that all experimental variables be exhaustively reported according to available standards, as proposed previously^[11],[29]^.”

It cites reference 29 (https://doi.org/10.1002/1878-0261.13647). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “As pre-analytical variables strongly influence exRNA measurements, their reporting is essential for meaningful interpretation and replication of results. ... In conclusion, our results highlight the lack of reporting pre-analytical variables in exRNA studies and advocate for a consistent use of available standards, endorsed by funders and journals.” Its parts were found in order, with the omissions marked.

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A24)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 109): “To correct for typical low library diversity of WRR methods, affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs, as employed in other studies^[1],[5],[41]^, is required.”

It cites reference 5 (https://doi.org/10.1038/s41467-021-22444-1). The full text was read from Europe PMC.

The quoted passage was found in the source: “Libraries were depleted of abundant sequences using the AnyDeplete kit for Human rRNA and Mitochondrial RNA (Tecan, 9132), which was supplemented with depletion probes targeting HB subunits (HBA1, HBA2, HBB, HBD), components of the major histocompatibility complex (B2M, CD74), and the RNA component of the signal recognition particle (RN7SL).”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A25)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 109): “The *in-silico* removal of unspliced reads, a strategy previously proposed to mitigate gDNA contamination^[2],[5],[24]^, is often impractical.”

It cites reference 2 (https://doi.org/10.7554/eLife.75181). The full text was read from Europe PMC.

The quoted passage was found in the source: “To avoid the impact of potential DNA contamination, only intron-spanning reads were considered.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A26)

The manuscript says, under Discussion (paper.md, line 119): “While other studies have highlighted the importance of technical factors^[1],[11],[12]^, ours is the first to systematically investigate this issue at such a comprehensive scale using a controlled, uniform bioinformatics pipeline, leading to several novel findings.”

It cites reference 11 (https://doi.org/10.1038/s41467-025-58607-7). The full text was read from Europe PMC.

The quoted passage was found in the source: “By evaluating their impact on deep transcriptome profiling of microRNAs and mRNAs in blood plasma or serum, we compared ten blood collection tubes, three blood processing time intervals, and eight RNA purification methods. ... In addition, we assessed interactions among a selected pre-analytical variable set, resulting in 456 extracellular transcriptomes. ... Blood preservation tubes failed to stabilize exRNA and RNA purification methods differed significantly in performance, causing variations in concentration, detected gene numbers, replicability and observed transcriptome complexity.” Its parts were found in order, with the omissions marked.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim A27)

The manuscript says, under Methods, Initial processing of external sequencing data, Collection and curation of clinical and experimental metadata (paper.md, line 139): “The collection center information for the Toden dataset was provided by the authors via the GitHub repository associated with the Vorperian *et al.* study^[39]^.”

It cites reference 39 (https://doi.org/10.1038/s41587-021-01188-9). The full text was read from Europe PMC.

The quoted passage was found in the source: “Sequencing batches and plasma volumes were obtained from the authors in Toden et al.”

The passage around the quote cites or reports other work (“et al.”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## The quoted passage was found in the source (claim A29)

The manuscript says, under Methods, Primary and secondary bioinformatics analysis (paper.md, line 182): “We used genome assembly version GRCh38 coupled with the GENCODE v39 annotation^[42]^.”

It cites reference 42 (https://doi.org/10.1093/nar/gkae1078). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “GENCODE produces comprehensive reference gene annotation for human and mouse.”

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A30)

The manuscript says, under Methods, Primary and secondary bioinformatics analysis (paper.md, line 184): “The sequencing data strandedness (namely, the fraction of fragments mapping to the correct gene orientation) was calculated using the “inferExperiment” module from the “RSeQC” package^[43]^.”

It cites reference 43 (https://doi.org/10.1093/bioinformatics/bts356). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “Results We developed the RSeQC package to comprehensively evaluate different aspects of RNA-seq experiments, such as sequence quality, GC bias, polymerase chain reaction bias, nucleotide composition bias, sequencing depth, strand specificity, coverage uniformity and read distribution over the genome structure.”

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A32)

The manuscript says, under Methods, Biotype representation (paper.md, line 190): “Based on Ensembl/GENCODE gene-biotype annotation^[42]^, a custom biotype classification was created to highlight relevant categories in the context of cfRNA.”

It cites reference 42 (https://doi.org/10.1093/nar/gkae1078). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “GENCODE produces comprehensive reference gene annotation for human and mouse. ... Our resources are freely available at our web portal www.gencodegenes.org, and via the Ensembl and UCSC genome browsers.” Its parts were found in order, with the omissions marked.

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A33)

The manuscript says, under Methods, Biotype representation (paper.md, line 192): “Gene TPM (transcripts per million) counts were produced by nf-core/rnaseq using Salmon^[34]^ (see above).”

It cites reference 34 (https://doi.org/10.1038/nmeth.4197). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “We introduce Salmon, a lightweight method for quantifying transcript abundance from RNA-seq reads.”

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim A34)

The manuscript says, under Methods, Cell type of origin deconvolution (paper.md, line 212): “The nu-SVR deconvolution method, as developed by Vorperian *et al.*^[39]^, was employed to predict the relative cell type contribution in cfRNA.”

It cites reference 39 (https://doi.org/10.1038/s41587-021-01188-9). The full text was read from Europe PMC.

The quoted passage was found in the source: “We performed nu-SVR using a linear kernel to learn θ from a subset of genes from the basis matrix to best recapitulate the observed signal b, where nu corresponds to a lower bound on the fraction of support vectors and an upper bound on the fraction of margin errors49.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.
