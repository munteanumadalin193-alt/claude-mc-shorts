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
p=dict(name='echo',length=730,looks={'skin':'hood.png','model':'wide'},player={'pos':[-.64,6,-3],'face':[-.64,7.62,9]},setup=['time set 11450','weather clear'],events=[],actions=[],cameras=[],export={'width':1080,'height':1920,'fps':60})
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
for tag,x,z,coat,trim,eyes in [('rose',.64,-3,'#bb2131','#ff955e','#fff4ba'),('pine',-1.86,-3.48,'#117765','#61e9ba','#fff6aa'),('plum',1.86,-3.48,'#703e9a','#f89fff','#adeaff')]:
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
 for z in [-9,1,10]:
  fill(3*s,6,z,3*s,8,z,'spruce_fence');block(3*s,9,z,'lantern')
 for z in [-17,18]:
  fill(4*s,6,z,4*s,15,z,'spruce_log')
  for k in range(4):fill(4*s-3+k,12+2*k,z-3+k,4*s+3-k,13+2*k,z+3-k,'spruce_leaves[persistent=true]')
fill(-2,6,-19,2,17,-15,'stone_bricks')
fill(-1,13,-15,1,15,-15,'ochre_froglight')
for i in range(4):fill(-3+i,17+i,-20+i,3-i,17+i,-14-i,'dark_oak_planks')
def hand(t,who,item):cmd(f'item replace entity {who} weapon.mainhand with {item}',t)
team='@e[type=mannequin]'
def march(t,back=False):
 for guy in p['people']:
  x,_,z=guy['at']
  cmd(f"!walkmob tag:{guy['id']} {x} {z+(0 if back else 3)} 0.11",t)
act(14,'walk',to=[-.64,6,0],speed=.51)
march(22)
act(56,'look',at=[-.64,7.62,8],speed=6)
for t,item in [(108,'apple'),(169,'diamond'),(218,'air')]:
 hand(t,'@p',item);hand(t+18,team,item)
act(251,'look',at=[1,7.48,1.6],speed=5)
act(310,'look',at=[.65,6.8,.6],speed=6)
hand(305,'@e[tag=rose]','poppy')
act(358,'look',at=[-1,6.7,.6],speed=5)
hand(400,'@p','poppy')
act(457,'look',at=[1,7.5,1],speed=6)
for i in range(15):
 import math
 a=math.pi*(i+1)/15
 cmd(f'!face tag:rose {.64+5*math.sin(a):.3f} {5*math.cos(a):.3f}',498+i)
act(593,'look',at=[-.64,7.62,-6],speed=5)
cmd('!walkmob tag:rose .64 -6 0.105',603)
act(620,'walk',to=[-.64,6,-6],speed=.5)
def shot(name,start,end,a,b,target,finish=None,f=62):
 start,end=int(start*20)+5,int(end*20)+5
 p['cameras'].append(dict(name=name,**{'from':start,'to':end},keys=[dict(t=start,pos=a,look=target,fov=f),dict(t=end,pos=b,look=finish or target,fov=f)]))
shot('a_march',0,2.8,[.28,7.12,5.3],[0,7.46,7.24],[0,7,-3],[0,7,0],68)
shot('b_line',2.8,4.9,[-2.85,7.3,5.6],[-1.86,7,5.1],[0,7,0],f=73)
shot('c_apple',4.9,6.18,[-1.27,7,2.38],[-.96,6.99,2.12],[-.78,7,0],f=64)
shot('d_three',6.18,8,[1,7,7.45],[.08,7.18,7.02],[0,7,0],f=68)
shot('e_diamond',8,10.2,[.5,7.09,4.45],[-.3,7.02,3.9],[0,7,0],f=62)
shot('f_air',10.2,12.6,[-.4,7.1,6.96],[.62,7.4,7.25],[0,7,0],f=69)
shot('g_red',12.6,14.5,[.05,7.43,3.1],[.57,7.46,1.66],[.64,7.44,0],f=55)
shot('h_poppy',14.5,17,[.15,7.18,4.4],[.15,7.18,4.4],[0,7.05,0],f=60)
shot('i_hand',17,21.5,[-.06,7.1,3.85],[-.2,6.95,3.53],[-.13,7,0],f=66)
shot('j_eyes',21.5,24,[-1.47,7.48,2.22],[-.26,7.5,1.65],[-.64,7.46,0],f=57)
shot('k_turn',24,26.5,[.37,7.21,4.17],[.1,7.28,3.82],[0,7,0],f=65)
shot('l_wait',26.5,29,[-.1,7.36,3],[-.5,7.32,2.69],[-.64,7.24,0],f=55)
shot('m_follow',29,34.6,[0,7.33,4.42],[0,8.3,1],[0,7,0],[0,7,-6],66)
p['events'].sort(key=lambda e:e['t'])
json.dump(p,open('echo.json','w'),indent=2)
