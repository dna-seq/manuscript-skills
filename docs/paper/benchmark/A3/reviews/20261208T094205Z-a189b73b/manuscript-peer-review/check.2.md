# Finding check: paper.md

This check read 46 findings from 3 simulated referees, before the defence pass, in which a separate reader checks each concern against the paper. 46 of them quote the manuscript word for word and give every required field, so they go on to the defence pass. The 46 findings that passed fall into 33 groups that share text, a group label or a near-identical concern. Of 20 strengths, 0 lack a verified quote.

A group's count says how many simulated referees raised the concern. Agreement between referees is not evidence that the concern is right.

## The referees' recommendations

- A simulated referee (evidence-statistics), for eLife: major revision (on the journal's form: "Major revision"). A Tools and Resources paper can rest on a useful tool and dataset without strict superiority, but the superiority, mechanism and generality claims as written need a fair, complete benchmark with simple baselines, uncertainty and proper ablations, or must be narrowed; the resource also needs an archived version and consistent description. It rests on EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-8, EV-9, EV-11, EV-12, EV-16 and EV-17.
- A simulated referee (skeptic), for eLife: major revision (on the journal's form: "Major revision"). As a Tools and Resources paper the tool and dataset could be valuable, but the comparative claim needs a demonstrably clean test split and an equal tuning budget for baselines, the gains need attributing (or not) to the new modules against a plain EDT+watershed baseline, and the abstract must be narrowed to what four nuclear-label datasets show. It rests on SK-1, SK-2, SK-3, SK-4, SK-5, SK-6, SK-7, SK-8 and SK-9.
- A simulated referee (champion), for elife: major revision (on the journal's form: "Major revision"). A useful tool and dataset with a fair core benchmark, but as a Tools and Resources paper it must make the released dataset obtainable and back the SGG contribution with its ablation; the baseline-tuning question bears on the size of the headline margin. It rests on CH-1, CH-2 and CH-4.

The simulated referee (evidence-statistics) gave no recommendation for elife, which another referee was asked about.

The simulated referee (skeptic) gave no recommendation for elife, which another referee was asked about.

The simulated referee (champion) gave no recommendation for eLife, which another referee was asked about.

## Groups

### 1. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-6, written by one simulated referee (skeptic; group G1).
In Abstract; Results, Design choices for Penumbria; Discussion; Table 1, the manuscript reads "We introduce Penumbria, a general-purpose 3D cell segmentation framework that [...] distinct cell populations and imaging conditions in volumetric microscopy." (line 5).
Finding SK-6 states the concern as follows. All four benchmarks are nuclear-label datasets (Platynereis nuclei, Mouse-Skull nuclei, Parhyale nuclei, zebrafish H2B-GCaMP neurons), so 'general-purpose cell segmentation' across 'morphologically distinct cell populations' is untested for whole-cell or membrane-labelled data, where non-convex shapes and the claimed advantage over star-convex priors would actually matter; 'state-of-the-art' is asserted against two tools only.

### 2. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-5, written by one simulated referee (skeptic; group G2).
In Abstract; Materials and Methods, Adaptive Optical Preprocessing, the manuscript reads "a Global Zernike Phase Layer, which learns Zernike-parameterized phase [...] the frequency domain to deal with optical aberrations such as defocus and tilt" (line 5).
Finding SK-5 states the concern as follows. No experiment shows the layer corrects any aberration: there is no dataset with known or induced aberrations, no inspection of learned coefficients against microscope PSFs, and the only evidence is a sub-1.5% MaP change. A learned phase applied to the Fourier transform of an already-recorded incoherent intensity image is also not the pupil-plane phase in which defocus and spherical aberration act, so the physical interpretation needs justification; and the abstract's 'tilt' does not match the Methods' indices ('longitudinal shift, defocus, and primary spherical aberration').

### 3. A major concern raised by 2 of 3 simulated referees

It comes from findings SK-7 and CH-6, written by two simulated referees (champion and skeptic; group G3).
In Abstract; Discussion, paragraph on benchmark strengths, the manuscript reads "Penumbria’s strong boundary accuracy further supports downstream analyses such as quantifying membrane dynamics or protein localization." (line 5).
Finding SK-7 states the concern as follows. No membrane dynamics or protein-localization analysis is performed, and boundary accuracy is inferred only from MaP at high IoU on nuclear masks; the abstract thereby switches from the measured outcome (instance-matching MaP) to an unmeasured biological use. This is the sentence a rejection letter would quote as claiming beyond the evidence.

### 4. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-16, written by one simulated referee (evidence-statistics; group G4).
In Abstract; Materials and Methods, Data preprocessing; Data availability, the manuscript reads "**We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes**, on which Penumbria can be easily and quickly trained." (line 5).
Finding EV-16 states the concern as follows. The released resource is described as seven volumes in the Abstract and Methods ('seven labeled image cubes') but as '6 annotated images' in Data availability, and no accession, version or licence is given; nor is the annotation procedure (annotator count, tool, whether any model output was used as a starting point, agreement) stated, which matters because the dataset is both a benchmark and a released resource.

### 5. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-8, written by one simulated referee (skeptic; group G5).
In Introduction, final paragraph; Abstract, the manuscript reads "[...] four diverse 3D datasets, **each difficult enough to avoid saturation yet capable of exposing specific contextual weaknesses**, we consistently outperform [...]" (line 17).
Finding SK-8 states the concern as follows. Datasets were chosen, by the authors' own description, for exposing the baselines' weaknesses, and the two modules were then designed around specific datasets ('This design specifically addresses cases ... such as in the Mouse Skull dataset'; distillation added 'to ... prevent performance drops on ... the Parhyale dataset'); the 38% headline on Mouse Skull is therefore the dataset the architecture was tuned to fix. No selection procedure or a dataset untouched during development is reported.

### 6. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-3, written by one simulated referee (evidence-statistics; group G6).
In Results, Evaluation on challenging 3D microscopy datasets, paragraph 1, the manuscript reads "Among these datasets, two were provided by [[12]]: Platynereis-Nuclei-CBG and Mouse-Skull-Nuclei-CBG." (line 41).
Finding EV-3 states the concern as follows. EmbedSeg [12], which released and benchmarked these two datasets and is a widely used proposal-free 3D instance segmentation method for exactly this task, is not among the comparators, although the paper claims state-of-the-art accuracy on its datasets. Only Cellpose-SAM and StarDist-3D are compared.

### 7. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-4, SK-2 and CH-4, written by three simulated referees (champion, evidence-statistics and skeptic; group G7).
In Results, Consistent performance gains, paragraph 1; Materials and Methods, Training and Inference, the manuscript reads "The baseline methods were trained with their recommended settings (supplementary Material)." (line 49).
Finding CH-4 reports something missing from Results, Consistent performance gains, paragraph 1; Materials and Methods, Training and Inference; the referee looked in Results, Consistent performance gains, Materials and Methods, Training and Inference and Supplementary file 1 (not supplied).
Finding EV-4 states the concern as follows. Penumbria receives up to 120,000 iterations with early stopping, a 300-trial Optuna search over five post-processing parameters on validation images, z-upsampling to near-isotropy and eight-fold TTA, while the comparators are run on 'recommended settings'; the main text does not state their training length, input resampling, post-processing threshold tuning or TTA, so the tuning effort cannot be judged equal.

### 8. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-1, SK-9 and CH-3, written by three simulated referees (champion, evidence-statistics and skeptic; group G8).
In Results, Consistent performance gains across datasets and IoU thresholds, paragraph 3 (Platy-CBG), the manuscript reads "Cellpose-SAM produced much lower results here when finetuned, with the model [...] failure. We therefore report Cellpose-SAM zero-shot performance." (line 55).
Finding EV-1 states the concern as follows. On Platy-CBG the comparison is between a Penumbria model trained on the dataset and an untrained (zero-shot) Cellpose-SAM, which is not a like-for-like comparison, yet this dataset is counted toward 'outperforms Cellpose-SAM on all four'. The authors themselves attribute the failure to the SAM release and note an earlier Cellpose version trained without it, but that trained earlier Cellpose was not run.

### 9. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-11, written by one simulated referee (evidence-statistics; group G9).
In Discussion, paragraph 3; Materials and Methods, Adaptive Optical Preprocessing, the manuscript reads "**First, we showed that the inclusion of a Global Zernike Layer at the input stage provides a learnable correction for optical aberrations**, as an ablation [...]" (line 61).
Finding EV-11 states the concern as follows. Nothing in the paper tests that the layer corrects optical aberrations: there are no data with known or induced aberrations, no inspection of learned coefficients against microscope properties, and no comparison with an equally parameterised generic learnable frequency filter; a sub-1.5% MaP change cannot distinguish aberration correction from an extra learnable input filter.

### 10. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-3, written by one simulated referee (skeptic; group G10).
In Materials and Methods, opening paragraphs; Results, Consistent performance gains, the manuscript reads "**Our method is most similar to the work carried out by Scherr et al** [[20]] and Lux and Matula [[14]]." (line 79).
Finding SK-3 states the concern as follows. The strongest alternative explanation for the gains is the long-established EDT-regression plus h-maxima/seeded-watershed pipeline (with Optuna tuning), not the xLSTM backbone or the two new modules; yet neither the methods the authors name as closest (Scherr et al.; Lux and Matula) nor a plain 3D U-Net with the same targets and post-processing is benchmarked, and EmbedSeg, which supplied two of the four datasets, is not compared either.

### 11. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-2, written by one simulated referee (evidence-statistics; group G11).
In Results, Consistent performance gains; Materials and Methods (opening paragraphs); Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "Our approach combines the strengths of these two works, as we found that [...] for seed extraction and subsequent watershed flooding to be very powerful." (line 83).
Finding EV-2 reports something missing from Results, Consistent performance gains; Materials and Methods (opening paragraphs); Results, Evaluation on challenging 3D microscopy datasets; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Results, Consistent performance gains across datasets and IoU thresholds, Table 2 legend, Materials and Methods, opening paragraphs and Discussion.
Finding EV-2 states the concern as follows. The benchmark has no baseline that isolates the architecture from the pipeline: a plain 3D U-Net trained on the same EDT target with the same h-dome/watershed post-processing and the same Optuna tuning (essentially the Scherr et al. / Lux and Matula design the Methods names as closest) is not run. Without it, the headline gains over Cellpose-SAM and StarDist-3D cannot be attributed to U-vixLSTM, the Zernike layer or SGG rather than to the regression target, the crop sampler and the 300-trial post-processing search that the comparators did not receive.

### 12. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-8 and SK-4, written by two simulated referees (evidence-statistics and skeptic; group G12).
In Materials and Methods, Adaptive Optical Preprocessing, paragraph after Figure 5 legend, the manuscript reads "Numerical gains remain robust, ranging from +0.11% in zebrafish neurons to +1.45% in Parhyale." (line 113).
Finding EV-8 states the concern as follows. Gains of 0.11% to 1.45% are reported without any between-run spread or test, whereas the SGG section itself treats 0.5% as a 'noise margin'; at least some of these gains sit inside that noise, so 'robust' and the Discussion's 'small but consistent performance gains' are not supported by the numbers shown.

### 13. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-5, written by one simulated referee (evidence-statistics; group G13).
In Materials and Methods, Adaptive Optical Preprocessing and Scaled Grid GeoCaps Layer; Discussion paragraph 3, the manuscript reads "Note that the ablation was carried out against vanilla U-vixLSTM, while the SGG [...] the Zernike layer. This reflects how we developed these modifications in turn." (line 113).
Finding EV-5 states the concern as follows. The Zernike indices were chosen because they 'produced the most consistent improvements in segmentation accuracy', and the SGG layer was developed specifically to fix the Mouse Skull 'outlier', but the paper does not say on which data these design decisions were evaluated; if they were made on the same folds later reported as test results, the benchmark and ablation numbers (notably the 15% Mouse Skull gain and the 38.1% Mouse Skull lead) are optimistically biased by design selection.

### 14. A major concern raised by 2 of 3 simulated referees

It comes from findings EV-9 and CH-2, written by two simulated referees (champion and evidence-statistics; group G14).
In Materials and Methods, Scaled Grid GeoCaps Layer, paragraph 3, the manuscript reads "While we do not provide a formal improvement table for this tuning, we found [...] while results for all other datasets remained within a noise margin of 0.5%." (line 123).
Finding EV-9 states the concern as follows. The SGG layer is one of the two claimed architectural contributions, but its ablation is reported only as a sentence without a table, spread or separation of the SGG layer from the label-hint distillation; the Discussion nonetheless states that 'ablation experiments demonstrated' its importance for large objects.

### 15. A major concern raised by 1 of 3 simulated referees

It comes from finding SK-1, written by one simulated referee (skeptic; group G15).
In Materials and Methods, Training and Inference; Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "We explicitly hold out the same folds for validation and testing for Penumbria and the methods we benchmark against." (line 131).
Finding SK-1 states the concern as follows. Read literally, this sentence says the validation folds and the test folds are the same, and Penumbria's five watershed parameters are tuned by Optuna for 300 iterations 'on the validation images'; if so, Penumbria's reported test scores are tuned on the test images, which would by itself produce a lead over baselines run at fixed recommended settings. No sentence anywhere states that test volumes were unseen during checkpoint selection (early stopping), post-processing tuning and the choice of Zernike indices.

### 16. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-6, written by one simulated referee (evidence-statistics; group G16).
In Results, Evaluation on challenging 3D microscopy datasets, paragraph 2; Materials and Methods, Training and Inference; Data preprocessing, the manuscript reads "Each algorithm is run 3 times on different folds for each dataset." (line 131).
Finding EV-6 reports something missing from Results, Evaluation on challenging 3D microscopy datasets, paragraph 2; Materials and Methods, Training and Inference; Data preprocessing; the referee looked in Results, Evaluation on challenging 3D microscopy datasets, Table 1 and Table 2 legends, Materials and Methods, Data preprocessing, Materials and Methods, Training and Inference and Data availability.
Finding EV-6 states the concern as follows. The number of training, validation and test volumes (and cells) per fold and per dataset is never given, so the unit of analysis behind each MaP and its standard deviation is unknown; for the zebrafish dataset of seven volumes the test set per fold can be one or two volumes. The standard deviation is computed 'across all images' rather than across the three runs, so run-to-run variability, which is the uncertainty relevant to a method comparison, is not reported.

### 17. A major concern raised by 3 of 3 simulated referees

It comes from findings EV-12, CH-1 and SK-15, written by three simulated referees (champion, evidence-statistics and skeptic; group G17).
In Abstract; Data availability; Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "6 annotated images of confocal h2bgcamp neurons in zebrafish." (line 141).
Finding CH-1 reports something missing from Data availability; Abstract; Materials and Methods, Data preprocessing; the referee looked in Abstract, Materials and Methods, Data preprocessing, Data availability, Code availability and Supplementary file 1 (not supplied).
Finding EV-12 states the concern as follows. All four benchmark datasets are nuclear (Platynereis, Mouse Skull and Parhyale nuclei, and H2B-GCaMP, a histone-fused and therefore nuclear-localised label, in zebrafish neurons), so the benchmark contains no membrane-labelled, non-convex or eccentric cell shapes. Claims of generality across 'morphologically distinct cell populations' and of an advantage for non-convex cells and boundary-dependent analyses are untested.

### 18. A major concern raised by 1 of 3 simulated referees

It comes from finding EV-17, written by one simulated referee (evidence-statistics; group G18).
In Additional information, Code availability; Materials and Methods, Training and Inference, the manuscript reads "Code is available at [https://github.com/postnubilaphoebus/Penumbria](https://github.com/postnubilaphoebus/Penumbria) under a non-commercial license." (line 151).
Finding EV-17 reports something missing from Additional information, Code availability; Materials and Methods, Training and Inference; the referee looked in Code availability, Materials and Methods, Training and Inference, Materials and Methods, Data preprocessing, Results, Consistent performance gains and Additional files (Supplementary file 1 is a PDF, not supplied to this review).
Finding EV-17 states the concern as follows. The code is given as a moving GitHub repository without a tagged release, commit or archive DOI, and the paper states no software versions (PyTorch, CUDA, Optuna, Cellpose-SAM, StarDist-3D), random seeds, fold assignments or trained weights; Table 2 cannot be regenerated at the version used.

### 19. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-20, written by one simulated referee (evidence-statistics; group G19).
In Abstract; Results, Evaluation on challenging 3D microscopy datasets, the manuscript reads "**Across four diverse 3D datasets selected to probe the limits of existing methods**, Penumbria outperforms Cellpose-SAM on all four and StarDist-3D on three, with [...]" (line 5).
Finding EV-20 states the concern as follows. The criteria for choosing these four datasets (and not, for example, other public 3D nuclear benchmarks on which the comparators were originally evaluated) are not stated; datasets chosen to expose comparators' weaknesses, including one built by the authors, can favour the new method, which limits how far the 'state-of-the-art' result generalises.

### 20. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-13 and SK-14, written by two simulated referees (evidence-statistics and skeptic; group G20).
In Abstract; Materials and Methods, Training and Inference; Materials and Methods (GPU pipeline paragraph), the manuscript reads "We also release a hand-labeled confocal dataset of 1,543 zebrafish neurons across seven volumes, **on which Penumbria can be easily and quickly trained**." (line 5).
Finding EV-13 reports something missing from Abstract; Materials and Methods, Training and Inference; Materials and Methods (GPU pipeline paragraph); the referee looked in Abstract, Results, Materials and Methods, Training and Inference, Materials and Methods, paragraph on simple thresholding and Discussion.
Finding EV-13 states the concern as follows. No training time, inference time, memory use, or desktop-versus-HPC accuracy comparison is reported, and the end-to-end GPU pipeline highlighted in the Abstract is, per Methods, an 'auxiliary result' with 'minor performance fluctuations' whose ablation sits only in a supplement not supplied; the usability and speed claims are unmeasured.

### 21. An optional concern raised by 1 of 3 simulated referees

It comes from finding CH-7, written by one simulated referee (champion; group G21).
In Results, Design choices, paragraph 4; Materials and Methods, Adaptive Optical Preprocessing, the manuscript reads "**This layer corrects optical aberrations such as tilt or defocus by applying a phase correction directly in the frequency domain**, acting as a physical [...]" (line 29).
Finding CH-7 states the concern as follows. The ablation shows small segmentation gains (+0.11% to +1.45%), but no experiment shows that the learned phase mask corrects an aberration, such as recovery of a known synthetic defocus or comparison with a measured PSF. The gain could come from extra learnable frequency-domain filtering and spectral dropout rather than optical correction.

### 22. An optional concern raised by 2 of 3 simulated referees

It comes from findings CH-5 and EV-21, written by two simulated referees (champion and evidence-statistics; group G22).
In Results, Evaluation on challenging 3D microscopy datasets, paragraph 2; Figure 2 legend, the manuscript reads "Shaded regions indicate one standard deviation across images." (line 37).
Finding EV-21 reports something missing from Table 1, Table 2, Table 3; Figures 2 and 3; the referee looked in Table 1 (legend only), Table 2 (legend only), Table 3 (legend only), figures/index.md: Figures 1-5 listed with no image and Supplementary file 1 (PDF, not supplied).
Finding CH-5 states the concern as follows. Spread is reported across images, not across the three runs/folds, and no interval is given for the averaged MaP differences. With a tie on Parhyale and gains as small as 9.5% on Platy-CBG, readers cannot tell which leads exceed run-to-run variation.

### 23. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-7, written by one simulated referee (evidence-statistics; group G23).
In Results, Evaluation on challenging 3D microscopy datasets, paragraph 2; Materials and Methods, Training and Inference, the manuscript reads "We evaluated each algorithm on the same data folds across runs, and performed three runs per algorithm-dataset pair." (line 45).
Finding EV-7 states the concern as follows. This sentence says runs use the same folds, while Methods says 'Each algorithm is run 3 times on different folds for each dataset'; it is unclear whether the three runs are repeated seeds on one split or a three-fold cross-validation, which changes what the reported variability and averages mean.

### 24. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-10, written by one simulated referee (skeptic; group G24).
In Results, Evaluation on challenging 3D microscopy datasets; Figure 2 legend; Table 2, the manuscript reads "[...] (MaP) at intersection-over-union (IoU) thresholds between 0.1 and 0.9, and **the standard deviation was calculated for each threshold across all images**." (line 45).
Finding SK-10 states the concern as follows. Variability is reported across images only, not across the three training runs, and no uncertainty is attached to the percentage leads; with the zebrafish set at seven volumes in total the test fold may be one or two volumes, so claims such as the 'tie' on Parhyale (0.443) and the 9.5% Platy gain cannot be judged against run-to-run noise.

### 25. An optional concern raised by 1 of 3 simulated referees

It comes from finding CH-8, written by one simulated referee (champion; group G25).
In Results, Evaluation on challenging 3D microscopy datasets, paragraph 2, the manuscript reads "MaP is calculated by dividing the number of true positives by the sum of true positives, false positives, and false negatives." (line 45).
Finding CH-8 states the concern as follows. TP/(TP+FP+FN) at a given IoU is the matching 'accuracy' used by StarDist and others, not mean average precision as defined in object detection. Calling it MaP may lead readers to compare these numbers with COCO-style mAP values reported elsewhere.

### 26. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-15, written by one simulated referee (evidence-statistics; group G26).
In Results, Evaluation on challenging 3D microscopy datasets, paragraph 2, the manuscript reads "Finally, we computed the high-to-low (H/L) ratio, a measure of performance [...] and dividing them by the sum of the MaPs in the lower range (0.1-0.4)." (line 45).
Finding EV-15 states the concern as follows. The H/L ratio is a new metric whose value rises when low-IoU detection is poor, so a method that misses many cells can score a higher 'consistency' than one that detects them all; a better H/L ratio is therefore not evidence of better boundary accuracy without the absolute high-IoU MaP beside it.

### 27. An optional concern raised by 2 of 3 simulated referees

It comes from findings EV-14 and SK-11, written by two simulated referees (evidence-statistics and skeptic; group G27).
In Results, Consistent performance gains, paragraph 2 (Parhyale), the manuscript reads "**To our knowledge, this is the first method to match StarDist-3D on Parhyale**, a dataset whose relatively regular nuclear shapes align well with StarDist-3D’s [...]" (line 53).
Finding EV-14 states the concern as follows. The paper's own comparison of prior methods on Parhyale is limited to Cellpose-SAM; no other published results on this dataset are cited or reproduced, so a 'first' statement cannot be supported by the benchmark shown, and a 'tie' at one averaged value without uncertainty is itself not a demonstrated equivalence.

### 28. An optional concern raised by 1 of 3 simulated referees

It comes from finding CH-9, written by one simulated referee (champion; group G28).
In Discussion, paragraph 5; Results, Consistent performance gains, paragraph 2, the manuscript reads "First, Penumbria handles initial cell detection well, as seen in the high scores at lower IoU thresholds." (line 69).
Finding CH-9 states the concern as follows. The Results state that on Parhyale 'StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements', so the low-IoU detection strength is not uniform. The more defensible strength, which the data support, is at high IoU.

### 29. An optional concern raised by 1 of 3 simulated referees

It comes from finding SK-13, written by one simulated referee (skeptic; group G29).
In Discussion, StarDist-3D paragraph, the manuscript reads "**This loss of resolution explains why StarDist-3D scores tend to drop off at higher IoU thresholds**, where precision is key." (line 73).
Finding SK-13 states the concern as follows. The causal explanation is asserted without an experiment: StarDist-3D's grid/subsampling and number of rays are configurable, and the paper does not show its performance at a finer grid; the same applies to the claim that Cellpose's 2D aggregation 'is fundamentally limited by a lack of axial coherence'. These explanations are presented as findings ('We observe that these performance differences are tied to the underlying architectures').

### 30. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-19, written by one simulated referee (evidence-statistics; group G30).
In Materials and Methods, final training paragraph before Data preprocessing; Scaled Grid GeoCaps Layer, the manuscript reads "[...] we predict heatmaps generated by the Euclidean distance transform, **with foreground values rescaled between -2.0 and +20.0 per cell and background set at -5.0**." (line 85).
Finding EV-19 states the concern as follows. The regression target constants (-2, +20, -5), the distillation rate ('during 20% of training'), the Zernike index set {3,4,12} and the half-cube tiling step are given without a stated reason or sensitivity analysis, and the target scale directly interacts with the Optuna-tuned prominence and thresholds, so a reader cannot tell whether results depend on these choices.

### 31. An optional concern raised by 2 of 3 simulated referees

It comes from findings SK-12 and CH-10, written by two simulated referees (champion and skeptic; group G31).
In Materials and Methods, Adaptive Optical Preprocessing, the manuscript reads "**To our knowledge, this is the first instance of using a learnable Zernike phase mask as a modular block within a deep imaging pipeline** ([Figure 4](#fig4))." (line 103).
Finding SK-12 states the concern as follows. End-to-end 'deep optics' work has used learnable phase masks parameterised by Zernike coefficients inside differentiable imaging pipelines, so the priority claim appears too broad as worded; at most a narrower claim (a learned Zernike phase applied to recorded volumes as a segmentation pre-processing layer) may be new.

### 32. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-18, written by one simulated referee (evidence-statistics; group G32).
In Materials and Methods, Adaptive Optical Preprocessing; Scaled Grid GeoCaps Layer; Training and Inference, the manuscript reads "During training, we randomly mask individual frequency components with probability p." (line 111).
Finding EV-18 reports something missing from Materials and Methods, Adaptive Optical Preprocessing; Scaled Grid GeoCaps Layer; Training and Inference; the referee looked in Materials and Methods, Adaptive Optical Preprocessing, Materials and Methods, Scaled Grid GeoCaps Layer, Materials and Methods, Core Architecture, Materials and Methods, Training and Inference and Figure 1 and Figure 5 legends.
Finding EV-18 states the concern as follows. Several parameters needed to rebuild the model are unstated: the spectral dropout probability p, the SGG number of scales, strides, dilation rates and routing iterations, the early-stopping criterion, and the Optuna search ranges for the five post-processing parameters.

### 33. An optional concern raised by 1 of 3 simulated referees

It comes from finding EV-10, written by one simulated referee (evidence-statistics; group G33).
In Materials and Methods, Core Architecture, the manuscript reads "We observe that FRN significantly reduces false positives, especially on datasets where brightness is the primary indicator of cell presence." (line 127).
Finding EV-10 states the concern as follows. No FRN-versus-BatchNorm (or GroupNorm/InstanceNorm) comparison, false-positive count or test is reported anywhere, so 'significantly' and the Discussion's statement that FRN 'preserves the brightness cues ... more effectively than other normalization methods' rest on no shown evidence.

## What each referee set out to check

Before reading the paper, each referee wrote down the problems that would count as major for its remit. A finding under one of them was looked for; a major one outside them is listed with the warnings below.

- A simulated referee (champion) wrote down 6 criteria; 5 led to a finding.
- A simulated referee (evidence-statistics) wrote down 7 criteria; 6 led to a finding.
- A simulated referee (skeptic) wrote down 7 criteria; 6 led to a finding.

## Warnings for the adjudicator

These do not stop a finding; the adjudicator decides whether the concern is fair as written.

- The concern of **EV-3**, raised by a simulated referee (evidence-statistics), reads "EmbedSeg [12], which released and benchmarked these two datasets and is a widely used proposal-free 3D instance segmentation method for exactly this task, is [...]" The concern rests on the paper not being state of the art, which matters only if the paper claims to be better than other methods. (fairness check: state-of-the-art).
- The concern of **EV-14**, raised by a simulated referee (evidence-statistics), reads "The paper's own comparison of prior methods on Parhyale is limited to Cellpose-SAM; no other published results on this dataset are cited or reproduced, so a [...]" The concern reads like a claim about prior work, but it is marked as not being one (external_claim is false); check that it names no existing work.
- The concern of **EV-20**, raised by a simulated referee (evidence-statistics), reads "The criteria for choosing these four datasets (and not, for example, other public 3D nuclear benchmarks on which the comparators were originally evaluated) are [...]" The concern rests on the paper not being state of the art, which matters only if the paper claims to be better than other methods. (fairness check: state-of-the-art).
- The concern of **SK-6**, raised by a simulated referee (skeptic), reads "All four benchmarks are nuclear-label datasets (Platynereis nuclei, Mouse-Skull nuclei, Parhyale nuclei, zebrafish H2B-GCaMP neurons), so 'general-purpose cell [...]" The concern rests on the paper not being state of the art, which matters only if the paper claims to be better than other methods. (fairness check: state-of-the-art).

## Prior work named in findings

- **EV-3** names Lalit, Tomancak, Jug (2022). EmbedSeg. Medical Image Analysis, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by manuscript-peer-review (scan.py --references-only --online, prior-work/scan.md)).
- **SK-11** names Lalit, Tomancak, Jug (2022). EmbedSeg. Medical Image Analysis, https://doi.org/10.1016/j.media.2022.102523. Its identifier resolved to this work (checked by manuscript-peer-review (scan.py --references-only --online, prior-work/scan.md)).
- **SK-12** names Sitzmann et al. (2018). End-to-end optimization of optics and image processing for achromatic extended depth of field and super-resolution imaging. ACM Trans. Graph., https://doi.org/10.1145/3197517.3201333. Its identifier resolved to this work (checked by manuscript-peer-review (scan.py --references-only --online, prior-work/scan.md)).
- **CH-10** names Nehme E et al. DeepSTORM3D: dense 3D localization microscopy and PSF design by deep learning. Nature Methods 2020, https://doi.org/10.1038/s41592-020-0853-5. Its identifier resolved to this work (checked by manuscript-peer-review (scan.py --references-only --online, prior-work/scan.md)).
