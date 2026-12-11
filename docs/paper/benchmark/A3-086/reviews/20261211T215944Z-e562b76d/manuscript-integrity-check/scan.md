# Mechanical scan of paper.md

This scan checks what editors and screening tools can check mechanically: text left over from chat interfaces, placeholders, required statements, numbers that disagree with their counts, citations and references, length limits, and wording that screeners count. It reports and never rewrites. Whether a claim is calibrated, or a denominator reported, is left to the full review.

**Readiness:** not ready yet. 4 findings would draw an objection from an editor or referee, but none would by itself get the paper returned without review.

## What needs action

- Fix now: the science and the evidence: 13 findings (3 important, 2 minor and 8 to look at); 11 of them are about single reference entries, listed in scan.references.md.
- Then the writing: 9 findings (5 minor and 4 to look at).
- Once you have chosen the journal: 3 findings (1 important and 2 minor); 2 of them are about single reference entries, listed in scan.references.md.
- Before submission, once the code is final: 3 findings (1 important and 2 to look at).
- 3 reference details the registries settle, counted under “Corrected, or ready to apply”, each listed in scan.references.md.

The manuscript is treated as work in progress: items for the last step before submission are listed at the end and not counted in the readiness (3 items this time). When you are about to submit, the scan runs again with them counted.

The body has about 4,988 words and the Abstract 261. Per 1,000 words, the body uses 4.01 of the words whose use in papers rose most after chat assistants appeared (Kobak et al. 2025) and 1.0 of the words to watch in Wikipedia's “Signs of AI writing”. The most frequent are holds (4), introduces (2), alongside (2), enhance (2), crucial (2), robust (1), spanning (1) and stands (1). 2 sentences end in a participle tail such as “, highlighting the importance of ...”. These rates describe the text; they are not evidence of how it was written.

Within each group the most serious findings come first: “Serious” marks what could get the paper returned without review, “Important” what an editor or referee would object to, “Minor” style and calibration, and “To look at” what needs a human eye and may be fine.

## Fix now: the science and the evidence

- **To look at.** The reference list shortens author lists the same way: 21 of the 21 entries whose record has more authors names at most 3 authors, without 'et al.'. That is read as the list's style, so those entries are offered no author repair. A journal's reference style decides how many authors to list; it is not an error per entry. Check the chosen journal's reference style once; most styles that shorten a list write 'et al.' after the names kept.
- **To look at.** The retraction status of 13 entries could not be checked, so they are not known to be clean: “3. Plested, Gedeon (2022). Deep transfer learning for image [...]” (line 175), “14. Lux, Matula (2020). Cell segmentation by combining [...]” (line 186), “28. Dutta, Bose, Roy (2024). Are vision xLSTM embedded UNet [...]” (line 200), “30. Alkin, Beck, Pöppel (2024). Vision-lstm: xlstm as [...]” (line 202), “34. Geirhos, Rubisch, Michaelis (2018). ImageNet-trained [...]” (line 206), “35. Xiao, Singh, Mintun (2021). Early convolutions help [...]” (line 207), “36. d’Ascoli, Touvron, Leavitt (2021). Convit: Improving [...]” (line 208), “37. Ioffe, Szegedy (2015). Batch normalization: [...]” (line 209), “Schwiegerling (2016). Description of zernike polynomials” (line 212), “41. Canterakis (1999). 3D Zernike moments and Zernike [...]” (line 213), “42. Sabour, Frosst, Hinton (2017). Dynamic routing between [...]” (line 214), “43. Romero, Ballas, Kahou (2014). FitNets: hints for thin [...]” (line 215) and 1 more. No registry that records retractions covers them (arXiv, DataCite and entries without an identifier are not covered), or the lookup failed. For any that carry the argument, check the publisher's page or the Retraction Watch database by hand.

## Then the writing

- **Minor.** Words whose use in papers rose sharply after chat assistants appeared (Kobak et al. 2025) occur 4.01 times per 1,000 words; the most frequent are holds (4), introduces (2), alongside (2), enhance (2), crucial (2) and robust (1). It is a density, not proof of anything: writing in a second language and permitted language polishing raise it too. Where one of these words stands in for a specific statement, use the specific word or a number.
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

## Before submission, once the code is final

These are done once the code, data and results are final. They are not problems with the current draft.

- **Important.** No 'Competing interests' statement was found in the manuscript. Most journals require one. Add the 'Competing interests' statement in the form the chosen journal asks for, once the code, data and results are final.
- **To look at.** No archived copy of the software or data is cited (for example on Zenodo, Software Heritage, figshare, Bioconductor or CRAN). An archive and its DOI come once the code is final. Whether the journal or the paper's reproducibility needs an archive is checked with the availability statement (manuscript-reporting-check).
- **To look at.** The text names an AI tool or a large language model ('Large language models'). In the Materials and Methods, Use of AI tools (line 137), the manuscript reads “**Large language models** were used to assist with language editing and improving the clarity and structure of the manuscript. In addition, AI-based code [...]”. If the sentence describes the authors' own use of the tool, check whether the chosen journal asks for a statement about that use.

## Corrected, or ready to apply

3 reference details differ from the registry records and have one right answer, so they are counted here rather than listed as problems: 3 author lists. 3 rest on one registry record, so the entry keeps its text until a second source (PubMed, Europe PMC or the publisher's page) gives the same.

Each correction is listed in scan.references.md.
