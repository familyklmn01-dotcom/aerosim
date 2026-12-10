#!/usr/bin/env python3
"""Offline original score, synthesized Foley and eSpeak draft voices. Not recorded voices or distress."""
import json, subprocess as sp, tempfile, math, shutil, re, argparse
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'assets/review/audio'; OUT.mkdir(parents=True,exist_ok=True)
VOICE=OUT/'dialogue'; VOICE.mkdir(exist_ok=True)
SR=32000; N=150*SR; rng=np.random.default_rng(20261211)
def run(*cmd): sp.run(cmd,check=True,stdout=sp.DEVNULL,stderr=sp.PIPE)
def tt(d): return np.arange(round(d*SR),dtype=np.float32)/SR
def zeros(): return np.zeros((N,2),np.float32)
def filt(x,lo,hi): return signal.sosfilt(signal.butter(2,[lo,hi],fs=SR,btype='bandpass',output='sos'),x).astype(np.float32)
def norm(x): return x/(np.sqrt(np.mean(x*x))+1e-9)
def env(t,d,a=.2,r=.4): return np.minimum(np.clip(t/a,0,1),np.clip((d-t)/r,0,1))
def put(a,s,x,g=1,pan=0):
 i=round(s*SR); x=x[:max(0,N-i)]; n=len(x)
 if n<=0:return
 if x.ndim==1:a[i:i+n,0]+=x*g*np.sqrt(1-pan);a[i:i+n,1]+=x*g*np.sqrt(1+pan)
 else:a[i:i+n]+=x*g
def noise(d,lo,hi): return norm(filt(rng.standard_normal(round(d*SR)).astype('float32'),lo,hi))
def peak(x,p): return x*(p/max(np.max(np.abs(x)),1e-9))
def encode(a,path,p):
 a=peak(a,p); tmp=path.with_suffix('.tmp.wav');wavfile.write(tmp,SR,np.int16(np.clip(a,-1,1)*32767));run('ffmpeg','-y','-v','error','-i',str(tmp),'-ar','48000','-b:a','128k',str(path));tmp.unlink();return a
# All notes in this score are original. Piano-like struck partials, bowed string-like
# harmonics, low pulses and percussion generated offline without samples or APIs.
def score():
 a=zeros()
 def note(s,d,n,g,kind,pan=0):
  t=tt(d);f=440*2**((n-69)/12);ph=2*np.pi*f*t
  if kind=='piano':
   x=sum(np.sin(ph*k*(1+.0004*k*k))*np.exp(-t*(.9+.35*k))/k**1.4 for k in range(1,7))*env(t,d,.008,.2)
  elif kind=='string':
   x=sum((np.sin(ph*k+.10*np.sin(2*np.pi*5.3*t))+.42*np.sin(ph*k*1.003))/k**1.5 for k in range(1,7))*env(t,d,.45,.65)
  else:
   x=(np.sin(ph)+.35*np.sin(ph*2)+.22*noise(d,40,300))*np.exp(-t*4.0)*env(t,d,.018,.12)
  put(a,s,x,g,pan)
 chords=[[50,57,62,65],[46,53,58,62],[53,60,65,69],[48,55,60,64]]
 for i,s in enumerate(np.arange(0,34,4.25)):
  c=chords[i%4]
  for j,n in enumerate(c):note(s+j*.57,2.4,n+12,.043,'piano',-.22+j*.12)
  for j,n in enumerate(c[:3]):note(s+.08+j*.10,4.14,n+12,.016,'string',-.38+j*.38)
  note(s,4.05,c[0]-12,.023,'string',0)
 for i,s in enumerate(np.arange(34,98.,4)):
  root=[38,37,41,39,38,40,37,38][i%8];level=min(.047,.018+i*.002)
  for j,n in enumerate([root,root+7,root+13]):note(s,3.88,n+12,level*.58,'string',-.3+j*.3)
  for j in range(8):note(s+j*.5,.43,root+(7 if j%4==3 else 0),level*(1.3 if j%4==0 else .8),'pulse',-.15)
  if s>=78:
   for j in range(4):note(s+j,.75,root-5,level*1.15,'pulse',0)
   note(s,3.5,root+25,level*.8,'string',.35)
 for i,s in enumerate([135,139,143,147]):
  c=chords[[0,1,2,0][i]]
  for j,n in enumerate(c):note(s+j*.34,min(2.5,149.8-s-j*.34),n+12,.033,'piano',-.15+j*.1)
  for j,n in enumerate(c[:3]):note(s,min(3.9,149.7-s),n+12,.015,'string',-.3+j*.3)
 t=tt(150);g=np.interp(t,[0,.45,13,14,34,78,95,97.6,98.2,134.8,135.5,147,150],[0,1,1,.8,.86,1.02,1.2,1.25,0,0,.8,.9,0]);a*=g[:,None];return a

