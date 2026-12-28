# /// script
# dependencies = ["pyyaml>=6"]
# ///
from pathlib import Path
import yaml,re
folder=Path(__file__).parent
sample=yaml.safe_load((folder/'claims-sample.yaml').read_text())
rows=yaml.safe_load((folder/'selected.yaml').read_text())['claims']
refs={int(a.split('.')[0]):a.split('doi.org/')[1] for a in Path('paper.md').read_text().split('## References')[-1].strip().splitlines()}
for row in sample['claims']:
 n=int(re.search(r'\d+',row['reference']).group())
 row['source']=f'doi:{refs[n]}'
for row in rows+sample['claims']:
 cid=row['id']
 row['outcome']='confirmed' if cid in ('A8','A9','A17','A23','A30','A37','A38','A41') else 'partial' if cid in ('A7','A13','A22','A32') else 'blocked'
 if row['outcome']!='blocked': assert row.get('quote'),cid
sample['claims']=rows+sample['claims']
(folder/'claims.yaml').write_text(yaml.safe_dump(sample,allow_unicode=True,sort_keys=False))
