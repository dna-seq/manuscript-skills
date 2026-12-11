# Do the cited sources contain the quoted passages?

This report covers the 40 claims in claims.yaml. For each claim it looks for the quoted passage in the source's text, then compares the claim's numbers and direction of effect with the passage. It is a mechanical check: a passage that was found still has to be read to decide whether it supports the claim.

For 29 claims, the quoted passage was found in the source and nothing was flagged. For 3 claims, the passage was found, but a number in the claim is not in it. For 1 claim, the passage was found, but it points in a different direction from the claim. For 2 claims, the quoted passage was not found in the source text. For 5 claims, no source text was available, so the check could not run.

The check ran offline, so sources given only as an identifier were read from the local cache. A run with the online lookups fetches their open-access text.

## The quoted passage was not found in the source (claim S24-r1)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 109): “affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs, as employed in other studies^[1],[5],[41]^, is required.”

It cites reference 1. The source text was read from the supplied file nesselbush.txt.

The quoted passage, “Here we describe RARE-seq (random priming and affinity capture of cfRNA fragments for enrichment analysis by sequencing), a method optimized for cfRNA analysis.”, was not found in the source text.
The closest passage in the source, about 86% alike, reads “of diseases1-6. here, we describe rareseq (random priming &amp; affinity capture of cellfree rna fragments for enrichment analysis by sequencing), a novel method optimized for cfrna analysis. we demonstrate”. The quote may be misquoted, or it may sit in a figure, a table or a supplement that the text lacks.

## The quoted passage was not found in the source (claim S27-r39)

The manuscript says, under Methods, Collection and curation of clinical and experimental metadata (paper.md, line 139): “The collection center information for the Toden dataset was provided by the authors via the GitHub repository associated with the Vorperian *et al.* study^[39]^.”

It cites reference 39. The source text was read from the supplied file vorperian.txt.


No quote was given. Locate the passage that carries the claim and add it.

## The passage points in a different direction from the claim (claim S2-r9)

The manuscript says, under Introduction (paper.md, line 9): “cfRNAs detected in maternal plasma can predict gestational age and risks of preterm birth or preeclampsia^[9],[10]^.”

