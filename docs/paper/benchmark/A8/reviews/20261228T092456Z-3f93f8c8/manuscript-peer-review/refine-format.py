# /// script
# dependencies = ["pyyaml"]
# ///
from pathlib import Path
import re, yaml, json
w=Path(__file__).parent
p=Path('paper.md').read_text()
a=(w/'open-draft.md').read_text()
missing=[s for s in re.findall('“(.*?)”',a) if s not in p and s not in (w/'venue.md').read_text()]
print("Review quotations missing",missing)
records=yaml.safe_load((w/'items-draft.yaml').read_text())
print([(i['id'],len(i['summary'].split())) for i in records['findings'] if len(i['summary'].split())>15])
print("Manuscript matches per item",[(i['id'],p.count(i['quote'])) for i in records['findings'] if p.count(i['quote'])!=1])
print("Missing or repeated brief IDs",list(set(x['id'] for x in json.loads((w/'findings.merged.json').read_text())['findings'])-set(i for f in records['findings'] for i in f['merges'])))
