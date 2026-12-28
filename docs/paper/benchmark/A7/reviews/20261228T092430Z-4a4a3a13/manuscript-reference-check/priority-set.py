# /// script
# dependencies = ["pyyaml>=6"]
# ///
from pathlib import Path
import yaml,re
folder=Path(__file__).parent
rows=yaml.safe_load((folder/'claims-all.yaml').read_text())['claims']
refs={int(a.split('.')[0]):a.split('doi.org/')[1] for a in Path('paper.md').read_text().split('## References')[-1].strip().splitlines()}
sel={5:6,6:5,7:7,8:8,9:8,10:9,11:9,12:10,13:11,17:11,18:5,19:17,20:19,21:20,22:8,23:23,24:24,25:25,26:26,28:5,29:8,30:27,31:29,32:7,33:30,34:32,35:33,36:10,37:34,38:23,39:21,40:22,41:36,42:38,43:39,44:40,45:43,46:44,55:24,64:58}
priority=[]
for i,n in sel.items():
 row=rows[i-1]
 row.update(priority='borrowed-number' if i in (5,12,19,36,64) else 'load-bearing',reference=f'[{n}]',source=f'doi:{refs[n]}')
 if (folder/f'sources/ref{n}.txt').exists():row['source']=f'sources/ref{n}.txt'
 priority.append(row)
(folder/'priority.yaml').write_text(yaml.safe_dump({'claims':priority},allow_unicode=True,sort_keys=False))
