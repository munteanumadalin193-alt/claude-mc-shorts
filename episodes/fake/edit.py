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
 for j,k in enumerate(lines):title(a,b,k,y+int(94*(j-(len(lines)-1)/2)),111,accent=c)
blue='BE540A'
def badge(a,b,s):
 box(a,b,135,211,760,88,'281509','23')
 box(a,b,135,211,10,88,gold)
 title(a,b,s,254,55,gold,695,515,2)
badge(0,3,'*ChunkClue*   /   JAVA 26.3')
badge(3,10,'*01*    /    FASTEST TOOL')
badge(10,17,'*02*    /    IGLOO SECRET')
badge(17,24,'*03*    /    1 IN 256 ODDS')
badge(24,30,'*ChunkClue*    /    REMOVED MOB')
def note(a,b,s,c=ice):
 title(a,b,s,389,62,c,800,515,5)
cap(0,1.73,'*4* Minecraft facts',1260)
cap(1.73,3,'that sound *FAKE*',1260,red)
cap(3,5.43,'*GOLD* tools mine',1280)
cap(5.43,8,'*FASTER* than Netherite.',1280)
cap(8,9.98,'*FASTER* than Netherite.',1280)
note(3,5.43,'*GOLD*   /   STONE',gold)
note(5.43,8,'*NETHERITE*   /   STONE')
note(8,10,'*2* OF 32 USES LEFT',gold)
cap(10,12.66,'*Igloos* hide a',1280)
cap(12.66,17,'*SECRET BASEMENT.*',1320)
note(10,12.66,'*50%*   /   IGLOO BUILD')
cap(17,21.18,'*1-in-256* chance',1280)
cap(21.18,24,'for *FOUR* chickens.',1310)
note(22.79,24,'*0.5×*   /   REPLAY')
cap(24,26.42,'Mojang *REMOVED*',1280,red)
cap(26.42,29.19,'The *KILLER BUNNY.*',1280,red)
cap(29.19,30,'And *those* are...',1270)
note(24,26.42,'*FROM NATURAL SPAWNS*')
note(26.42,29.19,'*HARD*   /   NO ARMOR',gold)
Path('words.ass').write_text(subs)
if 'layout' in sys.argv:sys.exit()
cuts=[
 (1.73,'mine/a_hyper',.58),
 (3,'arena/d_eyes',0),
 (5.43,'mine/b_gold',.17),
 (8,'mine/c_dark',.17),
 (10,'mine/d_break',.17),
 (12.12,'igloo/a_rug',.04),
 (13.34,'igloo/b_hatch',0),
 (14.54,'igloo/c_down',.67),
 (15.44,'igloo/d_treat',.11),
 (16.12,'igloo/f_lab',0),
 (17,'igloo/e_cell',.70),
 (19.1,'eggs/a_throw',0),
 (21.21,'eggs/b_ground',0),
 (22.79,'eggs/c_hatch',.12),
 (24,'eggs/d_above',.43),
 (25.57,'arena/a_spawn',.04),
 (27.09,'arena/b_rush',0),
 (29.42,'arena/c_view',0),
 (30,'mine/a_hyper',0)]
args=['ffmpeg','-hide_banner','-loglevel','error','-y']
filters=[]
frame=0
for i,(end,clip,offset) in enumerate(cuts):
 path=Path(clip+'.mp4')
 info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_streams','-of','json',str(path)]))['streams'][0]
 assert info['width']==1080 and info['height']==1920 and info['r_frame_rate']=='60/1',info
 n=round(60*end)-frame
 frame+=n
 speed=2 if clip=='eggs/d_above' else 1
 frames=(n+speed-1)//speed
 first=max(0,min(round(offset*60),int(info['nb_frames'])-frames))
 assert int(info['nb_frames'])>=frames,(path,n,info['nb_frames'])
 args+=['-threads','1','-i',str(path)]
 correction="eq=gamma=1.29:brightness=.021:saturation=1.1," if clip.startswith(("igloo/e_","igloo/f_","igloo/d_")) else ""
 extra=f'setpts=2*(PTS-STARTPTS),fps=60,trim=end_frame={n},' if speed==2 else ''
 filters.append(f'[{i}:v]trim=start_frame={first}:end_frame={first+frames},{extra}setpts=PTS-STARTPTS,{correction}setsar=1[v{i}]')
k=len(cuts)
assert frame==1800
filters.append(''.join(f'[v{i}]' for i in range(k))+f'concat=n={k}:v=1:a=0,eq=gamma=1.06:contrast=1.045:saturation=1.12,ass=words.ass[v]')
args+=['-i','score.wav','-filter_complex_threads','4','-filter_complex',';'.join(filters),'-map','[v]','-map',f'{k}:a','-af','volume=-1.8dB','-c:v','libx264','-threads','6','-preset','veryfast','-r','60','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-metadata','title=Minecraft Facts That Sound Fake','-movflags','+faststart','Minecraft-Facts-That-Sound-Fake.mp4']
sp.run(args,check=True)
# Supply real editorial boundaries for the motion checker. Intentional half-speed replay holds each frame twice.
Path('Minecraft-Facts-That-Sound-Fake_fx.json').write_text(json.dumps({'skip':[[round(t*60)/60-2/60,round(t*60)/60+2/60] for t,_,_ in cuts[:-1]]+[[22.79,24.0]]}))
