# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
# Annotate the plugin's sentence inventory with the reviewer's passage choices.
import re,yaml,json,html
from pathlib import Path
root=Path(__file__).parent
rows=yaml.safe_load((root/'claims-all.yaml').read_text())['claims']
notes={
  7:(33,'partial','Conversely, aak‐2 was not required for lifespan extension in mutants lacking germline stem cells ( glp‐1 ) or mutants of the eating response ( eat‐2 ).'),
  10:(27,'blocked','To better understand the molecular mechanisms underlying this relationship, we directly compared lifespan extension, resistance to external stressors, and gene expression in a panel of nine long‐lived Caenorhabditis elegans mutants from different pathways of lifespan extension.'),
  18:(27,'confirmed','To further explore the relationship between innate immunity and longevity, we disrupted the p38‐mediated innate immune signaling pathway in each of the long‐lived mutants and found that this pathway is required for lifespan extension in eight of nine mutants.'),
  19:(8,'confirmed','We find that reducing the levels of ribosomal proteins, ribosomal‐protein S6 kinase or translation‐initiation factors increases the lifespan of Caenorhabditis elegans .'),
  21:(46,'confirmed','As a test, we examined the relationship between future lifespan and the expression of 22 microRNA promoter::GFP constructs. Surprisingly, expression of nearly half of these reporters, well before death, could effectively predict lifespan.'),
  22:(49,'confirmed','We found that knockdown of drp-1 during development is sufficient to extend daf-2 lifespan, while tissue-specific knockdown of drp-1 in neurons, intestine or muscle failed to increase daf-2 longevity.'),
  23:(51,'blocked','We found that sequencing a pooled RNA sample could effectively identify genes that were found to be significantly upregulated in the two individually sequenced RNA-seq experiments.'),
  27:(53,'confirmed','In this study, we show that in Caenorhabditis elegans insulin/IGF-1 pathway mutants, IRE-1 and XBP-1 promote lifespan extension and enhance resistance to ER stress.'),
  28:(8,'confirmed','We find that reducing the levels of ribosomal proteins, ribosomal‐protein S6 kinase or translation‐initiation factors increases the lifespan of Caenorhabditis elegans .'),
  37:(63,'confirmed','We present DESeq2 , a method for differential analysis of count data, using shrinkage estimation for dispersions and fold changes to improve stability and interpretability of estimates.'),
}
out=[]
for k in range(1,66):
    f=root/'sources'/str(k)
    if f.with_suffix('.txt').stat().st_size:
        s=html.unescape(re.sub('<[^>]+>', '',f.with_suffix('.txt').read_text()))
        f.with_suffix('.abstract.txt').write_text(' '.join(s.split())+'\n')
for row in rows:
    a=int(row['id'][1:])
    if a in (11,12): continue
    ids=re.findall(r'\[(\d+)\]',row['reference'])
    row.update(priority='load-bearing' if a in [2,3,4,5,7,10,13,14,15,16,18,19,21,22,23,24,26,27,28,31,33,34,38] else 'other',outcome='blocked')
    if a in notes:
        k,kind,q=notes[a]
        row.update(source=f'sources/{k}.abstract.txt',outcome=kind,quote=q,reference=f'{k} (of {row["reference"]})')
    else:
        row.update(source='doi:'+json.loads((root/'sources'/f'{ids[0]}.json').read_text())['message']['DOI'])
    out.append(row)
(root/'claims.yaml').write_text(yaml.safe_dump({'claims':out},allow_unicode=True,sort_keys=False))
