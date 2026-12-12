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
# Use the complete spoken lines, removing only the silence around them.
voice=np.zeros(len(mix))
starts=[0,3,6,10,14,17,21.18,24,26.19,30]
for i,(a,b) in enumerate(zip(starts,starts[1:])):
 r,x=wav.read('voice/%02d.wav'%i)
 ix=np.flatnonzero(np.abs(x)>195)
 x=x[max(0,ix[0]-450):ix[-1]+600]
 target=b-a-.042
 # Compress long rests before fitting the take to the beat.
 w=r//100;chunks=x[:len(x)//w*w].reshape(-1,w)
 silent=np.max(abs(chunks),axis=1)<230
 keep=np.ones(len(chunks),bool)
 for j in range(4,len(silent)-4):
  if silent[j-4:j+5].all(): keep[j]=False
 if len(x)>target*r:x=np.concatenate([chunks[keep].ravel(),x[len(chunks)*w:]])
 factor=len(x)/r/target
 print(i,round(factor,3))
 data=sp.check_output(['ffmpeg','-loglevel','error','-f','s16le','-ar',str(r),'-i','-','-af',f'atempo={factor}','-ar','48000','-f','f32le','-'],input=x.tobytes())
 x=np.frombuffer(data,dtype='<f4').astype(float)
 x=sg.sosfilt(sg.butter(2,75,'highpass',fs=R,output='sos'),x)
 x=.72*np.tanh(x/(4.1*x.std()))
 x=x[:round((b-a-.01)*R)]
 x*=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/220)
 start=round((a+.004)*R)
 voice[start:start+len(x)]=x
# Two beats per second with short accents on all four reveals.
for n in range(60):
 s=n/2;t=wave(.37)
 f=[146.83,185,220,293.66,196,220,123.47,164.81][n%8]
 add(s,(tone(t,f/2)*.075+tone(t,f)*.018)*np.exp(-6*t)*np.minimum(t*250,1))
 if n%2==0:add(s,sg.chirp(t,147,.18,38,'logarithmic',phi=-90)*.117*np.exp(-15*t))
 else:add(s,noise(t,700,4500)*.033*np.exp(-21*t))
 strike(s+.24,f*4,.016,.21,.47*(-1)**n)
for a in [0,3,10,17,24]:
 for j,f in enumerate([740,988,1480]):strike(a+.072*j,f,.06,.32,j*.38-.42)
for s in [1.62,3,5.52,8,10,12.22,14.73,16.12,17,19.18,21.25,24,26.48,29.22,30]:
 t=wave(.29)
 add(s-.22,noise(t,220,3200)*np.sin(np.pi*t/.29)**3*.049)
for s in [0,.18,.38,.58,.78,.98,1.18,1.38,3.45,4.02,4.59,5.15,6.12,6.72,7.32,7.92,8.69,9.25,10.38,11.38]:
 t=wave(.23)
 add(s,(noise(t,210,3200)*.11+tone(t,119)*.16)*np.exp(-26*t)*np.minimum(500*t,1))
for f in [830,1160,1490,2220,2490,3680]:strike(9.25+rng.uniform(0,.11),f,.058,.49,rng.uniform(-.7,.7))
for s in [12.1,12.29,12.88,13.24,13.6,13.96,14.32]:
 t=wave(.21);add(s,(tone(t,218)*.083+noise(t,310,1470)*.064)*np.exp(-26*t))
for j in range(18):
 s=17.14+.248*j;t=wave(.11)
 add(s,.083*sg.chirp(t,420,.084,164,phi=-90)*np.exp(-22*t),.42*(-1)**j)
for j in range(4):
 t=wave(.24)
 add(21.94+j*.095,.075*sg.chirp(t,890+180*j,.22,1790+110*j,phi=-90)*np.sin(np.pi*t/.24)**2,(-1)**j*.58)
for a in [1.8,2.25,2.65,24.54,25.11,25.61,26.25,26.81,27.17,27.73,28.33]:
 t=wave(.14)
 add(a,.11*sg.chirp(t,143,.12,465,phi=-90)*np.exp(-15*t))
for t0 in [27.73,28.77]:
 t=wave(.18);add(t0,(noise(t,240,1880)*.076+tone(t,89)*.143)*np.exp(-17*t))
mix=np.tanh(mix+voice[:,None]*1.16)
wav.write('score.wav',R,mix.astype('float32'))
