# /// script
# dependencies = ["pyyaml"]
# ///
"""Enter the coordinator's decisions into the generated draft, keeping the defence evidence."""
from pathlib import Path
import json,yaml
w=Path(__file__).parent
doc=yaml.safe_load((w/'decisions-blank.yaml').read_text())
joined=json.loads((w/'before-verdicts.json').read_text())['findings']
flags={i:q['quote'] for f in joined for q in f.get('map_flags',[]) for i in q.get('finding_ids',[])}
links={
 'AM-7':('EV-11 SK-1 FP-11', 'Opposing expression does not show opposing dependence.'),
 'AM-8':('EV-17 SK-13 FP-22', 'The selected screen cannot estimate that fraction for all differentially expressed genes.'),
 'AM-9':('EV-11 SK-1 FP-11 SK-20', 'The conclusion conflates evidence for particular strains in earlier studies with expression in the panel.'),
 'AM-10':('SK-20 EV-13 SK-10 FP-12', 'An enrichment depends on the exact input and does not establish a regulatory role.'),
 'AM-14':('FP-5', 'This separate inference about eat-2 also depends on the overlap analysis. It is an additional map question, not a referee claim.'),
 'AM-15':('EV-11 FP-11 SK-21 SK-1', 'A difference in DAF-16 targets leaves dependence in group 2 open.'),
 'AM-16':('EV-13 SK-10 FP-12', 'Results says seven. This conflicts with the threshold in the legend.'),
 'AM-17':('EV-10 SK-9 FP-9', 'The two directions account for 30. Three calls or their classification remain open.')}
refuted={'EV-6':'The quoted claim ascribed to Figure 3 fails. The Abstract alone says most pairs, and the distinct statistical objection survives through SK-5 and FP-5.',
         'FP-3':'The Discussion proposes a shared shift, not opposing allocations. Only the separate whole-animal composition concern in EV-28 survives.'}
less={
 'EV-17':'The Discussion already identifies the population and limitations. The remaining overgeneralization is local to the conclusion.',
 'EV-12':'The paper reports raw counts. Evidence beyond list composition matters only if these are interpreted as preferential agreement.',
 'SK-19':'The authors explicitly call these potential applications. Only a clarification of the scope remains.',
 'FP-19':'Results already states the measured survival outcome. The remaining problem is interpretation of the legend.',
 'SK-4':'The four strains are named, leaving the extrapolation to all six open.',
 'FP-10':'The numerical example is explicitly restricted. Only its relevance to all six is unclear.',
 'SK-14':'The figure legend already states the exception. Effect estimates and effective depletion remain relevant for any claim of differential requirement.',
 'EV-23':'The general method specifies adulthood. Only the entry of screened animals and early losses need clarification.',
 'EV-16':'The authors distinguish retesting from the primary screen. The multiplicity question concerns unconfirmed hits.',
 'SK-16':'The observed ordering is reported and no formal synergy claim is made. Only an incremental benefit would need the direct comparison.',
 'EV-25':'The ranking is a reported observation, leaving precision of the incremental effect unknown.'}
# The residual question is still a major one in a few cases where the original premise was narrowed.
misread=set('EV-17 SK-13 FP-22 EV-19 FP-16 EV-20 SK-12 FP-24 SK-19 FP-19 EV-28 FP-17'.split())
for f in joined:
    i=f['id']
    d=doc['findings'][i]
    d['verdict']='refuted' if i in refuted else 'downgraded' if i in less else 'confirmed'
    d['triage']='misread-risk' if i in misread else 'substance'
    ev=f['verdict_evidence']
    if i in refuted:
        ev+=' '+refuted[i]
        d['route']='dropped'
        d['drop_reason']=refuted[i]
    if i in less:
        ev+=' '+less[i]
    if i in ('EV-3','SK-6','FP-7'):
        ev+=' With n=10 and signed r, the recomputed p values are 0.0003724 and 0.0027672. This would fit after rounding. No test or tenth point can be inferred from that agreement alone.'
    if i=='EV-29':
        ev+=' Reference review RF-3 reinforces this concern. The 61-gene source is absent as cited and the DAF-16 caption year differs from reference 38. Neither mismatch identifies the actual table, so the authors must supply the target IDs and source versions.'
    if i in ('EV-5','SK-8','FP-8'):
        ev+=' Reference review RF-4 distinguishes strain means and individual prediction. The cited examples cannot establish held-out performance here.'
    if i in ('FP-1','EV-1'):
        ev+=' The abstract of cited reference 27 supports prior comparison in a panel of nine mutants, as RF-1 notes. It does not establish sample identity.'
    for mid,(ids,reason) in links.items():
        if i in ids.split():
            ev+=f' The argument map ({mid}) identifies “{flags[mid]}”. {reason}'
    if i in ('EV-8','EV-9','SK-4','EV-12','EV-31'):
        ev+=' The map also reaches the broad conclusion about mechanisms, which does not by itself resolve this narrower question about the analysis.'
    d['verdict_evidence']=ev
    if f.get('defence_outcome')=='partly answered':
        assert d.get('concern') and d['concern']!=f['original_concern']
        # Preserve the specific request wherever it already asks only for the open part.
        if i=='EV-12':
            d['change_my_mind']='Identify the aging contrast, list and eligible background. To claim more than directional counts, give all four intersections and expectations preserving each directional list size.'
        if i=='EV-23':
            d['change_my_mind']='Clarify adult entry for the RNAi screen and confirmation relative to exposure from eggs, and how pre-adult losses and delays entered the denominator.'
        if i=='SK-14':
            d['change_my_mind']='Carry the two supported decreases from Figure 9C into Discussion. Leave strain dependence open without comparable depletion in daf-2 and eat-2 and a direct contrast.'
        if i=='FP-16':
            d['change_my_mind']='Carry the Results distinction between C08F11.7 and ugt-62 decreases and the K05C4.9 trend into the Discussion.'
        if i=='EV-19':
            d['change_my_mind']='Keep the two supported decreases in the Discussion. Report the inconclusive K05C4.9 estimate and interval in eat-2.'
        if i=='FP-19':
            d['change_my_mind']='Use the Results description of longer survival on PA14 in the legend and Discussion unless the relative benefit exceeds baseline and alternative explanations for survival can be separated.'
        if i=='SK-19':
            d['change_my_mind']='Keep disease as motivation. Close with the named line and measured survival outcomes, making clear that function and disease effects remain untested.'
assert len(doc['findings'])==len(joined)==77
(w/'decisions.yaml').write_text(yaml.safe_dump(doc,sort_keys=False,allow_unicode=True,width=130))
