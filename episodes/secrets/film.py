from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from math import *
import numpy as np,random,sys,subprocess as sp
from pathlib import Path
W,H=1080,1920
navy='#090d27';gold='#ffdc39';cyan='#5cffff';pink='#ff6797'
def sat(x):return min(1,max(0,x))
def smooth(x):x=sat(x);return x*x*(3-2*x)
def ease(x):return 1-(1-sat(x))**3
@lru_cache(None)
def font(n,small=False):
 path='/usr/share/fonts/truetype/artifacts/'+('montserrat/Montserrat_700Bold.ttf' if small else 'barlow-condensed/BarlowCondensed_700Bold.ttf')
 return ImageFont.truetype(path if Path(path).exists() else "DejaVuSans-Bold.ttf",n)
def txt(s,x,y,n,color='white',border=0,small=False,limit=895):
 f=font(n,small)
 if f.getlength(s)>limit:f=font(int(n*limit/f.getlength(s)),small)
 if border:D.text((x,y+7),s,font=f,anchor='mm',fill=navy,stroke_width=border,stroke_fill=navy)
 D.text((x,y),s,font=f,anchor='mm',fill=color,stroke_width=border,stroke_fill=navy)
def rect(x,y,w,h,c,r=0):
 if h<1 or w<1:return
 if r:D.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=c)
 else:D.rectangle((x,y,x+w,y+h),fill=c)
def line(a,b,c,w):D.line((a,b),c,int(w))
def disk(x,y,r,c):D.ellipse((x-r,y-r,x+r,y+r),c)
def star(x,y,r,c):
 D.polygon([(x+r*(1 if i%2==0 else .28)*cos(pi*i/4),y+r*(1 if i%2==0 else .28)*sin(pi*i/4)) for i in range(8)],c)
@lru_cache(6)
def sky(k):
 a,b=[('#0b2475','#137eed'),('#1478bf','#90effa'),('#082952','#139ca1'),('#411738','#ed542e'),('#171036','#712dbf')][k]
 a,b=[np.array(bytes2(s)) for s in [a,b]]
 y,x=np.mgrid[0:480,0:270];w=np.clip(1-((x-135)/201)**2-((y-196)/201)**2,0,1)
 a=(a[None,None,:]+(b-a)*w[:,:,None]).astype('uint8')
 return Image.fromarray(a).resize((W,H),Image.Resampling.BILINEAR)
@lru_cache(None)
def bytes2(c):return tuple(bytes.fromhex(c[1:]))
@lru_cache(None)
def tone(c,q):return tuple(min(255,round(v*q)) for v in bytes2(c))
def bg(k,t):
 global I,D
 I=sky(k).copy();D=ImageDraw.Draw(I)
 rng=random.Random(187)
 if k==1:
  for i in [6,7,8,9,0,1,2,3,4,5]:
   x=(rng.randrange(1500)+t*15)%1500-250;y=rng.randrange(50,735)
   rect(x,y,245,39,'#baf6fd');rect(x+55,y-30,114,32,'#baf6fd')
  for j,c in enumerate(['#68c7bc','#339f99','#227a77']):
   for i in range(-1,14):
    h=930+j*77+rng.randrange(-160,30);rect(i*90,h,90,1920-h,c)
  rect(0,1140,W,780,'#70bf52')
  for i in range(110):rect(rng.randrange(W),rng.randrange(1140,H),rng.randrange(20,86),11,rng.choice(['#8dcf54','#5daa50']))
 else:
  for j in range(0,17):
   y=1040+((j*39+30*t)%670)**1.12*.63
   line((0,y),(1080,y),['#185cc3','','#107887','#ae3835','#512685'][k],2)
  for j in range(-9,10):line((540+j*52,1040),(540+j*380,1920),['#185cc3','','#107887','#ae3835','#512685'][k],2)
 for i in range(52):
  x=rng.randrange(W);y=(rng.randrange(H)-t*rng.uniform(14,65))%H
  r=rng.randint(2,7)*(1+.4*sin(3*t+i))
  if i%6==0:star(x,y,2*r,'#fff4b4')
  else:rect(x,y,r,r,['#83d8ff','#e5ffff','#54e6d5','#ffac56','#bd86ff'][k])
