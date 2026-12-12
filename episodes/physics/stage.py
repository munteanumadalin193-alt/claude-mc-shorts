"""Build the ChunkClue physics sets and original presenter."""
import json,random
from PIL import Image,ImageDraw
rng=random.Random(2126)
im=Image.new('RGBA',(64,64))
d=ImageDraw.Draw(im)
navy='#135cd1';edge='#234383';dark='#0a112d';gold='#ffbf17';light='#ffed73'
def rect(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
for x,y,w,h in [(0,0,32,16),(0,16,16,16),(16,16,24,16),(40,16,16,16),(16,48,16,16),(32,48,16,16)]:
 rect(x,y,w,h,navy)
 for _ in range(w*h//5):rect(x+rng.randrange(w),y+rng.randrange(h),1,1,rng.choice(['#1461d4','#1447b8']))
rect(8,10,8,6,dark);rect(9,11,6,5,'#040817')
for x in (10,13):rect(x,12,1,2,'#56ffff')
rect(8,8,8,1,edge);rect(11,8,2,3,gold);rect(10,9,4,1,light)
rect(40,8,8,1,edge);rect(40,9,1,6,edge);rect(47,9,1,6,edge)
rect(16,20,24,2,gold);rect(16,21,24,1,'#d78007');rect(21,20,2,6,gold);rect(22,20,1,5,light)
rect(30,20,2,7,gold);rect(32,24,1,4,light);rect(16,29,24,1,dark)
for x,y in [(40,16),(32,48)]:rect(x,y+5,16,1,gold);rect(x,y+12,16,1,gold);rect(x,y+13,16,3,dark)
for x,y in [(0,16),(16,48)]:rect(x,y+12,16,1,edge);rect(x,y+13,16,3,dark)
im.save('hood.png')
def cmd(s,t=0):
 if t:p['events'].append(dict(t=t,cmd=s))
 else:p['setup'].append(s)
def fill(x,y,z,X,Y,Z,b,t=0):
 cmd('fill '+' '.join('~'+str(i) for i in [x,y,z,X,Y,Z])+' '+b,t)
def block(x,y,z,b,t=0):fill(x,y,z,x,y,z,b,t)
def act(t,a,**kw):p['actions'].append({'t':t,'do':a,**kw})
def shot(name,start,end,a,b,target,finish=None,f=62):
 start,end=int(start*20)+5,int(end*20)+5
 p['cameras'].append(dict(name=name,**{'from':start,'to':end},keys=[dict(t=start,pos=a,look=target,fov=f),dict(t=end,pos=b,look=finish or target,fov=f)]))
def scene(name,length,pos,face,protect=False):
 global p
 p=dict(name=name,length=length,looks={'skin':'hood.png','model':'wide'},player={'pos':pos,'face':face,'protect':protect},setup=['time set 3000','weather clear'],events=[],actions=[],cameras=[],export={'width':1080,'height':1920,'fps':60})
def save():
 p['events'].sort(key=lambda e:e['t'])
 json.dump(p,open(p['name']+'.json','w'),indent=2)
scene('ice',220,[0,4,-54],[0,5.62,50])
for z in [-65,0,65]:
 fill(-6,3,z,6,3,z+64,'blue_ice' if z>=0 else 'packed_ice')
 for x in [-3,3]:
  fill(x,4,z,x,4,z+64,'snow_block')
  for k in range(z,z+64,5):
   fill(x,4,k,x,5,k,'cyan_concrete' if k>=0 else 'orange_concrete')
   block(x,6,k,'sea_lantern')
   fill(2*x,4,k,2*x,8,k,'spruce_log')
   for j in range(3):
    w=2-j
    fill(2*x-w,7+j*2,k-w,2*x+w,8+j*2,k+w,'spruce_leaves[persistent=true]')
fill(-2,4,104,2,6,104,'snow_block')
cmd('summon oak_boat ~ ~4 ~-54 {Rotation:[0f,0f]}')
cmd('ride @p mount @e[type=oak_boat,limit=1,sort=nearest]',3)
act(16,'walk',to=[0,4,105],speed=1)
act(124,'stop')
shot('a_start',0,2.6,[1.5,5.55,-50],[.25,5.36,-42],[0,4.6,-54],[0,4.6,-47],74)
shot('b_race',2.6,6,[0,6,-49],[0,6,70],[0,4.65,-41],[0,4.6,78],78)
p['cameras'][-1]['pov']=True
shot('b_pass',2.4,6.4,[1.6,5.1,-5],[1.6,5.2,-5],[0,4.64,-15],f=76)
shot('b_blue',5.6,8.5,[0,6,21],[0,6,90],[0,5,35],f=77)
p['cameras'][-1]['pov']=True
shot('c_track',6,9,[.3,6.4,62],[.35,5.45,98],[0,4.6,84],[0,4.5,103],78)
shot('d_finish',9,10.5,[-1.55,5.65,101],[-.8,5.5,101],[0,4.6,103],f=80)
save()
scene('slime',236,[0,16,0],[0,17.6,8])
fill(-22,1,-22,22,3,22,'grass_block')
fill(-2,3,-2,2,3,2,'slime_block')
for x in [-4,4]:
 fill(x,4,-4,x,17,-4,'light_blue_concrete')
 for i in range(4,18,2):block(x,i,-4,'white_concrete')
for j in range(-16,17,4):
 for x in [-10,10]:
  for a,b in [(x,j),(j,18 if x>0 else x)]:
   fill(a,4,b,a,9,b,'cherry_log')
   fill(a-2,8,b-2,a+2,10,b+2,'cherry_leaves[persistent=true]')
block(0,15,0,'gold_block')
block(0,15,0,'air',25)
block(0,15,0,'gold_block',113)
cmd('tp @p ~ ~16 ~ 0 0',114)
act(123,'sneak',on=True)
block(0,15,0,'air',146)
act(195,'sneak',on=False)
shot('a_high',0,1.35,[2,18,3],[1,17,3],[0,16.6,0],f=70)
shot('b_bounce',1.35,5.25,[2,10,11],[0,9,9.6],[0,9,0],f=78)
shot('c_shift',5.65,7.2,[2,17,3],[.7,16.9,2.7],[0,16.65,0],f=70)
shot('d_drop',7.2,9.25,[0,10,11],[0,8,9],[0,9,0],[0,7,0],78)
shot('e_ouch',9.25,11.15,[1.5,5.25,3.4],[.1,5.23,2.5],[0,4.92,0],f=70)
save()
scene('bed',163,[0,5,3],[0,5,0],True)
p['stage']=dict(type='natural',seed='chunkclue',dimension='nether',at=[0,86,0])
p['slow']=[{'from':25,'to':110,'rate':5}]
fill(-12,5,-12,12,18,12,'air')
fill(-12,0,-12,12,4,12,'netherrack')
for x in [-5,5]:
 for z in [-6,-2,3,6]:
  h=rng.randint(8,14)
  fill(x,5,z,x,h,z,'basalt')
  block(x,h+1,z,'glowstone')
  block(x,5,z+1,'shroomlight')
for x in [-3,3]:
 for z in [-3,2]:block(x,5,z,'shroomlight')
block(0,5,-1,'red_bed[part=head,facing=north]')
block(0,5,0,'red_bed[part=foot,facing=north]')
act(60,'use',at=[0,5,0])
shot('a_nap',0,2.4,[2.2,6.7,1.5],[1.5,6.1,1.55],[0,5.35,-.25],f=76)
shot('b_boom',2.4,5.2,[4.4,8.4,1],[4.4,9.9,1],[0,5.5,1],f=80)
shot('c_crater',5.2,7.5,[2,11,4],[.5,10,3],[0,4,0],f=84)
save()
