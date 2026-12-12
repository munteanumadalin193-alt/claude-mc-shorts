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
 if a==0:anim=anim.replace('55,55','0,55').replace('110,65','0,65')
 event(a,b,rf'{{\pos({x},{y})\fs{size}\bord{stroke}{anim}}}'+txt)
def cap(a,b,s,y=1370,c=gold):
 lines=s.split('|')
 for j,k in enumerate(lines):title(a,b,k,y+int(94*(j-(len(lines)-1)/2)),111,accent=c)
blue='BE540A'
def badge(a,b,s):
 box(a,b,135,211,760,88,'281509','23')
 box(a,b,135,211,10,88,gold)
 title(a,b,s,254,55,gold,695,515,2)
green='7AFF89'
def words(rows,until,y=1318,size=108):
 for (t,phrase,*color),upcoming in zip(rows,rows[1:]+[(until,'')]):
  if phrase:title(t,upcoming[0],phrase,y,size,color[0] if color else gold,816)
def headline(a,b,phrase,col=gold):
 title(a,b,phrase,378,66,col,820,515,5)
def signal_text(a,b,phrase,col=ice,y=365):
 box(a,b,124,y-47,778,95,'180E09','22')
 box(a,b,124,y-47,9,95,col)
 title(a,b,phrase,y,57,col,712,515,3)
def run(scene,out,cuts,length):
 Path(scene+'.ass').write_text(subs)
 if 'layout' in sys.argv:return
 if 'proxy' in sys.argv:
  draft=[0]
  frames=[]
  from PIL import Image
  import io
  for end,clip,start in cuts:
   path=f'preview-{scene}/{clip}.mp4'
   t=start+(end-draft[-1])*.5
   pic=sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',path,'-vf',f'scale=540:960,setpts=PTS-STARTPTS+{(draft[-1]+end)/2}/TB,ass={scene}.ass,scale=182:324','-frames:v','1','-f','image2pipe','-vcodec','png','-'])
   frames.append(Image.open(io.BytesIO(pic)))
   draft.append(end)
  sheet=Image.new('RGB',(182*5,324*((len(cuts)+4)//5)))
  for i,img in enumerate(frames):sheet.paste(img,(182*(i%5),324*(i//5)))
  sheet.save(scene+'-proxy.jpg',quality=91)
  return
 args=['ffmpeg','-hide_banner','-loglevel','error','-y']
 filters=[]
 frame=0
 marks=[]
 for i,(end,clip,start) in enumerate(cuts):
  path=next(Path('.').glob(f'export-{scene}-*/{clip}.mp4'))
  m=json.loads(sp.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_streams','-of','json',str(path)]))['streams'][0]
  assert m['width']==1080 and m['height']==1920 and m['r_frame_rate']=='60/1'
  n=round(60*end)-frame
  marks.append(frame)
  frame+=n
  first=max(0,min(round(start*60),int(m['nb_frames'])-n))
  assert n>0 and int(m['nb_frames'])>=n,(path,n,m['nb_frames'])
  args+=['-threads','1','-i',str(path)]
  crop=",crop=900:1600:90:252,scale=1080:1920:flags=lanczos" if clip=="n_close" else ""
  filters.append(f'[{i}:v]trim=start_frame={first}:end_frame={first+n},setpts=PTS-STARTPTS,setsar=1{crop}[v{i}]')
 k=len(cuts)
 assert frame==round(60*length)
 tone='eq=gamma=1.07:contrast=1.052:saturation=1.12' if scene=='drop' else 'eq=gamma=1.22:contrast=1.065:saturation=1.09'
 filters.append(''.join(f'[v{i}]' for i in range(k))+f'concat=n={k}:v=1:a=0,{tone},ass={scene}.ass[v]')
 args+=['-i',scene+'.wav','-filter_complex_threads','4','-filter_complex',';'.join(filters),'-map','[v]','-map',f'{k}:a','-c:v','libx264','-threads','5','-preset','veryfast','-r','60','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-metadata','title='+out.replace('-',' '),'-movflags','+faststart',out+'.mp4']
 Path(out+'_fx.json').write_text(json.dumps({'skip':[[m/60-2/60,m/60+2/60] for m in marks[1:]]}))
 Path(scene+'-cuts.json').write_text(json.dumps(marks))
 sp.run(args,check=True)
