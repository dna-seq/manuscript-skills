# Mechanical scan of paper.md

This scan checks what editors and screening tools can check mechanically: text left over from chat interfaces, placeholders, required statements, numbers that disagree with their counts, citations and references, length limits, and wording that screeners count. It reports and never rewrites. Whether a claim is calibrated, or a denominator reported, is left to the full review.

**Readiness:** not ready yet. 1 finding would draw an objection from an editor or referee, but none would by itself get the paper returned without review.

The manuscript is treated as work in progress: items for the last step before submission are listed at the end and not counted in the readiness (3 items this time). When you are about to submit, the scan runs again with them counted.

The body has about 4,988 words and the Abstract 261. Per 1,000 words, the body uses 4.01 of the words whose use in papers rose most after chat assistants appeared (Kobak et al. 2025) and 1.0 of the words to watch in Wikipedia's “Signs of AI writing”. The most frequent are holds (4), alongside (2), introduces (2), crucial (2), enhance (2), leveraging (1), surpassed (1) and aligning (1). 2 sentences end in a participle tail such as “, highlighting the importance of ...”. These rates describe the text; they are not evidence of how it was written.

Within each group the most serious findings come first: “Serious” marks what could get the paper returned without review, “Important” what an editor or referee would object to, “Minor” style and calibration, and “To look at” what needs a human eye and may be fine.

## Then the writing

- **Minor.** Words whose use in papers rose sharply after chat assistants appeared (Kobak et al. 2025) occur 4.01 times per 1,000 words; the most frequent are holds (4), alongside (2), introduces (2), crucial (2), enhance (2) and leveraging (1). It is a density, not proof of anything: writing in a second language and permitted language polishing raise it too. Where one of these words stands in for a specific statement, use the specific word or a number.
- **Minor.** Stock phrases appear in 2 places. Such phrases say little, and readers and screeners associate them with text written by a language model. Say the specific thing instead, or cut the phrase.
  - In the Results, Design choices for Penumbria (line 23): “[...] the h-maxima transform highlights local extrema that are **not only significant but also** well-connected, conferring robustness to internal brightness [...]”
  - In the Materials and Methods (line 81): “[...] over simple thresholding that local extrema are more reliably detected, as they are then **not only a function of absolute value, but also** of local connectivity.”
- **Minor.** A figure said to be current carries no date: “This is part of a broader pattern currently emerging in computer vision, as we …”. In the Results, Design choices for Penumbria (line 25), the manuscript reads “Complementing this algorithmic choice is a neural network that remains highly competitive under various signal perturbations: U-vixLSTM [[28]]. It represents [...]”. Counts like this change, and without a date a reader cannot tell when it was true. Say when it was true (“as of October 2026”), or drop the “currently”.
- **Minor.** A figure said to be current carries no date: “The implementation of VisionLSTM for segmentation by [[28]] has so far received…”. In the Materials and Methods, Core Architecture (line 127), the manuscript reads “Penumbria uses U-VixLSTM [[28]] as its core architecture, which features a multi-stage Unet design with VisionLSTM at the bottleneck, combining the strengths [...]”. Counts like this change, and without a date a reader cannot tell when it was true. Say when it was true (“as of October 2026”), or drop the “currently”.
- **To look at.** Words that claim more than many results can show appear in 4 places. Editors and referees read such words as hype unless the paper's own evidence supports them. Keep such a word only where the evidence in this paper supports it. Prefer 'rediscovery' for known answers, and drop 'first' or 'novel' unless a literature search shows it.
  - In the Abstract (line 5): “[...] a general-purpose 3D cell segmentation framework that achieves **state-of-the-art** accuracy across morphologically distinct cell populations and imaging [...]”
  - In the Results, Design choices for Penumbria (line 25): “[...] such as Segmamba or Segformer, increasingly outperform single-**paradigm** methods [[32], [33]]. This is no coincidence, as CNNs and sequential [...]”
  - In the Results, Design choices for Penumbria (line 27): “Building on U-vixLSTM, we introduce two **novel** architectural contributions alongside a key modification. First, we replace BatchNorm with Filter Response [...]”
  - In the Results, Consistent performance gains across datasets and IoU thresholds (line 53): “[...] boundaries to retain detections. To our knowledge, this is the **first** method to match StarDist-3D on Parhyale, a dataset whose relatively regular [...]”

## Once you have chosen the journal

- **Important.** The Abstract has 261 words, and eLife recommends at most 200. The count includes everything between the Abstract heading and the next heading, labels included. Cut it to the recommended length, after checking in the author guidelines (https://reviewer.elifesciences.org/author-guide/journal-policies) which parts of a structured abstract count.
- **Minor.** 7 entries carry no DOI, PubMed ID or arXiv id. An identifier lets readers find the work, and many journals' reference styles ask for one. A run with the online lookups searches Crossref for it; add the identifier the work has.
  - In the References (line 206): “34. Geirhos, Rubisch, Michaelis (2018). ImageNet-trained CNNs are biased towards texture; increasing shape bias improves accuracy and robustness”
  - In the References (line 207): “35. Xiao, Singh, Mintun (2021). Early convolutions help transformers see better”
  - In the References (line 208): “36. d’Ascoli, Touvron, Leavitt (2021). Convit: Improving vision transformers with soft convolutional inductive biases”
  - In the References (line 209): “37. Ioffe, Szegedy (2015). Batch normalization: Accelerating deep network training by reducing internal covariate shift”
  - In the References (line 212): “Schwiegerling (2016). Description of zernike polynomials”
  - In the References (line 213): “41. Canterakis (1999). 3D Zernike moments and Zernike affine invariants for 3D image analysis and recognition”
  - In the References (line 214): “42. Sabour, Frosst, Hinton (2017). Dynamic routing between capsules”

## Before submission, once the code is final

These are done once the code, data and results are final. They are not problems with the current draft.

- **Important.** No 'Competing interests' statement was found in the manuscript. Most journals require one. Add the 'Competing interests' statement in the form the chosen journal asks for, once the code, data and results are final.
- **To look at.** No archived copy of the software or data is cited (for example on Zenodo, Software Heritage, figshare, Bioconductor or CRAN). An archive and its DOI come once the code is final. Whether the journal or the paper's reproducibility needs an archive is checked with the availability statement (manuscript-reporting-check).
- **To look at.** The text names an AI tool or a large language model ('Large language models'). In the Materials and Methods, Use of AI tools (line 137), the manuscript reads “**Large language models** were used to assist with language editing and improving the clarity and structure of the manuscript. In addition, AI-based code [...]”. If the sentence describes the authors' own use of the tool, check whether the chosen journal asks for a statement about that use.
