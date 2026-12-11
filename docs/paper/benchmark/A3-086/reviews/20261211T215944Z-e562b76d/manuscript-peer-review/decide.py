from pathlib import Path
import json,yaml
p=Path(__file__).parent
read=lambda name:yaml.safe_load((p/name).read_text())
d=read('draft.yaml')
d['groups']=read('group-plan.yaml')
items=read('items.yaml')['findings']
mapping=read('defence-ids.json')['map']
answers={mapping[x['id']]:x for x in read('defender/defence.json')['answers']}
original={x['id']:x for x in read('findings.merged.json')['findings']}
notes=read('map-notes.yaml')
for item in items:
 group=next(g for g in d['groups'].values() if g['findings']==item['merges'])
 for k in item['merges']:
  dec=d['findings'][k]; a=answers[k]
  dec['triage']=group['triage']
  dec['verdict']='downgraded' if k in ['EV-9','EV-14','EV-18','FP-3','FP-4','SK-4','SK-13'] else 'confirmed'
  if k=='SK-14':dec['verdict']='refuted'
  if k=='SK-4':
   dec['concern']='The state-of-the-art wording generalizes beyond two comparators on separately trained tasks.'
   dec['narrowed']=True
  if dec.get('concern'):
   dec['change_my_mind']=item['action']
  basis=a['note']
  if a.get('quote'):basis+=' '+a['location']+' — “'+a['quote']+'”'
  if a.get('open_part'):basis+=' '+a['open_part']
  if a['outcome']=='not answered':basis+=' Checked '+', '.join(a['looked_in'])+'.'
  if k=='SK-4':basis+=' The training criticism fails. The Abstract still claims field-wide performance without a wider benchmark.'
  if k=='SK-14':basis+=' Retain only the risk of misreading because the qualifier appears in Methods.'
  if k in ['SK-12','SK-13']:basis+=' RF-1 finds no reported search. No earlier priority inferred.'
  if k in ['FP-2','FP-5','FP-8']:basis+=' The uncited search records were not independently resolved. This verdict relies only on the manuscript.'
  if item['id'] in notes:basis+=' '+notes[item['id']]
  dec['verdict_evidence']=basis
(p/'decisions.yaml').write_text(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=120))
