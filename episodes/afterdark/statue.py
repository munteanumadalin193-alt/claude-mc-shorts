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
scene('statue',854,[0,6,5],[0,16,-2])
p['setup'][0]='time set 12590'
fill(-30,3,-30,30,5,30,'grass_block')
fill(-4,5,-8,4,5,6,'moss_block')
for i in range(200):
 x,z=rng.randint(-17,17),rng.randint(-12,17)
 if abs(x)>5:block(x,6,z,rng.choice(['red_tulip','fern','short_grass','azure_bluet','poppy']))
for s in [-1,1]:
 for z in [-8,-2,4,10,16]:
  for x in [s*rng.randint(10,13),s*16]:
   h=rng.randint(14,18)
   fill(x,6,z,x,h,z,'spruce_log')
   for j in range(4):fill(x-3+j,h-4+2*j,z-3+j,x+3-j,h-3+2*j,z+3-j,'spruce_leaves[persistent=true]')
 for z in [-6,-2,2,5]:
  block(4*s,6,z,'stone_bricks');block(4*s,7,z,'lantern')
for x in range(-15,16,5):
 fill(x,6,-13,x,17,-13,'spruce_log')
 for j in range(4):fill(x-3+j,12+2*j,-16+j,x+3-j,13+2*j,-10-j,'spruce_leaves[persistent=true]')
# Lantern cottage, open window looking north
fill(-5,5,6,5,5,14,'spruce_planks')
for x in (-5,5):fill(x,6,6,x,10,14,'spruce_planks')
for z in [6,14]:
 fill(-5,6,z,5,10,z,'stripped_spruce_log')
 for x in [-5,-2,2,5]:fill(x,6,z,x,10,z,'dark_oak_log')
fill(-1,7,6,1,9,6,'air')
fill(-1,6,6,1,6,6,'dark_oak_planks')
for s in [-1,1]:
 x=3*s
 fill(x,7,6,x,8,6,'ochre_froglight')
 block(2*s,9,5,'lantern[hanging=true]')
 block(2*s,9,7,'lantern[hanging=true]')
 fill(s*4,6,13,s*4,9,13,'bookshelf')
 block(s*3,6,13,'barrel');block(s*3,7,13,'lantern')
for i in range(7):fill(-6+i,11+i,5,6-i,11+i,15,'dark_oak_planks' if i%2==0 else 'spruce_planks')
fill(-6,10,5,6,10,5,'dark_oak_planks')
fill(-3,6,10,-3,6,11,'air')
block(-3,6,10,'red_bed[facing=south,part=foot]');block(-3,6,11,'red_bed[facing=south,part=head]')
block(-4,6,11,'barrel');block(-4,7,11,'lantern')
fill(-1,6,9,2,6,12,'red_carpet')
# Carve the narrator's hood in stone. The glowing eyes face the bedroom.
def move(z,t=0):
 fill(-3,6,-8,3,22,5,'air',t)
 for x in [-1,1]:
  fill(x-1,6,z-2,x,10,z,'deepslate_tiles',t)
  fill(x-1,6,z-2,x,6,z,'polished_blackstone',t)
 fill(-2,11,z-2,1,15,z,'polished_deepslate',t)
 fill(-3,11,z-2,2,15,z,'deepslate_bricks',t)
 fill(-3,11,z-2,2,11,z,'polished_blackstone',t)
 fill(-3,15,z,2,15,z,'waxed_oxidized_copper',t)
 fill(-1,13,z,-1,15,z,'gold_block',t)
 fill(-3,16,z-4,2,21,z,'deepslate_tiles',t)
 fill(-3,16,z,2,21,z,'blue_terracotta',t)
 fill(-2,16,z,1,19,z,'black_concrete',t)
 fill(-1,20,z,0,20,z,'gold_block',t)
 for x in [-2,1]:fill(x,17,z,x,18,z,'sea_lantern',t)