def burst(t,x,y,c):
 if not 0<=t<.7:return
 for i in range(34):
  a=i*2.4;r=(230+i%8*51)*ease(t/.7)
  rect(x+cos(a)*r,y+sin(a)*r+210*t*t,25*(1-t),25*(1-t),[gold,'white',c][i%3])
# Oblique projection of independently moving solids.
def world(x,y,scale,angle=.55,elev=.44):
 global X,Y,S,A,B,E,F,faces
 X,Y,S,A,B,E,F=x,y,scale,cos(angle),sin(angle),sin(elev),cos(elev)
 faces=[]
def pt(x,y,z):
 return X+S*(A*x-B*z),Y+S*(E*(B*x+A*z)-F*y)
def cub(x,y,z,w,h,d,c):
 if h<=0:return
 v=[pt(x+u*w*.5,y+v*h,z+r*d*.5) for v in [0,1] for r in [-1,1] for u in [-1,1]]
 faces.append(((B*x+A*z)*F+(y+h*.5)*E,v,c))
def draw():
 for _,v,c in sorted(faces,key=lambda a:a[0]):
  for ids,q in [((1,3,7,5),.65),((3,2,6,7),.91),((4,5,7,6),1.15)]:
   p=[v[i] for i in ids];D.polygon(p,tone(c,q),outline=tone(c,.52),width=2)
def island(n,grass=True):
 r=random.Random(68)
 for x in range(-n,n+1):
  for z in range(-n,n+1):
   cub(x,-.69,z,.996,.69,.996,r.choice(['#75412f','#875034','#925437']) if grass else '#263d65')
   cub(x,0,z,1,.16,1,r.choice(['#96de42','#8bce37','#96d342']) if grass else '#5783b0' if (x+z)%2 else '#6c9ac4')
def icon(x,y,s,a):
 # Rotating inspection lens.
 vx,vy=cos(a),sin(a)
 for i,c,w in [(0,navy,126),(0,'#4e65a7',85),(0,'#253572',48)]:
  line((x+140*s*vx,y+140*s*vy),(x+448*s*vx,y+448*s*vy),c,w*s)
 for r,c in [(293,navy),(274,'#ef8e15'),(260,gold),(222,navy),(207,'#45e2fc'),(187,'#19a5ee')]:disk(x,y,s*r,c)
 world(x,y+26*s,173*s,.55+.18*sin(t*3),.46)
 cub(0,-.47,0,1,.67,1,'#ab5f31');cub(0,.2,0,1,.28,1,'#8dda23');draw()
 star(x-150*s,y-157*s,44*s,'white')
def sheep(u,s,red=False):
 x=530+40*sin(2*u);y=1188-230*s+9*sin(u*5)-130*max(0,sin(pi*sat((u-3.92)/.64)))
 def ball(a,b,r,c):disk(x+s*a,y+s*b,r*s,c)
 wool=('#a51f42','#f33a4d','#ff7580') if red else ('#1536a0','#275fff','#5ab3ff')
 D.ellipse((x-290*s,1180,x+250*s,1227),'#498647')
 for a in [-202,-117,87,167]:
  rect(x+(a-23)*s,y+66*s,50*s,158*s,'#39253b',9)
  rect(x+(a-24)*s,y+182*s,56*s,51*s,navy,9)
 for q,c in [(16,navy),(0,wool[0]),(-19,wool[1])]:
  for i in range(13):
   a=2*pi*i/13
   ball(190*cos(a),100*sin(a)+q*.65,94+q,c)
  ball(0,0,166,c)
 for a,b in [(-185,-88),(-111,-135),(-27,-143),(51,-128),(-218,-11)]:
  ball(a,b,45,wool[2]);ball(a+13,b+17,43,wool[1])
 for a in [-1,1]:
  ball(142+123*a,-80,61,navy);ball(142+123*a,-80,49,'#f7ac54');ball(142+123*a,-80,30,'#aa4b23');ball(142+120*a,-87,17,'#ffcf6c')
 ball(142,-31,121,navy);ball(142,-31,109,'#453148')
 for a in [103,181]:
  ball(a,-42,26,'white');ball(a+6,-40,16,navy);ball(a+1,-48,6,'white')
 for a in [122,162]:ball(a,12,28,'#ffbbb3')
 ball(142,1,13,navy)
 for a in [75,131,185]:ball(a,-133,46,wool[2]);ball(a,-120,41,wool[1])
