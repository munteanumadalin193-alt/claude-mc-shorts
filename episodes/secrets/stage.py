"""Build the ChunkClue in-game illustrated sets."""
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
def meadow():
 fill(-32,1,-32,32,4,32,'stone');fill(-32,5,-32,32,5,32,'grass_block')
 for i in range(-25,26,4):
  for x,z in [(i,-15),(i,25),(-17,i),(17,i)]:
   h=rng.randrange(11,18)
   fill(x,6,z,x,h,z,'spruce_log')
   for j in range(4):
    w=[3,2,2,1][j]
    fill(x-w,h+j*2-3,z-w,x+w,h+j*2-2,z+w,'spruce_leaves[persistent=true]')
 for i in range(220):
  x,z=rng.randrange(-15,16),rng.randrange(-12,16)
  if abs(x)>6 or z<-5:block(x,6,z,rng.choice(['short_grass','poppy','dandelion','oxeye_daisy','cornflower']))
scene('wool',275,[0,6,9],[0,7.6,13])
meadow()
cmd('item replace entity @p weapon.mainhand with spyglass')
act(21,'look',at=[2,8,12],speed=7)
act(41,'look',at=[-5,8,12],speed=7)
act(61,'look',at=[0,8,0],speed=9)
act(69,'walk',to=[-1,6,6],speed=.68)
act(105,'look',at=[0,10,0],speed=6)
cmd('item replace entity @p weapon.mainhand with amethyst_shard',111)
act(140,'swing')
for s in [-1,1]:
 for z in [-2,2]:
  fill(s*2,6,z,s*2,7,z,'brown_terracotta')
  block(s*2,6,z,'blackstone')
# Sculpted ram, with projecting honey-coloured horns.
for y,w,l in [(8,2,3),(9,3,4),(10,3,4),(11,3,4),(12,2,3)]:
 fill(-w,y,-l,w,y,l,'blue_wool')
fill(-1,9,4,1,11,5,'gray_terracotta')
for s in (-1,1):
 block(s,10,6,'black_concrete')
 block(s,11,6,'white_concrete')
 fill(s*2,11,5,s*2,12,5,'yellow_terracotta')
 block(s*3,12,5,'yellow_terracotta')
 block(s*3,11,5,'orange_terracotta')
 block(s*3,10,5,'pink_terracotta')
fill(-1,9,6,1,9,6,'pink_concrete')
block(0,9,7,'brown_terracotta')
fill(-1,12,4,1,12,5,'blue_wool')
cmd('particle end_rod ~ ~10 ~5 1.9 1.6 1 .14 160 force',146)
cmd('fill ~-4 ~8 ~-5 ~4 ~13 ~6 red_wool replace blue_wool',151)
cmd('particle heart ~ ~12 ~5 1.5 1 .6 0 12 force',166)
shot('a_zoom',0,1.84,[1,7.4,12.5],[.1,7.52,10.16],[0,7.46,9],f=62)
shot('b_pan',1.84,3.74,[-2,7.3,11],[-.6,7.6,11.35],[0,7.23,9],f=68)
shot('c_ram',3.74,6.23,[-8,9,20],[-3,10,18],[0,9.2,2],f=72)
shot('d_spell',6.23,8.92,[1.5,8,17],[4,10,17],[0,9.8,3],f=74)
shot('e_red',8.92,12,[9,11,14],[10,10,9],[0,9.4,1],f=78)
save()
scene('cure',228,[0,6,0],[0,7.6,8])
meadow()
fill(-4,5,-4,4,5,4,'quartz_bricks')
for s in [-1,1]:
 fill(s*5,5,-5,s*5,5,5,'cyan_concrete')
 fill(-5,5,s*5,5,5,s*5,'cyan_concrete')
 for z in [-5,5]:
  fill(s*5,6,z,s*5,8,z,'oxidized_copper')
  block(s*5,9,z,'sea_lantern')
cmd('item replace entity @p weapon.mainhand with golden_apple')
act(7,'look',at=[-1,6,2],speed=5)
act(37,'look',at=[0,8,3],speed=6)
cmd('item replace entity @p weapon.mainhand with clock',49)
act(82,'look',at=[3,6,3],speed=7)
for i,x in enumerate([-3,-1,1,3]):
 t=95+i*5
 block(x,6,2,'red_bed[part=head,facing=north]',t)
 block(x,6,3,'red_bed[part=foot,facing=north]',t)
 act(t,'swing')
for i in range(6):
 block(i-3,6,-2,'iron_bars',121+i*5)
