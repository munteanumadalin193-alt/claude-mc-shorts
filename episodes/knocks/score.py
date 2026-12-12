"""Stereo procedural foley, chamber score and voice. Times in seconds."""
import numpy as np
from scipy import signal as sg
from scipy.io import wavfile as wav
R=48000
duration=33
rng=np.random.default_rng(2126)
mix=np.zeros((R*duration,2))
def add(s,a,pan=0):
 i=round(s*R); n=min(len(a),len(mix)-i)
 mix[i:i+n]+=a[:n,None]*np.sqrt([1-pan,1+pan])
def wave(d):return np.arange(int(d*R))/R
def tone(t,f):return np.sin(2*np.pi*f*t)
def noise(t,lo,hi):
 a=sg.sosfilt(sg.butter(3,(lo,hi),fs=R,btype='bandpass',output='sos'),rng.standard_normal(len(t)))
 return a/a.std()
def strike(s,f,v,d=1,pan=0):
 t=wave(d)
 a=sum(tone(t,f*r)*np.exp(-5*r**.58*t/d)*k for r,k in [(1,1),(2.01,.33),(3.98,.15),(6.13,.04)])
 add(s,v*a*np.minimum(t*230,1)*np.clip((d-t)*15,0,1),pan)
for start in [10.47,31.02]:
 for i,dt in enumerate([0,.38,1.04]):
  t=wave(1.2);f=[162,177,146][i]
  a=(tone(t,f)*np.exp(-24*t)+.59*tone(t,2.63*f)*np.exp(-39*t)+.29*noise(t,220,3000)*np.exp(-110*t)+.65*tone(t,85)*np.exp(-18*t))
  for lag,amp,pan in [(0,.39,0),(.046,.074,-.54),(.091,.05,.54),(.164,.025,0)]:
   add(start+dt+lag,a*amp,pan)
# Room tone, wind and a slow, detuned pedal
t=wave(duration);env=np.clip(t*3,0,1)*np.clip((duration-t)*1.5,0,1)
duck=np.ones_like(t)
for s,e in [(9.7,11.85),(21.5,22.9),(29.3,33)]:
 duck*=.12+.88*np.clip(np.maximum(s-t,t-e)*3,0,1)
for i in [-1,1]:
 add(0,(noise(t,150,1100)*.008+noise(t,2200,5000)*.0018)*env,i*.8)
 add(0,env*duck*(tone(t,73.416+i*.21)+.43*tone(t,110+i*.31))*(.026+.007*np.sin(t*2)),.6*i)
for s,f in [(0,587.33),(1.21,440),(2.71,349.23),(4.6,329.63),(5.58,233.08),(6.75,293.66),(7.88,440),(8.55,587.33),(12.05,146.83),(15.42,220),(16.4,293.66),(17.4,349.23),(18.34,440),(19.16,466.16),(20,659.26),(20.9,880),(22.8,174.61),(23.92,293.66),(25.05,440),(25.68,587.33),(27.1,233.08),(28.1,220),(29.42,146.83)]:
 strike(s,f,.047,2.8,.27*np.sin(s*6))
 strike(s+.17,f,.014,2.1,-.45)
for s in (0,5.52,12.04,15.44,21.93,26.96,32.06):
 t=wave(1.7);add(s,.139*sg.chirp(t,94,1.7,29,'logarithmic',phi=-90)*np.exp(-2.8*t)*np.minimum(48*t,1))
for s in (.1,.52,.94,1.36,1.78,2.2,14,14.46,14.95,15.64,16.12,16.55,17,17.45,17.9,18.35,18.8):
 t=wave(.3);dig=14<=s<15.2
 add(s,(noise(t,170,1650)*.052+tone(t,107)*.07)*np.exp(-22*t)*np.minimum(t*450,1)*(1.7 if dig else .72),.23*np.sin(s*7))
for s in (7.82,25.57):
 t=wave(.38);add(s,.037*noise(t,440,3400)*np.exp(-13*t))
for s in [2.67,6.59,15.39,19.15,21.89,27,29.62]:
 t=wave(.6);add(s-.44,noise(t,130,980)*np.sin(np.pi*t/.6)**3*.027)
voice=np.zeros(len(mix))
for i,s in enumerate([.05,2.72,4.49,6.74,9,12.05,13.95,15.68,19.18,22.26,24.04,27.16,29.62]):
 rate,x=wav.read('speech/%02d.wav'%i)
 x=sg.resample_poly(x.astype(float)/32768,R,rate)
 x=sg.sosfilt(sg.butter(2,72,'highpass',fs=R,output='sos'),x)
 x=.73*np.tanh(x/(4.2*x.std()))
 start=round(s*R);voice[start:start+len(x)]=x
 for j in range(1,5):add(s+.091*j,x*(.24 if 12<=s<24 or i==12 else .1)**j,(-1)**j*.43)
mix+=voice[:,None]*1.19
mix=np.tanh(mix)*env[:,None]
wav.write('score.wav',R,mix.astype('float32'))
