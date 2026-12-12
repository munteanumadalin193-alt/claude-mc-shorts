"""Build the sets, original channel costume and camera tracks for Who Moved First."""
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
p=dict(name='signal',length=883,looks={'skin':'hood.png','model':'wide'},player={'pos':[0,6,2.5],'face':[0,7.55,-2.5]},setup=['time set 12450','weather clear'],events=[],actions=[],cameras=[],export={'width':1080,'height':1920,'fps':60})
def cmd(s,t=0):
 if t:p['events'].append(dict(t=t,cmd=s))
 else:p['setup'].append(s)
def fill(x,y,z,X,Y,Z,b,t=0):
 cmd('fill '+' '.join('~'+str(i) for i in [x,y,z,X,Y,Z])+' '+b,t)
def block(x,y,z,b,t=0):fill(x,y,z,x,y,z,b,t)
def act(t,a,**kw):p['actions'].append({'t':t,'do':a,**kw})
p['people']=[]
p['looks']['people']={}
base=im.copy()
for tag,x,z,coat,trim,eyes in [('rose',0,-2.5,'#bb2131','#ff955e','#fff4ba')]:
 im=base.copy()
 for y in range(64):
  for u in range(64):
   r,g,b,a=im.getpixel((u,y))
   if a and b>r and b>=45:im.putpixel((u,y),tuple(bytes.fromhex(coat[1:]))+(255,))
 d=ImageDraw.Draw(im)
 for u in [10,13]:rect(u,12,1,2,eyes)
 rect(8,8,8,1,trim);rect(11,9,2,1,trim)
 rect(16,20,24,2,trim);rect(16,28,24,1,trim)
 for u in [40,32]:rect(u,28 if u==40 else 60,16,1,trim)
 im.save(tag+'.png')
 p['people'].append(dict(id=tag,at=[x,6,z],yaw=0))
 p['looks']['people'][tag]=tag+'.png'
fill(-27,1,-27,27,4,27,'stone');fill(-27,5,-27,27,5,27,'grass_block')
fill(-2,5,-21,2,5,21,'packed_mud')
for i in range(125):
 block(rng.randint(-2,2),5,rng.randint(-16,14),rng.choice(['coarse_dirt','mud_bricks','rooted_dirt']))
for s in (-1,1):
 for z in [-13,-4,5,14]:
  x=8*s
  fill(x-3,6,z-3,x+3,10,z+3,'white_terracotta')
  fill(x-3,6,z-3,x+3,6,z+3,'stone_bricks')
  for u in [x-3,x+3]:
   for k in [z-3,z+3]:fill(u,6,k,u,10,k,'spruce_log')
  for k in [-2,2]:
   fill(x-s*3,7,z+k,x-s*3,8,z+k,'ochre_froglight')
   block(x-s*4,7,z+k,'oak_trapdoor[open=true,facing='+('east' if s==1 else 'west')+']')
  fill(x-3*s,6,z,x-3*s,8,z,'dark_oak_planks')
  for i in range(5):
   fill(x-4,10+i,z-4+i,x+4,10+i,z+4-i,'spruce_planks' if i%2 else 'dark_oak_planks')
  for k in [-3,3]:block(x-4*s,9,z+k,'lantern[hanging=true]')
  for k in range(-3,4):block(4*s,6,z+k,rng.choice(['fern','short_grass','oxeye_daisy','cornflower']))
 for z in [-9,-5,6,10]:
  fill(3*s,6,z,3*s,8,z,'spruce_fence');block(3*s,9,z,'lantern')
 for z in [-17,18]:
  fill(4*s,6,z,4*s,15,z,'spruce_log')
  for k in range(4):fill(4*s-3+k,12+2*k,z-3+k,4*s+3-k,13+2*k,z+3-k,'spruce_leaves[persistent=true]')
fill(-2,6,-19,2,17,-15,'stone_bricks')
fill(-1,13,-15,1,15,-15,'ochre_froglight')
for i in range(4):fill(-3+i,17+i,-20+i,3-i,17+i,-14-i,'dark_oak_planks')
def hand(t,who,item):cmd(f'item replace entity {who} weapon.mainhand with {item}',t)
# Two different instruments stay on opposite sides of the path.
for s in [-1,1]:
 block(s,5,s,'spruce_planks')
 block(s,6,s,'note_block[note=6]')
 block(s*2,5,s,'copper_bulb')
 block(s*2,6,s,'lantern')
