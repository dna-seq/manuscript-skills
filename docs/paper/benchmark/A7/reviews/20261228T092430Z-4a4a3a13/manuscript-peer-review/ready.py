# /// script
# dependencies = []
# ///
import json,time
from pathlib import Path
w=Path(__file__).parent
for s in ('evidence-statistics','skeptic','practitioner'):
 d=w/'seats'/s
 while True:
  try:data=json.loads((d/'seat-run.json').read_text())
  except (json.JSONDecodeError,FileNotFoundError): time.sleep(2);continue
  if data['status']!='running': break
  time.sleep(3)
 assert data['status']=='answered',s
 f=json.loads((d/'findings.json').read_text())
 assert f['report'] and (d/'criteria.md').is_file(),s
 print(s,len(f['findings']),list(f)[-1],f['report']['recommendations'],flush=True)
 assert list(f)[-1]=='report'