def clock(u):
 r=270+12*sin(u*4)
 for a,c in [(r+45,navy),(r+30,gold),(r+9,'#af632f'),(r,'#152343')]:disk(540,820,a,c)
 for i in range(60):
  a=pi*i/30
  line((540+(r-12)*cos(a),820+(r-12)*sin(a)),(540+(r-(50 if i%5==0 else 28))*cos(a),820+(r-(50 if i%5==0 else 28))*sin(a)),gold if i%5==0 else 'white',10 if i%5==0 else 5)
 for a,l,w,c in [(u*3-1,197,14,cyan),(u*.39-1.9,125,27,'white')]:
  line((540,820),(540+l*cos(a),820+l*sin(a)),c,w)
 disk(540,820,23,gold)
def lab(u):
 world(540,1050,76+5*sin(u*1.9),.57+.26*sin(.85*u),.57)
 island(4,False)
 for i in [6,7,8,9,0,1,2,3,4,5]:
  x,z=(i-2.5,-2) if i<6 else ((i-7.5)*1.6,1)
  h=ease((u-.06-((i+4)%10)*.252)*6)
  if h:
   if i<6:
    for j in [-.29,.29]:cub(x+j,.16,z,.12,2.58*h,.13,'#daeefb')
    for j in [.4,1.73]:cub(x,.16+j*h,z,1,.13*h,.17,'#abb7d4')
   else:
    for j in [0,1]:
     cub(x,.17,1+j,.92,.33*h,.97,'#8d492c')
     cub(x,.17+.33*h,1+j,.92,.33*h,.97,'#f94c5b')
    cub(x,.17+.66*h,1,.91,.16*h,.53,'#ffffff')
 draw()
def reactor(u):
 world(540,956,127+6*sin(t*3),.58+.22*sin(t*2),.48)
 island(2)
 blocks=[(i,0,j,'#ffcb22' if i*j else '#8997ab') for i in [-1,1,0] for j in [-1,1,0]]+[(x,1,z,'#8291a8') for x in [-1,1] for z in [-1,1]]+[(0,1,0,'#20eaf2')]+[(i,2,j,'#9296ad') for i in range(-1,2) for j in range(-1,2) if not i*j]
 for i,(x,y,z,c) in enumerate(blocks):
  h=ease((u-i*.119)/.44)
  if h:cub(x,y+.16+5*(1-h),z,.98,.98,.98,c)
 draw()
def spire(u):
 world(540,1070,53+5*sin(2*u),.56+.23*sin(2*u),.33)
 island(5)
 r=random.Random(354)
 for j in range(13):
  w=4 if j<3 else 3 if j<8 else 2 if j<11 else 1
  for x in range(-w,w+1):
   for z in range(-w,w+1):
    if x not in [-w,w] and z not in [-w,w] and j not in [2,7,10,12]:continue
    h=ease((u-j*.108-r.random()*.22)/.26)
    c=r.choice(['#81223b','#b33242','#7d2437','#c94246','#672338'])
    if h:cub(x,j+.16,z,.996,h,.996,c)
 draw()
