from pathlib import Path
import subprocess as sp,json,sys
from PIL import Image
scene=sys.argv[1]
target=24 if scene=='alarm' else 39
video=next(Path('.').glob(('ChunkClue' if scene=='alarm' else 'My-Statue')+'*.mp4'))
info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',str(video)]))
v,a=info['streams']
assert v['r_frame_rate']=='60/1' and int(v['nb_frames'])==60*target and (v['width'],v['height'])==(1080,1920)
assert abs(float(v['duration'])-float(a['duration']))<.02
print(video, v['nb_frames'],v['duration'],a['duration'])
m=json.load(open(scene+'-cuts.json'))
sel=[(i+j)//2 for i,j in zip(m,m[1:]+[60*target])]+[60*target-3]
sel=','.join(map(str,sel))
raw=sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(video),'-vf',"select='"+'+'.join("eq(n,"+n+")" for n in sel.split(','))+"',scale=174:310",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'])
out=Image.new('RGB',(174*5,310*((len(m)+5)//5)))
stride=174*310*3
for i in range(len(m)+1):out.paste(Image.frombytes('RGB',(174,310),raw[stride*i:stride*(i+1)]),(i%5*174,i//5*310))
out.save(scene+'-review.jpg',quality=94)
sp.run(['ffmpeg','-loglevel','error','-y','-i',str(video),'-vf','scale=63:112,tile=10x6','-frames:v','1','-q:v','2',scene+'-first.jpg'],check=True)
log=sp.run(['ffmpeg','-hide_banner','-i',str(video),'-vn','-af','ebur128=peak=true','-f','null','-'],stderr=sp.PIPE,text=True)
print(log.stderr.split('Summary:')[-1][-600:])
