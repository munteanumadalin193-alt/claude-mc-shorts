"""Cut the AFK episode from 12 native camera recordings. Requires ffmpeg, flite, DejaVu Sans and Python with scipy, numpy and Pillow."""
import sys, json, os, subprocess as sp, tempfile, shutil
from pathlib import Path
from PIL import ImageFont
root=Path(sys.argv[1]).resolve()
plan=json.loads(Path(sys.argv[2]).read_text())
output=Path(sys.argv[3]).resolve()
temporary=tempfile.TemporaryDirectory()
os.chdir(temporary.name)
import numpy as np, scipy.signal as sg, scipy.io.wavfile as sf
parts=[
(0,"My friend went A F K","My friend went AFK"),
(1.6,"for five minutes.","for FIVE MINUTES."),
(3,"I made it look like","I made it look like"),
(4.35,"he'd been gone a hundred years.","he’d been gone|100 YEARS."),
(6.5,"I tore the roofs off the village,","I tore the roofs|off the village,"),
(8.6,"let vines swallow his house,","let VINES swallow|his house,"),
(10.6,"and planted a forest","and planted a FOREST"),
(12,"right on top of his farm.","right on top of his farm."),
(14,"Then I built him a statue.","Then I built him|a STATUE."),
(16.4,"Our founder.","OUR FOUNDER"),
(17.9,"Last seen in twenty twenty six.","LAST SEEN IN 2026"),
(20.4,"I even built a museum","I even built a MUSEUM"),
(22.1,"for his first wooden pickaxe.","for his first|wooden pickaxe."),
(24.6,"When he came back,","When he came back,"),
(26,"he took a few steps,","he took a few steps,"),
(27.55,"looked up at the statue,","looked up at the statue,"),
(29.35,"and checked the date.","and checked the DATE."),
(31.6,"Then he looked in his chest.","Then he looked|in his CHEST."),
(33.7,"There was a book inside.","There was a BOOK inside."),
(35.7,"I didn't put that there.","I didn’t put that there."),
(38.3,"You're not the first one","You’re not the first one"),
(40.3,"to wake up.","to WAKE UP."),
(43,"","")]
R=44100;t=np.arange(R*43)/R;out=np.zeros(len(t));rng=np.random.default_rng(45)
def add(start,y):
 i=int(start*R);out[i:i+len(y)]+=y[:len(out)-i]
def tone(s,d,f,v,dec=2,noise=0,end=None):
 x=np.arange(round(R*d))/R
 y=sg.chirp(x,f,d,end or f,phi=-90)+noise*rng.normal(size=len(x))
 add(s,v*y*np.exp(-x*dec)*np.minimum(1,x*160)*np.clip((d-x)*20,0,1))
for i,(s,v,c) in enumerate(parts[:-1]):
 open('words','w').write(v)
 if shutil.which('flite'):
  sp.run(['flite','-voice','slt','-f','words','-o','line.wav'],check=True)
  source=['-i','line.wav']
 else:
  source=['-f','lavfi','-i','flite=textfile=words:voice=slt']
 raw=sp.check_output(['ffmpeg','-loglevel','error',*source,'-ar',str(R),'-f','f32le','-'])
 a=np.frombuffer(raw,dtype='f');ix=np.where(abs(a)>.009)[0];a=a[max(0,ix[0]-1500):ix[-1]+2000]
 rate=max(.91 if s>34 else 1.03,len(a)/R/(parts[i+1][0]-s-.07))
 a=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(R),'-i','-','-af',f'atempo={rate},highpass=f=95','-f','f32le','-'],input=a.tobytes()),dtype='f')
 a=.46*np.tanh(a/(np.std(a)*2.6));add(s,a)
 if s>=35:
  for j in range(1,6):add(s+.16*j,a*.36**j)