samples=np.load('flip.npy')
wave=np.array([np.sqrt((a*a).mean()) for a in np.array_split(samples,47)])
wave=wave/wave.max()
def audio(u):
 phase=smooth((t-35.06)/.65)
 ratio=cos(pi*phase)
 rect(95,462,890,705,navy,68);rect(110,477,860,675,'#24174e',56)
 txt('SOUND TEST' if t<33.4 else 'ORIGINAL DEMO',540,563,38,cyan,small=True)
 for i,v in enumerate(wave):
  x=540+(i-23)*17*ratio
  a=sin(i*.4+t*10)
  h=18+v*(140+30*a) if t<34 else 15+145*v
  rect(x-5,801-h,11,h*2,cyan if i%3 else pink,4)
 if 34.09<=t<35.06 or 35.79<=t<36.87:
  x=141+798*sat((t-(34.09 if t<35.06 else 35.79))/.87)
  line((x,614),(x,995),gold,5);disk(x,615,11,gold)
 txt('LISTEN CLOSELY' if t<3.34 else 'FAN THEORY' if t<33.4 else ('REVERSED' if t<35.06 else 'FORWARD'),540,1065,60,gold,small=True)
def potion(u):
 world(540,1100,142,.67+.25*sin(2*u),.4)
 for j,(w,h,c,y) in enumerate([(2,.35,'#773bd7',0),(2.45,1.03,'#ac4bff',.35),(2,.4,'#ef88ff',1.38),(1,.65,'#8cf6ff',1.78),(1.37,.26,'#efffff',2.43),(.84,.38,'#d68a4a',2.69)]):
  cub(0,y+.16*sin(4*u),0,w,h,w,c)
 draw()
 for i in range(9):star(540+sin(7*i+u)*264,660-(t*145+i*61)%266,14+7*cos(i+u*6),gold)
def card(s,y=410,c=gold):
 txt(s,540,y,84,c,8)
captions=[
 (0,'FOUR SECRETS'),(1.64,'HEAR THE LAST?'),
 (3.34,'AN EVOKER'),(4.52,'BLUE SHEEP'),(5.59,'OUTSIDE COMBAT'),(6.32,'WOLOLO!'),(7.27,'RED SHEEP'),(8.27,'HIDDEN TRIBUTE'),(9.44,'AGE OF EMPIRES'),
 (11.16,'JAVA EDITION'),(12.1,'ZOMBIE VILLAGER'),(13.41,'3–5 MINUTES'),
 (15.35,'NEARBY BEDS'),(16.38,'IRON BARS'),(17.42,'SAVE SECONDS'),(18.5,'ONLY 14 BLOCKS'),
 (20.48,'POCKET EDITION'),(22.18,'BRING IT HERE'),(23.81,'GOLD + COBBLE'),(25.17,'REACTOR CORE'),(26.92,'NETHERRACK TOWER'),(28.52,'IN THE OVERWORLD'),
 (29.8,'ENDERMAN SOUNDS'),(31.3,'ENGLISH?'),(32.46,'PLAYED BACKWARDS'),(33.41,'TRY THIS'),(34.09,'WHAT WORD?'),(35.06,'FLIP IT'),(35.79,'“HIYA!”'),(36.87,'HEAR IT?'),(37.36,'NOW YOU KNOW')]
