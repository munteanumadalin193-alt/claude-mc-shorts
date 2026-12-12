"""Render the selected cameras from each saved performance in two independent passes."""
from pathlib import Path
import json,sys
name=sys.argv[1]
half=int(sys.argv[2])
f=Path(__file__).with_name(name+'.json')
plan=json.loads(f.read_text())
cams=plan['cameras']
if name=='drop':
 cams=[c for c in cams if c['name'] not in ['d2']]
 for c in cams:
  if c['name'] in ['c3','b3']:
   k=c['from']-48
   side=-1 if c['name']=='b3' else 1
   traj=[(48,38),(56,38),(61,37.1),(65,35.2),(69,32.3),(73,28.3),(77,23.45),(81,17.72),(85,11.2),(88,6),(89,6)]
   c['keys']=[dict(t=k+t,pos=[side*1.6,y+1.15,4.25],look=[0,y+.92,0],fov=78) for t,y in traj]
else:
 pass
plan['cameras']=cams if half==-1 else cams[half::2]
f.write_text(json.dumps(plan))