def ambience():
 a=zeros()
 for start,d,g,lo,hi in [(0,34.7,.032,45,520),(33,25,.059,45,670),(56,24,.019,110,1500),(77,21.4,.068,40,750),(98,37,.026,80,1900),(134,16,.017,120,1300)]:
  t=tt(d);x=noise(d,lo,hi);x=(.7*x+.2*np.sin(2*np.pi*(86*t+1.6*np.sin(t*.4)))+.1*np.sin(2*np.pi*132*t))*env(t,d,1.2,1.5);put(a,start,x,g,-.06)
 for start,d in [(24,10),(79,19)]:
  t=tt(d);ph=2*np.pi*np.cumsum(82+35*t/d)/SR;x=(np.sin(ph)+.5*np.sin(2.01*ph)+.22*noise(d,95,1100))*env(t,d,1,1);put(a,start,x,.046,.1)
 return a

def weather():
 a=zeros()
 for start,d,g in [(33,25,.056),(55.5,23.8,.009),(77.6,58.5,.071)]:
  t=tt(d);wind=noise(d,90,650);rain=noise(d,1000,8500);shower=(.76+.19*np.sin(t*.73)+.08*np.sin(t*1.83));fade=env(t,d,1.7,2.2);put(a,start,(rain*.73+wind*.40)*shower*fade,g,-.18);put(a,start,noise(d,1400,9200)*fade*shower,g*.38,.7)
 return a

def effects():
 a=zeros()
 def hit(s,d,amp,pan=0):
  t=tt(d);low=noise(d,26,190)*np.exp(-t/1.1);crack=noise(d,240,5700)*np.exp(-t/.12);roll=noise(d,50,700)*np.exp(-t/1.65)*(1+.25*np.sin(2*np.pi*2.3*t));put(a,s,(.70*low+.32*crack+.32*roll)*np.minimum(t/.008,1)*env(t,d,.009,.55),amp,pan)
 t=tt(2.2);put(a,6.55,noise(2.2,260,3500)*np.sin(np.pi*t/2.2)**2,.075,-.25);hit(8.2,1.7,.11)
 for j,s in enumerate([36.10,40.05,42.90,47.10,51.05,53.90,55.95,81.10,85.05,87.9,91.1,95.05,122.65,128.1,132.6]):hit(s,3.1,.14 if s<79 else .22,(-1)**j*.35)
 for s in [34,45,57,67,79,111,120,135]:
  t=tt(.15);put(a,s,noise(.15,650,3700)*np.exp(-t/.045),.085,.15)
 hit(97.82,3.0,.25);t=tt(1.5);put(a,98.05,noise(1.5,380,3500)*np.exp(-t/.3)*env(t,1.5,.01,.2),.10,-.2)
 for j,(s,d) in enumerate([(102,32.8),(109,25.3)]):
  t=tt(d);freq=(670+380*(.5+.5*np.sin(2*np.pi*t/(3.1+j*.9))))*(1-.10*np.tanh((t-13)/4));ph=2*np.pi*np.cumsum(freq)/SR
  x=(np.sin(ph)+.26*np.sin(2*ph)+.11*np.sin(3*ph))*env(t,d,2.8,2.3)*(.8+.2*np.sin(t*.36));put(a,s,x,.105 if j==0 else .065,(-1)**j*.6)
 return a

def human():
 # Stylized formant-synthesized cries/sobs; not recordings of humans.
 a=zeros()
 for j,(s,d,f0) in enumerate([(100.8,1.4,380),(103.2,2.2,290),(105.8,1.8,440),(108.6,2.3,310),(111.5,1.8,250),(115,1.4,340),(119.1,2.0,260),(125.4,1.2,290)]):
  t=tt(d);f=f0*(1+.22*np.sin(np.pi*t/d)-.14*t/d+.04*np.sin(2*np.pi*5.8*t));ph=2*np.pi*np.cumsum(f)/SR;raw=sum(np.sin(k*ph)/k**.9 for k in range(1,13));x=(filt(raw,500,1100)*.65+filt(raw,1250,2750)*.8+.08*noise(d,500,4500));pulse=(.55+.45*np.sin(2*np.pi*(2.1 if j%2 else .65)*t)**2);x=norm(x)*env(t,d,.13,.55)*pulse;put(a,s,x,.034 if j>3 else .047,(-1)**j*.5)
  for k in range(2):
   dt=.36;t=tt(dt);put(a,s+d+k*.55,noise(dt,250,1700)*env(t,dt,.06,.17),.018,(-1)**j*.5)
 return a

