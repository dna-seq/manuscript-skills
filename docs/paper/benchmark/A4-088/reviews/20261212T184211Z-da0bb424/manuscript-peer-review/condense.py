from pathlib import Path
import yaml
p=Path(__file__).parent
doc=yaml.safe_load((p/'items-complete.yaml').read_text())
actions=[
'Limit the claim to the fitted cohort or repeat the partition in plasma cfRNA.',
'Describe workflow combinations or estimate independent effects within laboratories.',
'Report the typical gene fraction or estimate within-study disease effects.',
'Qualify the PC associations or compare models with and without derived predictors.',
'Describe Figure 5A or estimate a dispersion ratio for plasma and ENCODE.',
'Report proxy values or calibrate FSR and FER against known admixtures.',
'Publish the exact NG80, FSR and FER rule or also test the sensitivity of the ranking.',
'Describe the Flomics regimen or test an extra DNase step on matched samples.',
'Limit advice to long-RNA composition or compare absolute coding breadth at equal depth.',
'Explain NG80 as concentration or test biomarker replication.',
'Relabel TPM percentages or measure actual fragment shares.',
'Report paired agreement or test for gene-specific losses.',
'Describe the EFL split or estimate error across lengths using the 35-mer PlusPF configuration.',
'Report relative assignments or test their origin with DNA-specific controls.',
'Describe the site association or isolate the effect of centrifugation.',
'Qualify mixture estimates or repeat the comparison on common markers.']
for n,f in enumerate(doc['findings'],1):
 s=f['section']; f['detail']=f['detail'].replace(s+'. ','',1)
 if n<=16:
  x,y=f['options']
  if n==1:x=x.replace('Report results only for the fitted mixture and report','For the mixture actually fitted, give')
  f['options']=[x,y]
  f['action']=actions[n-1]
 # The panel asks checker looks only in detail and action. Preserve named specifics in the problem statement.
  if n==3:f['detail']+=' Reggiardo and the repeated ENCODE tissues require separate treatment.'
  if n==6:f['detail']+=' The warnings from Verwilt and Li provide context.'
  if n==13:f['detail']+=' This applies to the paper by Wood, Lu and Langmead.'
  if n==14:f['detail']+=' The Chen and Tao precedents leave origin unresolved.'
  if n==15:f['detail']+=' Larson, Vorperian and Nesselbush studied related questions.'
  if n==6:f['options'][0]=x.split(' Distinguish the warning')[0]
  if n==13:f['options'][0]=x.split(' Wood, Lu')[0]
  if n==14:f['options'][0]=x.split(' and distinguish the Chen')[0]+'.'
  if n==15:f['options'][0]=x.split(' Distinguish the blood-cell')[0]
 f['detail']='('+s+') '+f['detail']
 if n==13:f['detail']=f['detail'].replace('A classifier simulation at one length cannot establish a minimum. This applies to the paper by Wood, Lu and Langmead.', 'Wood, Lu and Langmead simulate reads at one length, which cannot establish a minimum.')
 if n==15:f['detail']=f['detail'].replace('Larson, Vorperian and Nesselbush studied related questions.', 'Larson and Vorperian describe blood-cell signals, while Nesselbush tests spin speed.')
 if n==19:f['detail']=f['detail'].replace('The methods and critical readers reproduced the integrity check. The sum is', 'The methods and critical readers reproduced the integrity check and obtained')
 if n==22:f['detail']=f['detail'].replace('in the citation. The reporting check also found mutable code links.', 'in the citation, while the reporting check found mutable code links.')
(p/'items.yaml').write_text(yaml.safe_dump(doc,sort_keys=False,allow_unicode=True,width=120))
t=(p/'head-initial.md').read_text().replace('The authors requested eLife. The local catalogue records','For this eLife Research Article, the panel used the local catalogue’s').replace('Results say centrifugation differences “led to a significant disparity”. Site changes at the same time. Similarly, the authors explicitly acknowledge','Although Results say centrifugation differences “led to a significant disparity”, site changes at the same time. The authors also acknowledge')
t=t.replace('An expanded panel','An expanded five-referee panel')
(p/'head.md').write_text(t)
