"""Cut the AFK episode from 12 native camera recordings. Requires ffmpeg, Kokoro WAVs, DejaVu Sans and Python with scipy, numpy and Pillow."""
import sys, json, os, subprocess as sp, tempfile, shutil
from pathlib import Path
from PIL import ImageFont
root=Path(sys.argv[1]).resolve()
plan=json.loads(Path(sys.argv[2]).read_text())
output=Path(sys.argv[3]).resolve()
speech=Path(sys.argv[4]).resolve()
temporary=tempfile.TemporaryDirectory()
os.chdir(temporary.name)
import numpy as np, scipy.signal as sg, scipy.io.wavfile as sf
parts=[
(0,"My friend went A F K","My friend went AFK"),
(1.4,"for five minutes.","for FIVE MINUTES."),
(3,"I made it look like","I made it look like"),
(3.98,"he'd been gone a hundred years.","he’d been gone|100 YEARS."),
(6.5,"I tore the roofs off the village,","I tore the roofs|off the village,"),
(8.42,"let vines swallow his house,","let VINES swallow|his house,"),
(10.6,"and planted a forest","and planted a FOREST"),
(12,"right on top of his farm.","right on top of his farm."),
(14,"Then I built him a statue.","Then I built him|a STATUE."),
(16.4,"Our founder.","OUR FOUNDER"),
(17.9,"Last seen in twenty twenty six.","LAST SEEN IN 2026"),
(20.4,"I even built a museum","I even built a MUSEUM"),
(21.83,"for his first wooden pickaxe.","for his first|wooden pickaxe."),
(24.6,"When he came back,","When he came back,"),
(25.78,"he took a few steps,","he took a few steps,"),
(27.55,"looked up at the statue,","looked up at the statue,"),
(29.03,"and checked the date.","and checked the DATE."),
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
# Keep neighbouring clauses in the same take so the voice can carry through the cut.
starts = [0,2,4,6,8,9,10,11,13,15,17,18,19,20,21]
for i,following in zip(starts,starts[1:]+[22]):
 s=parts[i][0]
 span=(41.62 if i==21 else parts[following][0])-s
 raw=sp.check_output(['ffmpeg','-loglevel','error','-i',str(speech/f'{i:02}.wav'),'-ar',str(R),'-f','f32le','-'])
 a=np.frombuffer(raw,dtype='f')
 ix=np.where(abs(a)>.006)[0]
 a=a[max(0,ix[0]-2000):ix[-1]+3200]
 # Leave a beat between phrases, with extra silence just before the twist.
 available=span-(.32 if i in (9,19,20) else .11)
 rate=max(.875,len(a)/R/available)
 print(i,round(len(a)/R,2),round(rate,2),flush=True)
 a=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(R),'-i','-','-af',f'atempo={rate},highpass=f=78,equalizer=f=3000:t=q:w=1:g=1.3','-f','f32le','-'],input=a.tobytes()),dtype='f')
 a=.76*np.tanh(a/(np.std(a)*4.4))
 add(s,a)
 if i>=19:
  for j in range(1,5):add(s+.14*j,a*.26**j)
voice=out.copy()
out.fill(0)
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
sf.write('mix.wav',R,np.tanh(voice*1.32+out*.94).astype('f'));json.dump(parts,open('parts.json','w'))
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
 size=min(size,int(limit*111/f.getlength(s.replace('*',''))))
 tags=rf'\pos({x},{y})\fs{size}\bord{outline}\1c&H{color}&'
 if anim:tags+=r'\fscx92\fscy92\t(0,115,\fscx100\fscy100)'
 if '*' in s:
  pre,key,post=s.split('*')
  s=pre+r'{\1c&H48DFFF&}'+key+r'{\1c&HFFFFFF&}'+post
 event(t,e,'{'+tags+'}'+s)
captions=[
 'My friend went *AFK*','for *FIVE MINUTES*.','I made it look like','he’d been gone|*100 YEARS*.','I tore the *ROOFS*|off the village,',
 'let *VINES* swallow|his house,','and planted a *FOREST*','right on top|of his *FARM*.','Then I built him|a *STATUE*.',None,None,
 'I even built|a *MUSEUM*','for his first|*WOODEN PICKAXE*.','When he *CAME BACK*,','he took a few *STEPS*,',
 'looked up at|the *STATUE*,','and checked the *DATE*.','Then he looked|in his *CHEST*.','There was a *BOOK*|inside.','I *DIDN’T* put|that there.'
]
for i,cap in enumerate(captions):
 if not cap:continue
 start=parts[i][0]
 end=min(parts[i+1][0],37.77)
 lines=cap.split('|')
 for j,txt in enumerate(lines):
  y=1395 if i not in (5,13,14,16,17) else 350
  line(start,end,txt,y+int(92*(j-(len(lines)-1)/2)),97)
box(.05,2.9,521,340,270,105)
line(.05,2.9,'• AFK',338,73,yellow,1,521)
for k in range(26):
 s=3+k*.09
 line(s,s+.09 if k<25 else 6.45,str(2026+k*4),432,148,yellow,8,540,760,False)
box(16.4,20.4,530,950,842,322,'19121A','04')
box(16.4,20.4,530,790,842,9,'48DFFF','00')
box(16.4,20.4,530,1110,842,9,'48DFFF','00')
line(16.4,20.4,'OUR *FOUNDER*',895,90,'FFFFFF',1,530,760)
line(17.9,20.4,'LAST SEEN IN *2026*',1012,62,'FFFFFF',1,530,740)
line(20.4,24.6,'EXHIBIT  01',327,57,yellow,5)
box(29.45,31.59,520,1270,700,206)
line(29.45,31.59,'SERVER DATE',1225,49,'FFF082',1,520)
line(29.45,31.59,'11 DEC *2126*',1310,86,'FFFFFF',1,520)
box(37.85,41.9,540,960,1080,1920,'140D0A','41')
line(37.88,41.75,'PAGE   01',601,46,yellow,0,535)
line(38.3,41.75,'YOU’RE NOT',805,108,'FFFFFF',1,535)
line(38.3,41.75,'THE *FIRST* ONE',920,105,'FFFFFF',1,535)
line(40.3,41.75,'TO WAKE UP.',1082,122,'526CFF',1,535)
Path('labels.ass').write_text(subs)
if os.getenv('CHECK_LABELS'):
 shutil.copy('labels.ass',root/'labels.ass');shutil.copy('mix.wav',root/'mix.wav');sys.exit()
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

