#!/usr/bin/env python3
"""R04 offline original synthetic incident Foley; only two stems and optional mix change."""
import argparse, subprocess as sp, tempfile
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
SR=32000; N=150*SR; rng=np.random.default_rng(271206)
OUT=Path(__file__).resolve().parents[1]/'assets/review/audio'
def tt(d):return np.arange(round(d*SR),dtype=np.float32)/SR
def env(t,d,a=.1,r=.3):return np.clip(np.minimum(t/a,(d-t)/r),0,1)
def norm(x):return x/(np.sqrt(np.mean(x*x))+1e-9)
def band(x,lo,hi):return signal.sosfilt(signal.butter(2,[lo,hi],fs=SR,btype='bandpass',output='sos'),x).astype(np.float32)
def noise(d,lo,hi):return norm(band(rng.standard_normal(round(d*SR)).astype(np.float32),lo,hi))
def put(a,s,x,g=1,pan=0):
 i=round(s*SR);x=x[:max(0,N-i)];a[i:i+len(x),0]+=x*g*np.sqrt(1-pan);a[i:i+len(x),1]+=x*g*np.sqrt(1+pan)
def read(path):
 a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-ar',str(SR),'-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
 assert len(a)>=N;return a[:N].copy()
def save(a,path):
 a=np.tanh(a*1.12)/1.12;a*=min(1,.89/(np.max(np.abs(a))+1e-9))
 with tempfile.TemporaryDirectory() as d:
  w=Path(d)/'audio.wav';wavfile.write(w,SR,np.int16(np.clip(a,-1,1)*32767));sp.run(['ffmpeg','-y','-v','error','-i',str(w),'-ar','48000','-b:a','160k',str(path)],check=True)
def thunder(a,s,d,amp,pan):
 t=tt(d);crack=noise(d,180,6500)*np.exp(-t/.11);body=noise(d,35,220)*np.exp(-t/1.25);roll=noise(d,65,900)*np.exp(-t/2.2)*(.7+.3*np.sin(2*np.pi*(.8*t+.17*t*t))**2);sub=np.sin(2*np.pi*(48*t-2*t*t))*np.exp(-t/.42)
 put(a,s,(.4*crack+.66*body+.46*roll+.19*sub)*env(t,d,.018,.65),amp,pan)
 for lag in [.31,.82]:
  z=tt(min(d-lag,2.2));put(a,s+lag,noise(len(z)/SR,45,450)*np.exp(-z/.8)*env(z,len(z)/SR,.04,.4),amp*.22,-pan*.7)
def siren(a,s,d,mode,amp,pan):
 t=tt(d)
 if mode=='wail':freq=470+690*np.sin(np.pi*t/d)**1.25;gate=env(t,d,.38,.65)
 elif mode=='yelp':
  c=(t/.58)%1;freq=610+780*(1-np.abs(2*c-1));gate=env(t,d,.08,.15)*np.clip((.92-c)*18,0,1)*np.clip(c*22,0,1)
 else:
  c=(t/.92)%1;freq=np.where(c<.5,680,950);gate=env(t,d,.12,.26)*np.clip((.94-c)*18,0,1)
 phase=2*np.pi*np.cumsum(freq)/SR;horn=np.sin(phase)+.32*np.sin(2*phase)+.14*np.sin(3*phase)+.07*np.sin(5*phase)
 put(a,s,horn*gate*(.45+.55*np.sin(np.pi*t/d)**2),amp,pan)
