from pathlib import Path
import json,sys
p=Path(__file__).parent
material={a:(b,c) for a,b,c in (l.split('\t') for l in (p/'quoted.tsv').read_text().splitlines())}
out='claims:\n'
for line in (p/'claims-doi.yaml').read_text().split('- id: ')[1:]:
 n=line.splitlines()[0]
 state,q=material.get(n,('blocked',''))
 if sys.argv[1]=='priority' and ('load-bearing' not in line or state!='confirmed'):continue
 if n=='A17.12':line=line.split('  claim:')[0]+'  claim: "As described in previous *CARS1* patients, the proband presents with brittle hair"\n  reference:'+line.split('  reference:')[1]
 if n=='A17.4':line=line.split('  claim:')[0]+'  claim: "the proband presents with brittle hair, which has also been described in patients with *AARS1‐* and *MARS1‐*associated trichothiodystrophy (Kuo et al. 2019; Botta et al. 2021)."\n  reference:'+line.split('  reference:')[1]
 out+='- id: '+line+'  outcome: '+state+'\n'+('  quote: '+json.dumps(q,ensure_ascii=False)+'\n' if q else '')
(p/(sys.argv[1]+'.yaml')).write_text(out)