It cites reference 9 (https://doi.org/10.1126/science.aar3819). The full text was read from Europe PMC.

The quoted passage was found in the source: “In a pilot study of 31 healthy pregnant women, we found that measurement of nine cell-free RNA (cfRNA) transcripts in maternal blood predicted gestational age with comparable accuracy to ultrasound but at substantially lower cost.”

The passage states no difference or association, but the claim states an association. A word list cannot read every sentence, so read both and decide.

## A number in the claim is not in the passage (claim S6-r2)

The manuscript says, under Results, Lack of standardization (paper.md, line 23): “We curated a diverse collection of cfRNA-Seq data from 15 published studies^[2]–[4],[7]–[9],[18]–[26]^”.

It cites reference 2 (https://doi.org/10.7554/eLife.75181). The full text was read from Europe PMC.

The quoted passage was found in the source: “human and microbial cfRNAs both have cancer type specificity”.

The claim gives 15, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.

## A number in the claim is not in the passage (claim S11-r3)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 43): “Notably, a stark divergence was observed even within the same protocol, with the Roskams-Hieter “pilot” and “validation” cohorts showing markedly different median mapping rates of 31% and 87%, respectively, despite an identical processing workflow^[3]^.”

It cites reference 3 (https://doi.org/10.1038/s41698-022-00270-y). The full text was read from Europe PMC.

The quoted passage was found in the source: “Samples were randomly shuffled for RNA extraction, library preparation, and sequencing in Illumina flow cells”.

The claim gives 31 and 87, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.

## A number in the claim is not in the passage (claim S35-r44)

The manuscript says, under Methods, Cell type of origin deconvolution (paper.md, line 212): “We used Tabula Sapiens^[44]^ 1.0, as provided in the Vorperian *et al.* paper, as the cell type basis matrix for nu-SVR.”

It cites reference 44. The source text was read from the supplied file tabulasapiens.txt.

The quoted passage was found in the source: “We created a human reference atlas comprising nearly 500,000 cells from 24 different tissues and organs, many from the same donor.”

The claim gives 1.0, which the passage does not contain. The number may be wrong, or it may sit in a nearby sentence, a table or a conversion, so read the source around the passage before deciding.

## This claim could not be checked: no source text was available (claim S15-r12)

The manuscript says, under Results, Genomic DNA contamination (paper.md, line 53): “Prior studies have highlighted genomic DNA (gDNA) contamination as a significant challenge in cfRNA analysis^[12]^.”

It cites reference 12 (https://doi.org/10.1073/pnas.2001675117).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).
The passage to look for is “When DNA gets in the way: A cautionary note for DNA contamination in extracellular RNA-seq studies”.

## This claim could not be checked: no source text was available (claim S26-r12)

The manuscript says, under Discussion (paper.md, line 119): “While other studies have highlighted the importance of technical factors^[1],[11],[12]^, ours is the first to systematically investigate this issue at such a comprehensive scale using a controlled, uniform bioinformatics pipeline, leading to several novel findings.”

It cites reference 12 (https://doi.org/10.1073/pnas.2001675117).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).
The passage to look for is “When DNA gets in the way: A cautionary note for DNA contamination in extracellular RNA-seq studies”.

## This claim could not be checked: no source text was available (claim P2-r12)

The manuscript says, under Discussion (paper.md, line 121): “We show for the first time on a large scale that human gDNA contamination of cfRNA creates strong biases in human gene expression quantification.”

It cites reference 12 (https://doi.org/10.1073/pnas.2001675117).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).
The passage to look for is “When DNA gets in the way: A cautionary note for DNA contamination in extracellular RNA-seq studies”.

## This claim could not be checked: no source text was available (claim S28-r31)

The manuscript says, under Methods, Primary and secondary bioinformatics analysis (paper.md, line 182): “All RNA-Seq datasets were processed using the nf-core/rnaseq^[31]^ Nextflow^[32]^ pipeline (version 3.8.1”.

It cites reference 31 (https://doi.org/10.5281/zenodo.14537300).

This claim could not be checked. The source is given as an identifier, and reading it needs the online lookups (or save the source's text and give its path).

## This claim could not be checked: no source text was available (claim S10-r33)

The manuscript says, under Results, A best-practice, uniform data processing pipeline (paper.md, line 39): “the pipeline encapsulates best-practice methodologies for NGS analysis of long RNAs, including extensive data quality assessment, mapping of reads with STAR^[33]^”.

It cites reference 33 (https://doi.org/10.1093/bioinformatics/bts635). Only the abstract was read from Europe PMC.

This claim could not be checked. The full text is in PubMed Central (PMC3530905), but Europe PMC's API did not return it (a scanned article, or the request failed); only the abstract was read. Read the full text at the link below, or run the fetch again.
A free full text is listed at https://europepmc.org/article/PMC/PMC3530905, https://academic.oup.com/bioinformatics/article-pdf/29/1/15/17101697/bts635.pdf, https://europepmc.org/articles/PMC3530905, https://europepmc.org/articles/PMC3530905?pdf=render and https://doi.org/10.1093/bioinformatics/bts635; read it there.

Only the abstract was available and no quote was given; read the full text.

## The quoted passage was found in the source (claim S1-r1)

The manuscript says, under Introduction (paper.md, line 9): “Plasma cell-free RNA (cfRNA) has recently emerged as a non-invasive analyte of considerable promise, offering a dynamic and systemic view into human physiological and pathological states^[1]–[6]^.”

It cites reference 1. The source text was read from the supplied file nesselbush.txt.

The quoted passage was found in the source: “Sensitive methods for detection of cell-free RNA (cfRNA) could facilitate non-invasive gene expression profiling and monitoring of diseases”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S2-r2)

The manuscript says, under Introduction (paper.md, line 9): “For example, studies have demonstrated significant disruptions in cfRNA profiles in patients with various cancers^[2]–[4],[7],[8]^”.

It cites reference 2 (https://doi.org/10.7554/eLife.75181). The full text was read from Europe PMC.

The quoted passage was found in the source: “Our data support the diagnostic value of human and microbe-derived plasma cfRNAs for cancer detection”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S3-r11)

The manuscript says, under Introduction (paper.md, line 13): “A primary hurdle is the biochemical instability of RNA in solution, which leads to exceedingly low concentrations of cfRNA in plasma, combined with high levels of molecular fragmentation^[11]^.”

It cites reference 11 (https://doi.org/10.1038/s41467-025-58607-7). The full text was read from Europe PMC.

The quoted passage was found in the source: “Femto Pulse analyzes also demonstrated that blood-derived exRNA was highly fragmented”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S4-r13)

The manuscript says, under Introduction (paper.md, line 13): “Each step of the cfRNA-Seq workflow (from blood extraction to bioinformatics analysis) represents a critical control point where variability, bias and error can be introduced^[11]–[13]^.”

It cites reference 13 (https://doi.org/10.1186/s40364-022-00409-w). The full text was read from Europe PMC.

The quoted passage was found in the source: “To control for these biases, every step of the study must be well controlled and documented, with balanced cohorts in all of these factors”.

The passage around the quote cites or reports other work (“[79]”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## The quoted passage was found in the source (claim S5-r14)

The manuscript says, under Introduction (paper.md, line 15): “Most studies examining the influence of pre-analytical variables have either been limited to miRNAs, or confined to targeted mRNA analysis using PCR-based methods on a small number of genes^[14]–[17]^.”

It cites reference 14 (https://doi.org/10.1016/j.cell.2019.03.024). Only the abstract was read from Europe PMC.

The quoted passage was found in the source: “The relative efficiency with which each method accessed different exRNA carrier subclasses was determined by estimating the proportions of extracellular vesicle (EV)-, ribonucleoprotein (RNP)-, and high-density lipoprotein (HDL)-specific miRNA signatures in each profile.”

Located in the abstract; the full text was not available.

## The quoted passage was found in the source (claim S7-r29)

The manuscript says, under Results, Lack of standardization (paper.md, line 27): “Furthermore, these critical parameters were often insufficiently reported, as described previously^[29]^, hindering reproducibility.”

It cites reference 29 (https://doi.org/10.1002/1878-0261.13647). The full text was read from Europe PMC.

The quoted passage was found in the source: “By evaluating 200 exRNA studies, we pinpoint a lack of reporting pre‐analytical variables associated with blood collection, plasma preparation and RNA purification”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S8-r30)

The manuscript says, under Results, Lack of standardization (paper.md, line 29): “In contrast to the random priming used by most protocols, the Reggiardo dataset employed an oligo-dT-based strategy^[30]^.”

It cites reference 30 (https://doi.org/10.1038/nbt.2282). The full text was read from Europe PMC.

The quoted passage was found in the source: “converted poly(A)+ RNA to full-length cDNA using oligo(dT) priming and SMART template switching technology”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S12-r35)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 47): “To test this, we performed taxonomic classification of raw sequencing data for all samples using the Kraken2 software^[35]^.”

It cites reference 35 (https://doi.org/10.1186/s13059-019-1891-0). The full text was read from Europe PMC.

The quoted passage was found in the source: “Here, we introduce Kraken 2, which provides a major reduction in memory usage as well as faster classification”.

The passage around the quote cites or reports other work (“[14]”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## The quoted passage was found in the source (claim S13-r35)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 47): “This is possibly attributable to the shorter effective fragment length (EFL, which depends on both cDNA fragment size and sequencing fragment length) of these libraries ([Supplementary fig. 1B](#supp4)), a factor known to impair the software’s classification accuracy^[35]^.”

It cites reference 35 (https://doi.org/10.1186/s13059-019-1891-0). The full text was read from Europe PMC.

The quoted passage was found in the source: “We used Mason 2 [ 35 ] to simulate 100-bp paired-end Illumina sequence data from our strains of origin”.

The passage around the quote cites or reports other work (“[35]”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## The quoted passage was found in the source (claim S14-r2)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 49): “The observed differences in microbial sequence enrichment could stem from several sources: the experimental protocol, laboratory contaminations, or genuine biological differences in the cell-free sequence composition of the donors, as reported elsewhere^[2],[24],[36]^.”

It cites reference 2 (https://doi.org/10.7554/eLife.75181). The full text was read from Europe PMC.

The quoted passage was found in the source: “human and microbial cfRNAs both have cancer type specificity”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S14-r24)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 49): “genuine biological differences in the cell-free sequence composition of the donors, as reported elsewhere^[2],[24],[36]^.”

It cites reference 24. The source text was read from the supplied file tao.txt.

The quoted passage was found in the source: “microbial cfRNA abundance (derived from total cfRNA-seq data) more effectively distinguished the two cancer types compared with features derived from human cfRNAs”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S14-r36)

The manuscript says, under Results, Cell-free RNA libraries are enriched in microbial sequences (paper.md, line 49): “genuine biological differences in the cell-free sequence composition of the donors, as reported elsewhere^[2],[24],[36]^.”

It cites reference 36. The source text was read from the supplied file ju.txt.

The quoted passage was found in the source: “RNA modification patterns in microbiome-derived cfRNA accurately reflect host microbiota activity and hold potential for the early detection of colorectal cancer.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S16-r37)

The manuscript says, under Results, Genomic DNA contamination (paper.md, line 53): “As gDNA fragments lack distinctive features to differentiate them from most RNA-derived reads, they can skew transcriptome profiles and gene quantification^[37],[38]^.”

It cites reference 37. The source text was read from the supplied file li.txt.

The quoted passage was found in the source: “Genomic DNA alters the quantitation of low-abundance transcripts, leading to false-positive results”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S17-r1)

The manuscript says, under Results, The cellular origin of cfRNA (paper.md, line 77): “its composition can be biased by experimental factors leading to cellular RNA contamination, as reported previously^[1],[11]^.”

It cites reference 1. The source text was read from the supplied file nesselbush.txt.

The quoted passage was found in the source: “We demonstrate that platelet contamination can substantially confound cfRNA analyses and develop an approach to overcome it.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S18-r39)

The manuscript says, under Results, The cellular origin of cfRNA (paper.md, line 77): “Across all studies, the cfRNA landscape was dominated by only six major cell types ... all of them hematopoietic, consistent with previous findings^[5],[39]^.”

It cites reference 39. The source text was read from the supplied file vorperian.txt.

The quoted passage was found in the source: “erythrocyte/erythroid progenitors and leukocytes comprised the majority of observed signal”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S18-r5)

The manuscript says, under Results, The cellular origin of cfRNA (paper.md, line 77): “all of them hematopoietic, consistent with previous findings^[5],[39]^.”

It cites reference 5. The source text was read from the supplied file larson.txt.

The quoted passage was found in the source: “suggesting that cfRNA and cfDNA in non-cancer plasma share a common etiology derived from normal turnover of blood cells and blood-filtering organs”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S19-r1)

The manuscript says, under Results, The cellular origin of cfRNA (paper.md, line 81): “This finding is consistent with recent studies linking platelet RNA contamination with centrifugation settings in cfRNA-Seq data^[1]^.”

It cites reference 1. The source text was read from the supplied file nesselbush.txt.

The quoted passage was found in the source: “average expression of platelet-specific genes (n=130)12 was significantly associated with centrifugation speed”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S20-r1)

The manuscript says, under Results, Determinants of cfRNA profile variation (paper.md, line 87): “A primary goal of cfRNA-Seq is the discovery of disease-related gene signatures^[1]–[6]^.”

It cites reference 1. The source text was read from the supplied file nesselbush.txt.

The quoted passage was found in the source: “Sensitive methods for detection of cell-free RNA (cfRNA) could facilitate non-invasive gene expression profiling and monitoring of diseases”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S21-r40)

The manuscript says, under Results, Determinants of cfRNA profile variation (paper.md, line 99): “To provide a more quantitative assessment of these drivers, we performed a variance partition analysis (VPA)^[40]^ across the entire cohort”.

It cites reference 40. The source text was read from the supplied file variancepartition.txt.

The quoted passage was found in the source: “We describe a statistical and visualization framework, variancePartition, to prioritize drivers of variation based on a genome-wide summary”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S22-r11)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 105): “We do not cover topics that have already been extensively evaluated by the exRNAQC consortium^[11]^, such as blood collection tubes,RNA extraction kits, or small RNA profiling.”

It cites reference 11 (https://doi.org/10.1038/s41467-025-58607-7). The full text was read from Europe PMC.

The quoted passage was found in the source: “a dedicated selection of precise and sensitive exRNA purification methods and blood collection tubes was further evaluated in exRNAQC phase 2”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S23-r29)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 107): “we strongly advise that all experimental variables be exhaustively reported according to available standards, as proposed previously^[11],[29]^.”

It cites reference 29 (https://doi.org/10.1002/1878-0261.13647). The full text was read from Europe PMC.

The quoted passage was found in the source: “our results highlight the lack of reporting pre‐analytical variables in exRNA studies and advocate for a consistent use of available standards”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S24-r5)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 109): “affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs, as employed in other studies^[1],[5],[41]^, is required.”

It cites reference 5. The source text was read from the supplied file larson.txt.

The quoted passage was found in the source: “Libraries were depleted of abundant sequences using the AnyDeplete kit for Human rRNA and Mitochondrial RNA (Tecan, 9132)”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S24-r41)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 109): “affinity-based depletion of abundant, presumably uninformative genes such as rRNA and srpRNAs, as employed in other studies^[1],[5],[41]^, is required.”

