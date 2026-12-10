# Claims used in adjudication

Designs are software tool and method benchmark. Domain is supervised 3D microscopy instance segmentation. Target is eLife Tools and Resources, Reviewed Preprint.

| Claim | Location | Evidence in supplied draft | Stated boundary |
|---|---|---|---|
| C1. Comparative accuracy and consistency | Abstract, Results, Discussion | Shared folds, three runs and four selected datasets, threshold sweep, H/L ratio and quoted margins | Parhyale tie, Platy-CBG mode switch, comparisons to StarDist-3D and Cellpose-SAM |
| C2. Shape-flexible reconstruction from regressed distance maps | Abstract, Design choices, Materials and Methods | EDT labels, h-dome seed selection, watershed and qualitative comparison caption | Watershed hyperparameters selected on validation stacks |
| C3. Optical correction and phase ablation | Design choices, Discussion and Adaptive Optical Preprocessing | Learned phase mask, stated +0.11% to +1.45% score changes and synthetic example caption | Small gains and stability exception on Mouse Skull |
| C4. Spatial agreement and normalization effects | Design choices, Discussion, SGG and Core Architecture | Combined 15% Mouse Skull ablation and near-zero changes elsewhere, qualitative FRN account | SGG was tested with Zernike included and with localized feature distillation |
| C5. Biomedical utility and ease of use | Abstract, Discussion and Training and Inference | Higher-threshold scores, training specifications and named hardware | Training data and morphology tuning required, fully GPU threshold route auxiliary |
| C6. New labeled zebrafish data | Abstract, Data preprocessing and Data availability | Seven annotated volumes and 1,543 labels in the study, six images in the release note | Release scope and locator unresolved |

This map was kept in the coordinator’s folder and was never supplied to either the referees or defender.
