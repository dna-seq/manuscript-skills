# Finding check: paper.md

This check read 19 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 19 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 19 findings that passed fall into 19 groups that share text, a group label or a near-identical concern. Of 5 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations


These simulated referees wrote findings but no report, so they have no recommendation: practitioner, skeptic and software-methods. Ask each one's own agent again (SKILL.md, step 3), or say in the result that they gave none; never write one for them.

### Reports that do not meet the contract

- The report by a simulated referee (software-methods.2). The recommendation for elife rests on SW-1, which another referee (software-methods) raised. The recommendation for elife rests on SW-2, which another referee (software-methods) raised. The recommendation for elife rests on SW-4, which another referee (software-methods) raised.
- The report by a simulated referee (skeptic.2). The recommendation for elife rests on SK-2, which another referee (skeptic) raised. The recommendation for elife rests on SK-3, which another referee (skeptic) raised. The recommendation for elife rests on SK-5, which another referee (skeptic) raised.
- The report by a simulated referee (practitioner.2). The recommendation for elife rests on FP-1, which another referee (practitioner) raised. The recommendation for elife rests on FP-2, which another referee (practitioner) raised. The recommendation for elife rests on FP-4, which another referee (practitioner) raised. The recommendation for elife rests on FP-6, which another referee (practitioner) raised.

## Groups

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-1, written by one simulated referee (skeptic; group G1).
In Abstract (5), the manuscript reads "We introduce Penumbria, **a general-purpose 3D cell segmentation framework that achieves state-of-the-art accuracy** across morphologically distinct cell [...]" (line 5).
Finding SK-1 states the concern as follows. The tested examples mostly include nuclear benchmarks and rely on training within each dataset. The benchmark cannot separate broad usefulness after retraining from transfer across microscopes, labels or specimen types.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-5, written by one simulated referee (practitioner; group G2).
In Abstract (5), the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained.**" (line 5).
Finding FP-5 states the concern as follows. A new lab needs to know how much annotation and parameter search are required. The paper describes dataset-dependent tuning but gives no evidence that a small number of annotated volumes or a short setup will suffice on another sample.

### 3. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-1, written by one simulated referee (practitioner; group G3).
In Results, Evaluation (41), the manuscript reads "**The datasets cover multiple imaging modalities, cell types, and densities**, and include cells with eccentric shapes, anisotropic resolution, and intracellular [...]" (line 41).
Finding FP-1 states the concern as follows. I cannot tell which labels are nuclei versus cell bodies, how anisotropic and crowded the test images are, or whether the reported examples resemble a new user's data. Three datasets are identified as nuclear tasks in the text, making the target definition of the new confocal dataset particularly important.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-3, written by one simulated referee (software-methods; group G4).
In Results, Evaluation (45), the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding SW-3 states the concern as follows. This score depends on the one-to-one matching rule and on whether counts are pooled or volume-level scores are averaged. A standard deviation across images cannot show reproducibility of the training or substantiate rank stability across folds.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-2, written by one simulated referee (practitioner; group G5).
In Results, Consistent performance gains (49), the manuscript reads "To evaluate Penumbria, **we compared it against two established approaches: CellPose-SAM [[24]] and StarDist-3D [[22]].**" (line 49).
Finding FP-2 states the concern as follows. For nuclear datasets inherited from EmbedSeg the study would be more informative against EmbedSeg itself or another applicable native 3D microscopy comparator. The comparisons currently tell me how the tool fares against these two configurations, while the Abstract makes a broader superiority claim.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-2, written by one simulated referee (software-methods; group G6).
In Results, Consistent performance gains (49), the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding SW-2 states the concern as follows. The main text gives substantial configuration detail for Penumbria but does not establish parity for baseline preprocessing, validation tuning, postprocessing or allowed inference budget. An apparent architecture gain could arise from this asymmetry.

### 7. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-3, written by one simulated referee (practitioner; group G7).
In Results, Consistent performance gains (55), the manuscript reads "Cellpose-SAM produced much lower results here when finetuned, with the model [...] texture and generating many false positives across multiple configurations." (line 55).
Finding FP-3 states the concern as follows. The account treats the hypothesized texture failure as release-specific, but a switch to zero-shot makes it hard to separate model behavior from fine-tuning, thresholds and preprocessing. I would need to see the failure to choose a model for a similarly noisy stack.

### 8. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-2, written by one simulated referee (skeptic; group G8).
In Discussion (61), the manuscript reads "[...] of a Global Zernike Layer at the input stage **provides a learnable correction for optical aberrations**, as an ablation analysis demonstrated small but [...]" (line 61).
Finding SK-2 states the concern as follows. Training against a segmentation objective can select a useful phase perturbation even if it recovers no actual aberration. The physical interpretation requires knowing how a unit-modulus frequency mask can reverse the relevant measured degradation for these images.

