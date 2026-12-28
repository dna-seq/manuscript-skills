# /// script
# dependencies = []
# ///
import json,pathlib
p=pathlib.Path(__file__).parent
d=json.loads((p/'common.json').read_text())
# The other two map items match the same passages as integrity findings. Keep their original source IDs.
# AM-3 -> PR-5. AM-10 -> IC-3 originally, so explicitly retain with PR-9 because PR-9 quotes a different sentence.
d['merge'].append({'keep':'PR-6','ids':['AM-6'],'severity':'major'})
for it in d['merge']:
 if it['keep']=='PR-18': it['ids'].append('AM-12')
 if it['keep']=='PR-9': it['ids'].append('AM-10')
d['keep_apart']=[{'ids':['IC-9','PR-22'],'why':'The display filter overlaps but the passage and family cutoffs require a distinct sensitivity analysis.'},{'ids':['IC-12','PR-16'],'why':'Abstract length is journal guidance. Overinterpretation of therapy is a question of scope.'}]
(p/'merges.json').write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
