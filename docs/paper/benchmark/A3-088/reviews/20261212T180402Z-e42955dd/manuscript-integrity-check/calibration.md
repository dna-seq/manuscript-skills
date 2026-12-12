# Evidence and scope

| Claim and location | Type and wording | Support offered and limit |
|---|---|---|
| Advanced 3D tool (title), superiority (Abstract, Results 49–55) | Comparative effect, strong generalization | Four selected datasets and two baseline families. Supports reported comparisons for tested modes. Cannot establish superiority across the field or transfer. |
| Boundary fidelity and applications (Abstract, Discussion 69–75) | Practical benefit, plain assertion | High overlap suggests retention of instances, with no measurement of local boundary distance or downstream error. |
| Learned optical correction (Design choices 29, Discussion 61) | Demonstrated mechanism | Ablation gives an indication of segmentation effects. No optical calibration. Higher modes can cause ringing (63), an explicit cost. Mouse Skull stability exception (113) retained. |
| Agreement and split protection (31, 65, 119–123) | Necessary condition and causal effect | Combined change with hints and phase layer gives a descriptive comparison. No split measure or control isolating routing. Hints described as training-only. |
| Normalization and competitor limitations (67, 71–73, 127) | Necessity and causal attribution | Statements on false positives and resolution lack controlled comparisons. SAM failure and varying overlap profiles do not establish the mechanisms. Star-convex need not mean convex. |
| Fully accelerated alternative (Abstract, 91) | Possibility | Supported as a design option. Different seed extraction changes accuracy, extent not checkable here. |
| Training ease and dataset release (Abstract, 95, 141) | General practical value and availability | Hardware and run limits only, release contents uncertain. Labels needed for tuning (69). Cubic inputs divisible by 32 impose resampling or padding costs (95, 127). |
| Two firsts (53, 103) | Priority | No documented search, see reference review. |
| Architecture summary and training recipe | Description | Plausible design descriptions, no code confirmation. AI use concerns language and implementation. Nothing in that disclosure identifies an AI-designed scientific study. |

## Other numerical checks

Four named datasets and three runs imply 12 algorithm–dataset runs per method if complete. The separate zero-shot comparison cannot be counted from this text. Only aggregate values appear. Ratios of high to low sums omit 0.5 by definition. No table cells, whole-number means, test statistics, timed stages or run-level values permit the other arithmetic checks. The architecture requires multiples of 32 and 128/32 = 4, 64/32 = 2. Equality of rounded 0.443 values supports a reported tie, not an equivalence test. Against the 0.324 Cellpose score the gap is 0.119, not the lead over the runner-up. The 15% component change and 38.1% between-method lead have different denominators. No contradiction follows from those numbers alone.
