"""Build the sets, original channel costume and camera tracks for The Third Knock."""
import json,random
from PIL import Image,ImageDraw
rng=random.Random(2126)
im=Image.new('RGBA',(64,64))
d=ImageDraw.Draw(im)
navy='#142350';edge='#234383';dark='#0a112d';gold='#ffbf17';light='#ffed73'
def rect(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
for x,y,w,h in [(0,0,32,16),(0,16,16,16),(16,16,24,16),(40,16,16,16),(16,48,16,16),(32,48,16,16)]:
 rect(x,y,w,h,navy)
 for _ in range(w*h//5):rect(x+rng.randrange(w),y+rng.randrange(h),1,1,rng.choice(['#182b61','#11204a']))
rect(8,10,8,6,dark);rect(9,11,6,5,'#040817')
for x in (10,13):rect(x,12,1,2,'#56ffff')
rect(8,8,8,1,edge);rect(11,8,2,3,gold);rect(10,9,4,1,light)
rect(40,8,8,1,edge);rect(40,9,1,6,edge);rect(47,9,1,6,edge)
rect(16,20,24,2,gold);rect(16,21,24,1,'#d78007');rect(21,20,2,6,gold);rect(22,20,1,5,light)
rect(30,20,2,7,gold);rect(32,24,1,4,light);rect(16,29,24,1,dark)
for x,y in [(40,16),(32,48)]:rect(x,y+5,16,1,gold);rect(x,y+12,16,1,gold);rect(x,y+13,16,3,dark)
for x,y in [(0,16),(16,48)]:rect(x,y+12,16,1,edge);rect(x,y+13,16,3,dark)
im.save('hood.png')
p=dict(name='knocks',length=770,looks={'skin':'hood.png','model':'wide'},player={'pos':[0,6,9],'face':[0,7,0]},setup=['time set 12750','weather clear'],events=[],actions=[],cameras=[],export={'width':1080,'height':1920,'fps':60})
def cmd(s,t=0):
 if t:p['events'].append(dict(t=t,cmd=s))
 else:p['setup'].append(s)
def fill(x,y,z,X,Y,Z,b,t=0):
 cmd('fill '+' '.join('~'+str(i) for i in [x,y,z,X,Y,Z])+' '+b,t)
def block(x,y,z,b,t=0):fill(x,y,z,x,y,z,b,t)
def act(t,a,**kw):p['actions'].append({'t':t,'do':a,**kw})
fill(-30,0,-28,30,4,28,'stone');fill(-30,5,-28,30,5,28,'grass_block')
for side in [-1,1]:
 for j in range(-5,6):
  for x,z in [(side*rng.randint(11,17),j*4),(j*4,side*rng.randint(16,20))]:
   h=rng.randint(11,17)
   fill(x,6,z,x,h,z,'spruce_log')
   for k in range(4):
    w=[3,2,2,1][k]
    fill(x-w,h-3+k*2,z-w,x+w,h-2+k*2,z+w,'spruce_leaves[persistent=true]')
 for z in range(-10,14,4):
  x=side*6
  fill(x,6,z,x,7,z,'mossy_cobblestone_wall')
  block(x,8,z,'lantern')
  for j in range(3):block(side*rng.randint(4,8),6,z+j,rng.choice(['fern','poppy','short_grass','blue_orchid']))
 for z in [-7,-3,2,6,10]:
  x=side*9
  fill(x-1,6,z,x+1,7,z,'stone_bricks');block(x,8,z,'stone_brick_slab')
  block(x,6,z+1,'soul_lantern')
fill(-5,6,-10,5,6,-10,'mossy_stone_bricks')
for x in [-5,-3,3,5]:
 fill(x,6,-10,x,10,-10,'polished_deepslate');block(x,11,-10,'lantern')
fill(-3,11,-10,3,11,-10,'stone_bricks')
for z in range(5,15):
 for x in range(-1,2):block(x,5,z,rng.choice(['coarse_dirt','rooted_dirt','packed_mud']))
# Marker and flower bed. Leave the centre glass as a sightline to the surface.
fill(-2,6,0,2,6,0,'stone_bricks')
fill(-1,7,0,1,8,0,'polished_blackstone_bricks')
fill(-1,9,0,1,9,0,'stone_brick_slab')
for x in [-2,2]:
 fill(x,6,0,x,7,0,'chiseled_stone_bricks');block(x,8,0,'lantern')
 block(x,6,1,'red_tulip');block(x,6,2,'fern')
fill(-1,5,1,1,5,3,'coarse_dirt')
block(0,5,2,'grass_block')
fill(0,5,3,0,5,4,'glass')
# A mine gallery under the path
fill(-1,1,1,1,4,15,'air')
fill(-1,0,1,1,0,15,'spruce_planks')
for z in [1,5,9,13]:
 for x in [-1,1]:
  fill(x,1,z,x,3,z,'stripped_spruce_log')
  block(x,3,z+1,'shroomlight' if x==1 else 'ochre_froglight')
 fill(-1,4,z,1,4,z,'dark_oak_log[axis=x]')
for z in [3,4,8,12]:
 block(0,0,z,'sea_lantern')
for x in [-3,3]:
 for z in [1,5,10]:block(x,6,z,'lantern')
cmd('item replace entity @p weapon.mainhand with dandelion')
act(6,'walk',to=[0,6,4],speed=.51)
cmd('tp @p ~ ~6 ~4 180 8',94)
act(66,'look',at=[0,7.7,0],speed=5)
act(149,'look',at=[0,6,2],speed=6)
for t in [174,591]:
 act(t,'swing');block(0,6,2,'dandelion',t+2)
 cmd('item replace entity @p weapon.mainhand with air',t+2)
act(210,'look',at=[-4,7,2],speed=5)
act(254,'look',at=[0,5,3],speed=7)
for t in [307,317,327]:act(t,'swing')
fill(-1,5,3,-1,5,4,'air',316);block(-1,4,4,'air',324)
block(0,6,2,'air',412)
cmd('item replace entity @p weapon.mainhand with dandelion',413)
fill(-1,5,3,-1,5,4,'coarse_dirt',425)
act(446,'look',at=[0,7.6,0],speed=6)
act(489,'look',at=[0,5,3],speed=5)
act(534,'look',at=[0,6,2],speed=6)
act(677,'look',at=[-4,7,2],speed=5)
act(729,'look',at=[0,5,3],speed=7)
def shot(name,start,end,a,b,target,finish=None,f=62):
 start,end=int(start*20)+5,int(end*20)+5
 p['cameras'].append(dict(name=name,**{'from':start,'to':end},keys=[dict(t=start,pos=a,look=target,fov=f),dict(t=end,pos=b,look=finish or target,fov=f)]))
shot('a_marker',0,3.3,[3.7,8.3,8.4],[1.9,7.5,6.7],[0,7.35,1],f=69)
shot('b_name',3.3,7.5,[0,7.92,3.55],[0,7.89,3.08],[0,7.87,0])
shot('c_flower',7.5,10.5,[3.65,7.44,1.92],[3.35,7.18,2.28],[0,6.93,3.1],[0,6.78,3.03],76)
shot('d_listen',10.5,13.4,[-.88,7.4,1.42],[.15,7.44,1.68],[0,7.39,4])
shot('e_below',13.4,16.8,[-.5,10.7,2],[-.75,9.2,2.4],[-.4,5.5,3.1],[-.75,5,3.4],73)
shot('f_tunnel',16.8,21.3,[0,2.1,14.5],[0,2.25,6.1],[0,2.15,1])
shot('g_glass',21.3,24,[0,1.55,2.74],[0,3.36,2.85],[0,5.25,3.4],[0,6.5,3.88],72)
shot('h_face',24,27,[0,3.5,2.54],[0,4.26,2.4],[0,7.39,4.15],f=42)
shot('i_repeat',27,30.7,[3.65,7.44,1.92],[3.35,7.18,2.28],[0,6.93,3.1],[0,6.78,3.03],76)
shot('j_warning',30.7,33.5,[0,2.45,2.6],[0,3.94,2.73],[0,6.7,3.85],[0,7.35,4.1],69)
shot('k_knocks',33.5,37,[-.88,7.4,1.42],[.15,7.44,1.68],[0,7.39,4])
p['events'].sort(key=lambda e:e['t'])
json.dump(p,open('knocks.json','w'),indent=2)
