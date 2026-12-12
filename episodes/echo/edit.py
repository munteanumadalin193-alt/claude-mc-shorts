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
cap(0,1.46,'This entire|*Minecraft village*')
cap(1.46,2.72,'was *copying me*.')
cap(2.74,3.74,'I walked *forward*.')
cap(3.74,4.67,'So did *they*.',c=ice)
cap(4.71,6,'I pulled out|an *apple*.',350,red)
cap(6.05,7.49,'*Three* more apples.',350)
cap(7.6,8.44,'A *diamond*?',350,ice)
cap(8.44,9.56,'*Same* thing.',350)
cap(9.72,11.78,'So I put|*everything* away.',350)
cap(12,13.72,'Watch the one|in *RED*.',c=red)
cap(13.94,15.66,'He took out|a *poppy*.',350,red)
cap(16.2,17.9,'My hand was|*empty*.',350,ice)
cap(18.02,18.82,'Then…',350)
cap(18.97,20.3,'*there it was*.',350,red)
cap(20.53,22.55,'I didn’t even|*have* a poppy.')
cap(22.91,24.71,'He turned *around*.',355)
cap(25.16,27.52,'I took my hands|off the *keyboard*.')
cap(29.33,31.39,'And I *followed* him.',c=red)
# Matched pixel callouts below the two hands.
def bloom(a,x):
 b=a+1.12
 box(a,b,x-81,1177,162,178,'25140E','0A')
 for i in range(3):
  box(a,b,x-9-10*i,1120+i*13,18+i*20,13,gold)
 for u in [-1,1]:
  for v in [-1,1]:
   box(a,b,x+u*70-4,1266+v*82-4,8,8,gold)
 for j,row in enumerate(['..rr.rr..','.rppprrr.','.prrrrdr.','..rdddr..','...ddd...','....g..l.','.l..g.gl.','..lggg...','....g....']):
  for i,k in enumerate(row):
   if k!='.':box(a,b,x-63+14*i,1203+14*j,14,14,dict(r='3743FF',p='899DFF',d='2824B9',g='47AB5C',l='59EEAC')[k])
bloom(14.41,630)
bloom(19.06,226)
Path('words.ass').write_text(subs)
if 'layout' in sys.argv:sys.exit()
plan=json.load(open('echo.json'))
cuts=[0,2,4.7,5.9,7.6,9.7,12,13.8,16.15,20.45,22.8,25.15,27.5,32.8]
offsets=[0,0,0,0,0,0,0,0,0,0,0,0,0]
args=['ffmpeg','-hide_banner','-loglevel','error','-y']
filters=[]
for i,c in enumerate([plan['cameras'][j] for j in [1,0,*range(2,13)]]):
 path=Path('camera')/(c['name']+'.mp4')
 info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_streams','-of','json',str(path)]))['streams'][0]
 assert info['width']==1080 and info['height']==1920 and info['r_frame_rate']=='60/1',info
 n=round(60*(cuts[i+1]-cuts[i]))
 first=max(0,min(round(60*offsets[i]),int(info['nb_frames'])-n))
 assert int(info['nb_frames'])>=n
 args+=['-threads','2','-i',str(path)]
 filters.append(f'[{i}:v]trim=start_frame={first}:end_frame={first+n},setpts=PTS-STARTPTS,setsar=1[v{i}]')
filters.append(''.join(f'[v{i}]' for i in range(13))+'concat=n=13:v=1:a=0,eq=gamma=1.09:contrast=1.05:saturation=1.12,ass=words.ass,fade=t=out:st=32.46:d=0.26[v]')
args+=['-i','score.wav','-filter_complex_threads','4','-filter_complex',';'.join(filters),'-map','[v]','-map','13:a','-af','volume=-1.75dB','-c:v','libx264','-threads','6','-preset','veryfast','-r','60','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','Who-Moved-First.mp4']
sp.run(args,check=True)
