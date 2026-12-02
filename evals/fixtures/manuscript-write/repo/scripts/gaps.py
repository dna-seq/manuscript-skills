"""Writes results/blood/gaps.csv and results/cortex/gaps.csv: how much less essential promoters drift with age."""
for tissue in ("blood", "cortex"):
    out = f"results/{tissue}/gaps.csv"