def effects(original):
 a=np.zeros((N,2),np.float32);a[:34*SR]=original[:34*SR]
 for j,s in enumerate([36,40,42.9,47.1,50.9,53.8,55.9,81.05,84.95,87.85,91.05,95,122.55,128,132.55]):thunder(a,s,3.3,.14 if s<79 else .20,(-1)**j*.28)
 for s in [34,45,57,67,79,111,120,135]:
  t=tt(.14);put(a,s,noise(.14,650,3700)*np.exp(-t/.043),.08,.12)
 t=tt(.72);put(a,92.8,noise(.72,55,1400)*env(t,.72,.015,.35)*np.exp(-t/.28),.10,-.13)
 thunder(a,97.82,4.1,.31,.08);t=tt(2.1);boom=np.sin(2*np.pi*(51*t-3*t*t))*np.exp(-t/.62);put(a,97.82,(boom+.52*noise(2.1,28,140)*np.exp(-t/.72))*env(t,2.1,.012,.45),.29,.03)
 for lag,d,g in [(0,.32,.20),(.16,.65,.12),(.43,1.15,.09)]:
  t=tt(d);put(a,97.82+lag,noise(d,260,7200)*np.exp(-t/.19)*env(t,d,.006,.10),g,(-1)**int(lag*10)*.28)
 for s,d,m,g,p in [(101.5,3.3,'wail',.17,-.48),(105.5,2.2,'yelp',.13,.45),(108.4,3.8,'wail',.19,-.35),(112.9,2.65,'hi-lo',.13,.54),(116.4,3,'yelp',.15,-.34),(120.1,4,'wail',.13,.48),(125.1,2.3,'yelp',.10,-.40),(128.1,3,'wail',.12,.37),(132,2.4,'hi-lo',.08,-.34)]:siren(a,s,d,m,g,p)
 return a
def vowel_voice(d,f0,kind,seed):
 t=tt(d);q=t/d;vib=.035*np.sin(2*np.pi*(5.7+seed*.17)*t)+.022*np.sin(2*np.pi*13.1*t)
 if kind=='scream':f=f0*(.83+.42*np.sin(np.pi*q)-.21*q+vib);gate=env(t,d,.065,.35);forms=[(750,1500),(1550,2800),(2750,4000)];weights=[.8,.65,.23]
 else:f=f0*(1+.13*np.sin(2*np.pi*2.8*t)-.22*q+vib);gate=env(t,d,.07,.15)*(.2+.8*np.maximum(0,np.sin(2*np.pi*(2.4+seed*.12)*t))**1.5);forms=[(430,1000),(1100,2200),(2400,3400)];weights=[.85,.52,.16]
 phase=2*np.pi*np.cumsum(f)/SR;raw=sum(np.sin(k*phase+.09*np.sin(2*np.pi*(k*.77+1)*t))/(k**1.04) for k in range(1,21));voice=sum(g*norm(band(raw,lo,hi)) for g,(lo,hi) in zip(weights,forms))+.28*noise(d,550,4800)
 return norm(voice)*gate
def human():
 a=np.zeros((N,2),np.float32)
 events=[(99.9,1.65,380,'scream',.094,-.48),(100.7,1.1,260,'scream',.071,.38),(103.4,1.55,440,'scream',.076,.57),(106.1,1,315,'scream',.067,-.30),(108.2,1.4,390,'scream',.058,.30),(102,2.5,260,'sob',.060,-.30),(105.1,2.1,305,'sob',.075,.24),(109.8,2.8,232,'sob',.062,-.42),(113.5,2.3,285,'sob',.046,.43),(117,1.9,220,'sob',.038,-.24)]
 for j,(s,d,f,k,g,p) in enumerate(events):
  put(a,s,vowel_voice(d,f,k,j),g*(1.25 if k=='scream' else 1.48),p)
  if k=='sob':
   for lag in [.35,.91]:
    z=tt(.23);put(a,s+d+lag,noise(.23,280,2600)*env(z,.23,.035,.08),g*.35,p)
 return a
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--baseline-effects',type=Path,required=True);args=p.parse_args();save(effects(read(args.baseline_effects)),OUT/'sound-effects-review.mp3');save(human(),OUT/'human-atmosphere-review.mp3');print('R04 SFX and human stem rendered')
 mix=np.zeros((N,2),np.float32)
 for name,g in [('music-score',.82),('ambience',.48),('weather',.72),('sound-effects',.86),('human-atmosphere',.67)]:mix+=read(OUT/(name+'-review.mp3'))*g
 save(mix,OUT/'sound-design-mix-review.mp3')
