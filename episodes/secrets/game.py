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
def tag(a,b,s):
 box(a,b,135,211,760,88,'281509','23')
 box(a,b,135,211,10,88,gold)
 title(a,b,s,254,55,gold,695,515,2)
tag(0,3.34,'*ChunkClue*   /   JAVA EDITION')
tag(3.34,11.16,'*01*    /    WOOL REENACTMENT')
tag(11.16,20.48,'*02*    /    CURE TIMER')
tag(20.48,29.8,'*03*    /    REACTOR MODEL')
tag(29.8,33.4,'*04*    /    FAN THEORY')
tag(33.4,38,'*04*    /    AUDIO DEMO')
lines=[(0,'FOUR *SECRETS*'),(1.6,'HEAR THE *LAST?*'),
 (3.34,'AN *EVOKER*'),(4.52,'*BLUE* SHEEP'),(5.59,'OUTSIDE *COMBAT*'),(6.32,'*WOLOLO!*'),(7.27,'*RED* SHEEP'),(8.27,'HIDDEN *TRIBUTE*'),(9.44,'AGE OF *EMPIRES*'),
 (11.16,'JAVA *EDITION*'),(12.1,'ZOMBIE *VILLAGER*'),(13.41,'*3–5* MINUTES'),
 (15.35,'NEARBY *BEDS*'),(16.38,'IRON *BARS*'),(17.42,'SAVE *SECONDS*'),(18.5,'ONLY *14 BLOCKS*'),
 (20.48,'POCKET *EDITION*'),(22.18,'BRING IT *HERE*'),(23.81,'*GOLD* + COBBLE'),(25.17,'REACTOR *CORE*'),(26.92,'NETHERRACK *TOWER*'),(28.52,'IN THE *OVERWORLD*'),
 (29.8,'ENDERMAN *SOUNDS*'),(31.3,'*ENGLISH?*'),(32.46,'PLAYED *BACKWARDS*'),(33.41,'TRY *THIS*'),(34.09,'WHAT *WORD?*'),(35.06,'*FLIP IT*'),(35.79,'*“HIYA!”*'),(36.87,'HEAR *IT?*'),(37.36,'NOW YOU *KNOW*'),(38,'')]
for (a,s),(b,_) in zip(lines,lines[1:]):
 title(a,b,s,1330,111,red if a==7.27 else ice if a in [4.52,25.17,35.79] else gold)
title(15.35,18.5,'*9 × 9 × 9*',408,68,ice)
title(18.5,20.46,'6 BARS  +  4 BEDS',405,62)
title(34.09,35.06,'*REVERSED*',411,60,ice)
title(35.79,36.86,'*FORWARD*',411,60,ice)
Path('words.ass').write_text(subs)
cuts=[
 (1.75,'wool/a_zoom',.1),(3.63,'wool/b_pan',0),
 (6.08,'wool/c_ram',0),(8.55,'wool/d_spell',0),(11.16,'wool/e_red',.1),
 (13.41,'cure/a_apple',0),(15.35,'cure/b_time',.14),
 (16.75,'cure/c_build',0),(18.5,'cure/d_bars',0),(20.48,'cure/e_over',.39),
 (22.22,'machine/a_phone',0),(23.81,'machine/b_field',0),(25.66,'machine/c_base',0),
 (27.06,'machine/d_core',0),(30.1,'machine/e_tower',0),
 (31.75,'machine/f_listen',.45),(33.88,'machine/g_waves',0),
 (35.97,'machine/h_flip',.03),(38,'machine/i_final',.42)]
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
assert frame==2280
filters.append(''.join(f'[v{i}]' for i in range(k))+f'concat=n={k}:v=1:a=0,eq=gamma=1.06:contrast=1.045:saturation=1.12,ass=words.ass[v]')
args+=['-i','score.wav','-filter_complex_threads','4','-filter_complex',';'.join(filters),'-map','[v]','-map',f'{k}:a','-af','volume=-2dB','-c:v','libx264','-threads','6','-preset','veryfast','-r','60','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ChunkClue-Minecraft-Secrets.mp4']
sp.run(args,check=True)
