# /// script
# requires-python = ">=3.11"
# dependencies = ["scipy"]
# ///
"""Hand recomputation of the paper's statistics from its printed values (benchmark B1)."""
import math
from scipy import stats

print("== Correlations: p and Fisher-z 95% CI from r and n ==")
for label, r, n, printed in [("test-retest r=0.88", 0.88, 129, "CI 0.83-0.91, p=0.15"),
                             ("test-retest r=0.88 (n=122)", 0.88, 122, ""),
                             ("TECS-E vs TROG-2 r=0.48", 0.48, 129, "CI 0.33-0.60, p=0.17"),
                             ("TECS-E vs TROG-2 r=0.48 (n=131)", 0.48, 131, "")]:
    t = r * math.sqrt((n - 2) / (1 - r * r))
    p = 2 * stats.t.sf(t, n - 2)
    z, se = math.atanh(r), 1 / math.sqrt(n - 3)
    lo, hi = math.tanh(z - 1.96 * se), math.tanh(z + 1.96 * se)
    print(f"{label}: n={n} t={t:.2f} p={p:.3g} CI {lo:.3f}-{hi:.3f}  printed: {printed}")
print("which p gives 0.15 for r=0.88? none for n>=5; r giving p=0.15 at n=129:",
      round(stats.t.isf(0.075, 127) / math.sqrt(127 + stats.t.isf(0.075, 127) ** 2), 3))

print("\n== F tests: p from F and df ==")
for label, f, d1, d2, printed in [("construction", 55.34, 2, 1728, "<0.00001"), ("age", 101.64, 5, 1728, "<=0.000"),
                                  ("SES", 26.71, 1, 1728, "<=0.000"), ("sex", 14.66, 1, 1728, "=0.000"),
                                  ("age x sex", 3.738, 5, 1728, "0.002"), ("sex x SES", 4.0858, 1, 1728, "0.043"),
                                  ("age x SES", 2.0701, 5, 1728, "0.066")]:
    print(f"{label}: F({d1},{d2})={f} p={stats.f.sf(f, d1, d2):.4g} printed {printed}")

print("\n== Error df of the full factorial ANOVA ==")
cells = 3 * 6 * 2 * 2
print("construction(3) x age(6) x sex(2) x SES(2) cells =", cells)
print("observations if each child gives 3 scores = 600*3 =", 1800, "; error df = 1800 - 72 =", 1800 - cells)
print("observations if each child is one row = 600; error df =", 600 - 6 * 2 * 2, "(construction then cannot be a between factor)")
print("=> printed error df 1728 = 1800 - 72: the three construction scores of each child entered as independent rows")

print("\n== Test-retest sample size ==")
bins = [13, 14, 14, 15, 48, 25]
print("Results bins sum =", sum(bins), "; Methods/Table 1 total = 122; TROG-2 sample in Table 1 = 131, Results n = 129")
print("Table 1 test-retest SES: 65+37+20+0 =", 65 + 37 + 20 + 0, " sex 61+61 =", 122)

print("\n== Table 3: family means against the mean of their sentence types ==")
rc = [90.4, 87.7, 82.4]; cc = [83.9, 83.0, 81.5, 67.5]; ad = [82.6, 78.2, 71.8, 70.6]
print("RC", round(sum(rc) / 3, 2), "printed 86.9 | CC", round(sum(cc) / 4, 2), "printed 78.9 | AD", round(sum(ad) / 4, 2), "printed 75.8")
print("total (11 types, equal items)", round(sum(rc + cc + ad) / 11, 2), "printed 80.0")
print("Variance = SD^2 check:")
for sd, var in [(1.49, 2.22), (1.50, 2.24), (3.34, 11.15), (1.18, 1.39), (1.31, 1.71), (1.50, 2.25), (5.10, 26.06), (1.84, 3.40),
                (1.57, 2.45), (1.39, 1.92), (1.57, 2.48), (4.92, 24.21), (1.44, 2.07), (1.61, 2.58), (1.63, 2.66), (1.48, 2.19), (12.13, 147.16)]:
    print(f"  SD {sd}: SD^2={sd*sd:.2f} printed {var} sqrt(var)={math.sqrt(var):.3f}")

print("\n== Table 1: standardisation sample ==")
rows = {"5;0-5;5": [52, 48, 73, 27, 5, 54, 22, 19], "5;6-5;11": [52, 48, 70, 30, 8, 39, 34, 19], "6;0-6;5": [46, 54, 66, 34, 8, 31, 43, 18],
        "6;6-6;11": [56, 44, 55, 45, 12, 25, 56, 7], "7;0-7;11": [42, 58, 68, 32, 12, 36, 42, 10], "8;0-8;11": [55, 45, 81, 19, 17, 46, 29, 8]}
for k, v in rows.items():
    print(k, "sex", v[0] + v[1], "loc", v[2] + v[3], "SES", sum(v[4:]))
tot = [sum(v[i] for v in rows.values()) for i in range(8)]
print("column totals", tot, "printed 303 297 413 187 62 231 226 81")
print("percent", [round(100 * t / 600, 2) for t in tot])
print("disadvantaged 81/600 =", round(81 / 6, 2), "% vs the census target 11.6% stated in Methods; male 297/600 =", 49.5, "vs 49.66")
print("disadvantaged per bin:", [v[7] for v in rows.values()], "-> 19% at 5;0 to 7-8% at 6;6+ : SES confounded with age bin")
print("TROG sample: 16+73+15+27 =", 16 + 73 + 15 + 27, "; 70+61 =", 131)

print("\n== Bland-Altman ==")
print("mean diff -1.7, LoA -11.5 to 8.2 -> implied SD of differences", round((8.2 - (-11.5)) / (2 * 1.96), 2),
      "; centre of LoA", round((8.2 + -11.5) / 2, 2), "(printed mean -1.7)")
sd = (8.2 + 11.5) / 3.92
se = sd / math.sqrt(129)
print("paired t for mean diff -1.7 with n=129:", round(-1.7 / se, 2), "p =", f"{2*stats.t.sf(1.7/se,128):.2g}", "(Discussion calls it non-significant)")
se122 = sd / math.sqrt(122)
print("with n=122:", round(-1.7 / se122, 2), "p =", f"{2*stats.t.sf(1.7/se122,121):.2g}")
