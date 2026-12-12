from pathlib import Path
import yaml, json
p=Path(__file__).parent
ms=Path('paper.md').read_text()
groups=[]
ids=[]
for l in (p/'group-text.tsv').read_text().splitlines():
 n,merges,sev,stage,cost,sec,title,q,detail,act,*extra=l.split('\t')
 if q not in ms:print('check quote',n,q)
 extra=[s for s in extra if s]
 spec=dict(id='PR-'+n,summary=title,detail=detail,action=act+(' Alternatively, '+extra[0][0].lower()+extra[0][1:] if extra else ''),quote=q,severity=sev,category='Claims and evidence',stage=stage,section=sec,merges=merges.split(),triage='substance' if stage=='now' else 'misread-risk' if stage=='writing' else 'polish')
 if extra:spec.update(decision=True,options=[act,*extra],cost=cost,route='author-required')
 else:spec.update(cost='text',placement=cost,route='fixable-in-text')
 if n in ('18','19'):spec['owner']='manuscript-integrity-check'
 if n=='20':spec['owner']='manuscript-reporting-check'
 if n=='21':spec['owner']='manuscript-reference-check'
 groups.append(spec)
 ids+=spec['merges']
print(len(groups),len(ids),len(set(ids)),set(f['id'] for f in json.loads((p/'findings.merged.json').read_text())['findings'])-set(ids))
doc=dict(findings=groups,not_checked=[
 dict(check='Figures and supplementary files',why='The six legends were available, but their images, tables and additional plots were missing.',leaves_open='Axes, sample membership, distributions and details supplied only in those files remain unverified.'),
 dict(check='Implementation and data',why='The exercise excluded access to external repositories and individual records.',leaves_open='No reconstruction of the fitted models, library processing or sample exclusions was possible.'),
 dict(check='Current journal instructions',why='The local catalogue lacks a reviewer form and the blind protocol excludes live verification.',leaves_open='The simulation cannot establish present editorial requirements.')])
(p/'items.yaml').write_text(yaml.safe_dump(doc,sort_keys=False,allow_unicode=True,width=115))