act(150,'look',at=[0,12,2],speed=5)
cmd('particle happy_villager ~ ~7 ~ 2 .6 2 0 35 force',166)
shot('a_apple',0,2.37,[1.6,7,2.66],[-.7,7.15,2.09],[0,7.04,0],f=60)
shot('b_time',2.37,4.61,[-1,7,2.38],[-1.4,7,1.5],[-.24,6.92,0],f=57)
shot('c_build',4.61,6.1,[.1,10,10],[1,11,10],[0,6.3,2],f=72)
shot('d_bars',6.1,7.98,[-2,9,-9],[.3,8,-8.85],[0,6.5,-2],f=73)
shot('e_over',7.98,10.7,[0,20,6],[0,21,1],[0,6,0],f=70)
save()
scene('machine',440,[0,6,4],[0,7.6,10])
p['slow']=[{'from':135,'to':242,'rate':8}]
meadow()
cmd('item replace entity @p weapon.mainhand with gold_block')
for x in [-1,1]:
 for z in [-1,1]:block(x,6,z,'gold_block',80)
for i,(x,z) in enumerate([(0,0),(0,1),(1,0),(-1,0),(0,-1)]):block(x,6,z,'cobblestone',90+i*2)
for x in [-1,1]:
 for z in [-1,1]:block(x,7,z,'cobblestone',104)
block(0,7,0,'diamond_block',115)
for x,z in [(0,0),(0,1),(1,0),(-1,0),(0,-1)]:block(x,8,z,'cobblestone',134)
cmd('particle flame ~ ~8 ~ 1 1 1 .12 75 force',142)
for j in range(17):
 w=5 if j<5 else 4 if j<9 else 3 if j<12 else 2 if j<15 else 1
 fill(-w,6+j,-w,w,6+j,w,'netherrack',147+j*2)
cmd('tp @p ~ ~6 ~18 180 0',141)
shot('a_phone',0,1.95,[2,7,7],[0,7.4,6.4],[0,7.11,4],f=64)
shot('b_field',1.95,3.87,[2,10,10],[-2,9,9],[0,6.6,1],f=65)
shot('c_base',3.87,5.77,[2.7,10,4],[0,9.5,4],[0,6.4,0],f=71)
shot('d_core',5.77,7.21,[-1.7,8.3,3.5],[.1,7.9,3.35],[0,7.46,0],f=76)
shot('e_tower',7.21,10.41,[7,12,17],[14,18,21],[0,10,0],[0,14,0],f=72)
# Transform the studio into a note-block sequencer after the tower shot.
fill(-13,6,-12,13,28,20,'air',217)
fill(-13,5,-12,13,5,20,'polished_blackstone',218)
fill(-11,6,-5,11,16,-5,'black_concrete',218)
cmd('time set 17500',219)
cmd('tp @p ~ ~6 ~4 180 0',220)
cmd('item replace entity @p weapon.mainhand with music_disc_cat',221)
for x in range(-4,5):
 block(x,6,0,'note_block',220)
 block(x,5,1,'sea_lantern',220)
 fill(x,6,-1,x,12,-1,'purple_stained_glass',221)
for s in [-1,1]:
 for x in [5,7]:
  fill(s*x,6,-2,s*x,14,-2,'amethyst_block',220)
  for y in [7,10,13]:block(s*x,y,-1,'pearlescent_froglight',221)
for i in range(40):
 t=226+i*5
 for x in range(-4,5):
  h=rng.randrange(1,6)
  fill(x,7,0,x,12,0,'air',t)
  fill(x,7,0,x,6+h,0,'magenta_concrete' if t<346 else 'cyan_concrete',t)
  block(x,6+h,0,'pearlescent_froglight',t)
 cmd(f'particle note ~{(i%9)-4} ~8 ~1 0 0 0 0 1 force',t)
act(243,'look',at=[-3,9,0],speed=5)
act(280,'look',at=[3,8,0],speed=5)
act(322,'look',at=[0,8,0],speed=5)
act(342,'swing')
cmd('tp @p ~ ~6 ~4 0 0',366)
act(365,'look',at=[0,7.5,9],speed=6)
shot('f_listen',11.5,13.65,[-2,7.7,8],[1,7.5,8],[0,7.3,4],f=67)
shot('g_waves',13.65,15.88,[-3,9,13],[0,9,12],[0,8.4,0],f=74)
shot('h_flip',15.88,18.08,[2,8,10.6],[-2,8,10.6],[0,8,0],f=76)
shot('i_final',18.08,20.8,[1,7.4,7.77],[0,7.4,6.5],[0,7.24,4],f=75)
save()
