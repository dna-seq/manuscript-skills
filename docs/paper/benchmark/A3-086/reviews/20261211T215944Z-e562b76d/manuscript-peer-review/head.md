# Simulated review of Penumbria for eLife Tools and Resources

The methods referee, critical reader and microscopy practitioner each recommend **major revision**. The most useful first step is to reconstruct the comparison from existing runs. New measurements would be needed to keep claims about physical correction and downstream biological accuracy if the authors have no direct tests.

The panel used the requested article type and the plugin’s eLife entry, consulted 11 December 2026 (recorded author guidance at https://reviewer.elifesciences.org/author-guide/journal-policies). Because the entry lacked a reviewer form, the panel used its own four choices for advice to the authors. No editorial decision is predicted. The recorded abstract length is advisory, and I could verify no binding desk barrier.

The methods referee also considered software reproducibility because the contribution depends on a trained pipeline. Three fresh Codex sessions read the manuscript, then a fourth tested each anonymized concern against it. I reused the integrity, citation and reporting checks of 11 December. A five-referee panel could add a figure specialist and a reader arguing for publication once the missing materials are available.

## Part 1 — Referee reports

### Referee 1 — Experimental design and statistics

**Major revision.** I need a reconstructable benchmark with identified data, comparable tuning and paired results to judge the advantage. The defence located the shared folds and validation search, narrowing my concern to assignments, selection and comparative budgets.

The authors combine distance prediction with watershed segmentation, a recurrent backbone and two additional modules. I find the Parhyale comparison particularly useful. Results says “StarDist-3D leads at lower IoU thresholds while Penumbria maintains performance at stricter overlap requirements”, a distinction an average hides.

**Major concerns**

1. Results says “The baseline methods were trained with their recommended settings” and later “We therefore report Cellpose-SAM zero-shot performance.” I understand the reason for switching on Platy-CBG. I need to know which data drove that decision and how the competitors were tuned. Methods refers to “a confidence threshold c” without defining the cell statistic or search objective (EV-1, EV-2, EV-16).
2. Training gives “different folds for each dataset”. Show me the specimens behind each one and how the seven cubes map to “6 annotated images” in Data availability. Without that information I cannot judge independence or reproduce the dataset (EV-3, EV-4).
3. In Evaluation, “the number of true positives” depends on how conflicting overlaps are assigned. Figure 2 gives “one standard deviation across images”, which leaves paired uncertainty open. I would like to see the absolute values underlying the lead and the smallest ablation gain (EV-5, EV-6, EV-11).
4. The Abstract’s “state-of-the-art accuracy” extends past two alternatives. The reported “strong boundary accuracy” also leaves membrane measurements untested. Scope both claims to the comparison unless direct evidence is available (EV-7, EV-20).
5. Discussion describes “a learnable correction for optical aberrations”. Specify how the spectrum becomes real input and how correction was assessed. Scaled Grid GeoCaps reports a gain “in combination with this regularization”, which cannot isolate routing (EV-10, EV-12, EV-17).

**Minor concerns**

Table 2’s “higher -> better” needs absolute scores beside the retention ratio. Core Architecture invokes “our own experiments” and says “FRN significantly reduces false positives”. I could not find matched backbone or normalization comparisons. The Discussion’s “This loss of resolution explains” and Results’ “appears connected to the SAM-based release” require controlled contrasts for causal interpretation (EV-8, EV-9, EV-13, EV-14, EV-15).

**Questions.** Which revision corresponds to “Code is available” in Code availability? How much time and intervention does “easily and quickly trained” in the Abstract entail (EV-18, EV-19)?

### Referee 2 — Claims and competing explanations

**Major revision.** The comparison needs auditable partitions, settings and paired results. The defence correctly identified “training entirely from scratch” in the Introduction and a rounded gain. My remaining objection concerns how far the authors extend that comparison.

I see a useful combination of regression, seeded reconstruction and learned features. The authors distinguish inherited ideas from their proposed adaptation in Design choices, and Results candidly reports “We replicated this failure on multiple machines.”

**Major concerns**

1. Results’ “recommended settings” and Training’s “3 times on different folds” leave the selection history unclear. Which data informed the modules and the Platy choice? Table 2’s “average percentage difference” also needs a denominator and order of averaging (SK-1, SK-2, SK-3).
2. The Abstract claims “state-of-the-art accuracy” and “seven volumes”. Two comparators support a limited ranking, and Data availability’s “6 annotated images” leaves the release population ambiguous (SK-4, SK-5).
3. Discussion’s “learnable correction for optical aberrations” could reflect spectral regularization. Adaptive Optical Preprocessing specifies a “learned phase mask” without defining conjugate symmetry or real conversion. Those choices can change the resulting filter (SK-6, SK-7).
4. Scaled Grid GeoCaps reports a “15% performance increase” for a combination. I could not identify a fixed-hint control or split counts by size. The Abstract’s “membrane dynamics or protein localization” would require evidence about those endpoints (SK-8, SK-9).

**Minor concerns**

The Discussion’s “lack of axial coherence” and Core Architecture’s “optimal normalization choice” go beyond the contrasts shown. Results’ “first method to match StarDist-3D” and Methods’ “first instance of using a learnable Zernike phase mask” need a defined comparison history (SK-10, SK-11, SK-12, SK-13).

**Question.** How long did the zebrafish training and tuning take, given the Abstract’s “easily and quickly trained” (SK-15)?

### Referee 3 — Microscopy practice

**Major revision.** A laboratory needs a consistent account of the released volumes and independent samples. The defence clarified that the large-object result includes regularization, leaving the contribution of routing open.

I would consider the method for labelled volumes. I appreciate the practical attention to “Euclidean-distance-weighted feathering” in Training and Inference and the threshold crossover in Results. The reported Mouse Skull gain makes the precise configuration particularly important.

**Major concerns**

1. Discussion names “membrane dynamics and protein localization”. A nuclear label can be accurate while the membrane remains misplaced. Design choices says the layer “corrects optical aberrations”, yet the phase operation alone does not demonstrate restored image information. Show direct measurements or narrow both claims (FP-1, FP-2).
2. Training reports “different folds” and Data availability lists “6 annotated images”. How many fish and acquisitions produced the seven cubes? Adjacent regions from one volume would give a different test from new specimens (FP-6, FP-7).
3. The Abstract’s “state-of-the-art accuracy” leaves out closely related approaches such as EmbedSeg, already cited in Evaluation. Scaled Grid GeoCaps claims “effectively reducing split errors” without split counts. A tile cannot directly supply context beyond its input (FP-8, FP-9).
4. Results gives “recommended settings” and Evaluation counts “true positives”. I need the anisotropy handling, validation choices and matching rule to interpret those scores (FP-5, FP-10).

**Minor concerns**

Discussion’s “downsampling the image by a factor of 4” needs to distinguish an input change from a coarser prediction grid. A failure replicated “on multiple machines” in Results still leaves software and training differences open (FP-3, FP-4).

**Question.** Which spacing, grid and ray settings were actually used on Mouse Skull?
