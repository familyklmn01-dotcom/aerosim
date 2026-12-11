#!/usr/bin/env python3
"""R05: offline editing of owner-supplied effects; no live runtime dependency.
Run: python tools/mix-r07-effects.py --sources PATH --baseline PATH --output PATH
Baseline = unmodified R05 assets/review/audio directory. Output must be separate.
Requires numpy, scipy, FFmpeg. Source provenance/license is not established by the filenames.
"""
import argparse, json, hashlib, subprocess as sp
from pathlib import Path
import numpy as np
from scipy import signal
SR=32000; N=150*SR
# stem, master time, source file, source start, duration, target mono RMS, pan, fade-in, fade-out, HP, LP
THUNDER='freesound_community-thunder-54823.mp3'
FIRE='fire-truck-siren-sound-effect-521118.mp3'
POLICE='police-siren-cinematic-hd-371856.mp3'
BOA='sirene-boa.mp3'
MAN='crying-man-effect-free-450354.mp3'
WOMAN='emale-crying-291098.mp3'
BABY='baby-crying-64996.mp3'
SCREAM='male-voice-screaming-loudly-6147.mp3'
FRANTIC='phobiix-frantic-screaming-213549.mp3'
IMPACT='soundreality-boom-impact-645942.mp3'
MAYDAY='soundreality-mayday-166011.mp3'
CUES=[
 ('effects',35.95,THUNDER,0,3.45,.130,-.18,.025,.65,32,4800),
 ('effects',39.85,THUNDER,5.5,2.65,.082,.22,.10,.60,35,3900),
 ('effects',42.75,THUNDER,11.5,2.5,.085,-.15,.10,.55,35,3800),
 ('effects',47.05,THUNDER,.65,3.1,.145,.15,.025,.55,30,5400),
 ('effects',50.9,THUNDER,6,2.6,.105,-.20,.08,.60,35,4100),
 ('effects',53.75,THUNDER,0,3.2,.130,.12,.025,.65,32,4600),
 ('effects',81.02,THUNDER,.55,3.45,.19,-.17,.025,.65,27,6500),
 ('effects',84.9,THUNDER,6,2.65,.115,.2,.05,.6,30,4500),
 ('effects',87.72,THUNDER,0,3.5,.175,-.08,.025,.7,28,5900),
 ('effects',92.0,THUNDER,11.5,3.2,.115,.16,.06,.6,30,4300),
 ('effects',95.0,THUNDER,5.5,2.4,.105,-.1,.05,.55,30,4800),
 ('effects',44.75,MAYDAY,0,11.75,.039,0,.15,.55,240,3100),
 ('effects',97.82,IMPACT,0,6.2,.52,0,.004,1.15,22,10000),
 # First siren: complete decoded BOA recording, including its natural tail.
 ('effects',100.6,BOA,0,None,.145,-.28,.035,.12,100,4800),
 ('effects',116.0,FIRE,4.9,4.1,.125,-.34,.3,.65,120,4200),
 ('effects',120.35,POLICE,4.0,3.5,.078,-.32,.6,.9,180,2800),
 ('effects',124.25,FIRE,1.3,3.25,.080,.36,.65,.85,180,2900),
 ('effects',128.2,POLICE,.5,4.1,.075,-.38,.65,.85,160,2800),
 ('effects',132.8,POLICE,1.0,2.0,.050,.25,.45,.6,200,2600),
 ('effects',122.6,THUNDER,6.0,2.0,.085,.22,.10,.55,40,3400),
 ('effects',128.4,THUNDER,11.5,2.55,.075,-.12,.1,.65,40,3300),
 ('human',100.05,SCREAM,.3,2.1,.19,-.37,.12,.45,170,3800),
 ('human',101.25,FRANTIC,.6,3.2,.13,.42,.12,.65,160,4200),
 ('human',103.55,MAN,.55,4.2,.12,-.32,.55,.65,120,2900),
 ('human',105.0,WOMAN,3.3,3.6,.105,.31,.35,.55,120,3500),
 ('human',106.4,BABY,13.0,3.0,.058,-.48,.65,.65,200,2700),
 ('human',108.95,SCREAM,3.1,1.7,.105,.32,.16,.55,200,3100),
 ('human',109.75,MAN,11.0,4.2,.087,-.22,.4,.8,130,2600),
 ('human',112.9,WOMAN,11.7,2.6,.070,.42,.35,.6,150,2900),
 ('human',115.1,MAN,17.5,3.1,.060,-.42,.5,.8,170,2400),
 ('human',119.0,BABY,27.0,2.65,.039,.45,.55,.8,200,2200),
 ('human',123.4,WOMAN,3.5,2.5,.039,-.4,.4,.75,180,2400),
]
def decode(p,channels=2):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(SR),'-ac',str(channels),'-f','f32le','-']),np.float32).reshape(-1,channels).copy()
def rms(x):return np.sqrt(np.mean(x*x,dtype=np.float64)+1e-12)
def env(n,a,r):
 e=np.ones(n,np.float32)
 for k,rev in [(min(n,round(a*SR)),False),(min(n,round(r*SR)),True)]:
  if k:
   f=(.5-.5*np.cos(np.linspace(0,np.pi,k))).astype(np.float32)
   if rev:e[-k:]*=f[::-1]
   else:e[:k]*=f
 return e

