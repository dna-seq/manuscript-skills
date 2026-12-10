```mermaid
flowchart BT
  R1["R1: Penumbria is a general-purpose 3D segmenter with state-of-the-art accuracy across cell"]
  R2["R2: Distance regression gives instances without shape priors and allows end-to-end GPU inf"]
  R3["R3: The U-Net with an xLSTM bottleneck gives multi-scale features and long-range spatial c"]
  R4["R4: The Zernike layer learns phase corrections that deal with aberrations such as defocus "]
  R5["R5: The Scaled Geocaps layer makes a detection confident only where scales agree."]
  R6["R6: On four datasets Penumbria beats Cellpose-SAM on all and StarDist-3D on three, ties on"]
  R7["R7: The largest gain over the second-best method is 38% in mean average precision."]
  R8["R8: Its boundary accuracy supports downstream analyses such as membrane dynamics or protei"]
  R9["R9: The authors release a hand-labeled confocal zebrafish dataset of 1,543 neurons in seve"]
  R10["R10: Penumbria trains easily and quickly on that dataset."]
  R11["R11: A natively 3D approach with minimal shape priors and adaptive postprocessing gives a "]
  R12["R12: It suits fields with training data where shape fidelity matters."]
  E1("E1: The four datasets span modalities, cell types, densities and hard shapes.")
  E2("E2: Two datasets (Platynereis and Mouse Skull nuclei) come from EmbedSeg, one is Parhyale ")
  E3("E3: All methods ran on the same folds, three runs each.")
  E4("E4: Baselines were trained with their recommended settings.")
  A1{{"A1: The score called mean average precision is TP/(TP+FP+FN)."}}
  C1["C1: Penumbria scores higher than both baselines on most datasets."]
  C2["C2: Penumbria keeps its score better at strict IoU thresholds than the baselines."]
  E5("E5: On Mouse Skull Penumbria averages 0.732, 38.1% above Cellpose-SAM.")
  E6("E6: StarDist-3D averages 0.256 on Mouse Skull.")
  E7("E7: On Parhyale Penumbria and StarDist-3D tie at 0.443.")
  E8("E8: On Parhyale StarDist-3D leads at low IoU, Penumbria at strict IoU.")
  C3["C3: Penumbria is the first method to match StarDist-3D on Parhyale."]
  E9("E9: Cellpose averages 0.324 on Parhyale.")
  E10("E10: On Platynereis Penumbria is 9.5% above StarDist-3D, from strict thresholds.")
  E11("E11: Fine-tuned Cellpose-SAM failed on Platynereis by latching onto background texture.")
  E12("E12: The failure repeated on several machines.")
  C4["C4: The failure seems specific to the SAM-based Cellpose release."]
  CT1[["CT1: EmbedSeg's benchmark of an older Cellpose showed no such failure."]]
  E13("E13: On Platynereis the Cellpose-SAM baseline is zero-shot, not fine-tuned.")
  E14("E14: On zebrafish Penumbria leads CellPose by 22%.")
  E15("E15: On zebrafish CellPose beats StarDist-3D at low IoU, StarDist-3D at high IoU.")
  C5["C5: Penumbria beat Cellpose-SAM everywhere and matched or beat StarDist-3D, gains 9-38%."]
  C6["C6: Penumbria detects cells well, judged by low-IoU scores."]
  C7["C7: Penumbria stays more accurate at strict overlap (IoU at least 0.6)."]
  C8["C8: So it suits counting and boundary-critical work such as membrane dynamics and protein "]
  C9["C9: The performance differences come from each method's architecture."]
  C10["C10: Cellpose's 2D-to-3D integration is limited by lack of axial coherence."]
  C11["C11: Aggregated 2D features cannot replace a natively 3D model."]
  A2{{"A2: StarDist-3D must downsample by 4 to fit in GPU memory."}}
  C12["C12: StarDist-3D's downsampling explains its drop at high IoU."]
  C13["C13: The drop is worse for eccentric or non-convex cells."]
  C14["C14: Distance-transform regression avoids discretization issues of standard methods."]
  C15["C15: Distance regression plus morphological-reconstruction seeds and watershed works very "]
  C16["C16: h-maxima seeding resists brightness variation inside cells and avoids false splits."]
  CT2[["CT2: The seeding follows Vincent's h-maxima and watershed methods."]]
  CT3[["CT3: Lux and Matula's reconstruction seeds detect extrema more reliably than thresholds."]]
  C17["C17: Reconstruction seeding is more consistent across datasets than thresholding."]
  E16("E16: A supplementary ablation compares seeding with and without reconstruction.")
  C18["C18: Thresholded seeds allow a fully GPU, end-to-end pipeline."]
  C19["C19: The GPU pipeline fluctuates across datasets, so it is only an auxiliary result."]
  C20["C20: Penumbria needs training data, since postprocessing must be tuned."]
  C21["C21: The xLSTM bottleneck captures global context that removes false positives."]
  C22["C22: U-vixLSTM beats vanilla U-Nets and Segformer3d across datasets."]
  E17("E17: The authors' own (unshown) experiments compared backbones.")
  CT4[["CT4: The U-vixLSTM paper reports the improvement."]]
  C23["C23: U-vixLSTM stays competitive under signal perturbations."]
  CT5[["CT5: Hybrid architectures increasingly beat single-paradigm ones."]]
  CT6[["CT6: CNNs capture texture, sequence models global coherence."]]
  C24["C24: FRN instead of BatchNorm was necessary for 3D."]
  A3{{"A3: BatchNorm needs batch sizes that 3D processing cannot afford."}}
  CT7[["CT7: FRN is stable at small batches and keeps brightness cues (Singh and Krishnan)."]]
  E18("E18: FRN cut false positives, mostly where brightness marks cells (no numbers given).")
  C25["C25: FRN is the optimal normalization over InstanceNorm, BatchNorm and GroupNorm."]
  C26["C26: The ablation shows the Zernike layer corrects aberrations with small consistent gains"]
  E19("E19: Zernike layer gains range from 0.11% (zebrafish) to 1.45% (Parhyale).")
  E20("E20: The Zernike layer steadies fold-to-fold results except on Mouse Skull.")
  C27["C27: The SGG layer fixes the Mouse Skull outlier."]
  E21("E21: Only modes 3, 4, 12 (shift, defocus, spherical) gave the most consistent gains.")
  E22("E22: Adding mode 24 can create ringing artifacts.")
  E23("E23: The two ablations had different baselines; they were done in sequence.")
  C28["C28: First learnable Zernike phase mask used as a modular deep-network block."]
  C29["C29: The Zernike layer standardizes volumes across microscopes."]
  CT8[["CT8: Zernike polynomials are an orthogonal basis on the lens disc; extendable to 3D."]]
  C30["C30: Ablations show the SGG layer keeps large objects coherent."]
  C31["C31: Multi-scale grid alignment plus distillation improves spatial coherence."]
  C32["C32: Cross-scale agreement reduces split errors in large or elongated cells."]
  E24("E24: SGG plus distillation gave +15% on Mouse Skull and no change elsewhere.")
  C33["C33: No table is given for the SGG and distillation result."]
  C34["C34: The strided, dilated scales handle cells larger than the crop, as in Mouse Skull."]
  C35["C35: Injected label hints make the xLSTM's representation spatially coherent."]
  C36["C36: Distillation prevents performance drops on morphologies such as Parhyale."]
  CT9[["CT9: The routing comes from Capsule Networks."]]
  C37["C37: Reflective padding with masked loss improves edges."]
  C38["C38: Dynamic crop sampling improves generalization and separation."]
  E25("E25: Penumbria was trained on an A100 cluster and on an RTX 4090 desktop.")
  C39["C39: It performs as well on a desktop as on a cluster."]
  E26("E26: The zebrafish set is seven labeled cubes, 1,543 neurons.")
  E27("E27: The data statement offers six annotated zebrafish images.")
  E28("E28: Training runs up to 120,000 iterations with early stopping.")
  E5 --> C1
  E6 --> C1
  E7 --> C1
  E9 --> C1
  E10 --> C1
  E14 --> C1
  E3 --> C1
  E4 --> C1
  A1 --> C1
  E1 --> C1
  E2 --> C1
  E13 -.-> C1
  E13 -.-> R6
  E11 --> C1
  E12 --> C4
  CT1 --> C4
  E7 --> C3
  C1 --> R6
  C1 --> R1
  C1 --> C5
  E5 --> C5
  E10 --> C5
  C5 --> R6
  C5 --> R7
  C5 --> R11
  E8 --> C2
  E10 --> C2
  C2 --> C7
  E8 --> C7
  E10 --> C7
  C7 --> C8
  C6 --> C8
  C8 --> R8
  C2 --> R1
  C9 --> R11
  C10 --> C9
  C11 --> C10
  C12 --> C9
  A2 --> C12
  E8 --> C12
  E10 --> C12
  E15 --> C12
  C13 --> C9
  C14 --> R2
  C14 --> R11
  C15 --> R2
  C15 --> R11
  C16 --> C15
  CT2 --> C16
  CT3 --> C15
  C17 --> C15
  E16 --> C17
  C18 --> R2
  C19 --> R2
  C20 --> R1
  C20 --> R10
  C20 -.-> R12
  R11 --> R12
  C21 --> R3
  CT4 --> C21
  CT4 --> C22
  E17 --> C22
  C22 --> R3
  CT5 --> C23
  CT6 --> C23
  C23 --> R3
  A3 --> C24
  CT7 --> C24
  E18 --> C25
  C25 --> C24
  C24 --> R11
  E19 --> C26
  E21 --> C26
  E22 --> E21
  E20 --> C26
  E24 --> C27
  E23 --> C26
  E23 --> C30
  CT8 --> C29
  C29 --> R4
  C26 --> R4
  C26 --> R1
  E24 --> C30
  C34 --> C30
  C33 --> C30
  C30 --> R5
  CT9 --> C32
  C32 --> R5
  C35 --> C31
  C36 --> C31
  C31 --> R5
  E25 --> C39
  C39 --> R10
  E26 --> R9
  E27 --> R9
  linkStyle 13 stroke:#c0392b,stroke-width:2px
  linkStyle 53 stroke:#c0392b,stroke-width:2px
  linkStyle 54 stroke:#c0392b,stroke-width:2px
  linkStyle 55 stroke:#c0392b,stroke-width:2px
  linkStyle 74 stroke:#c0392b,stroke-width:2px
  linkStyle 76 stroke:#c0392b,stroke-width:2px
  linkStyle 77 stroke:#c0392b,stroke-width:2px
  linkStyle 84 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,R12 root
  class C15,C16,C19,C2,C20,C21,C22,C23,C25,C26,C28,C29,C3,C30,C32,C33,C37,C38,C39,C5,C7,C8,CT2,CT4,CT5,CT6,CT8,CT9,E10,E18,E21,E23,E26,E27,E28,E5,E8,R1,R10,R11,R12,R2,R3,R4,R5,R7,R8,R9 flagged
```
