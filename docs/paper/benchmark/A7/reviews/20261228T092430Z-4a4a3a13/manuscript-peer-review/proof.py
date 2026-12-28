# /// script
# dependencies = ["pyyaml"]
# ///
from pathlib import Path
import json,re,yaml
w=Path(__file__).parent
paper=Path('paper.md').read_text()
items=yaml.safe_load((w/'items.yaml').read_text())['findings']
f={f['id'] for f in json.loads((w/'findings.merged.json').read_text())['findings']}
m=[i for item in items for i in item['merges']]
assert len(m)==len(set(m)) and set(m)==f
print(len(items),'groups, all',len(f),'concerns accounted for once.')
for i in items:
 if i['quote'] not in paper: print(i['id'],'quote mismatch',i['quote'])
for q in re.findall('“(.*?)”',(w/'head.md').read_text()):
 if q not in paper: print('Check quote or suggested wording',q)
ids=json.loads((w/'defence-ids.json').read_text())['map']
partial={ids[a['id']] for a in json.loads((w/'defender/defence.json').read_text())['answers'] if a['outcome']=='partly answered'}
print('Difference between partial answers and revised requests',partial.symmetric_difference(yaml.safe_load((w/'narrowing.yaml').read_text())))
