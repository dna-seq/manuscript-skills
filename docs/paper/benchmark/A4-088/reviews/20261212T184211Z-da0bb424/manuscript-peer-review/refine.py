from pathlib import Path
import yaml
p=Path(__file__).parent
doc=yaml.safe_load((p/'items-initial.yaml').read_text())
d={int(f['id'][3:]):f for f in doc['findings']}
def extend(n,idx,t):
 f=d[n]
 if 'options' not in f:f['action']+=' '+t;return
 f['options'][idx]+=' '+t
def replace(n,b,a):
 f=d[n]
 for k in ('summary','detail','action'):f[k]=f[k].replace(b,a)
 if f.get('options'):f['options']=[x.replace(b,a) for x in f['options']]
replace(1,'Which libraries entered the variance model?','The actual libraries in the fitted model remain unclear.')
replace(1,'Describe the fitted mixture','Report results only for the fitted mixture')
replace(2,'Estimate within-laboratory','In plasma cfRNA estimate within-laboratory')
extend(3,0,'Mark inseparable comparisons such as Reggiardo and separate the repeated ENCODE tissues.')
extend(3,1,'Repeat the gene filter within studies and report where donors cannot be linked.')
replace(4,'the fitted associations','the PC and model associations')
extend(4,1,'To explain variation in NG80 itself, model it as the outcome.')
extend(6,0,'Distinguish the warning attributed to Verwilt and the bias study by Li from calibration here.')
replace(9,'for long RNA','for long-RNA comparisons')
extend(9,1,'Evaluate custom arms separately for the fragments each targets.')
extend(11,1,'Test each proposed noncoding class separately.')
replace(13,'including the stated 35-base parameter','using the 35-mer PlusPF index')
extend(13,0,'Wood, Lu and Langmead describe the classifier without validating this cutoff.')
extend(13,1,'Include unclassified fractions by taxonomic rank.')
replace(14,'Label the Chen tests exploratory.','Label the Chen tests exploratory and distinguish the Chen and Tao precedents from evidence of origin.')
replace(14,'Source attribution needs controls that discriminate molecules and origins.','For source attribution add DNA-specific measurements, matched nuclease controls and extraction blanks.')
extend(15,0,'Distinguish the blood-cell work of Larson and Vorperian and the spin experiment by Nesselbush from the site contrast here.')
replace(17,'subtypes in maternal blood in Elovitz','maternal blood subtypes in [Elovitz](https://doi.org/10.1038/s41467-025-58157-y)')
extend(17,0,'Point to within-site contrasts such as Moufarrej for the separate question of disease effects.')
extend(18,0,'Give the 100-tissue-library selection rule and the rows for each cfRNA study and Flomics in Supplementary Table 1.')
replace(18,'100-tissue-library selection rule','selection rule for 100 tissue libraries')
replace(21,'the common processing','the common long-RNA processing')
replace(22,'Check the executed version','Check the executed version')
d[22]['quote']='version 3.8.1, [Fig. 1D](#fig1)'
d[19]['placement']='with-claim'
for n,f in d.items():
 if 'options' in f:
  x,y=f['options']
  f['action']=x+' Alternatively, '+y[0].lower()+y[1:]
 f['detail']=f['section']+'. '+f['detail']
(p/'items.yaml').write_text(yaml.safe_dump(doc,sort_keys=False,allow_unicode=True,width=120))
