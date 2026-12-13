"""Time the two original scores and voices against the selected gameplay."""
import sys,subprocess as sp,json,re
from pathlib import Path
scene=sys.argv[1]
import numpy as np
from scipy import signal as sg
from scipy.io import wavfile as wav
R=48000
duration=24 if scene=="alarm" else 39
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
from times import times
grid=times[scene]
def rock(s,pan=0,gain=.16):
 t=wave(.6)
 a=noise(t,120,950)*np.exp(-12*t)+noise(t,2030,3900)*.17*np.exp(-9*t)
 add(s,a*gain*np.minimum(250*t,1),pan)
 impact(s,61,gain*1.25)
if scene=='statue':
 t=wave(duration)
 env=np.minimum(1,t*5)*np.clip((duration-t)*6,0,1)
 # The drone cuts when the narrator blinks. The music then plays in reverse order.
 hold=1-.99*np.clip((t-24.21)*4,0,1)*np.clip((26.08-t)*4,0,1)
 for j in [-1,1]:
  add(0,(noise(t,300,1300)*.0063+noise(t,2300,4400)*.0021)*env*hold,j*.91)
  add(0,env*(tone(t,65.4+j*.25)*.038+tone(t,98.0-j*.28)*.016)*(.7+.26*np.cos(2.1*t))*hold,j*.59)
 for n,s in enumerate([0,2.51,5.14,7.43,10.58,12.23,14.44,17.03,19.47,21.62,25.86,28.13,30.24,33.04,35.06,36.93]):
  f=[392,311,293.66,196,207.65,146.83,138.59,130.8,98,65.4,130.8,138.59,146.83,207.65,293.66,392][n]
  strike(s,f,.047,2.28,.29*(-1)**n)
  strike(s+.14,f*1.5,.022,1.74,-.54)
 for s in [0,5.14,9.31,12.23,14.66,15.86,16.86,18.06,18.89,25.86,30.24,35.93]:rock(s,gain=.14 if s<14 or s>24 else .089)
 for s in [2.28,4.84,7.19,10.3,11.9,14.19,16.73,19.18,21.35,25.34,29.98,32.87,34.72,36.74,38.51]:rush(s,.42,.024)
 for s in [19.8,20.81,21.76,22.62,23.39,24.07,27.18,28.12,28.94,29.71,30.4,31,31.53,32.01,32.45]:
  impact(s,67,.129);impact(s+.17,62,.09)
 t=wave(1.73)
 add(23.03,noise(t,170,1800)*.042*(t/1.73)**2*np.clip((1.73-t)*21,0,1))
 strike(31.85,1046.5,.048,2.87,-.38)
else:
 for i in range(56):
  s=i*3/7
  if any(abs(s-u)<.28 for u in [4,8.57,11.63,15.48,23]):continue
  f=[82.41,65.41,73.42,98][i//4%4]
  t=wave(.37)
  add(s,(tone(t,f)+.36*tone(t,2*f))*.066*np.exp(-7*t)*np.minimum(t*230,1)*np.clip((.37-t)*23,0,1))
  if i%2==0:impact(s,85,.053)
  else:
   t=wave(.11)
   add(s,noise(t,1400,8600)*.026*np.minimum(t*300,1)*np.exp(-39*t))
  strike(s+.213,[493.88,659,740,783.99,587.33,440,392,329.6][i%8],.037,.45,.33*(-1)**i)
 for s in [0,2.88,6.64,9.91,13.23,18.57,21.47]:
  strike(s,740,.064,.45);strike(s+.075,1110,.06,.32)
 for s in [4.02,8.58,11.65,23.03]:
  impact(s,85,.168);strike(s,392,.093,.28);strike(s+.12,293.66,.08,.37)
 for i,f in enumerate([587.33,739.99,880,1174.66]):strike(15.71+i*.092,f,.07,.49)
 for s in [0,1.02,1.92,2.66,3.65,6.45,8.18,9.73,11.25,13.06,15.16,18.36,21.19,22.63]:rush(s,.32,.037)
# Retain the in-world sculk clicks and the double's walk to bed.
cues=([('a4',4.06,.92,.74,.42),('b4',8.6,.92,.8,.42),('c4',11.69,.92,.75,.42),('d4',15.66,.92,.5,.35),('e4',23.03,.92,.7,.42)] if scene=='alarm' else [('q',37.49,1.,.7,1.1)])
for clip,when,at,dur,gain in cues:
 source=next(Path('.').glob(f'export-{scene}-*/{clip}.mp4'))
 audio=sp.check_output(['ffmpeg','-v','error','-i',str(source),'-vn','-ar','48000','-ac','1','-f','f32le','-'])
 cue=np.frombuffer(audio,dtype='<f4')[round(R*(at-.06)):round(R*(at+dur))].astype(float)
 if len(cue):
  cue*=np.minimum(1,np.minimum(np.arange(len(cue))/960,np.arange(len(cue))[::-1]/3200))
  add(when-.06,cue*gain)
for i,(a,b) in enumerate(zip(grid,grid[1:])):speak(i+(17 if scene=='alarm' else 0),a,b)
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
