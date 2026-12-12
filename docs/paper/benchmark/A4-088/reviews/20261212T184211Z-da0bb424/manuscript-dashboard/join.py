from pathlib import Path
import json
d=Path(__file__).parent
records={f['id']:f for f in json.loads((d/'findings.draft.json').read_text())['findings']}
merges=[]
def merge(keep,ids,extra=''):
 z=dict(keep=keep,ids=ids.split())
 if extra:z['detail']=records[keep]['detail']+' '+extra
 merges.append(z)
merge('PR-1','RP-1')
merge('PR-2','AM-1','A standardized alignment and quantification pipeline does not make the acquisition conditions comparable.')
merge('PR-3','IC-3')
merge('PR-4','AM-9','A claim about what determines NG80 needs an analysis with NG80 as the outcome.')
merge('PR-5','IC-4')
merge('PR-6','IC-5 AM-15','A correlation between FSR and PC2 cannot establish the size of gene-level bias.')
merge('PR-7','IC-7')
merge('PR-8','IC-6 AM-4','The map also links the spin comparison and the general promise of improved replication to this causal inference. Capture lacks an untreated matched group here.')
merge('PR-10','IC-10')
merge('PR-11','AM-7 AM-8','The one oligo-dT series may also have cellular RNA. Test the contribution of each noncoding class. Related claims about filtering, depletion and length are addressed separately.')
merge('PR-13','IC-8 RF-10','The source reports a simulation at 100 bp. That choice alone cannot calibrate the cutoff.')
merge('PR-14','IC-9 AM-14','The comparison cannot establish that degradation or low yield independently increased the amount of contaminating material.')
merge('PR-15','IC-11')
merge('PR-16','AM-17','In Zhu the authors acknowledge a possible biological origin for the platelet signal.')
merge('PR-17','IC-14')
merge('PR-18','IC-2 RF-1','The Sun study also describes serum. Verify the retained specimens from the accession table.')
merge('IC-1','PR-19')
merge('PR-20','RP-4','Include the actual per-library commands and parameters.')
merge('PR-21','RF-4')
merge('PR-22','RF-3 RP-7')
updates=[
 dict(id='AM-6',assessment='confirmed',summary='A bounded gene count need not be easier to interpret than Gini.'),
 dict(id='AM-18',assessment='confirmed',summary='The study did not compare prevention and correction on a common outcome.'),
 dict(id='AM-19',assessment='confirmed',summary='Missing site data limit how often confounding can be established.',action='Report at least three examples among six datasets with site information and eight of fourteen missing that information. Check Figure 1C before specifying an exact count.')]
(d/'merges.json').write_text(json.dumps(dict(merge=merges,update=updates),indent=2,ensure_ascii=False)+'\n')
