"""Select a real four-chick hatch in the recorded game. Never add chickens."""
import json,collections
from pathlib import Path
folder=Path('engine/out/eggs')
data=json.loads((folder/'log.json').read_text())
counts=collections.defaultdict(list)
for e in data['events']:
 if 'chicken#' in e['name'] and e['name'].endswith('.appear'):
  counts[e['t']].append((e['x'],e['y'],e['z']))
candidates=[t for t,v in counts.items() if len(v)==4 and len(set(v))==1 and t>40]
if not candidates:
 print('No single four-chick hatch. Review take.');raise SystemExit(1)
def score(t):
 return 8*int(t%100<12 or t%100>70)+sum(len(counts[k]) for k in range(t-22,t+30) if k!=t)
t=min(candidates,key=score)
x,y,z=counts[t][0]
x-=data['origin'][0];y-=data['origin'][1];z-=data['origin'][2]
print('Quadruple hatch',t,x,y,z,candidates)
cams=json.load(open('episodes/fake/eggs.json'))['cameras']
for i,a,b,fr,to in [(0,[2.35,7.35,4.8],[1.82,7.51,5.5],9,53),(1,[-4.6,8,2],[-3.99,7.45,1.7],55,102),(2,[x+.56,y+1.17,z+2.34],[x-.45,y+1.03,z+2.1],t-18,t+30),(3,[x+2.7,y+3.35,z+.5],[x+2.1,y+4.59,z+.54],t-7,t+34)]:
 c=cams[i];c['from']=fr;c['to']=to
 for key,time,pos in zip(c['keys'],[fr,to],[a,b]):
  key.update(t=time,pos=pos)
  if i>=2:key.update(look=[x,y+.21,z],fov=74)
(folder/'cameras.json').write_text(json.dumps(cams))
(folder/'hatch.json').write_text(json.dumps([t,x,y,z,candidates]))
