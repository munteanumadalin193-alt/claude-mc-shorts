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
title(.1,2.63,'12 DEC 2126',290,58,white,720,540,3)
cap(.02,1.32,'I found my|*OWN GRAVE*',c=red)
cap(1.32,2.61,'in *Minecraft*.')
box(2.7,6.59,127,739,826,407,'151019','24')
for y in (739,1140):box(2.7,6.59,127,y,826,6,'B7B3BB')
title(2.7,6.59,'HERE  LIES',812,48,white,720,540,2)
title(2.7,6.59,'*SaveFile2126*',933,108,gold,750,540,2)
title(4.5,6.59,'13 DEC 2126',1064,66,white,746,540,2)
cap(2.72,4.33,'That’s my *username*.')
cap(4.46,5.36,'And that *date*?')
cap(5.36,6.59,'That’s *TOMORROW*.',c=red)
cap(6.68,8.95,'I left a *yellow flower*|on it.',355)
cap(9.18,10.32,'Then I heard *this*.',c=ice)
cap(12.03,13.85,'It came from|*UNDERNEATH*.',345,ice)
cap(13.96,15.29,'I dug *down*.',345)
cap(15.59,16.96,'There was a *tunnel*.')
cap(16.96,19.04,'It ran right|under the *path*.')
cap(19.12,20.04,'At the *end*,')
cap(20.04,21.84,'I looked up|through the *glass*.',c=ice)
cap(22.22,23.6,'That’s *ME*.',c=red)
cap(23.99,25.04,'Same *scarf*.',355)
cap(25.04,26.99,'Same *yellow flower*.',355)
cap(27.12,29.24,'I tried to *warn* him.',c=ice)
cap(29.59,30.91,'So I *knocked*.')
for base in (10.47,31.02):
 for i,delay in enumerate((0,.38,1.04)):
  a=base+delay
  for j in range(3):box(a,base+1.53,430+j*75,1365,46,11,gold if j<=i else '777777')
Path('words.ass').write_text(subs)
if 'layout' in sys.argv:sys.exit()
plan=json.load(open('knocks.json'))
cuts=[0,2.7,6.6,9.2,12,15.4,19.1,21.7,23.8,27,29.6,33]
offsets=[.24,.14,.23,0,0,.75,0,.54,.13,.1,0]
args=['ffmpeg','-hide_banner','-loglevel','error','-y']
filters=[]
for i,c in enumerate(plan['cameras']):
 path=Path('camera')/(c['name']+'.mp4')
 info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_streams','-of','json',str(path)]))['streams'][0]
 assert info['width']==1080 and info['height']==1920 and info['r_frame_rate']=='60/1',info
 n=round(60*(cuts[i+1]-cuts[i]))
 first=max(0,min(round(60*offsets[i]),int(info['nb_frames'])-n))
 assert int(info['nb_frames'])>=n
 args+=['-threads','2','-i',str(path)]
 filters.append(f'[{i}:v]trim=start_frame={first}:end_frame={first+n},setpts=PTS-STARTPTS,setsar=1[v{i}]')
filters.append(''.join(f'[v{i}]' for i in range(11))+'concat=n=11:v=1:a=0,eq=gamma=1.09:contrast=1.05:saturation=1.12,ass=words.ass,fade=t=out:st=32.57:d=0.26[v]')
args+=['-i','score.wav','-filter_complex_threads','4','-filter_complex',';'.join(filters),'-map','[v]','-map','11:a','-af','volume=-1.55dB','-c:v','libx264','-threads','6','-preset','veryfast','-r','60','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','The-Third-Knock.mp4']
sp.run(args,check=True)
