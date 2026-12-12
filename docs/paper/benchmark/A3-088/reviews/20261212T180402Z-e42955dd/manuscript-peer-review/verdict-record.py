"""Insert the coordinator's case-specific verdicts in the plugin draft. The plugin alone groups the items."""
from pathlib import Path
import re,sys,yaml
p=Path(sys.argv[1])
a=Path(sys.argv[2])
source=(p/'blank-decisions.yaml').read_text()
draft=yaml.safe_load(source)
asks=yaml.safe_load((p/'open-asks.yaml').read_text())
ev=dict(re.findall(r'^  ([A-Z]+-\d+):\n.*?\n    # defence: .*?Drafted evidence: (.*?)$',source,re.M))
nodes={n['id']:n['quote'] for n in yaml.safe_load((a/'argument.yaml').read_text())['nodes']}
byid=draft['findings']
assert set(ev)==set(byid)
assert set(asks)=={k for k,f in byid.items() if f.get('concern')}
confirm="""SW-1 SW-2 SW-3 SW-4 SW-5 SW-8 SW-9 SW-10 SW-11 SW-12 SW-14 SW-16 SW-17 SW-18 SW-19 SW-20 SW-21 SW-22 SW-23 SW-25 SW-27
SK-1 SK-2 SK-3 SK-4 SK-6 SK-8 SK-9 SK-10 SK-11 SK-12 SK-13 SK-14 SK-15 SK-16 SK-18 SK-19 SK-20 SK-22
FP-1 FP-2 FP-3 FP-5 FP-6 FP-7 FP-8 FP-9 FP-10 FP-11 FP-12 FP-13""".split()
lower={
 'SW-6':'The switch is explicit in the dataset paragraph. Only the summary, rule for mode selection and missing paired outcomes are at issue.',
 'SW-7':'Results calls the cause apparent. Limit the concern to what replication establishes, without reading a definitive causal assertion into the text.',
 'SW-13':'The authors describe the workflow. Packaging a runnable snapshot is a final step, with no established defect in the repository.',
 'SW-15':'The comparison is named and Mouse Skull excepted. This is a secondary question about isolating a small numerical effect.',
 'SW-24':'Methods makes the auxiliary path explicit. Bring that qualification forward and identify the scored mode.',
 'SW-26':'The scaling factors and return interpolation are present. The missing label grid details concern reproduction. No observed label corruption follows.',
 'SK-5':'Results gives the crossover and the tie. The open question concerns variation over folds and precision of comparisons.',
 'SK-7':'Results reports the exception. Clarify the summarized comparison and how the mode was selected.',
 'SK-17':'The attribution already appears. The open issue is the separate statement about the in-house trials.',
 'SK-21':'The capability is explicit in Methods. The Abstract and score labels can clarify its scope.',
 'FP-4':'The proposed release explanation is tentative and Results discloses the failure. Paired versions would be necessary only to identify the cause.'}
assert set(confirm).isdisjoint(lower) and set(confirm)|set(lower)==set(byid)
links=[
 (6,'R9','SW-17 SK-14'),(9,'R12','SW-23 SK-19 FP-1'),(10,'R15','SW-25 SK-22'),
 (11,'C6','SK-8'),(18,'C18','SW-20 SW-21 SK-16 SK-17'),(19,'C24','SK-12'),
 (22,'C33','SW-27 SK-18 FP-5'),(23,'C34','FP-6'),(24,'E17','SW-6 SW-7 SK-7 FP-4'),
 (25,'E23','SW-21 SK-17'),(26,'C30','SW-18 SW-19 SK-13 SK-15 FP-9'),
 (27,'E3','SW-9 SK-20 FP-10')]
for num,node,people in links:
 for fid in people.split():
  ev[fid]+=f' The second reading also flags AM-{num}, node {node}, “{nodes[node]}”.'
for fid in ('SK-12','SK-8'):
 ev[fid]+=' RF-1 identifies both unbounded priority claims. No supplied source settles priority, and this is not evidence that an earlier identical result exists.'
for fid in ('SW-21','SK-17'):
 ev[fid]+=' RF-2 supports context modelling, leaving error reduction to be tested.'
for fid,f in byid.items():
 f['verdict']='confirmed' if fid in confirm else 'downgraded'
 f['triage']='misread-risk' if fid in ['SW-24','SK-21','SK-8','SK-12'] else 'substance'
 if fid in asks:
  f['change_my_mind']=asks[fid]
  f['narrowed']=True
 if fid in lower: ev[fid]+=' '+lower[fid]
 f['verdict_evidence']=ev[fid]
byid['FP-2']['concern']='The Abstract extends the ranking beyond the two pipelines. The comparison lacks a rationale for their representativeness or a flexible 3D alternative on shared splits. The supplied records do not establish another tool’s rank.'
byid['SW-7']['concern']='The multiple-machine observation is not linked to specific runs or false-positive counts. It cannot isolate a release effect from configuration changes, even though the paper phrases that explanation tentatively.'
(p/'decisions.yaml').write_text(yaml.safe_dump(draft,sort_keys=False,allow_unicode=True,width=120))
print(len(confirm),'confirmed,',len(lower),'downgraded,',len(asks),'narrowed')