def voice_files():
 cues=json.loads((ROOT/'assets/SCN01-VOICE-CUES.json').read_text());out=[]
 roles={'narrator':('id+m3',44,151),'atc':('en-us+m2',43,162),'copilot':('en-us+f3',55,164),'station_ops':('id+f2',54,157),'station_mgr':('id+m4',39,156),'ecc':('id+f4',48,165)}
 with tempfile.TemporaryDirectory() as tmp:
  # Some stock eSpeak variants include 120–140 ms echo. Use isolated, dry copies
  # of the installed variants; never modify the system eSpeak installation.
  version=sp.check_output(['espeak','--version'],text=True,stderr=sp.STDOUT)
  match=re.search(r'Data at:\s*(.+)',version)
  if not match: raise RuntimeError('Cannot locate eSpeak data from --version')
  data=Path(match.group(1).strip())
  dry=Path(tmp)/'espeak-data';shutil.copytree(data,dry)
  for _,(voice,_,_) in roles.items():
   variant=voice.split('+')[1];path=dry/'voices/!v'/variant
   config=path.read_text()
   config=re.sub(r'(?m)^\s*echo\s+[^\n]*\n?', '\n', config)
   # Explicitly disable the delay, including any inherited setting.
   config+='\necho 0 0\n';path.write_text(config)
   assert not any(line.strip().startswith('echo ') and line.split()[1:]!=['0','0'] for line in config.splitlines())
  for c in cues:
   role=c['role'];v,p,speed=roles[role];fn=Path(c['file']).name;raw=Path(tmp)/fn;text=c['text'];maxd=c['maximum_seconds']-.18
   if c['language']=='id-ID':text=text.replace('EX 2026','E X dua nol dua enam').replace('CGK','C G K').replace('OCC','O C C').replace('FAC','F A C')
   for _ in range(4):
    run('espeak',f'--path={tmp}','-v',v,'-p',str(p),'-s',str(speed),'-a','110','-w',str(raw),text);sr,x=wavfile.read(raw);d=len(x)/sr
    if d<=maxd:break
    speed=math.ceil(speed*d/maxd*1.015)
   radio=role in ['atc','copilot','station_mgr'];band='highpass=f=180,lowpass=f=4200' if radio else 'highpass=f=85,lowpass=f=8000' if role=='narrator' else 'highpass=f=120,lowpass=f=6000'
   f=band+',acompressor=threshold=0.12:ratio=2:attack=10:release=90';f+=f',atempo={d/maxd:.5f}' if d>maxd else ''
   wav=VOICE/fn;run('ffmpeg','-y','-v','error','-i',str(raw),'-af',f,'-ar',str(SR),'-ac','1','-c:a','pcm_s16le',str(wav));_,x=wavfile.read(wav);x=x.astype(np.float32)/32768
   x=peak(x,.68);x*=env(tt(len(x)/SR),len(x)/SR,.008,.02);wavfile.write(wav,SR,np.int16(x*32767));assert len(x)/SR<=c['maximum_seconds'];out.append((c,x));print('voice',c['scene'],len(x)/SR,flush=True)
 return out

def mix_existing_stems(voice):
 # Rebuild only the optional offline reference mix. The five approved source MP3s
 # are read, never rewritten. Live browser mixing is unchanged.
 mix=zeros();duck=np.ones(N,np.float32)
 for c,x in voice:
  put(mix,c['start_seconds'],x,.88);i=round(c['start_seconds']*SR);duck[i:min(N,i+len(x))]=.58
 sos=signal.butter(1,2,fs=SR,output='sos');duck=signal.sosfilt(sos,duck,zi=signal.sosfilt_zi(sos))[0].astype(np.float32)
 for name,g in [('music-score',.82),('ambience',.48),('weather',.72),('sound-effects',.86),('human-atmosphere',.67)]:
  path=OUT/(name+'-review.mp3')
  raw=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-ar',str(SR),'-ac','2','-f','f32le','-'])
  a=np.frombuffer(raw,np.float32).reshape(-1,2)
  if len(a)<N-32:raise ValueError('Incomplete review stem: '+str(path))
  n=min(N,len(a));gain=duck if name=='music-score' else (.75+.25*duck);mix[:n]+=a[:n]*g*gain[:n,None]
  del a,raw
 mix*=min(1,.89/max(float(np.max(np.abs(mix))),1e-9))
 path=OUT/'sound-design-mix-review.mp3'
 with tempfile.TemporaryDirectory() as tmp:
  wav=Path(tmp)/'mix.wav';wavfile.write(wav,SR,np.int16(np.clip(mix,-1,1)*32767));run('ffmpeg','-y','-v','error','-i',str(wav),'-ar','48000','-b:a','128k',str(path))

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--voice-only',action='store_true',help='Regenerate dry dialogue only, preserving all existing sound stems byte-for-byte');args=parser.parse_args()
 if args.voice_only:
  mix_existing_stems(voice_files());raise SystemExit(0)
 items=[('music-score-review',score,.48,.82),('ambience-review',ambience,.25,.48),('weather-review',weather,.35,.72),('sound-effects-review',effects,.65,.86),('human-atmosphere-review',human,.32,.67)]
 voice=voice_files();v=zeros();duck=np.ones(N,np.float32)
 for c,x in voice:
  put(v,c['start_seconds'],x,.88);i=round(c['start_seconds']*SR);j=min(N,i+len(x));duck[i:j]=.58
 sos=signal.butter(1,2,fs=SR,output='sos');duck=signal.sosfilt(sos,duck,zi=signal.sosfilt_zi(sos))[0].astype(np.float32)
 mix=v.copy()
 for name,func,p,g in items:
  a=encode(func(),OUT/(name+'.mp3'),p);d=duck if name.startswith('music') else (.75+.25*duck);mix+=a*g*d[:,None];print('stem',name,flush=True);del a
 encode(mix,OUT/'sound-design-mix-review.mp3',.89)
 print('complete',flush=True)
