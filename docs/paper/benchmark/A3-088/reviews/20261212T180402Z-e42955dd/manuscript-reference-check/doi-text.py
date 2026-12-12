import urllib.request as u, json, re, time, html
from pathlib import Path
src=Path(__file__).parent/'sources'
src.mkdir(exist_ok=True)
for line in Path('paper.md').read_text().split('## References')[-1].splitlines():
 if 'doi.org/' not in line: continue
 n=line.split('.')[0]
 doi=line.split('doi.org/')[-1].strip()
 dc=doi.lower().startswith('10.48550/')
 endpoint=('https://api.datacite.org/dois/' if dc else 'https://api.crossref.org/works/')+doi
 try:
  with u.urlopen(endpoint,timeout=12) as res: data=json.load(res)
  if dc:
   m=data['data']['attributes']
   title=m['titles'][0]['title']
   authors=[x.get('name') for x in m['creators']]
   abstract=' '.join(z['description'] for z in m.get('descriptions',[]) if z['descriptionType']=='Abstract')
  else:
   m=data['message']
   title=m['title'][0]
   authors=[x.get('family') for x in m.get('author',[])]
   abstract=m.get('abstract','')
  text=html.unescape(re.sub('<[^>]+>',' ',abstract)).strip()
  info=dict(endpoint=endpoint,title=title,authors=authors,abstract=text)
  (src/(n+'.json')).write_text(json.dumps(info,ensure_ascii=False,indent=2))
  if text: (src/(n+'.txt')).write_text(text)
  print(n,len(text),title,authors[:4],flush=True)
 except Exception as e: print(n,endpoint,e,flush=True)
 time.sleep(.2)
