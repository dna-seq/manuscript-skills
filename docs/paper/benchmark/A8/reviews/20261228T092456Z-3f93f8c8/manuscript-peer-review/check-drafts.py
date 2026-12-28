# /// script
# dependencies = ["pyyaml"]
# ///
import sys,yaml,json,pathlib
w=pathlib.Path(__file__).parent
doc=yaml.safe_load((w/sys.argv[1]).read_text())
f=json.loads((w/'findings.merged.json').read_text())['findings']
paper=pathlib.Path('paper.md').read_text()
m=[i for r in doc['findings'] for i in r['merges']]
print('Groups:',len(doc['findings']),'Members:',len(m),'unique:',len(set(m)), 'outside:',set(x['id'] for x in f)-set(m))
for r in doc['findings']:
 if r['quote'] not in paper: print('check quote',r['id'],r['quote'])
