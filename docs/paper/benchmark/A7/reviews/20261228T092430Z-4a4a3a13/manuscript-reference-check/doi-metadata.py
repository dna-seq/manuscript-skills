# /// script
# dependencies = []
# ///
import html,json,re,time,urllib.request,sys
from pathlib import Path
src=Path(__file__).parent/'sources'
for line in Path('paper.md').read_text().split('## References')[-1].strip().splitlines():
 n,doi=int(line.split('.')[0]),line.split('https://doi.org/')[1]
 if n not in (4,5,6,7,8,9,10,11,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,58):continue
 path=src/f'ref{n}.crossref.json'
 try:
  if not path.exists():
   time.sleep(.5)
   with urllib.request.urlopen('https://api.crossref.org/works/'+doi,timeout=12) as res: path.write_bytes(res.read())
  j=json.loads(path.read_text())['message']
  assert j['DOI'].lower()==doi.lower()
  abstract=html.unescape(re.sub('<[^>]+>', ' ',j.get('abstract',''))).strip()
  if abstract:(src/f'ref{n}.txt').write_text(' '.join(abstract.split()))
  print(n,doi,len(abstract),flush=True)
 except Exception as e: print(n,doi,str(e),flush=True)
