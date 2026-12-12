from pathlib import Path
import subprocess as sp,json
video='ChunkClue-Minecraft-Secrets.mp4'
info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',video]))
v,a=info['streams']
assert v['r_frame_rate']=='60/1' and int(v['nb_frames'])==2280 and (v['width'],v['height'])==(1080,1920)
assert abs(float(v['duration'])-float(a['duration']))<.02
sp.run(['ffmpeg','-y','-xerror','-hide_banner','-i',video,'-vf','fps=1,scale=180:320,tile=6x7','-frames:v','1','-update','1','-q:v','2','summary.jpg','-vn','-af','ebur128=peak=true','-f','null','-'],stderr=open('audit.log','w'),check=True)
print(Path('audit.log').read_text()[-620:])