def put(a,start,x,pan):
 i=round(start*SR);x=x[:N-i]
 a[i:i+len(x),0]+=x*np.sqrt(1-pan);a[i:i+len(x),1]+=x*np.sqrt(1+pan)
def limit(x,ceiling=.89):
 # Preserve moderate samples; compress only peaks with a continuous soft knee.
 z=np.abs(x);k=.62; span=ceiling-k
 return np.sign(x)*np.where(z<=k,z,k+span*np.tanh(np.maximum(0,z-k)/span))
def save(x,p):
 assert x.shape==(N,2) and np.isfinite(x).all()
 sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-ar','48000','-b:a','160k',str(p)],input=x.astype(np.float32).tobytes(),check=True)
def main():
 p=argparse.ArgumentParser();p.add_argument('--sources',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 assert a.baseline.resolve()!=a.output.resolve(),'Keep R05 baseline intact.'
 a.output.mkdir(parents=True,exist_ok=True)
 effects=np.zeros((N,2),np.float32);human=np.zeros_like(effects)
 old=decode(a.baseline/'sound-effects-review.mp3');assert len(old)>=N
 effects[:34*SR]=old[:34*SR]
 # Retain the existing intro and recreate only the short communication clicks and landing contact.
 rng=np.random.default_rng(271206)
 def noise(d,lo,hi):
  v=signal.sosfilt(signal.butter(2,[lo,hi],fs=SR,btype='bandpass',output='sos'),rng.standard_normal(round(d*SR))).astype(np.float32)
  return v/rms(v)
 for s in [34,45,57,67,79,111,120,135]:
  t=np.arange(round(.14*SR))/SR;put(effects,s,noise(.14,650,3700)*np.exp(-t/.043)*.065,.1)
 t=np.arange(round(.72*SR))/SR;put(effects,92.8,noise(.72,55,1400)*np.exp(-t/.28)*env(len(t),.015,.35)*.105,-.13)
 source_names=sorted({c[2] for c in CUES}); decoded={n:decode(a.sources/n,1)[:,0] for n in source_names}
 records=[]
 for stem,start,name,offset,duration,target,pan,fade_in,fade_out,hp,lp in CUES:
  if duration is None:duration=len(decoded[name])/SR-offset
  x=decoded[name][round(offset*SR):round((offset+duration)*SR)].copy()
  assert len(x)>=round(duration*SR)-1,(name,offset,duration)
  x=signal.sosfilt(signal.butter(2,[hp,lp],fs=SR,btype='bandpass',output='sos'),x).astype(np.float32)
  x*=target/max(rms(x),1e-6)
  if name==IMPACT:
   bass=signal.sosfilt(signal.butter(2,[27,125],fs=SR,btype='bandpass',output='sos'),x).astype(np.float32)
   x+=bass*.45
  x=limit(x,.90 if name==IMPACT else .82)*env(len(x),fade_in,fade_out)
  put(effects if stem=='effects' else human,start,x,pan)
  records.append(dict(stem=stem,time=start,source=name,source_offset=offset,duration=duration,target_rms=target,pan=pan,fade_in=fade_in,fade_out=fade_out,highpass_hz=hp,lowpass_hz=lp))
 effects=limit(effects);human=limit(human)
 for name,v in [('sound-effects',effects),('human-atmosphere',human)]:save(v,a.output/(name+'-review.mp3'))
 mix=np.zeros_like(effects)
 for name,gain in [('music-score',.82),('ambience',.48),('weather',.72),('sound-effects',.86),('human-atmosphere',.67)]:
  loc=a.output if name in ['sound-effects','human-atmosphere'] else a.baseline
  x=decode(loc/(name+'-review.mp3'));assert len(x)>=N;mix+=x[:N]*gain
 peak=float(np.max(np.abs(mix))); print('Combined five-stem peak before review limiter:',peak)
 # The offline review limiter does not change live track gains.
 save(limit(mix,.93),a.output/'sound-design-mix-review.mp3')
 manifest={'scope':'R07 supplied sound integration','sample_rate':SR,'duration_seconds':150,'source_rights':'Owner supplied; individual licenses unverified. Confirm permission before public release.','sources':[{ 'filename':n,'sha256':hashlib.sha256((a.sources/n).read_bytes()).hexdigest()} for n in source_names],'cues':records,'live_mix_peak_estimate':peak}
 (a.output/'R07-EFFECT-CUES.json').write_text(json.dumps(manifest,indent=2)+'\n')
 print(len(records),'cues;',len(source_names),'source files used')
if __name__=='__main__':main()
