# Join the authored group decisions and specific evidence to the plugin's draft.
from pathlib import Path
import json,yaml,re
w=Path(__file__).parent
raw=(w/'draft.yaml').read_text()
draft=yaml.safe_load(raw)
notes=dict(re.findall(r'^  (\w+-\d+):\n.*?\n    # defence: .*?Drafted evidence: (.*)$',raw,re.M))
assert len(notes)==41
groups=draft['groups']
mapping=json.loads((w/'map-review.json').read_text())
for item in yaml.safe_load((w/'items.yaml').read_text())['findings']:
 i=int(item['id'][3:])
 g=groups[item['summary']]=dict(findings=item['merges'],severity='major' if item['severity']=='major' else 'optional',triage='misread-risk' if i==15 else 'substance',stage=item.get('stage','now'),route='author-required' if item.get('decision') else 'fixable-in-text',cost='new-data' if i in (5,6,9) else 'reanalysis' if item.get('decision') else 'text')
 if not item.get('decision'):g['placement']='methods' if i in [1,14,16,20] else 'with-claim'
 if item.get('owner'):g['hand_to']=item['owner']
 if i==20:g['hand_to']='manuscript-reporting-check'
 for fid in item['merges']:
  f=draft['findings'][fid]
  f['triage']=g['triage']
  f['verdict']='downgraded' if fid in ['FP-11','EV-15','SK-14'] else 'confirmed'
  f['change_my_mind']=item['action']
  f['verdict_evidence']=notes[fid]+' '+item['detail']
  if item['id'] in mapping:f['verdict_evidence']+=' '+mapping[item['id']]
assert sum(len(g['findings']) for g in groups.values())==41
(w/'decisions.yaml').write_text(yaml.safe_dump(draft,allow_unicode=True,sort_keys=False,width=140))
