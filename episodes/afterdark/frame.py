"""Choose the cameras for the cut and split long renders into two passes."""
from pathlib import Path
import json,sys
name=sys.argv[1]
half=int(sys.argv[2])
f=Path(__file__).with_name(name+'.json')
plan=json.loads(f.read_text())
cams=plan['cameras']
if name=='alarm':
 keep='a1 a3 a4 a5 b2 b3 b4 c2 c3 c4 d2 d3 d4 d5 gap e3 e4 e5 wide'.split()
 cams=[c for c in cams if c['name'] in keep]
if name=='statue':
 def fix(n,left,right,target,finish=None,fov=78):
  c=next(x for x in cams if x['name']==n)
  for k,loc,look in zip(c['keys'],[left,right],[target,finish or target]):
   k.update(pos=loc,look=look,fov=fov)
 fix('g',[6.85,12.4,3.2],[6.6,11.6,3.29],[0,10.2,2.7],fov=98)
 fix('h',[6.91,10.65,4.74],[6.61,9.7,4.75],[0,9.72,4.12],fov=95)
 fix('m',[.45,19.15,6.13],[.41,19.08,6.08],[3,14.4,11],[4.2,11,8.02],90)
 fix('s',[5.81,17.98,9.26],[3.37,18.7,9.26],[0,17.85,5.6],fov=76)
 fix('i',[-.13,8,7.77],[-.43,8.36,7.3],[0,8.15,5.28],[0,9.2,5.28],85)
 fix('f',[3.88,7.72,2.35],[1.31,6.39,1.91],[.8,6.4,.67],fov=82)
 fix('r',[-1.45,8.14,10.34],[-1.71,7.01,10.16],[-2.69,6.59,11.32],fov=80)
plan['cameras']=cams if half==-1 else cams[half::2]
f.write_text(json.dumps(plan))