for i in range(63):
 s=.5*i;f=[293.66,440,587,740,554,440,370,440,247,370,494,587,740,587,494,370][i%16]
 tone(s,1.4,f,.038,3);tone(s,1.1,2*f,.013,5)
 if not i%4:tone(s,2.1,[73.4,92.5,61.75,82.4][i//4%4],.068,1.5)
 if i%2==0:tone(s,.15,145,.064,25,0,48)
for s in [3,6.5,7,7.4,7.8,8.1,10.6,11.9,12.4,13,14,16.4,20.4,24.6,26,26.4,26.8,27.2,29.35,31.65,32.2,33.7,37.7,41.6]:
 tone(s,.32,135,.11,14,.32,36)
for s in [2.7,6.1,13.6,20,24.2,31.2,37.2]:
 x=np.arange(int(.56*R))/R;add(s,sg.sosfilt(sg.butter(3,1500,fs=R,output='sos'),rng.normal(size=len(x)))*np.sin(x/.56*np.pi)**2*.2)
for s in [14,20.4,29.35,33.7,41.6]:
 for f in [880,1320,1782]:tone(s,1.9,f*(.28 if s>31 else 1),.048,2.4)
for f in [55,55.6,82.4,111,165.7]:tone(31.5,11.5,f,.035,.035)
tone(41.45,1.55,90,.24,2,0,24)
sf.write('mix.wav',R,np.tanh(out*1.4).astype('f'));json.dump(parts,open('parts.json','w'))
subs=r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Text,DejaVu Sans,82,&H00FFFFFF,&H00FFFFFF,&H0017110F,&H70000000,-1,0,0,0,100,100,0,0,1,7,4,5,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def stamp(t):
 n=round(100*t)
 return f"0:00:{n//100:02d}.{n%100:02d}"
def event(t,e,v,l=1):
 global subs
 subs+=f"Dialogue: {l},{stamp(t)},{stamp(e)},Text,,0,0,0,,{v}\n"
def box(t,e,x,y,w,h,fill='20170F',alpha='16'):
 x0,y0=x-w//2,y-h//2
 event(t,e,r'{\an7\pos(0,0)\bord0\shad0\p1\1c&H'+fill+r'&\alpha&H'+alpha+r'&}'+f'm {x0} {y0} l {x0+w} {y0} {x0+w} {y0+h} {x0} {y0+h} {x0} {y0}',0)
yellow='48DFFF'
def line(t,e,s,y,size=92,color='FFFFFF',outline=7,x=515,limit=835,anim=True):
 f=ImageFont.truetype('DejaVuSans-Bold.ttf',100)
 size=min(size,int(limit*111/f.getlength(s)))
 tags=rf'\pos({x},{y})\fs{size}\bord{outline}\1c&H{color}&'
 if anim:tags+=r'\fscx92\fscy92\t(0,115,\fscx100\fscy100)'
 event(t,e,'{'+tags+'}'+s)
for i,(s,_,cap) in enumerate(parts[:-1]):
 if i in (9,10,20,21):continue
 end=min(parts[i+1][0],37.77)
 lines=cap.split('|')
 for j,txt in enumerate(lines):
  y=1395 if i not in (5,13,14,16,17) else 350
  line(s,end,txt,y+int(92*(j-(len(lines)-1)/2)),94,yellow if any(k.isupper() and len(k)>1 for k in txt.split()) else 'FFFFFF')
box(.05,2.9,521,340,270,105)
line(.05,2.9,'• AFK',338,73,yellow,1,521)
for k in range(26):
 s=3+k*.09
 line(s,s+.09 if k<25 else 6.45,str(2026+k*4),432,148,yellow,8,540,760,False)
box(16.4,20.4,530,950,842,322,'19121A','04')
box(16.4,20.4,530,790,842,9,'48DFFF','00')
box(16.4,20.4,530,1110,842,9,'48DFFF','00')
line(16.4,20.4,'OUR FOUNDER',895,90,yellow,1,530,760)
line(17.9,20.4,'LAST SEEN IN 2026',1012,62,'FFFFFF',1,530,740)
line(20.4,24.6,'EXHIBIT  01',327,57,yellow,5)
box(29.45,31.59,520,1270,700,206)
line(29.45,31.59,'SERVER DATE',1225,49,'FFF082',1,520)
line(29.45,31.59,'11 DEC 2126',1310,86,'FFFFFF',1,520)
box(37.85,41.9,540,960,1080,1920,'140D0A','41')
line(37.88,41.75,'PAGE   01',601,46,yellow,0,535)
line(38.3,41.75,'YOU’RE NOT',805,108,'FFFFFF',1,535)
line(38.3,41.75,'THE FIRST ONE',920,105,'FFFFFF',1,535)
line(40.3,41.75,'TO WAKE UP.',1082,122,'526CFF',1,535)
Path('labels.ass').write_text(subs)
args=['ffmpeg','-nostdin','-loglevel','error','-y']
filters=[]
cuts=[0,3,8.6,10.6,14,16.4,20.4,24.6,27.55,29.35,31.6,38,43]
for i,c in enumerate(plan['cameras']):
 path=root/(c['name']+'.mp4')
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams',str(path)]))['streams'][0]
 if (meta['width'],meta['height'])!=(1080,1920):raise ValueError(f'{path} requires a native HD export')
 n=round(cuts[i+1]*30)-round(cuts[i]*30)
 args+=['-threads','2','-i',str(path)]
 filters.append(f'[{i}:v]fps=30,tpad=stop_mode=clone:stop_duration=0.2,trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1[v{i}]')
filters.append(''.join(f'[v{i}]' for i in range(12))+'concat=n=12:v=1:a=0,eq=contrast=1.045:saturation=1.17:gamma=1.045,ass=labels.ass,fade=t=out:st=41.61:d=0.22[v]')
args+=['-i','mix.wav','-filter_complex_threads','3','-filter_complex',';'.join(filters),'-map','[v]','-map','12:a','-af','afade=t=out:st=42.45:d=0.55','-c:v','libx264','-threads','5','-r','30','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(output)]
sp.run(args,check=True)