def frame(n):
 global t
 t=n/60
 k=sum(t>=v for v in [3.34,11.16,20.48,29.8])
 bg(k,t)
 if k==0:
  if t<1.64:
   icon(503,790,1.02+.4*exp(-t*6)+.11*sin(t*4),.7+.12*sin(3*t))
   burst(t,540,750,gold)
  else:
   audio(t)
 elif k==1:
  u=t-3.34
  scale=1.11+.17*sin(2*u) if u<2.25 else (.92 if u<3.93 else 1.28-.18*sin(2*u))
  sheep(u,scale,u>=3.93)
  if 5.58<t<7.29:
   for i in range(25):
    a=i*.67+t*3;r=330+48*sin(i+4*t)
    star(540+r*cos(a),804+280*sin(a),8+17*abs(sin(i+6*t)),[gold,'white',cyan][i%3])
  burst(t-7.27,540,800,pink)
  if t>8.36:
   card('BLUE  TO  RED',434)
 elif k==2:
  if t<13.41:potion(t-11.16)
  elif t<15.35:clock(t-13.41)
  else:
   lab(t-15.35)
   if t<18.5:card('9 × 9 × 9',525,cyan)
   else:
    card('6 + 8 = 14',489);txt('6 BARS    +    4 BEDS',540,602,41,'white',4,True)
    burst(t-18.5,540,695,gold)
 elif k==3:
  if t<23.81:
   rect(236,399,608,788,navy,69);rect(257,419,566,747,'#535879',53);rect(279,475,522,623,'#89e6ff',12)
   rect(473,443,134,14,navy,7);disk(540,1132,21,navy)
   world(540,905,70,.65+.2*sin(t*2),.49);island(2)
   cub(0,.14,0,.55,1.23,.55,'#985130');cub(0,1.37,0,2,1.42,2,'#559f22');cub(0,2.79,0,1.23,.48,1.23,'#73bf27');draw()
   if t>22.18:
    rect(279,475,522,623,'#7c1836',12)
    world(540,940,64,.69,.49)
    for j in range(5):cub(0,j,0,4-.64*j,.99,4-.64*j,'#cd4348' if j%2 else '#952a41')
    draw();burst(t-22.18,540,747,gold)
  elif t<26.92:reactor(t-23.81)
  else:spire(t-26.92);burst(t-27.64,540,755,gold)
 elif t<31.5:
  y=860+22*sin(t*5)
  for r,c in [(337,navy),(316,cyan),(292,navy),(260,'#452184')]:
   D.arc((540-r,y-r,540+r,y+r),180,360,c,width=36)
  for d in [-1,1]:
   x=540+d*295
   rect(x-85,y-71,170,242,navy,54);rect(x-69,y-55,138,202,'#ac69fb',45)
   rect(x-46,y-33,92,156,'#6d2daf',30)
   rect(x-27,y-13,54,114,cyan,20)
  for j in range(15):
   h=36+110*abs(sin(t*8+j*.68))*exp(-((j-7)/6)**2)
   rect(535+(j-7)*26,y-h,15,2*h,cyan if j%3 else pink,6)
  txt('FAN THEORY',540,1122,58,gold,6,True)
 else:audio(t-29.8)
 label=['CHUNKCLUE','01    /    EASTER EGG','02    /    CURE TIMER','03    /    REMOVED','04    /    SOUND MYTH'][k]
 rect(179,208,722,102,navy,24);txt(label,540,257,43,gold,0,True,650)
 st,cap=next(c for c in reversed(captions) if c[0]<=t)
 size=int(119+10*sin(pi*sat((t-st)/.18)))
 txt(cap,517,1330,size,gold if t<3.34 or st in [6.32,9.44,13.41,18.5,25.17,35.79] else 'white',10,limit=875)
 rect(125,1452,780,12,navy,6);rect(125,1452,780*(t/38),12,gold,6)
 return I
if __name__=='__main__':
 if 'test' in sys.argv:
  m=Image.new('RGB',(180*5,320*4))
  for i,t0 in enumerate([.4,2,4.7,6.83,7.62,9.6,11.9,14.3,16.8,19.8,21.6,23,24.6,26.7,27.8,29,31,34.4,35.4,36.2]):
   m.paste(frame(int(t0*60)).resize((180,320)),(180*(i%5),320*(i//5)))
  m.save('layout.jpg',quality=95)
 else:
  p=sp.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -i score.wav -af volume=-2dB -c:v libx264 -preset veryfast -crf 16 -threads 5 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ChunkClue-Secrets.mp4'.split(),stdin=sp.PIPE)
  for n in range(2280):p.stdin.write(frame(n).tobytes())
  p.stdin.close();assert p.wait()==0
