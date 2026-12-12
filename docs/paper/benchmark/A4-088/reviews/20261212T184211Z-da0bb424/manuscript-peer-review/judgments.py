from pathlib import Path
import yaml,json
p=Path(__file__).parent
doc=yaml.safe_load((p/'decisions-unfilled.yaml').read_text())
d=doc['findings']
asks=dict(l.split('\t') for l in (p/'open-asks.tsv').read_text().splitlines())
# The exact number is wrong but it need not change the clustering. An unknown record is not evidence that an analysis was not done.
notes={
'EV-9':'The reported total is inconsistent, but this alone does not invalidate the clustering.',
'SK-17':'The sum is decisive about inconsistency and cannot identify the typo without the eigenvalues.',
'SK-18':'The counterexample does not disprove an empirical correlation in this dataset. Only its precision and interpretation remain in question.',
'EV-22':'A repeated count could be intentional. The remaining request is to identify the intersection, not to infer exclusion from identical numbers.',
'EV-25':'The difference between a citation and the run version is a traceability issue. It does not show the authors ran the wrong pipeline.',
'SK-15':'Earlier related work limits claims about precedence but does not disprove the narrower comparison at this scale.',
'FP-20':'The authors describe enrichment. Their remaining claim about absolute exclusion can be qualified without further experiments.',
'FP-11':'The stated long-RNA scope addresses most of this concern. Carry it into the recommendation for custom assays.',
'EV-8':'Only the exclusivity of the advice and the unreported before-and-after correlations remain in question.',
'FP-6':'The manuscript evaluates global separation, so targeted papers illustrate a scope distinction and need not be added.',
'SK-14':'The discussion already acknowledges other methods. Only the word “only” and inference about recovery need changing.',
'FP-19':'The arithmetic is compatible with reference samples already in the pool. The missing allocation still obscures eligibility.',
'EV-26':'The Methods specify TPM. The concern is limited to wording unless the authors want to infer actual read consumption.',
'SK-10':'The external spin comparison supports plausibility, leaving only independent identification within this cohort unresolved.',
'FP-16':'The site imbalance supports a descriptive association and no extra study is needed for that statement.',
'EV-16':'The Results describe prediction. The distinction between signal and contamination needs to persist in Discussion.',
'EV-17':'The authors acknowledge several sources. That qualification needs to follow the later attribution to microbial DNA.',
'SK-11':'The text already gives biological and laboratory alternatives. The later molecular attribution still exceeds the evidence.',
'FP-13':'The remaining question concerns the stronger wording in Discussion, not whether the authors considered other sources.',
}
minor=set('EV-8 EV-9 EV-16 EV-17 EV-24 EV-25 EV-26 SK-10 SK-11 SK-15 SK-17 SK-18 FP-6 FP-11 FP-13 FP-16 FP-19 FP-20'.split())
optional_text=set('EV-8 EV-16 EV-17 EV-24 EV-26 SK-10 SK-11 SK-18 FP-11 FP-13 FP-16 FP-20'.split())
uncertain=set('EV-20 EV-22 EV-23 FP-9 FP-18'.split())
by_id={f['id']:f for f in json.loads((p/'findings.merged.json').read_text())['findings']}
for key,fields in d.items():
 fields['verdict']='downgraded' if key in notes and key not in ('EV-9','SK-17') else 'confirmed'
 fields['triage']='misread-risk' if key in ('SK-15','FP-11','EV-26','FP-20','EV-8','FP-6','SK-14','EV-17','SK-11','FP-13','SK-10','FP-16','EV-16') else 'polish' if key=='EV-25' else 'substance'
 if key in minor:fields['severity']='optional'
 if key in uncertain:fields['severity']='uncertain'
 if key in optional_text:fields.update(route='fixable-in-text',cost='text',placement='with-claim' if key not in ('SK-18','EV-24') else 'methods')
 if key in asks:
  assert fields.get('concern')
  fields['change_my_mind']=asks[key]
 if key=='SK-18':fields['concern']='The unit, statistic and precision of the observed inverse correlation are unclear. An illustrative tie on NG80 cannot disprove the empirical correlation in these libraries.'
 if key in notes:fields['adjudicator_note']=notes[key]
(p/'decisions.yaml').write_text(yaml.safe_dump(doc,sort_keys=False,allow_unicode=True,width=125))