move(-2)
move(-1,75)
cmd('tp @p ~3 ~6 ~1 125 27',110)
cmd('item replace entity @p weapon.mainhand with red_concrete',113)
act(126,'look',at=[1,5,0],speed=10)
act(148,'swing');fill(-2,5,0,1,5,0,'red_concrete',149)
cmd('time set 14500',172)
cmd('tp @p ~-2 ~6 ~10 90 22',175)
cmd('item replace entity @p weapon.mainhand with air',176)
cmd('!sleep -3 6 11',196)
move(0,227);cmd('time set 1200',228)
cmd('tp @p ~ ~6 ~8 180 -42',258)
for i in range(1,6):
 move(i,273+24*i)
 cmd('time set '+str(11900+230*i),273+i*24)
act(416,'look',at=[0,17,5],speed=11)
cmd('time set 14600',454)
act(479,'look',at=[-1,7.5,5],speed=6)
act(507,'look',at=[0,16,5],speed=10)
cmd('time set 12500',556)
cmd('tp @p ~ ~6 ~8 180 -30',563)
act(638,'look',at=[0,12,5],speed=7)
act(675,'look',at=[0,17,5],speed=11)
cmd('item replace entity @p weapon.mainhand with red_concrete',704)
act(708,'look',at=[0,6,6],speed=10)
act(739,'swing')
fill(-1,6,6,1,6,6,'red_concrete',740)
act(768,'walk',to=[-2,6,10],speed=.67)
cmd('time set 14500',779)
act(801,'stop')
cmd('!sleep -3 6 11',804)
def cam(n,a,b,xyz,to,look,end=None,f=66):
 p['cameras'].append(dict(name=n,**{'from':a,'to':b},keys=[dict(t=a,pos=xyz,look=look,fov=f),dict(t=b,pos=to,look=end or look,fov=f)]))
cam('a',6,60,[2.7,14,6-1.2],[.2,17.8,2.6],[-.5,17.92,-2],f=72)
cam('b',19,74,[9.96,14.53,4.61],[8.72,13.88,4.53],[-.15,9.1,1.65],f=81)
cam('c',78,128,[9.96,14.53,4.61],[8.72,13.88,4.53],[-.15,9.1,1.65],f=81)
cam('d',115,170,[1.75,8.42,4.25],[.64,8.87,3.28],[1.17,6.15,.36],f=75)
cam('e',174,225,[-.24,7.46,9.08],[-.71,7.49,9.88],[-2.8,6.92,10.68],f=73)
cam('f',231,277,[1.62,7.18,3.52],[.38,6.91,2.63],[-.45,6.48,0],f=76)
cam('g',268,340,[10.15,13.8,3.25],[9.37,12.18,3.04],[0,10.84,2.5],f=87)
cam('h',339,407,[10.8,12.47,4.83],[10,11.23,4.78],[0,10.85,4.4],f=84)
cam('i',397,452,[.27,7.42,8.45],[.06,7.67,7.55],[0,8.23,5],[0,8.65,5],77)
cam('j',436,495,[.38,7.4,5.81],[.1,7.54,6.3],[0,7.35,8],f=66)
cam('k',477,537,[6.5,18,9],[4.78,18.6,8.76],[-.5,18,5],f=66)
cam('l',507,554,[.25,7.47,5.74],[.05,7.55,6.66],[0,7.46,8],f=65)
cam('m',565,640,[-.46,18.16,5.58],[-.46,18.15,5.77],[0,13.6,10],[0,8,6.98],82)
cam('n',613,672,[.04,9.38,5.58],[.27,8.16,5.93],[0,7.38,8],f=75)
cam('o',659,717,[-.2,7.61,6.05],[.01,7.6,6.67],[0,7.45,8],f=64)
cam('p',708,766,[.9,7.5,5.74],[.4,7.24,5.61],[0,6.99,7.07],f=82)
cam('q',762,816,[1,7.31,7.1],[.4,7.8,8.66],[-.5,7,8.6],[-2.56,6.81,10.47],76)
cam('r',802,850,[-1.57,8.27,9.5],[-1.31,7.51,10.17],[-3,6.6,10.91],f=74)
cam('s',570,630,[10,15,9.4],[7.28,17.7,9.58],[0,14,4],[0,17.6,4],76)
save()
