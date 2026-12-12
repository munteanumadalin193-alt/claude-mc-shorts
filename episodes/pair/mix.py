"""Time the two original scores and voices against the selected gameplay."""
import sys,subprocess as sp,json,re
from pathlib import Path
scene=sys.argv[1]
import numpy as np
from scipy import signal as sg
from scipy.io import wavfile as wav
R=48000
duration=28 if scene=='drop' else 41
rng=np.random.default_rng(2126)
mix=np.zeros((round(R*duration),2))
def add(s,a,pan=0):
 i=round(s*R); n=min(len(a),len(mix)-i)
 mix[i:i+n]+=a[:n,None]*np.sqrt([1-pan,1+pan])
def wave(d):return np.arange(round(d*R))/R
def tone(t,f):return np.sin(2*np.pi*f*t)
def noise(t,lo,hi):
 a=sg.sosfilt(sg.butter(3,(lo,hi),fs=R,btype='bandpass',output='sos'),rng.standard_normal(len(t)))
 return a/a.std()
def strike(s,f,v,d=1,pan=0):
 t=wave(d)
 a=sum(tone(t,f*r)*np.exp(-5*r**.58*t/d)*k for r,k in [(1,1),(2.01,.33),(3.98,.15),(6.13,.04)])
 add(s,v*a*np.minimum(t*230,1)*np.clip((d-t)*15,0,1),pan)
def speak(i,a,b):
 r,x=wav.read('narration/%02d.wav'%i)
 ix=np.flatnonzero(np.abs(x)>155)
 x=x[max(0,ix[0]-525):ix[-1]+575]
 factor=max(.93,len(x)/r/(b-a-.045))
 data=sp.check_output(['ffmpeg','-loglevel','error','-f','s16le','-ar',str(r),'-i','-','-af',f'atempo={factor}','-ar','48000','-f','f32le','-'],input=x.tobytes())
 x=np.frombuffer(data,dtype='<f4').astype(float)
 x=sg.sosfilt(sg.butter(2,85,'highpass',fs=R,output='sos'),x)
 x=.7*np.tanh(x/(4.1*x.std()))
 x=x[:round((b-a)*R)]
 x*=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/210)
 if i in (3,15):
  x=sg.sosfilt(sg.butter(2,[260,5100],'bandpass',fs=R,output='sos'),x)*1.25
  add(a+.155,x*.22,.64)
 add(a,x*1.74)
 print(i,round(a,2),round(a+len(x)/R,2),round(factor,2))
def rush(s,d=.32,vol=.035):
 t=wave(d)
 add(s,noise(t,180,2600)*np.sin(np.pi*t/d)**3*vol)
def impact(s,f=85,v=.21):
 t=wave(.4)
 add(s,(tone(t,f)+.53*noise(t,151,3300))*v*np.exp(-21*t)*np.minimum(500*t,1))
def knock(s,frequency=277,pan=0):
 t=wave(.24)
 snap=(tone(t,frequency)+.53*tone(t,frequency*2.13)+.22*tone(t,frequency*4.3)+noise(t,600,3600)*.36)*np.exp(-25*t)*np.minimum(t*850,1)
 add(s,snap*.26,pan)
 add(s+.099,snap*.043,-pan)
 strike(s,frequency,.072,.55,pan)
if scene=='signal':
 t=wave(duration)
 env=np.minimum(1,t*4)*np.clip((duration-t)*3,0,1)
 for j in [-1,1]:
  add(0,(noise(t,230,1050)*.006+noise(t,2400,5200)*.0025)*env,j*.92)
  add(0,env*(tone(t,73.42+j*.19)*.029+tone(t,110-j*.23)*.012)*(.66+.29*np.cos(2*t)),j*.61)
 for s,f in [(0,293.66),(1.85,220),(3.68,329.6),(5.45,293.66),(8.36,220),(10.74,146.83),(12.74,138.59),(16.03,146.83),(19.33,110),(21,220),(23,146.83),(24.5,138.59),(26,130.81),(27.1,110),(30.45,164.81),(32.44,155.56),(34,146.83),(35.15,138.59),(36,130.81)]:
  strike(s,f,.052,2.29,.3)
  strike(s+.146,f*2,.023,1.73,-.48)
 for s in [0,3.07,7.62,14.61,19.8,24.17,29.06,33.6,36.95]:impact(s,68,.094)
 for s in [5.34,19.45,29.45]:
  strike(s,880,.056,.5,-.4);strike(s+.112,1174,.052,.42,.15)
 for s in [2.9,7.4,11.2,16,19.33,22.95,28.92,31.52,33.44,36.66]:rush(s,.4,.024)
 for s in [30.6,30.96,31.32,31.68,34.22,34.59,34.96,35.33,35.7,36.07,36.44,36.81]:
  impact(s,112,.092)
 for s in [13.1,13.7]:knock(s,293.66,.38)
 for s in [17.61,18.26]:knock(s,220,-.45)
 for j,s in enumerate([38.46,39.26,40.06]):
  knock(s,185,.24);impact(s,61,.23)
  strike(s,92,.07,1.22)
