## Decisions for you

- For the Platynereis comparison with Cellpose-SAM (IC-3): train an earlier Cellpose on it, or count three datasets in the Abstract.
- For "state-of-the-art" (IC-4): add EmbedSeg and a plain 3D U-Net to the benchmark, or say what was shown.
- For the Zernike layer (IC-9): test aberration correction on data with known aberrations, or describe the layer as a learnable frequency filter.
- eLife allows declared AI help; the "Use of AI tools" section in Materials and Methods is where eLife asks for it, so nothing more is needed now.

## What could not be checked

- The tables (Tables 1 to 3) and figures (Figures 1 to 5) were not in the reading copy, only their captions, so no table value, figure panel or the per-threshold scores behind the averages could be checked.
- Supplementary file 1 (baseline settings, the GPU-pipeline ablation) was not available.
- The authors' code was not read: the repository is public, but it was not cloned for this run, so no statement about what the software does was checked against its code, and how the reported numbers were measured is unknown.
- eLife's live pages were not re-read in this run; its rules come from the plugin's catalogue (read 2026-10-15 and 2026-11-15). Its software and licence policy has not been recorded there.
- Claim support was checked for five cited sentences chosen as load-bearing (EmbedSeg, U-vixLSTM, Filter Response Normalization, and two on StarDist-3D), from the open-access arXiv versions; the published EmbedSeg article (Medical Image Analysis 2022) was not read, only its 2021 arXiv version. No random sample of the other cited sentences was drawn, so nothing can be said about them.
- Three arXiv entries (references 3, 43 and 49) did not answer the registry lookup; their identity and retraction status are unchecked.

## Corrected, or ready to apply

Twenty-six reference details differ from the registry records and have one right answer: 25 author lists given as three names with no "et al." and one preprint now published (reference 28, in Neural Networks 2025). None of them changes what a sentence claims; seven are confirmed by two registries and the others by one, and nothing was applied, because this run was report only.

## Questions

- Where did the constants in IC-18 come from (a source, a pilot on validation data, or chosen by hand)?
- Which StarDist-3D prediction grid, and which Cellpose-SAM configurations, did the benchmark use (IC-13, IC-15)?
