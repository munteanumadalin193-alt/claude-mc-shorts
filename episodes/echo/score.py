"""Stereo procedural foley, chamber score and voice. Times in seconds."""
import numpy as np
from scipy import signal as sg
from scipy.io import wavfile as wav
R=48000
duration=32.8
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
t=wave(duration)
env=np.clip(t*6,0,1)*np.clip((duration-t)*2.7,0,1)
for i in [-1,1]:
 add(0,(noise(t,260,1240)*.009+noise(t,2000,5100)*.002)*env,.9*i)
 add(0,env*(tone(t,82.41+i*.24)*.025+tone(t,123.47-i*.17)*.009)*np.clip((t-10)*.3,0,1)*(.9+.1*np.cos(2*t)),i*.62)
for s,f in [(0,330),(.42,392),(.84,494),(1.35,659),(2.06,330),(2.48,392),(2.9,494),(3.32,659),(4.12,392),(6.72,330),(7.14,392),(9.74,392),(10.18,330),(11.02,247),(12,164.8),(13.5,155.56),(16.08,155.56),(17.95,123.47),(20.51,164.8),(21.3,155.56),(22.12,123.47),(23.5,82.41),(25.1,164.8),(27.5,123.47),(29.62,82.41),(30.64,123.47),(31.72,155.56)]:
 strike(s,f,.043,2.35,-.22)
 strike(s+.18,2*f,.013,1.94,.42)
for a,b,f in [(4.96,5.88,493.88),(7.82,8.72,739.99),(10.16,11.06,392),(14.33,18.92,311.13)]:
 for j,s in enumerate([a,b]):
  v=j if a<14 else 1-j
  strike(s,f*([1,1.498][v]),.092,1.4,.5-v)
  t=wave(.25)
  add(s,(noise(t,1200,4400)*.035+tone(t,250+v*60)*.082)*np.exp(-28*t)*np.minimum(500*t,1))
for s in [1.97,11.96,14.34,18.92,23.43,27.93,32.1]:
 t=wave(1.35)
 add(s,.136*sg.chirp(t,106,1.35,28,'logarithmic',phi=-90)*np.exp(-2.95*t)*np.minimum(t*72,1))
for s in [2.4,2.83,3.25,3.67,4.1,4.47,28.42,28.83,29.24,29.63,30.02,30.45,30.89,31.3,31.73,32.16]:
 t=wave(.25)
 add(s,(noise(t,162,1760)*.062+tone(t,111)*.083)*np.exp(-21*t)*np.minimum(t*320,1),.39*np.sin(8*s))
for s in [1.96,4.71,7.56,11.92,13.78,18.91,23.45,27.9]:
 t=wave(.5)
 add(s-.37,noise(t,200,1450)*np.sin(np.pi*t/.5)**3*.033)
voice=np.zeros(len(mix))
starts=[.02,2.75,4.7,6.09,7.61,9.79,12.08,14.04,16.28,18.12,20.64,23.01,25.32,29.51]
for i,s in enumerate(starts):
 rate,x=wav.read('speech/%02d.wav'%i)
 x=sg.resample_poly(x.astype(float)/32768,R,rate)
 x=sg.sosfilt(sg.butter(2,72,'highpass',fs=R,output='sos'),x)
 x=.73*np.tanh(x/(4.2*x.std()))
 start=round(s*R)
 assert s+len(x)/R<(starts+[duration])[i+1]
 voice[start:start+len(x)]=x
 for j in range(1,5):add(s+.095*j,x*(.21 if i in [9,13] else .08)**j,(-1)**j*.43)
mix+=voice[:,None]*1.19
mix=np.tanh(mix)*env[:,None]
wav.write('score.wav',R,mix.astype('float32'))
