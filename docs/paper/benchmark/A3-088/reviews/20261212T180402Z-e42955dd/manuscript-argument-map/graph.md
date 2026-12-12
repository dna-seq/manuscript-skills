```mermaid
flowchart BT
  R1["R1: Penumbria advances 3D cell segmentation in biomedical images."]
  B1["B1: Measuring cell structure in 3D helps explain tissue organization, disease progression "]
  B2["B2: Effective 2D tools exist, but varied shapes, weak signals and scarce labels still make"]
  T1[["T1: The cited work describes how changes in imaging modality hinder reuse of pretrained mo"]]
  R2["R2: Penumbria achieves leading accuracy across cell shapes and imaging conditions."]
  R3["R3: Penumbria treats the distance to the cell boundary as the value to predict."]
  R4["R4: Distance predictions let Penumbria recover individual cells without assuming a particu"]
  R5["R5: The approach allows the whole inference pipeline to run on a GPU."]
  R6["R6: U-Net, xLSTM and patch embeddings extract features at several scales, capture distant "]
  R7["R7: Penumbria adds a Global Zernike Phase Layer and a Scaled Geocaps Layer."]
  R8["R8: The Zernike layer learns to adjust phase in the frequency domain to correct defocus an"]
  R9["R9: Scaled Geocaps compares features at fixed grid points and requires agreement across sc"]
  R10["R10: Penumbria beats Cellpose-SAM on all four datasets and beats StarDist-3D on three, tyi"]
  R11["R11: Penumbria’s largest gain in mean average precision over the runner-up is 38%."]
  R12["R12: Accurate boundaries help researchers measure membrane dynamics or protein localizatio"]
  R13["R13: The authors release confocal images with 1,543 manually labeled zebrafish neurons."]
  R14["R14: The zebrafish dataset spans seven volumes."]
  R15["R15: Training Penumbria on the zebrafish images is quick and easy."]
  R16["R16: The authors find a clear advantage on complex volumes for native 3D processing with f"]
  R17["R17: Penumbria works well for a range of 3D segmentation tasks in dense samples."]
  R18["R18: Penumbria is especially useful in biomedicine when training data are available and ac"]
  C1["C1: The datasets vary in imaging method, cell type and density. They include irregular sha"]
  C2["C2: Image artifacts and background patterns can resemble cells and reveal differences betw"]
  E1("E1: The authors compare the methods on four datasets with different segmentation challenge")
  T2[["T2: The cited study supplied the Platynereis and Mouse Skull nuclei images."]]
  T3[["T3: The cited study supplied the Parhyale nuclei data."]]
  E2("E2: The authors count 1,543 zebrafish neurons in their confocal data.")
  E3("E3: The authors used seven labeled zebrafish image cubes.")
  E4("E4: The data availability statement lists six annotated confocal images of zebrafish neuro")
  E5("E5: The zebrafish images have weak signals and closely packed neurons.")
  E6("E6: Each algorithm used the same folds in three runs per dataset.")
  E7("E7: The three runs for each method use different folds of each dataset.")
  K12>"K12: Penumbria was trained from scratch for the comparisons."]
  C3["C3: Penumbria scores above both other methods on most benchmarks."]
  C4["C4: Penumbria retains more of its performance as the overlap threshold rises."]
  E8("E8: Penumbria has the higher ratio of scores at high versus low overlap thresholds.")
  A1{{"A1: The paper treats a higher ratio of scores at strict and loose overlap thresholds as a "}}
  E9("E9: On Mouse Skull, Penumbria averages 0.732, beating Cellpose-SAM by 38.1%.")
  E10("E10: StarDist-3D averages 0.256 on Mouse Skull.")
  E11("E11: Penumbria loses little accuracy between overlap thresholds of 0.1 and 0.6 on Mouse Sk")
  C5["C5: Penumbria and StarDist-3D tie on average on Parhyale but perform differently as the ov"]
  E12("E12: Both methods average 0.443 on Parhyale.")
  E13("E13: StarDist-3D leads at low overlap on Parhyale, while Penumbria holds up at high overla")
  E14("E14: Cellpose averages 0.324 on Parhyale.")
  C6["C6: To the authors’ knowledge Penumbria is the first method to match StarDist-3D on Parhya"]
  K1>"K1: The regular nuclei in Parhyale fit the star-convex shape that StarDist-3D assumes."]
  E15("E15: Penumbria and StarDist-3D follow similar trends at low overlap on Platy-CBG.")
  E16("E16: Penumbria’s higher scores at strict overlap give it a 9.5% average lead on Platy-CBG.")
  C7["C7: The authors suspect that the texture error on Platy-CBG is specific to the SAM release"]
  E17("E17: After fine-tuning, Cellpose-SAM repeatedly mistook background texture for cells on Pl")
  E18("E18: The authors reproduced the texture error on several machines.")
  T4[["T4: An earlier Cellpose version avoided this error in the cited Platy-CBG benchmark."]]
  K2>"K2: The reported Platy-CBG comparison uses Cellpose-SAM without fine-tuning."]
  E19("E19: On zebrafish neurons Penumbria averages 22% above Cellpose.")
  E20("E20: On zebrafish, Cellpose leads StarDist-3D at low overlap and trails it at high overlap")
  C8["C8: Penumbria beats Cellpose-SAM and matches or beats StarDist-3D. Its gains range from 9%"]
  C9["C9: Penumbria detects cells well when only loose overlap is required."]
  E21("E21: Penumbria scores highly at low overlap thresholds.")
  C10["C10: Penumbria retains higher accuracy at overlap thresholds of 0.6 and above."]
  A2{{"A2: A detection must match the cell boundary closely to pass a strict overlap threshold."}}
  C11["C11: Good detection and precise outlines make the tool useful for counting cells and study"]
  A3{{"A3: Membrane and protein measurements depend on the exact shape of the cell boundary."}}
  K3>"K3: Tuning the morphological postprocessing requires training data."]
  C12["C12: Predicting scaled distances avoids many of the problems of assigning discrete labels."]
  C13["C13: Continuous regression gives the network a smooth target and lets regions grow along c"]
  T5[["T5: The authors draw on prior work combining heatmap prediction with seeded watershed segm"]]
  T6[["T6: Scherr and colleagues use distances within each cell to represent its shape and a seco"]]
  A4{{"A4: The authors treat local peaks as cell centers from which regions can grow."}}
  C14["C14: Selecting connected peaks helps prevent brightness changes within a cell from causing"]
  T7[["T7: The authors use earlier work on finding seeds by morphological reconstruction before w"]]
  T8[["T8: In the account of Lux and Matula’s method, connectivity helps distinguish peaks more r"]]
  C15["C15: Morphological reconstruction gives steadier performance across datasets than simple t"]
  E22("E22: The authors report a supplementary comparison of the two ways of finding seeds.")
  C16["C16: Using a simple cutoff for seeds allows the entire inference pipeline to run on a GPU."]
  A5{{"A5: The rainfall watershed computation can run in parallel."}}
  K4>"K4: The GPU version is secondary because its thresholded seeds give slightly more variable"]
  C17["C17: The authors present Zernike and Scaled Grid Geocaps as two innovations and the normal"]
  C18["C18: Convolutions produce patch embeddings at different scales and VisionLSTM uses wider c"]
  T9[["T9: The cited study reports competitive results for U-vixLSTM under varied signal disturba"]]
  T10[["T10: The cited architectures combine recurrent sequence modeling with U-Net features at se"]]
  T11[["T11: Prior work links convolutions to texture and sequence models to overall coherence."]]
  T12[["T12: The authors cite other hybrid models as examples of gains from combining architecture"]]
  C19["C19: VisionLSTM segmentation consistently outperforms plain U-Net and Segformer3d."]
  T13[["T13: The authors cite the original VisionLSTM study for improvements over U-Net and Segfor"]]
  E23("E23: The authors also report improvements over U-Net and Segformer3d in their own experime")
  K5>"K5: The backbone requires isotropic volumes with dimensions divisible by 32."]
  C20["C20: Resampling the image, usually along the depth axis, can meet the size restriction."]
  C21["C21: The authors found it necessary to replace BatchNorm with FRN for 3D training."]
  C22["C22: Compared with BatchNorm, FRN keeps brightness cues while adjusting feature scales and"]
  T14[["T14: The authors cite FRN’s small-batch stability and retention of brightness information "]]
  T15[["T15: The authors contrast FRN with InstanceNorm on intensity, BatchNorm on stability and G"]]
  A6{{"A6: Stable BatchNorm estimates need batches larger than the authors consider feasible for "}}
  E24("E24: The authors report fewer false positives with FRN, especially when brightness indicat")
  C23["C23: Adjusting phase in the frequency domain corrects tilt or defocus before segmentation."]
  T16[["T16: The cited work describes how Zernike polynomials can represent variation over the len"]]
  T17[["T17: The cited extension allows the polynomials to describe a volume."]]
  E25("E25: The paper illustrates how individual and combined coefficients change a synthetic cel")
  K6>"K6: The synthetic example illustrates the correction in only two dimensions."]
  C24["C24: The authors know of no earlier deep imaging pipeline with a learnable Zernike mask as"]
  C25["C25: The Zernike ablation shows small but consistent accuracy gains under different imagin"]
  E26("E26: The gains from adding the phase layer range from 0.11% on zebrafish to 1.45% on Parhy")
  E27("E27: Scores usually varied less between folds with the phase layer.")
  K7>"K7: Mouse Skull was the exception to the increased stability across folds."]
  C26["C26: Learning only modes 3, 4 and 12 gave the most consistent improvement in segmentation."]
  A7{{"A7: The chosen low-order modes represent recurring distortions such as defocus and spheric"}}
  K8>"K8: Including a higher-order mode such as mode 24 can create background rings."]
  K9>"K9: The Zernike test uses plain U-vixLSTM as its baseline. The SGG test starts with Zernik"]
  C27["C27: SGG applies capsule routing to the same location at different scales in place of part"]
  T18[["T18: Capsule Networks supply the mechanism for routing information by agreement."]]
  C28["C28: A cell’s shape label provides a spatial pattern that helps organize the xLSTM feature"]
  T19[["T19: The authors relate cell-specific hints to earlier work on teacher-student feature dis"]]
  C29["C29: Agreement across scales helps prevent large or elongated cells from splitting into mu"]
  C30["C30: The authors find that SGG helps preserve the shape of objects larger than the network"]
  A8{{"A8: A cell larger than a crop, as in Mouse Skull, needs wider spatial context to keep its "}}
  E28("E28: Adding SGG with local shape hints improved Mouse Skull performance by 15%.")
  E29("E29: On the other three datasets the change was within the 0.5% noise margin.")
  K10>"K10: The paper gives no formal table for the SGG tuning results."]
  K11>"K11: For shapes such as those in Parhyale, the authors add local shape hints to guard agai"]
  C31["C31: The authors link differences in performance to the design of each model."]
  T20[["T20: The original Cellpose approach recovers shapes by following a predicted flow field."]]
  T21[["T21: Cellpose-SAM draws on large-scale pretraining."]]
  C32["C32: Poor alignment of Cellpose’s 2D predictions through the depth of a volume limits 3D s"]
  A9{{"A9: The authors consider a native 3D transformer too costly because sequence length grows "}}
  T22[["T22: StarDist-3D uses distances along rays to describe each cell as a star-convex polyhedr"]]
  A10{{"A10: The authors say predicting 97 values per voxel requires fourfold downsampling to fit "}}
  C33["C33: The authors attribute the decline in StarDist-3D scores at strict overlap to lost res"]
  C34["C34: StarDist-3D loses more accuracy on irregular or nonconvex cells because they violate "]
  R2 --> R1
  R18 --> R1
  T1 --> B2
  R10 --> R2
  R11 --> R2
  C1 --> R2
  K5 --> R2
  C13 --> R3
  R3 --> R4
  C13 --> R4
  T5 --> R4
  A4 --> R4
  C14 --> R4
  C16 --> R5
  K4 -.-> R5
  C18 --> R6
  T9 --> R6
  T10 --> R6
  C17 --> R7
  C23 --> R8
  C27 --> R9
  C8 --> R10
  E9 --> R11
  E10 --> R11
  K12 -.-> R11
  C11 --> R12
  A3 --> R12
  E2 --> R13
  E4 --> R13
  E3 --> R14
  R4 --> R16
  R10 --> R16
  C15 --> R16
  C31 --> R16
  R16 --> R17
  E5 --> R17
  E19 --> R17
  C11 --> R17
  K3 -.-> R17
  R12 --> R18
  R17 --> R18
  K3 -.-> R18
  C2 --> C1
  E1 --> C1
  T2 --> C1
  T3 --> C1
  E5 --> C1
  E17 --> C2
  E6 --> C3
  E7 --> C3
  E9 --> C3
  E10 --> C3
  E16 --> C3
  E19 --> C3
  K2 -.-> C3
  E8 --> C4
  A1 --> C4
  E11 --> C4
  E12 --> C5
  E13 --> C5
  K1 -.-> C5
  C5 --> C6
  E17 --> C7
  E18 --> C7
  T4 --> C7
  C3 --> C8
  C5 --> C8
  E14 --> C8
  E21 --> C9
  C4 --> C10
  E13 --> C10
  E15 --> C10
  E16 --> C10
  C9 --> C11
  C10 --> C11
  A2 --> C11
  C13 --> C12
  T6 --> C13
  T7 --> C14
  T8 --> C14
  E22 --> C15
  A5 --> C16
  C24 --> C17
  C27 --> C17
  T11 --> C18
  T12 --> C19
  T13 --> C19
  E23 --> C19
  C22 --> C21
  A6 --> C21
  E24 --> C21
  T14 --> C22
  T15 --> C22
  T16 --> C23
  T17 --> C23
  E25 --> C23
  C25 --> C23
  K6 -.-> C23
  E27 --> C25
  C26 --> C25
  K7 --> C25
  K9 -.-> C25
  E26 --> C26
  A7 --> C26
  K8 -.-> C26
  T18 --> C27
  T19 --> C28
  R9 --> C29
  C28 --> C29
  K11 -.-> C29
  C29 --> C30
  A8 --> C30
  E28 --> C30
  E29 --> C30
  K10 --> C30
  K9 -.-> C30
  C7 --> C31
  E20 --> C31
  C8 --> C31
  C12 --> C31
  C19 --> C31
  C21 --> C31
  C25 --> C31
  C30 --> C31
  C32 --> C31
  C33 --> C31
  C34 --> C31
  T20 --> C32
  T21 --> C32
  A9 --> C32
  E13 --> C33
  E16 --> C33
  A2 --> C33
  A10 --> C33
  T22 --> C34
  C33 --> C34
  K1 -.-> C34
  linkStyle 6 stroke:#c0392b,stroke-width:2px
  linkStyle 100 stroke:#c0392b,stroke-width:2px
  linkStyle 114 stroke:#c0392b,stroke-width:2px
  classDef claim fill:#eef4fb,stroke:#2c6db5
  class R1,B1,B2,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,R12,R13,R14,R15,R16,R17,R18,C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18,C19,C20,C21,C22,C23,C24,C25,C26,C27,C28,C29,C30,C31,C32,C33,C34 claim
  classDef evidence fill:#eef8ef,stroke:#2e8540
  class E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11,E12,E13,E14,E15,E16,E17,E18,E19,E20,E21,E22,E23,E24,E25,E26,E27,E28,E29 evidence
  classDef citation fill:#f4f0fa,stroke:#6b4fa3
  class T1,T2,T3,T4,T5,T6,T7,T8,T9,T10,T11,T12,T13,T14,T15,T16,T17,T18,T19,T20,T21,T22 citation
  classDef assumption fill:#fdf6e3,stroke:#b7791f
  class A1,A2,A3,A4,A5,A6,A7,A8,A9,A10 assumption
  classDef caveat fill:#fbefe9,stroke:#c0622d
  class K12,K1,K2,K3,K4,K5,K6,K7,K8,K9,K10,K11 caveat
  classDef root stroke-width:4px
  classDef flagged stroke:#c0392b,stroke-width:2px,stroke-dasharray:5 3
  class R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,R12,R13,R14,R15,R16,R17,R18 root
  class A4,A5,A9,C11,C12,C13,C14,C16,C18,C22,C24,C25,C27,C28,C29,C30,C32,C33,C34,C6,C8,C9,E11,E13,E15,E16,E17,E18,E21,E22,E23,E24,E26,E27,E3,E4,E8,K10,R10,R12,R14,R15,R3,R4,R5,R6,R7,R9,T10,T11,T14,T15,T18,T19,T20,T21,T5,T6,T7,T8,T9 flagged
```