fill(-2,6,17,2,15,20,'stone_bricks')
fill(-1,11,17,1,13,17,'ochre_froglight')
for i in range(4):fill(-3+i,15+i,16+i,3-i,15+i,21-i,'dark_oak_planks')
def sound(s,t):
 cmd(f'setblock ~{s} ~5 ~{s} redstone_block',t)
 cmd(f'setblock ~{s} ~5 ~{s} spruce_planks',t+4)
 cmd(f'particle minecraft:note ~{s} ~7.26 ~{s} 0 0 0 0.3 1 force',t+1)
def track(n,a,b,u,v,target,end=None,f=64):
 p['cameras'].append(dict(name=n,**{'from':a,'to':b},keys=[dict(t=a,pos=u,look=target,fov=f),dict(t=b,pos=v,look=end or target,fov=f)]))
act(62,'look',at=[1,6.6,1],speed=7)
act(115,'look',at=[0,7.55,-2.5],speed=10)
act(227,'look',at=[1,6.53,1],speed=10)
for t in [261,273]:
 act(t,'swing')
 sound(1,t)
act(282,'look',at=[0,7.58,-2.5],speed=10)
for t in [357,370]:sound(-1,t)
act(391,'look',at=[-1,6.5,-1],speed=8)
act(427,'look',at=[0,7.55,-2.5],speed=9)
act(613,'walk',to=[0,6,-1.22],speed=.42)
act(664,'stop')
# Return to the narrator's perspective between cuts.
cmd('tp @p ~ ~6 ~2.5 180 0',668)
act(670,'look',at=[0,7.55,-2.5],speed=9)
cmd('!walkmob tag:rose 0 1.1 0.064',713)
for t in [785,801,817]:sound(1,t)
track('a_face',6,68,[.22,7.44,.58],[.05,7.49,-.91],[0,7.25,-2.5],[0,7.48,-2.5],59)
track('b_alone',68,121,[.18,7.36,-.71],[.45,7.45,-1.06],[0,7.43,-2.5],f=60)
track('c_msg',123,180,[.47,7.14,-.57],[-.51,7.56,.26],[0,7.15,2.5],f=66)
track('d_street',171,233,[.7,12.5,5.78],[1.33,11.36,4.43],[0,6.2,0],f=70)
track('e_me',197,244,[.14,7.69,2.06],[.03,6.97,2.43],[1,6.52,1],f=70)
track('f_run',208,254,[.14,7.79,-2.1],[.14,7.1,-2.14],[-1,6.5,-1],f=69)
track('g_hit',243,290,[2.96,7.68,.25],[2.58,7.18,.04],[.47,6.94,1.74],f=72)
track('h_still',286,340,[-.42,7.35,.61],[.29,7.43,-.45],[0,7.18,-2.5],f=63)
track('i_reply',333,392,[-1.64,7.2,1.91],[-1.32,7.1,.84],[-.61,6.97,-1.56],f=70)
track('j_blue',395,454,[.06,7.39,.61],[-.45,7.49,.86],[0,7.43,2.5],f=57)
track('k_reverse',455,505,[0,7.58,-2.1],[0,7.58,-1.2],[0,7.03,2.5],f=70)
track('l_left',496,567,[.22,7.15,-1.1],[-.08,7.4,-.25],[0,7.24,2.5],f=61)
track('m_chat',557,612,[1.75,8.65,4.38],[1.19,8.02,4.12],[0,7.16,-.2],f=71)
track('n_close',607,664,[0,7.35,-2.1],[0,7.34,-2.4],[0,7.09,2.42],[0,7.44,-1.08],f=74)
track('o_me',674,712,[.41,7.13,-.69],[.23,7.21,.36],[0,7.03,2.5],f=64)
track('p_close',703,771,[0,7.36,2.19],[0,7.36,2.02],[0,7.17,-2.5],[0,7.51,1.05],f=72)
track('q_both',770,831,[2.42,10.95,2.96],[2.2,10.09,2.5],[.28,6.8,1.47],f=69)
track('r_last',809,867,[.38,7.33,2.15],[.01,7.56,2.11],[0,7.49,1.1],f=64)
p['events'].sort(key=lambda e:e['t'])
json.dump(p,open('signal.json','w'),indent=2)
