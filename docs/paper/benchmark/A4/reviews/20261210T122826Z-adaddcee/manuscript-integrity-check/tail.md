## Decisions for the authors

- For the tissue comparison, the phenotype share and the standardization conclusion: add the analysis named in each
  finding, or narrow the sentence to what the current analysis shows.
- Whether the serum and buffy-coat batches stay in the plasma analyses or the set is described as blood-derived.

## Corrected, or ready to apply

All 44 references resolve to the works they name and none carries a retraction or an expression of concern (the
Zenodo record of nf-core/rnaseq could not be checked, since no registry covers it). 36 entries name fewer authors
than the registry records without saying "et al." (for example "Nesselbush, et (2025)" and "Van, et (2024)", where
the record names Van Paemel and 46 others); 32 of these are confirmed by Crossref and Europe PMC together and 4 rest on
one record. None changes what a sentence claims. Under report-only mode nothing was applied.

## Questions

- Where do the thresholds come from (median FSR above 10% or FER above 75% for "gDNA-free"; NG80 above 1,000 and FSR
  above 20% for "high-quality"; 10% of reads in 10% of samples for a major cell type; 100 bp for Kraken2 filtering;
  0.999 for collinearity), and how do the dataset classes and Fig. 6 change at nearby values?
- Which variables did the 0.999 collinearity rule remove, and on how many samples and genes was the variance
  partition fitted?
- Did Toden et al. treat their RNA with DNase? The paper infers it; a confirmation from the authors, as for the
  collection centres, would settle the exome-capture argument.
