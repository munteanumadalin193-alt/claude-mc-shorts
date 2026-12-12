"""Stereo procedural foley, arcade score and voice. Times in seconds."""
import numpy as np
from scipy import signal as sg
from scipy.io import wavfile as wav
R=48000
duration=38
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
from pathlib import Path
starts=[0,3.34,6.32,7.27,11.16,15.35,18.5,20.48,23.81,29.8,33.41,34.09,35.06,36.87]
ends=[3.31,6.29,7.2,11.12,15.31,18.46,20.41,23.77,29.76,33.38,34.05,34.96,35.68,37.98]
speech=np.zeros(len(mix))
for i,(a,b) in enumerate(zip(starts,ends)):
 r,x=wav.read('speech/%02d.wav'%i)
 ix=np.flatnonzero(abs(x)>230)
 x=x[max(0,ix[0]-360):ix[-1]+680]
 factor=len(x)/r/(b-a)
 data=sp.check_output(['ffmpeg','-loglevel','error','-f','s16le','-ar',str(r),'-i','-','-af',f'atempo={factor}','-ar','48000','-f','f32le','-'],input=x.tobytes())
 x=np.frombuffer(data,dtype='<f4').astype(float)
 x=sg.sosfilt(sg.butter(2,72,'highpass',fs=R,output='sos'),x)
 x=.74*np.tanh(x/(4.1*x.std()))
 x=x[:round((b-a+.014)*R)]
 x*=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/240)
 if i==11:
  np.save('flip.npy',x)
  speech[round(35.79*R):round(35.79*R)+len(x)]=x
  x=x[::-1]
 s=round(a*R);speech[s:s+len(x)]=x
for i in range(76):
 s=i/2
 if 33.1<s<36.8 or 6.1<s<7.2:continue
 t=wave(.43);f=[130.81,164.81,196,246.94,146.83,196,220,164.81][i%8]
 if 20.48<s<33.3:f*=.75
 add(s,(tone(t,f/2)*.088+tone(t,f)*.024)*np.exp(-6*t)*np.minimum(t*250,1))
 add(s,sg.chirp(t,131,.18,38,'logarithmic',phi=-90)*.11*np.exp(-16*t) if i%2==0 else noise(t,500,5500)*.033*np.exp(-21*t))
 strike(s+.25,f*4,.018,.24,(-1)**i*.58)
for a in [0,3.34,7.27,11.16,15.35,18.5,20.48,23.81,27,29.8,35.77]:
 for j,f in enumerate([660,990,1320]):strike(a+.064*j,f,.055,.31,j*.36-.35)
for a in [1.6,3.34,5.68,7.27,9.2,11.16,13.45,15.35,18.5,20.48,23.81,27,29.8,31.32,35.73,37.98]:
 t=wave(.38)
 add(a-.27,noise(t,230,2600)*np.sin(np.pi*t/.38)**3*.055)
for i in range(14):
 strike(16.13+i*.153,336+32*i,.032,.2)
for i in range(16):
 t=wave(.19);add(26.86+i*.103,(tone(t,99+i*8)*.14+noise(t,150,1200)*.09)*np.exp(-30*t),(-1)**i*.45)
t=wave(2.7);add(26.8,noise(t,40,118)*.066*np.sin(np.pi*t/2.7))
wav.write('score.wav',R,np.tanh(mix+speech[:,None]*1.16).astype('float32'))
