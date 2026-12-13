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
plan['cameras']=cams if half==-1 else cams[half::2]
f.write_text(json.dumps(plan))