It cites reference 41. The source text was read from the supplied file everaert.txt.

The quoted passage was found in the source: “We developed an easy-to-use strategy based on high-affinity RNA-binding oligonucleotides to block reverse transcription and PCR amplification of specific RNA transcripts”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S25-r2)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 109): “The *in-silico* removal of unspliced reads, a strategy previously proposed to mitigate gDNA contamination^[2],[5],[24]^, is often impractical.”

It cites reference 2 (https://doi.org/10.7554/eLife.75181). The full text was read from Europe PMC.

The quoted passage was found in the source: “To avoid the impact of potential DNA contamination, only intron-spanning reads were considered.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S25-r24)

The manuscript says, under Results, Recommendations for cfRNA-Seq studies (paper.md, line 109): “The *in-silico* removal of unspliced reads, a strategy previously proposed to mitigate gDNA contamination^[2],[5],[24]^, is often impractical.”

It cites reference 24. The source text was read from the supplied file tao.txt.

The quoted passage was found in the source: “To avoid the impact of potential DNA contamination, only intron-spanning reads were considered for gene expression quantification.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S29-r42)

The manuscript says, under Methods, Primary and secondary bioinformatics analysis (paper.md, line 182): “We used genome assembly version GRCh38 coupled with the GENCODE v39 annotation^[42]^.”