else:
 # Muted, springy bass and plucked offbeats. Leave the landings clear.
 seq=[293.66,369.99,440,554.37,493.88,440,369.99,329.63]
 for n in range(56):
  s=.5*n
  if any(abs(s-u)<.31 for u in [7.43,12.58,17.05,25.24]):continue
  f=[73.42,61.735,49,55][n//4%4]
  t=wave(.42)
  add(s,(tone(t,f)+.36*tone(t,2*f))*.064*np.exp(-7*t)*np.minimum(t*210,1)*np.clip((.42-t)*23,0,1))
  if n%2==0:impact(s,72,.06)
  else:
   t=wave(.108)
   add(s,noise(t,1700,7600)*.035*np.minimum(t*200,1)*np.exp(-37*t))
  strike(s+.25,seq[n%8]*(1 if n%16<8 else 1.5),.038,.4,.35*(-1)**n)
 for s in [0,2.66,5.6,9.6,14.46,21.11,23.7]:
  strike(s,587,.069,.4)
  strike(s+.075,880,.061,.28)
 for s in [1.59,7.43,12.58,17.05,25.24,28]:
  rush(s-.89,.94,.068)
  if s<28:impact(s,89,.184)
 for s in [7.43,12.58]:
  strike(s,392,.122,.34);strike(s+.13,293.66,.089,.47)
 for s in [17.05,25.24]:
  t=wave(.48)
  add(s,noise(t,620,3900)*.067*np.minimum(t*50,1)*np.exp(-8*t))
  for n,f in enumerate([587,740,880]):strike(s+.1+n*.094,f,.091,.51)
 for s in [20.16,26.45]:
  strike(s,740,.082,.5,-.3);strike(s+.08,1175,.069,.35,.3)
# Mix only the isolated, synced game cues under the original score.
cues=([('a4',7.43,1.10,.51,.29),('b4',12.58,1.10,.62,.29),('c4',17.05,1.1,.5,.38),('d1',23.36,1.19,.54,.39),('d4',25.24,1.1,.53,.39)] if scene=='drop' else [('g_hit',13.1,1.05,1.17,.26),('i_reply',17.61,1.35,1.32,.25),('q_both',38.46,.87,2.05,.28)])
for clip,when,at,dur,gain in cues:
 source=next(Path('.').glob(f'export-{scene}-*/{clip}.mp4'))
 audio=sp.check_output(['ffmpeg','-v','error','-i',str(source),'-vn','-ar','48000','-ac','1','-f','f32le','-'])
 cue=np.frombuffer(audio,dtype='<f4')[round(R*(at-.06)):round(R*(at+dur))].astype(float)
 if len(cue):
  cue*=np.minimum(1,np.minimum(np.arange(len(cue))/960,np.arange(len(cue))[::-1]/3200))
  add(when-.06,cue*gain)
from times import times
grid=times[scene]
for i,(a,b) in enumerate(zip(grid,grid[1:])):speak(i+(19 if scene=='drop' else 0),a,b)
mix=np.tanh(mix)*.79
mix[:200]*=np.linspace(0,1,200)[:,None]
mix[-650:]*=np.linspace(1,0,650)[:,None]
def save():wav.write(scene+'.wav',R,mix.astype('float32'))
save()
res=sp.run(['ffmpeg','-hide_banner','-i',scene+'.wav','-af','ebur128=peak=true','-f','null','-'],stderr=sp.PIPE,text=True).stderr.split('Summary:')[-1]
lufs=float(re.search(r'I:\s+(-*[\d.]+) LUFS',res).group(1))
peak=float(re.search(r'Peak:\s+(-*[\d.]+)',res).group(1))
print('Original loudness',lufs,peak)
gain=min(-14-lufs,-1.4-peak)
mix*=10**(gain/20)
save()
