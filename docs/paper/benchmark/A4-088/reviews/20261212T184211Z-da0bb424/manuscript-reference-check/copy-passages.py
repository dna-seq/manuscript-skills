from pathlib import Path
import runpy,yaml
v=Path(__file__).parent
read=runpy.run_path(str(v/'read-cited.py'))
source,sents,refs=[read[k] for k in ('source','sents','refs')]
allrows=yaml.safe_load((v/'claims-all.yaml').read_text())['claims']
for table,doc in [('ratings','claims'),('additional','additional')]:
 rows=[]
 for l in (v/(table+'.tsv')).read_text().splitlines():
  if not l.strip():continue
  index,n,pos,*status=l.split()
  c=dict(allrows[int(index)-1])
  n=int(n)
  c['source']='doi:'+refs[n-1]['doi']
  c['reference']=str(n)
  if pos!='-':
   parts=[sents(n)[int(j)] for j in pos.split(',')]
   c['quote']=' ... '.join(parts)
  if status:c.update(outcome=status[0],priority=status[1])
  else:c.update(id=c['id']+'r'+str(n),priority='other')
  rows.append(c)
 rows.sort(key=lambda c:int(c['id'].split('r')[0][1:]))
 print(doc,len(rows),'of 35 sentence ids, still absent',sorted(set(range(1,36))-{int(c['id'].split('r')[0][1:]) for c in rows}))
 (v/(doc+'.yaml')).write_text(yaml.safe_dump(dict(manuscript='paper.md',claims=rows),allow_unicode=True,sort_keys=False))