It cites reference 42. The source text was read from the supplied file gencode.txt.

The quoted passage was found in the source: “Table 1 summarizes the annotation statistics from the most recent GENCODE genebuild releases for human and mouse”.

The passage around the quote cites or reports other work (“previous report” and “et al.”), so the number may come from a primary study. Cite that study after checking its own text, or write “as summarised by”.

## The quoted passage was found in the source (claim S32-r42)

The manuscript says, under Methods, Biotype representation (paper.md, line 190): “Based on Ensembl/GENCODE gene-biotype annotation^[42]^, a custom biotype classification was created”.

It cites reference 42. The source text was read from the supplied file gencode.txt.

The quoted passage was found in the source: “the functional classification we set, is defined by the biotype of the transcripts it contains”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S33-r34)

The manuscript says, under Methods, Biotype representation (paper.md, line 192): “Gene TPM (transcripts per million) counts were produced by nf-core/rnaseq using Salmon^[34]^”.

It cites reference 34. The source text was read from the supplied file salmon.txt.

The quoted passage was found in the source: “We introduce Salmon , a method for quantifying transcript abundance from RNA-seq reads that is accurate and fast.”

Nothing was flagged. Read the passage to decide whether it carries the claim as written.

## The quoted passage was found in the source (claim S34-r39)

The manuscript says, under Methods, Cell type of origin deconvolution (paper.md, line 212): “The nu-SVR deconvolution method, as developed by Vorperian *et al.*^[39]^, was employed”.

It cites reference 39. The source text was read from the supplied file vorperian.txt.

The quoted passage was found in the source: “support vector regression, a deconvolution method previously applied to decompose bulk tissue transcriptomes into fractional cell type contributions”.

Nothing was flagged. Read the passage to decide whether it carries the claim as written.
