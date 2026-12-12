from pathlib import Path
import json,sys,urllib.request,urllib.parse,html,re
v=Path(__file__).parent
records=json.loads((v.parent/'manuscript-integrity-check'/'scan.json').read_text())['references']
target=v/'registry';target.mkdir(exist_ok=True)
for arg in sys.argv[1:]:
 n=int(arg);doi=records[n-1]['doi']; url='https://api.crossref.org/works/'+urllib.parse.quote(doi,safe='/')
 try:
  with urllib.request.urlopen(url,timeout=25) as x:msg=json.load(x)['message']
  assert msg['DOI'].lower()==doi.lower()
  data={k:msg.get(k) for k in ['DOI','title','published-online','published-print','abstract']}
  (target/f'cited-{n}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
  abstract=html.unescape(re.sub('<[^>]*>',' ',data.get('abstract') or '')).strip()
  if abstract:(target/f'cited-{n}.txt').write_text(abstract)
  print(n,doi,data['published-online'],abstract[:200])
 except Exception as e: print('Could not access',n,str(e))
