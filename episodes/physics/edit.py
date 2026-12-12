"""Assemble the continuous 60 fps episode from its originals without intermediate re-encoding."""
import json,subprocess as sp,sys
from pathlib import Path
from PIL import ImageFont
subs=r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,DejaVu Sans,90,&H00FFFFFF,&H00FFFFFF,&H001B120A,&H870A0806,-1,0,0,0,100,100,0,0,1,7,4,5,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def tick(t):return '0:00:%05.2f'%t
def event(a,b,v,l=1):
 global subs
 subs+=f'Dialogue: {l},{tick(a)},{tick(b)},Main,,0,0,0,,{v}\n'
def box(a,b,x,y,w,h,c,alpha='00'):
 r=x+w;d=y+h
 event(a,b,r'{\an7\pos(0,0)\bord0\shad0\p1\1c&H'+c+r'&\alpha&H'+alpha+r'&\fad(80,65)}'+f'm {x} {y} l {r} {y} {r} {d} {x} {d} {x} {y}',0)
gold='43D9FF';ice='FFEE79';red='675CFF';white='FAFBFF'
def title(a,b,txt,y,size=99,accent=gold,limit=828,x=515,stroke=7):
 f=ImageFont.truetype('DejaVuSans-Bold.ttf',100)
 size=min(size,int(limit*111/f.getlength(txt.replace('*',''))))
 if '*' in txt:
  pre,key,post=txt.split('*')
  txt=pre+r'{\1c&H'+accent+r'&}'+key+r'{\1c&HFAFBFF&}'+post
 anim=r'\fad(55,55)\fscx97\fscy97\t(0,125,0.6,\fscx100\fscy100)' if stroke>3 else r'\fad(110,65)'
 event(a,b,rf'{{\pos({x},{y})\fs{size}\bord{stroke}{anim}}}'+txt)
def cap(a,b,s,y=1370,c=gold):
 lines=s.split('|')
 for j,k in enumerate(lines):title(a,b,k,y+int(94*(j-(len(lines)-1)/2)),accent=c)
blue='BE540A'
def badge(a,b,s):
 box(a,b,110,200,802,92,'351505','14')
 box(a,b,110,200,12,92,gold)
 title(a,b,s,246,57,gold,735,515,2)
badge(.02,2.95,'*ChunkClue*   /   JAVA 26.3')
badge(3,9.97,'*01*    /    ICE HIGHWAY')
badge(10,19.4,'*02*    /    THE SLIME TEST')
badge(19.45,25.78,'*03*    /    NETHER NAP')
badge(25.8,28.96,'*ChunkClue*    /    REPLAY')
cap(0,.88,'*Minecraft* logic')
cap(.88,1.74,'makes *ZERO* sense',c=red)
cap(1.74,2.96,'and it actually|*saves your life*.',440)
cap(3.05,3.98,'First, take your *boat*')
cap(3.98,4.85,'out of the *water*.',c=ice)
cap(4.91,6.33,'On *packed ice*,|it flies.')
cap(6.38,7.2,'On *blue ice*,',c=ice)
cap(7.2,8.6,'it’s almost|*TWICE* as fast.',c=ice)
cap(8.75,9.97,'That’s your|new *highway*.')
cap(10.1,11.5,'Next, jump|onto *slime*.')
cap(11.67,12.52,'You *bounce*',425)
cap(12.52,14.03,'and take *ZERO*|fall damage.',400)
cap(14.2,15.44,'Hold *SHIFT*|on landing',c=red)
cap(15.44,16.76,'and the *bounce*|is gone.',444,red)
cap(17.12,17.97,'Same *drop*.',425,ice)
cap(17.97,19.29,'Still *FULL HEARTS*.',c=gold)
cap(19.5,20.54,'Finally, try *sleeping*')
cap(20.54,21.55,'in the *Nether*.',c=red)
title(21.91,22.39,'*BOOM!*',505,162,red)
cap(22.39,24,'Beds explode|in the *End*, too.',c=red)
cap(24.04,25.78,'So keep your bed|in the *Overworld*.')
cap(25.8,27.05,'*NO SHIFT*  =  BOUNCE',420)
cap(27.05,28.95,'*SHIFT*  =  STOP',420,c=red)
cap(29,30,'And *that’s why*…')
def hearts(a,b):
 for i in range(10):
  x=195+70*i
  for j,line in enumerate(['0110110','1111111','1111111','0111110','0011100','0001000']):
   l=line.index('1')
   box(a,b,x+8*l,556+j*8,line.count('1')*8,8,'3543FF' if j<4 else '1233BD')
  box(a,b,x+8,564,8,8,'D9E2FF')
hearts(12.66,14.02)
hearts(18,19.34)
Path('words.ass').write_text(subs)
# The last second leads directly into the first without a title card.
cuts=[
 (1,'ice/a_start',1.14),
 (1.76,'bed/b_boom',.08),
 (3,'slime/b_bounce',.22),
 (5.15,'ice/a_start',0),
 (6.44,'ice/b_pass',.12),
 (8.75,'ice/b_race',1),
 (10,'ice/c_track',1.65),
 (11.31,'slime/a_high',.05),
 (14.2,'slime/b_bounce',0),
 (15.73,'slime/c_shift',0),
 (17.59,'slime/d_drop',0),
 (19.45,'slime/e_ouch',0),
 (21.33,'bed/a_nap',.54),
 (22.17,'bed/b_boom',0),
 (23.64,'bed/b_boom',1.35),
 (25.8,'bed/c_crater',0),
 (27.05,'slime/b_bounce',.12),
 (29,'slime/d_drop',.05),
 (30,'ice/a_start',.14)]
args=['ffmpeg','-hide_banner','-loglevel','error','-y']
filters=[]
frame=0
for i,(end,clip,offset) in enumerate(cuts):
 path=Path(clip+'.mp4')
 info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_streams','-of','json',str(path)]))['streams'][0]
 assert info['width']==1080 and info['height']==1920 and info['r_frame_rate']=='60/1',info
 n=round(60*end)-frame
 frame+=n
 first=max(0,min(round(offset*60),int(info['nb_frames'])-n))
 assert int(info['nb_frames'])>=n,(path,n,info['nb_frames'])
 args+=['-threads','1','-i',str(path)]
 filters.append(f'[{i}:v]trim=start_frame={first}:end_frame={first+n},setpts=PTS-STARTPTS,setsar=1[v{i}]')
k=len(cuts)
assert frame==1800
filters.append(''.join(f'[v{i}]' for i in range(k))+f'concat=n={k}:v=1:a=0,eq=gamma=1.06:contrast=1.045:saturation=1.12,ass=words.ass[v]')
args+=['-i','score.wav','-filter_complex_threads','4','-filter_complex',';'.join(filters),'-map','[v]','-map',f'{k}:a','-af','volume=-1dB','-c:v','libx264','-threads','6','-preset','veryfast','-r','60','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ChunkClue-Physics.mp4']
sp.run(args,check=True)
