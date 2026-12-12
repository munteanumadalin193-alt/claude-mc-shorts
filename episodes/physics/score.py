"""Stereo procedural foley, arcade score and voice. Times in seconds."""
import numpy as np
from scipy import signal as sg
from scipy.io import wavfile as wav
R=48000
duration=30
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
import subprocess as sp
# A 120 BPM loop. Duck the beat around the impact and punchlines.
env=wave(duration)
duck=np.ones_like(env)
for a,b in [(11.93,12.4),(16.65,17.5),(21.1,22.53),(28.9,29.7)]:
 duck*=.08+.92*np.clip(np.maximum(a-env,env-b)*9,0,1)
for n in range(60):
 s=n*.5
 if duck[int(s*R)]<.2:continue
 f=[164.81,196,246.94,293.66,220,246.94,196,146.83][n%8]
 t=wave(.36)
 add(s,(tone(t,f/2)*.068+tone(t,f)*.021)*np.exp(-6*t)*np.minimum(180*t,1))
 if n%2==0:add(s,sg.chirp(t,138,.2,38,'logarithmic',phi=-90)*.115*np.exp(-17*t))
 else:add(s,noise(t,900,4500)*.03*np.exp(-24*t))
 strike(s+.24,f*4,.017,.2,(-1)**n*.5)
 t=wave(.12)
 add(s+.25,noise(t,5500,12000)*.013*np.exp(-40*t))
for s in [0,3,10.1,19.5,25,29]:
 strike(s,740,.056,.29)
 strike(s+.09,988,.04,.33)
for a,b in [(3.7,9.68),(10.84,12),(15.96,16.82)]:
 t=wave(b-a)
 for j in [-1,1]:add(a,noise(t,250,3700)*.029*np.sin(np.pi*t/(b-a))**2,j*.83)
def bounce(s):
 t=wave(.45)
 add(s,sg.chirp(t,135,.42,760,method='quadratic',phi=-90)*np.exp(-5*t)*.19)
for s in [2.22,12.02,26.37]:bounce(s)
for s in [16.48,27.72]:
 t=wave(.26)
 add(s,(noise(t,210,1500)*.15+tone(t,87)*.25)*np.exp(-22*t))
for s in [1.49,21.92]:
 t=wave(1.85)
 for k in [-1,1]:
  add(s,(noise(t,37,157)*.31+noise(t,330,4600)*.128*np.exp(-6*t))*np.exp(-3.4*t),.64*k)
for s in [1,1.78,2.98,6.45,10,14.15,19.42,24.97,28.95]:
 t=wave(.34)
 add(s-.24,noise(t,210,2200)*np.sin(np.pi*t/.34)**3*.044)
voice=np.zeros(len(mix))
starts=[.01,3.06,4.94,8.79,10.13,11.72,14.22,19.56,21.98,24.07,29.0,17.14]
for i,s in enumerate(starts):
 raw=sp.check_output(['ffmpeg','-loglevel','error','-i','voice/%02d.wav'%i,'-af','atempo=1.30' if i==0 else 'anull','-ar','48000','-f','f32le','-'])
 x=np.frombuffer(raw,dtype='<f4')
 last=np.where(abs(x)>.006)[0][-1]
 x=x[:last+int(.035*R)]
 x=sg.sosfilt(sg.butter(2,72,'highpass',fs=R,output='sos'),x)
 x=.68*np.tanh(x/(4.3*x.std()))
 start=round(s*R)
 print(i,s,round(s+len(x)/R,2))
 assert start+len(x)<=len(voice) and not voice[start:start+len(x)].any()
 voice[start:start+len(x)]=x
mix=np.tanh(mix*duck[:,None]**.19+voice[:,None]*1.2)
mix*=np.clip((duration-env)*45,0,1)[:,None]
wav.write('score.wav',R,mix.astype('float32'))
