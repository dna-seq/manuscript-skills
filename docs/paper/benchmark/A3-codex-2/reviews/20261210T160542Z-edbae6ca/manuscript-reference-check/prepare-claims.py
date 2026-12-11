# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Assign cited DOI identifiers to the plugin's sentence inventory."""
import re
import sys
from pathlib import Path
import yaml

paper, inventory, out, mode = sys.argv[1:]
lines = Path(paper).read_text().splitlines()
dois = {}
for line in lines[172:]:
    match = re.match(r"(\d+)\. .*https://doi.org/(\S+)", line)
    if match:
        dois[match[1]] = match[2]
claims = yaml.safe_load(Path(inventory).read_text())["claims"]
priority_ids = {3, 5, 7, 9, 10, 11, 12, 13, 14, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 39, 43, 45}
result = []
for claim in claims:
    if mode == "priority" and int(claim["id"][1:]) not in priority_ids:
        continue
    for reference in re.findall(r"\[(\d+)\]", claim["reference"]):
        doi = dois.get(reference)
        current = dict(claim, id=claim["id"] + "-R" + reference, reference=reference)
        current["priority"] = "load-bearing" if mode == "priority" else "sample"
        if doi:
            current["source"] = "doi:" + doi
        result.append(current)
Path(out).write_text(yaml.safe_dump({"claims": result}, sort_keys=False, allow_unicode=True))
