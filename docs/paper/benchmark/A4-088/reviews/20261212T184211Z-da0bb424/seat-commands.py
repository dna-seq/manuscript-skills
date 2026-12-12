from pathlib import Path
import json
root=Path(__file__).parent
for f in root.rglob('seat-run.stdout.txt'):
 outcomes=[]
 for l in f.read_text().splitlines():
  try:j=json.loads(l)
  except ValueError:continue
  i=j.get('item',{})
  if j.get('type')=='item.completed' and i.get('type')=='command_execution':
   outcomes.append(i.get('exit_code'))
   if i.get('exit_code')!=0:print(f.parent.name,i.get('exit_code'),i.get('command','')[:150],i.get('aggregated_output','')[-220:])
 print(f.relative_to(root),len(outcomes),'shell commands;',sum(c!=0 for c in outcomes),'non-zero')
