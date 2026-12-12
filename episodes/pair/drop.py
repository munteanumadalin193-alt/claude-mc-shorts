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
scene('drop',604,[0,38,0],[0,39,9])
cmd('gamerule natural_health_regeneration false')
fill(-41,4,-41,41,5,41,'grass_block')
for x in range(-28,30,5):
 for u,v in [(x,-14),(x,16),(16,x),(-16,x)]:
  h=rng.randint(10,14)
  fill(u,6,v,u,h,v,'cherry_log')
  fill(u-2,h-1,v-2,u+2,h+1,v+2,'cherry_leaves[persistent=true]')
  fill(u-1,h+2,v-1,u+1,h+2,v+1,'cherry_leaves[persistent=true]')
for i in range(160):
 x,z=rng.randint(-14,14),rng.randint(-14,14)
 if max(abs(x),abs(z))>6:block(x,6,z,rng.choice(['short_grass','poppy','cornflower','white_tulip']))
for i,m in [(7,'deepslate_tiles'),(6,'quartz_block'),(5,'light_blue_concrete'),(4,'smooth_quartz'),(3,'polished_deepslate')]:
 fill(-i,5,-i,i,5,i,m)
for s in [-1,1]:
 x=3*s
 fill(x,6,-3,x,39,-3,'cyan_concrete')
 for j in range(6,39,2):block(x,j,-3,'white_concrete' if (j-6)%8 else 'yellow_concrete')
 fill(x,6,-4,x,39,-4,'dark_prismarine')
 fill(x,39,-3,x,40,-3,'ochre_froglight')
 for z in [-7,7]:
  fill(s*7,6,z,s*7,8,z,'polished_deepslate')
  block(s*7,9,z,'lantern')
fill(-3,37,-3,3,37,-3,'dark_prismarine')
fill(-1,37,-2,1,37,-2,'gold_block')
fill(-1,37,-1,1,37,-1,'quartz_block')
block(0,37,0,'gold_block')
def camera(n,a,b,start,end,aim,aim2=None,f=66):
 p['cameras'].append(dict(name=n,**{'from':a,'to':b},keys=[dict(t=a,pos=start,look=aim,fov=f),dict(t=b,pos=end,look=aim2 or aim,fov=f)]))
for i,(n,mat,item) in enumerate([('a','hay_block','hay_block'),('b','honey_block','honey_block'),('c','powder_snow','powder_snow_bucket'),('d','powder_snow','leather_boots')]):
 k=i*145
 if i:
  block(0,37,0,'gold_block',k)
  cmd('tp @p ~ ~38 ~ 0 0',k+1)
  cmd('effect give @p instant_health 1 5 true',k+4)
 fill(-2,5,-2,2,5,2,mat,k)
 cmd('item replace entity @p weapon.mainhand with '+item,k+3)
 if i==3:cmd('item replace entity @p armor.feet with leather_boots',k+30)
 cmd('item replace entity @p weapon.mainhand with air',k+43)
 act(k+34,'look',yaw=0,pitch=55,speed=8)
 block(0,37,0,'air',k+55)
 act(k+92,'look',yaw=-9,pitch=0,speed=9)
 if i==2:act(k+114,'jump')
 if i==3:act(k+108,'walk',to=[0,6,2],speed=.47)
 camera(n+'1',k+9,k+53,[-1.65,39.5,3.42],[.24,39.08,2.32],[0,38.86,0],f=64)
 camera(n+'2',k+13,k+53,[3.9,12,5.3],[1.56,10.95,5.1],[0,5.86,0],f=75)
 camera(n+'3',k+48,k+89,[1.3,42,2.8],[.4,39,2.1],[0,37.3,0],[0,5,0],f=84)
 camera(n+'4',k+65,k+106,[2,7.2,4.3],[-.26,7.58,4.02],[0,7.87,0],[0,6.7,0],f=75)
 camera(n+'5',k+95,k+141,[-1.32,7.01,3.36],[.35,6.8,2.76 if i!=3 else 4.55],[0,6.47 if i==2 else 6.91,0],[0,6.62 if i==2 else 6.98,1.5 if i==3 else 0],67)
save()
