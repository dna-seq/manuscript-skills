from pathlib import Path
import re,yaml
s=Path('paper.md').read_text().splitlines()
rows=[]
for num,para in enumerate(s,1):
 if para.startswith('#'): section=para.lstrip('# ')
 if num not in (5,17,23,27,29,31,33,35,37,41,45,49,51,53,55,59,61,63,65,67,69,71,73,75,83,85,87,89,91,95,99,103,107,109,111,113,115,119,121,123,127,131,133,141,151): continue
 for q in re.split(r'(?<=[.!?])\s+(?=[A-Z"\x27(])',para):
  if q.startswith(('Quantitative','There are effective','For an overview','This is part','Its mathematical','Traditionally','This borrows','Analogically','An overview','Each color','Please note','For clarity','Taking inspiration','Among these','To our knowledge','For context','This is no coincidence','By contrast,','Finally, it is worth','This makes the tool','The data reveals')):continue
  kind='measurement' if num in [17,37,41,45,49,51,53,55,61,65,67,69,71,73,113,115,123,141] or re.search('outperforms|found that|increases|reduces|improves|replicated|performance|accuracy',q) else 'default' if num in [85,87,89,95,111,131,133] else 'behaviour'
  if 'available at' in q or 'release a' in q: kind='availability'
  rows.append(dict(id=f'CC{len(rows)+1}',claim=q,where=f'{section} (paper.md, line {num})',kind=kind,verdict='not-settled',why='The project supplied no implementation, manifest, release or benchmark outputs. The external repository is outside this blind review.'))
Path(__file__).with_name('code-claims.yaml').write_text(yaml.safe_dump(dict(claims=rows),allow_unicode=True,sort_keys=False))
print(len(rows))
