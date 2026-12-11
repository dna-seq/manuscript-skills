# Reporting and access
The most useful addition would be a list of the volumes in each fold, linked to the predictions and scores. The [DOME audit](audit.md) covers supervised learning. This study evaluates segmentation rather than a diagnostic test, so STARD and its AI extension do not apply. There is no separate EQUATOR guideline for a software comparison.

## What to fix, in order

### Fix now: the science and the evidence

1. **Readers cannot reconstruct the test sets.** (Major) The manuscript reads “We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against.”. Training and Inference establishes comparability across tools but leaves the independence of training, tuning and test volumes unclear. Crops or time points from one specimen could be related. Give specimen identifiers, annotation procedures, counts, exclusions and fold assignments for each dataset, including which images informed the 300 tuning trials.
2. **The reported spread cannot establish the precision of the gains.** (Major) The manuscript reads “Shaded regions indicate one standard deviation across images.”. Figure 2 describes heterogeneity across images. Three runs on different folds mix training and sample variation, and the number of independent specimens is unclear. Show paired scores by volume and fold with seeds and sample counts. Give uncertainty at the independent unit where feasible or describe differences as observed.
3. **The release statement gives no way to retrieve the annotations.** (Major) The manuscript reads “6 annotated images of confocal h2bgcamp neurons in zebrafish.”. Data availability describes images without a location. Readers also need to identify the exact subsets from references 12 and 44. Give stable links or an access procedure for each stack, labels and split manifest, with reuse terms.

### Before submission, once the code is final

4. **The repository link does not identify the evaluated version.** (Minor) The manuscript reads “Our method is implemented in Python using PyTorch.”. Code availability links https://github.com/postnubilaphoebus/Penumbria under non-commercial terms. Readers cannot identify the original configuration from that link alone. Pin the release and provide dependencies, settings, seeds, weights, evaluation scripts and example outputs with their licences.

### Not checked

- Repository contents and eLife MDAR form: External access excluded and no local copies supplied. It leaves open: Release, licence, installability and applicable form fields remain unverified.

The analyses appear descriptive. No named significance tests or multiplicity procedure accompany the comparisons. Which specimens, if any, contributed to more than one partition in a run?
