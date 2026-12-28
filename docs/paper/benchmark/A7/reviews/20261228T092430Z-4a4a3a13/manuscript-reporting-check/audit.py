# /// script
# dependencies = []
# ///
import json, hashlib
from pathlib import Path
src=Path('paper.md').read_bytes()
folder=Path(__file__).parent
for sheet in ['mdar','strega']:
 rows=json.loads((folder/f'{sheet}.json').read_text())
 checks=(folder/f'{sheet}-judgements.txt').read_text().splitlines()
 assert len(rows)==len(checks),(sheet,len(rows),len(checks))
 table=[f'# {sheet.upper()} item audit','', 'Source paper.md, SHA256 '+hashlib.sha256(src).hexdigest()+'. See the reporting review for sources and dates. Unclear entries depend on material outside the supplied text.','', '| Item | Topic | State | Evidence in manuscript | Timing | Comment |','|---|---|---|---|---|---|']
 for r,line in zip(rows,checks):
  state,where,q,stage,why=line.split('|')
  assert q in src.decode(),q
  table.append('| '+' | '.join([r['guideline']+' ('+r['n']+')',r['topic'],state,where+' “'+q+'”' if q else '–',stage,why or '–'])+' |')
  r.update(state=state,section=where,quote=q,stage=stage,note=why)
 (folder/f'{sheet}-audit.md').write_text('\n'.join(table)+'\n')
 (folder/f'{sheet}-audit.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 print(sheet,len(rows))
