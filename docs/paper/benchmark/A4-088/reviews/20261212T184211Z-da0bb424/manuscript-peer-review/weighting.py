from pathlib import Path
import yaml,json
p=Path(__file__).parent
a=p.parent/'manuscript-argument-map'
doc=yaml.safe_load((p/'first-decisions.yaml').read_text())
d=doc['findings']
before={f['id']:f for f in json.loads((p/'individual.json').read_text())['findings']}
graph=json.loads((a/'argument-map.json').read_text())
nodes={n['id']:n['quote'] for n in graph['nodes']}
links={f['node']:f['finding_ids'][0] for f in graph['flags'] if f.get('finding_ids')}
compare={
 'Controlled':'EV-1 EV-3 SK-1 FP-3',
 'Reproducibility':'SK-14 EV-8',
 'EBDigestion':'EV-11 SK-8 FP-10',
 'DigestionEffect':'EV-11 SK-8 FP-10',
 'SpinEffect':'EV-15 SK-10 FP-16',
 'Biotypes':'EV-12 FP-8 FP-12',
 'HumanLoss':'EV-18 EV-20 SK-12 FP-14',
 'MinimumLength':'EV-19 SK-13 FP-15',
 'Deplete':'SK-8',
 'NoncodingEffect':'SK-7 FP-12 EV-26',
 'DiversitySources':'EV-5 FP-5 SK-4',
 'Susceptibility':'EV-17 SK-11 FP-13',
 'HumanBias':'EV-10 SK-6 FP-1',
 'PlateletBias':'EV-16 FP-17 SK-10',
 'PCAFraction':'EV-9 SK-17'}
for key,v in d.items():
 f=before[key]
 ev=f['verdict_evidence']
 if v.get('adjudicator_note'):ev+=' '+v.pop('adjudicator_note')
 if key=='EV-25':ev+=' The DataCite title says “v3.18.0 - Lithium Lynx” (RF-3). Verify the executed release against a run manifest.'
 if key=='SK-15':ev+=' The consortium reports 456 extracellular transcriptomes (RF-4), a related comparison without evidence for absolute priority.'
 for node,targets in compare.items():
  if key in targets.split():
   nums=[g['finding_ids'][0] for g in graph['flags'] if g.get('finding_ids') and g['node']==node]
   ev+=f' The argument reading supports this point ({", ".join(nums)}, {node}) with “{nodes[node]}”.'
 v['verdict_evidence']=ev
(p/'decisions.yaml').write_text(yaml.safe_dump(doc,sort_keys=False,allow_unicode=True,width=125))
