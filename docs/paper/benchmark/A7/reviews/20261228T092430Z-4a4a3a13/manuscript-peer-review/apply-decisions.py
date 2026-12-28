# /// script
# dependencies = ["pyyaml"]
# ///
"""Fill the plugin's decision worksheet with the assessed verdicts, preserving individual asks."""
from pathlib import Path
import json,yaml
w=Path(__file__).parent
def read(name): return yaml.safe_load((w/name).read_text())
d=read('decisions.draft.yaml')
narrow=read('narrowing.yaml')
downgrade=read('assessment.yaml')
links=read('map-evidence.yaml') or {}
q=read('defence-ids.json')['map']
defence={q[a['id']]:a for a in read('defender/defence.json')['answers']}
ff={a['id']:a for a in read('findings.merged.json')['findings']}
assert set(ff)==set(defence)==set(d['findings'])
# The plugin will supply triage, severity and route from --items.
for k,v in d['findings'].items():
 a=defence[k]
 f=ff[k]
 v.pop('triage',None)
 v['verdict']='downgraded' if k in downgrade else 'confirmed'
 ev=[]
 if k in narrow:
  assert a['outcome']=='partly answered'
  v['concern']=a['open_part']
  v['change_my_mind']=narrow[k]
  ev.append(f"At {a['location']} the manuscript gives “{a['quote']}” {a['note']} {a['open_part']}")
 else:
  assert a['outcome']=='not answered'
  assert a['looked_in']
  ev.append(f"“{f['quote']}” ({f['location']}). {a['note']} The defender checked {', '.join(a['looked_in'])}.")
 if k in downgrade: ev.append(downgrade[k])
 if k in ('EV-15','SK-12','FP-13'):
  ev.append('From 1/11, 2/26, 3/13 the uncorrected Pearson test gives P = 0.358 for three groups or P = 0.153 pooled below P90. Two-sided Fisher P = 0.173 in the binary table. See carriers.log.')
 if k in ('EV-17','SK-10','FP-11'):
  ev.append('The reference review of the family studies supports resemblance, leaving the age at measurement and the mechanism open (RF-1 and RF-2).')
 if k in links: ev.append(links[k])
 v['verdict_evidence']=' '.join(ev)
assert set(links)<=set(ff)
(w/'decisions.yaml').write_text(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=120))
print('Verdicts',len(ff)-len(downgrade),'confirmed,',len(downgrade),'downgraded,',len(narrow),'narrowed,',len(links),'with map evidence.')