### 9. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-4, written by one simulated referee (skeptic; group G9).
In Discussion (67), the manuscript reads "Finally, we also found that **replacing BatchNorm with Filter Response Normalization (FRN) was a practical necessity for 3D work.**" (line 67).
Finding SK-4 states the concern as follows. A single selected training regime cannot establish necessity. The supplied paper does not quantify the comparison with GroupNorm or show whether lower false-positive rates reflect brightness retention.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-4, written by one simulated referee (practitioner; group G10).
In Discussion (69), the manuscript reads "Second, **it maintains a higher accuracy even as overlap requirements become more stringent (IoU ≥ 0.6).**" (line 69).
Finding FP-4 states the concern as follows. Averages cannot tell me whether strict-overlap gains come from fewer merges, fewer splits, better z-axis contours or slightly larger masks. For dense neuroimaging, those failure modes change whether the masks can be used without manual corrections.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-6, written by one simulated referee (skeptic; group G11).
In Discussion (69), the manuscript reads "[...] counting tasks and **more demanding work, such as membrane dynamics and protein localization, where the exact shape of the cell boundary is the primary focus.**" (line 69).
Finding SK-6 states the concern as follows. High mask overlap does not establish a membrane-local distance error or a reliable protein-localization measurement. The provided labels often represent nuclei.

### 12. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-5, written by one simulated referee (skeptic; group G12).
In Discussion (73), the manuscript reads "Regressing 97 parameters per voxel requires downsampling the image by a factor of 4 to fit the model into GPU memory." (line 73).
Finding SK-5 states the concern as follows. The paper presents four-fold downsampling as inherent to StarDist-3D, without showing the ray-count, hardware, crop or tiled-inference alternatives. A different resolution on the largest gain dataset can change strict overlap scores independently of the shape prior.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding FP-6, written by one simulated referee (practitioner; group G13).
In Methods, Scaled Grid GeoCaps Layer (121), the manuscript reads "[...] addresses cases where **cells are larger than the image crops fed into the network, such as in the Mouse Skull dataset**, where the model requires a [...]" (line 121).
Finding FP-6 states the concern as follows. A tile-local context branch cannot directly observe voxels outside its input crop. The text does not show how the tile and feathering protocol can preserve identities across tiles when objects are larger than the crop.

### 14. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G14).
In Methods, Scaled Grid GeoCaps Layer (123), the manuscript reads "[...] we found that **the SGG layer, in combination with this regularization, led to a 15% performance increase on the Mouse Skull dataset**, while results for [...]" (line 123).
Finding SK-3 states the concern as follows. A gain for GeoCaps plus label hints does not isolate routing or demonstrate that it prevents splits of large objects. A conventional multi-scale fusion branch of matched capacity with the same crops would test whether routing is the relevant intervention.

### 15. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-1, written by one simulated referee (software-methods; group G15).
In Training and Inference (131), the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
Finding SW-1 states the concern as follows. The split description leaves open which whole volumes or specimens reached early stopping and watershed tuning, and whether images from a specimen or time series can occur on both sides. A paired benchmark cannot be checked without knowing the experimental unit and disjointness.

### 16. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-4, written by one simulated referee (software-methods; group G16).
In Methods, Training and Inference (133), the manuscript reads "We use eight-fold test-time augmentation (TTA) in 3D by rotating the image crop axially and radially and averaging predictions." (line 133).
Finding SW-4 states the concern as follows. The benchmark does not isolate the effect of this inference ensemble and tuned watershed from the network itself. A compact distance-transform U-Net with the same postprocessing and inference settings would test whether the large pipeline is needed for the gain.

### 17. A major concern raised by 1 of 3 simulated referees

It comes from finding SW-6, written by one simulated referee (software-methods; group G17).
In Methods, Training and Inference (133), the manuscript reads "We trained Penumbria with mixed precision on both the MPCDF Raven cluster [...] a local RTX 4090 (GPU memory requirements depend on configuration and dataset)" (line 133).
Finding SW-6 states the concern as follows. Hardware names establish where training ran but give a user no estimate of the resources needed per volume for the advertised GPU workflow.

### 18. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-7, written by one simulated referee (skeptic; group G18).
In Materials and Methods (79), the manuscript reads "Our method is most similar to the work carried out by Scherr et al [[20]] and Lux and Matula [[14]]." (line 79).
Finding SK-7 states the concern as follows. The introduction does not clearly distinguish the contribution of the combination from the two nearest cited regress-and-watershed methods. It is difficult to know which advance the authors intend readers to generalize.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding SW-5, written by one simulated referee (software-methods; group G19).
In Methods, Scaled Grid GeoCaps Layer (123), the manuscript reads "**By providing sparse shape hints via a shallow MLP to random cells during 20% of training**, we leverage the spatially anchored nature of the SGG layer to enforce [...]" (line 123).
Finding SW-5 states the concern as follows. Training-only label hints change the computation feeding the bottleneck. The described training schedule does not specify what occupies that input at validation and inference or whether the reported inference can run without any label-derived inputs.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (practitioner) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (skeptic) wrote down 5 criteria; 5 led to a finding.
- A simulated referee (software-methods) wrote down 5 criteria; 5 led to a finding.

## Prior work named in findings

- **SK-7** names Scherr et al., On improving an already competitive segmentation algorithm for the cell tracking challenge, https://doi.org/10.1101/2021.06.26.450019. Its identity is not confirmed, because the identifier could not be resolved.
- **SK-7** names Lux and Matula, Cell segmentation by combining marker-controlled watershed and deep learning, https://doi.org/10.48550/arXiv.2004.01607. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-2** names Lalit et al., EmbedSeg: Embedding-based instance segmentation for biomedical microscopy data, https://doi.org/10.1016/j.media.2022.102523. Its identity is not confirmed, because the identifier could not be resolved.
- **FP-2** names Achard et al., CellSeg3D, Self-supervised 3D cell segmentation for fluorescence microscopy, https://doi.org/10.7554/elife.99848. Its identity is not confirmed, because the identifier could not be resolved.
