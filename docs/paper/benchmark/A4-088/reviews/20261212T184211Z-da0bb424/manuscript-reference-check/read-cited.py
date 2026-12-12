from pathlib import Path
import sys,json,re
v=Path(__file__).parent
refs=json.loads((v.parent/'manuscript-integrity-check'/'scan.json').read_text())['references']
def source(n):
 r=refs[n-1]
 return v/'sources'/('doi_'+re.sub('[^A-Za-z0-9._-]','_',r['doi'])+'.txt')
def sents(n):
 f=source(n)
 if not f.exists():return []
 return [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+',f.read_text()) if len(s.strip())>28]
if __name__=='__main__':
 for arg in sys.argv[1:]:
  n,q,k=(arg+'::').split(':')[:3]; n=int(n); f=source(n)
  print(n, json.loads(f.with_suffix('.json').read_text())['scope'] if f.exists() else 'no text')
  rows=[(idx,z) for idx,z in enumerate(sents(n)) if re.search(q,z,re.I)]
  for idx,z in rows[:int(k or 2)]:print(idx,z[:305])
