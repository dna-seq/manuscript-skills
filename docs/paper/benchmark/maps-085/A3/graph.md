```mermaid
flowchart BT
  C0["C0: 3D segmentation is held back by varied shapes, low SNR and little labelled data."]
  C1["C1: Penumbria is state of the art across cell types and imaging conditions."]
  C2["C2: Beats Cellpose-SAM on four datasets, StarDist-3D on three and ties on one."]
  C3["C3: The largest gain over the runner-up is 38 % MaP."]
  C4["C4: Boundary accuracy makes it fit for membrane and protein-localisation analyses."]
  C5["C5: A new labelled zebrafish dataset of seven volumes is released."]
  C5b["C5b: Penumbria trains easily and fast on that dataset."]
  C6["C6: The Zernike layer corrects optical aberrations."]
  C7["C7: The U-Net/xLSTM backbone gives multi-scale and long-range context."]
  C8["C8: Distance regression needs no shape prior and runs end to end on GPU."]
  C10["C10: The SGG layer makes detections confident only when scales agree."]
  C9["C9: A native-3D, prior-light approach has a clear advantage on complex volumes."]
  C11["C11: It is a versatile tool for dense samples."]
  I1[["I1: Pretraining transfers poorly across microscopy modalities (ref 5)."]]
  I2["I2: 2D features aggregated in 3D are worse than native 3D."]
  I3["I3: Introduction restates the benchmark result."]
  R1["R1: h-maxima seeding is robust to brightness variation inside cells."]
  CT1[["CT1: Seeded watershed after Vincent (refs 26, 27)."]]
  R2["R2: U-vixLSTM stays competitive under signal perturbations."]
  CT2[["CT2: Hybrid architectures outperform single-paradigm ones (refs 32, 33)."]]
  R3["R3: Two new layers and one modification are introduced."]
  R4["R4: BatchNorm needs batches too large for 3D, hence FRN."]
  R5["R5: The four datasets span modalities, cell types and densities."]
  E1("E1: Table 1 lists organisms, modalities and challenges.")
  E2("E2: Same folds, three runs per method and dataset.")
  R6["R6: Penumbria scores higher than both baselines on most datasets."]
  R7["R7: Penumbria keeps its accuracy better at strict IoU."]
  E3("E3: Table 2 gives MaP, percentage lead and H/L per method and dataset.")
  E3b("E3b: Figure 2: MaP over IoU thresholds for all methods.")
  E4("E4: Mouse Skull: 0.732 MaP, 38.1 % over Cellpose-SAM.")
  E5("E5: Mouse Skull: StarDist-3D 0.256.")
  E6("E6: Parhyale: tie with StarDist-3D at 0.443.")
  E7("E7: Parhyale: StarDist-3D ahead at low IoU, Penumbria at high IoU.")
  R8["R8: First method to match StarDist-3D on Parhyale."]
  E8("E8: Parhyale: Cellpose 0.324.")
  E9("E9: Platy: 9.5 % over StarDist-3D, from strict IoU.")
  K1>"K1: Fine-tuned Cellpose-SAM failed on Platy."]
  K2>"K2: On Platy the Cellpose-SAM comparison is against zero-shot, not a trained model."]
  E10("E10: The fine-tuning failure was replicated.")
  K3>"K3: An earlier Cellpose trained fine on Platy in ref 12."]
  E11("E11: Zebrafish: 22 % over Cellpose.")
  E12("E12: Zebrafish: Cellpose ahead of StarDist-3D at low IoU, behind at high.")
  E13("E13: Baselines used recommended settings.")
  D1["D1: The xLSTM bottleneck removes false positives through global context."]
  CT3[["CT3: Ref 28 for the xLSTM bottleneck."]]
  D2["D2: The Zernike layer corrects optical aberrations, shown by ablation."]
  D3["D3: Gains come with moments 3, 4 and 12 only."]
  D4["D4: SGG keeps large cells coherent."]
  D5["D5: FRN was needed for 3D training."]
  CT4[["CT4: Ref 38 for FRN's properties."]]
  D6["D6: Discussion restates the benchmark result."]
  D7["D7: Penumbria detects cells well at low IoU."]
  D8["D8: Penumbria keeps higher accuracy at strict IoU."]
  D9["D9: So it suits counting and boundary-critical analyses."]
  K4>"K4: It needs training data to tune postprocessing."]
  D10["D10: The differences come from the methods' architectures."]
  D11["D11: Cellpose's 2D-to-3D integration lacks axial coherence."]
  A1{{"A1: StarDist-3D must downsample fourfold."}}
  D12["D12: Downsampling explains StarDist-3D's drop at high IoU."]
  K5>"K5: Scope limited to settings with training data."]
  M1("M1: Own experiments said to confirm U-vixLSTM beats Unet and Segformer3d; not shown.")
  M2("M2: FRN said to reduce false positives; not shown.")
  M3("M3: Zernike ablation: +0.11 % to +1.45 % MaP.")
  K6>"K6: No stabilisation on Mouse Skull."]
  K7>"K7: Ablations were sequential, not on one shared base."]
  M4("M4: Moments 3, 4, 12 work best; comparison not shown.")
  M5("M5: Moment 24 adds ringing; not shown.")
  M6["M6: First learnable Zernike phase mask as a block."]
  M7["M7: SGG reduces split errors in large or elongated cells."]
  M8("M8: SGG with distillation: +15 % on Mouse Skull, others within 0.5 %.")
  K8>"K8: No table for the SGG ablation."]
  M9("M9: Seeding ablation in the supplement.")
  K9>"K9: The end-to-end GPU pipeline is the weaker, auxiliary one."]
  M10("M10: Seven labelled cubes, 1,543 neurons.")
  M11("M11: Data statement gives six images.")
  I1 --> C0
  E3 --> R6
  E3b --> R6
  E2 --> R6
  E13 --> R6
  E4 --> R6
  E5 --> R6
  E6 --> R6
  E8 --> R6
  E9 --> R6
  E11 --> R6
  E3 --> R7
  E7 --> R7
  E9 --> R7
  E6 --> R8
  R6 --> C2
  R8 --> C2
  R6 --> I3
  R6 --> D6
  E4 --> C3
  E3 --> C3
  R5 --> C1
  E1 --> R5
  C2 --> C1
  K1 --> C2
  K2 --> C2
  K3 --> C2
  K4 -.-> C1
  K5 -.-> C9
  K4 -.-> C9
  R7 --> D8
  D8 --> D9
  D7 --> D9
  E3b --> D7
  E7 --> D7
  E12 --> D7
  D9 --> C4
  D9 --> C11
  D10 --> C9
  D6 --> C9
  D6 --> D10
  D11 --> D10
  D12 --> D10
  A1 --> D12
  E7 --> D12
  E12 --> D12
  I2 --> D11
  D11 --> C9
  R2 --> C7
  CT2 --> R2
  M1 --> R2
  D1 --> C7
  CT3 --> D1
  M1 --> D1
  D2 --> C6
  M3 --> D2
  K6 --> D2
  K7 -.-> D2
  K7 -.-> D4
  D3 -.-> D2
  M4 --> D3
  M5 --> D3
  M6 --> R3
  D4 --> C10
  M7 --> D4
  M8 --> D4
  K8 --> D4
  D5 --> R3
  R4 --> D5
  CT4 --> D5
  M2 --> D5
  R3 --> C1
  R1 --> C8
  CT1 --> R1
  M9 --> C8
  K9 --> C8
  M10 --> C5
  M11 --> C5
  E11 --> C5b
  linkStyle 24 stroke:#c0392b,stroke-width:2px
  linkStyle 25 stroke:#c0392b,stroke-width:2px
  linkStyle 26 stroke:#c0392b,stroke-width:2px
  linkStyle 34 stroke:#c0392b,stroke-width:2px
  linkStyle 35 stroke:#c0392b,stroke-width:2px
  linkStyle 56 stroke:#c0392b,stroke-width:2px
  linkStyle 66 stroke:#c0392b,stroke-width:2px
  linkStyle 75 stroke:#c0392b,stroke-width:2px
  classDef root stroke-width:3px
  classDef flagged stroke:#d35400,stroke-dasharray:4 2
  class C0,C1,C2,C3,C4,C5,C5b,C6,C7,C8,C10,C9,C11 root
  class C0,C11,C2,C4,C5,CT1,D11,D12,D4,D5,D7,D9,E10,E12,E7,I2,K3,K8,M1,M10,M11,M2,M4,M5,M6,M7,R1,R3,R4,R8 flagged
```
