"""Frame the actual rabbit hops and hits using replay positions."""
from pathlib import Path
import json
out=Path('engine/out/arena')
data=json.load(open(out/'log.json'))
ox,oy,oz=data['origin']
r=data['entities']['rabbit#1']['rows']
pl=data['player']['rows']
first=next(x[0] for x in pl if x[13]<20)
last=next(x[0] for x in pl if x[13]==0)
print('hits',first,last)
cams=[]
def nearest(rows,t):return min(rows,key=lambda x:abs(x[0]-t))
def track(name,start,end,mode):
 keys=[]
 for t in list(range(start,end-2,4))+[end]:
  row=nearest(r,t)
  z=row[4]-oz;x=row[2]-ox
  p=nearest(pl,t)
  if mode=='front':
   aim=[x,6.65,z]
   eye=[x+.39,6.63,z+2]
   f=63
  elif mode=='side':
   aim=[x,6.75,z]
   eye=[x+2.24,6.65,z+.46]
   f=60
  else:
   mid=(p[4]-oz+z)/2
   aim=[0,6.8,mid]
   eye=[4.12,7.18,mid+.53]
   f=77
  keys.append(dict(t=t,pos=eye,look=aim,fov=f))
 cams.append({'name':name,'from':start,'to':end,'keys':keys})
track('a_spawn',6,40,'front')
track('b_rush',first-41,first-1,'side')
track('c_view',first-13,first+35,'both')
track('d_eyes',first-35,first-2,'front')
(out/'cameras.json').write_text(json.dumps(cams))
