# /// script
# dependencies = []
# ///
# Use only the two title + DOI pairs already returned by workspaces.py for nonbibliographic prior work.
import json,sys,re
from pathlib import Path
w=Path(__file__).parent
records=(w/'literature.md').read_text().splitlines()
bib=Path('paper.md').read_text().lower()
p=w/'findings.merged.json'
data=json.loads(p.read_text())
for f in data['findings']:
 for z in f.get('prior_work',[]):
  doi=z['identifier'].lower()
  if doi in bib:continue
  hit=next(line for line in records if 'doi:'+doi in line.lower())
  title=hit.split('**')[1]
  assert title.lower() in z['citation'].lower() and z['status']=='verified'
  print(f['id'],doi,title)
  z.update(checked_by='manuscript-reference-check (title and DOI from the Europe PMC record returned by workspaces.py literature)',resolved_title=title,resolved_on='2026-12-28')
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
