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
scene('alarm',660,[0,6,-2],[0,6.4,2])
fill(-21,3,-21,21,5,21,'deepslate_tiles')
for s in [-1,1]:
 for k in range(-14,15):
  for x,z in [(k,s*13),(s*13,k)]:
   h=rng.randint(9,16)
   fill(x,6,z,x,h,z,rng.choice(['tuff_bricks','polished_deepslate','deepslate_bricks','gray_terracotta']))
   if k%3==0:
    fill(x,6,z,x,h,z,'dark_prismarine')
    block(x,h,z,'sea_lantern')
   if k%2:
    fill(round(x*.85),6,round(z*.85),round(x*.85),rng.randint(7,10),round(z*.85),'amethyst_block')
    block(round(x*.77),6,round(z*.77),'verdant_froglight')
for i,m in [(9,'polished_deepslate'),(8,'cyan_concrete'),(7,'sea_lantern'),(6,'dark_prismarine'),(5,'polished_blackstone'),(4,'smooth_quartz')]:
 fill(-i,5,-i,i,5,i,m)
for x in [-6,6]:
 for z in [-6,6]:
  fill(x,6,z,x,11,z,'polished_blackstone_bricks')
  fill(x,8,z,x,9,z,'sea_lantern')
  block(x,12,z,'amethyst_cluster')
fill(-1,5,-3,1,5,-1,'yellow_concrete')
block(0,5,-2,'gold_block')
fill(-3,5,0,3,5,0,'deepslate_tiles')
fill(-1,5,2,1,5,3,'polished_blackstone')
block(0,6,3,'redstone_lamp')
block(0,6,2,'sculk_sensor')
def camera(n,a,b,start,end,aim,aim2=None,f=66):
 p['cameras'].append(dict(name=n,**{'from':a,'to':b},keys=[dict(t=a,pos=start,look=aim,fov=f),dict(t=b,pos=end,look=aim2 or aim,fov=f)]))
for i,(n,m) in enumerate(zip('abcde',['air','glass','obsidian','red_wool','air'])):
 k=125*i
 if i in [1,2,3]:
  fill(-1,6,0,1,8,0,m,k+4)
  cmd('item replace entity @p weapon.mainhand with '+m,k+6)
 if i==4:
  block(0,6,0,'air',k+4)
  cmd('item replace entity @p weapon.mainhand with air',k+6)
 act(k+8,'look',at=[2.5,7,-.6],speed=9)
 act(k+38,'look',at=[0,6.1,1],speed=9)
 act(k+57,'jump')
 for t in range(72,95,3):cmd('execute if block ~ ~6 ~3 redstone_lamp[lit=true] run experience add @p 1 levels',k+t)
 act(k+102,'look',at=[-2,7,0],speed=10)
 camera(n+'1',k+9,k+52,[2.18,7.2,-.65],[1.26,7.05,-.48],[0,6.99,-2],f=70)
 camera(n+'2',k+7,k+60,[3.6,9.67,4.15],[2.4,8.9,3.14],[0,7.15,0],f=72)
 camera(n+'3',k+41,k+94,[4.33,11.91,-4.51],[4.42,9.24,-4.94],[0,6.59,-1.08],[0,6.96,-1.33],68)
 camera(n+'4',k+57,k+113,[-2.35,8.85,4.96],[-1.22,7.85,4.62],[0,6.52,2.03],[0,6.5,2.44],68)
 camera(n+'5',k+68,k+122,[2.89,7.48,2.13],[1.69,7.29,2.56],[0,6.48,2.37],f=65)
camera('gap',515,566,[.01,6.54,1.24],[0,6.54,.65],[0,6.48,0],f=77)
camera('wide',8,57,[8.89,11.1,4.15],[7.92,12.56,3.72],[0,6.15,.23],f=79)
save()
