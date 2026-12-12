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
def hand(item,t=0):
 cmd('item replace entity @p weapon.mainhand with '+item,t)
def pen():
 meadow()
 for s in [-1,1]:
  fill(-6,6,s*6,6,6,s*6,'oak_fence')
  fill(s*6,6,-6,s*6,6,6,'oak_fence')
  for j in [-5,0,5]:
   fill(j,6,s*6,j,7,s*6,'spruce_log')
   block(j,8,s*6,'lantern')
scene('eggs',2840,[0,6,0],[0,6,3])
pen()
p['watch']=['chicken']
p['player']['gamemode']='creative'
p['player']['pitch']=36
hand('egg')
act(1,'look',yaw=0,pitch=36,speed=10)
for t in range(8,2770,2):act(t,'use')
for t in range(100,2800,100):cmd('tp @e[type=chicken,distance=..10] ~23 ~6 ~18',t)
shot('a_throw',0,2,[2,7.5,4],[1,7.5,4],[0,7,0],f=68)
shot('b_ground',2,4,[-4,8,1],[-5,8,1],[0,6.8,1],f=73)
shot('c_hatch',4,6,[1,8,4],[0,7,4],[0,6,2],f=75)
shot('d_above',6,8,[3,8,2],[3,9,2],[0,6,2],f=74)
save()
scene('mine',275,[0,6,2],[0,7,0])
meadow()
fill(-9,6,-5,9,13,-5,'deepslate_tiles')
for s in [-1,1]:
 for i in [2,5,8]:
  fill(i*s,6,-4,i*s,12,-4,'stripped_spruce_log')
  fill(i*s,8,-3,i*s,9,-3,'shroomlight')
fill(-7,5,-4,7,5,5,'polished_andesite')
fill(-1,6,-1,1,7,0,'netherrack')
hand('golden_pickaxe[enchantments={efficiency:5}]')
for i,(x,y,z) in enumerate([(x,y,z) for z in (0,-1) for x in (-1,0,1) for y in (7,6)]):
 act(6+i*4,'mine',at=[x,y,z],id='nether'+str(i))
shot('a_hyper',0,2.82,[3.6,7.6,1.28],[3.16,7.53,.2],[0,6.94,1],f=72)
for t,name,tool in [(64,'b_gold','golden_pickaxe'),(129,'c_dark','netherite_pickaxe'),(194,'d_break','golden_pickaxe[damage=30]')]:
 fill(-1,6,-1,1,7,0,'air',t-2)
 fill(0,6,-1,0,7,0,'stone',t)
 hand(tool,t)
 act(t+1,'look',at=[0,7,0],speed=11)
 for i,(y,z) in enumerate([(7,0),(6,0),(7,-1),(6,-1)]):
  if name=='d_break' and i>=2:break
  if i==0:act(t+6,'mine',at=[0,y,z],id=name+'0')
  else:p['actions'].append({'after':name+str(i-1)+'.mined','delay':1,'do':'mine','at':[0,y,z],'id':name+str(i)})
 a,b=([3.8,7.25,.41],[3.37,7.3,.17]) if name=='d_break' else ([4.85,7.62,.96],[4.56,7.41,.8])
 shot(name,(t-4)/20,(t+58)/20,a,b,[0,6.95,1.21 if name=="d_break" else .77],f=75)
for t in range(60,255,20):cmd('kill @e[type=item]',t)
save()
scene('igloo',254,[0,16,2],[0,15,0])
meadow()
fill(-12,6,-12,12,15,12,'snow_block')
for j,w in enumerate([4,4,4,3,2]):
 fill(-w,16+j,-w,w,16+j,w,'snow_block')
 if w>=3:fill(1-w,16+j,1-w,w-1,16+j,w-1,'air')
for s in [-1,1]:
 fill(s*4,17,-1,s*4,17,1,'ice')
 block(s*2,16,-2,'redstone_torch')
block(-3,16,-1,'crafting_table');block(-3,16,0,'furnace[facing=east]')
fill(-1,16,-1,1,16,1,'white_carpet')
block(0,16,1,'red_carpet')
fill(-4,4,-6,4,9,4,'stone_bricks')
fill(-3,5,-5,3,8,3,'air')
fill(0,8,0,0,15,0,'air')
fill(0,8,0,0,14,0,'ladder[facing=south]')
block(0,15,0,'oak_trapdoor[half=top,facing=south,open=false]')
block(0,16,0,'white_carpet')
fill(-2,5,-3,2,7,-3,'iron_bars')
fill(-1,5,-5,-1,7,-4,'stone_bricks')
fill(2,5,-5,2,7,-4,'stone_bricks')
for x in [-3,3]:
 block(x,8,-2,'sea_lantern')
 block(x,8,1,'sea_lantern')
block(-1,5,-2,'polished_andesite')
block(-1,6,-2,'brewing_stand[has_bottle_0=true]')
block(2,5,-2,'chest[facing=south]')
cmd('item replace block ~2 ~5 ~-2 container.0 with golden_apple')
cmd('summon zombie_villager ~.5 ~5 ~-4 {Rotation:[0f,0f],NoAI:1b,PersistenceRequired:1b}')
p['player']['pitch']=50
act(9,'mine',at=[0,16,1]);act(24,'mine',at=[0,16,0])
act(43,'use',at=[0,15,0])
act(47,'walk',to=[0,16,.25],speed=.49)
act(64,'stop')
cmd('tp @p ~ ~15 ~.18 180 64',67)
act(68,'look',yaw=180,pitch=67,speed=8)
act(141,'look',at=[.5,6.6,-4],speed=7)
cmd("tp @p ~ ~5 ~.24 180 0",144);hand('golden_apple',146)
shot('a_rug',0,2.27,[2.46,18.45,1.2],[1.73,18.56,.62],[0,16.46,1],f=80)
shot('b_hatch',2.27,3.66,[.35,18.4,.23],[.47,17.84,.71],[0,15.7,0],f=70)
shot('c_down',3.66,7.39,[0,15,.1],[0,6,.1],[0,5,0],f=76)
p['cameras'][-1]['pov']=True
shot('d_treat',7.39,8.85,[1.22,6.98,-1.2],[.45,6.78,-1.34],[.23,5.87,.04],f=67)
shot('e_cell',8.85,10.51,[-.9,6.64,.85],[-.69,6.75,-.49],[-.04,6.35,-3.4],f=73)
cmd('tp @p ~2 ~5 ~2 180 0',214)
shot('f_lab',10.7,12.18,[-.89,6.72,.93],[-.44,6.62,.1],[-.47,6.3,-2.57],f=76)
save()
scene('arena',208,[0,6,3],[0,6.3,-1])
pen()
cmd('difficulty hard');cmd('gamerule natural_health_regeneration false')
p['watch']=['rabbit']
cmd('execute positioned ~ ~6 ~-3 run summon rabbit ~ ~ ~ {RabbitType:99}',16)
act(17,'look',entity='rabbit',speed=8)
shot('a_spawn',0,1.75,[.45,6.6,-1.32],[.85,6.65,-.43],[0,6.42,-3],[0,6.46,-2],69)
shot('b_rush',1.75,3.88,[4.75,7.21,.52],[4.66,6.81,2.21],[0,6.53,1.45],[0,6.6,3],f=80)
shot('c_view',3.88,6.32,[1.93,6.68,2],[2.57,6.75,3],[0,6.6,3.53],f=85)
shot('d_eyes',6.32,9.65,[0,7.2,4],[0,7.2,4],[0,6.4,2],f=75)
p['cameras'][-1]['pov']=True
save()
