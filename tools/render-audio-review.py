"""Original procedural noise-based sound-design sketches, not field recordings.
No oscillators, voice synthesis, or third-party sound assets. Review only."""
from pathlib import Path
import subprocess, numpy as np
from scipy.signal import butter, sosfilt
from scipy.ndimage import gaussian_filter1d
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'assets/review/audio'; OUT.mkdir(parents=True,exist_ok=True)
SR=24000; D=150; N=SR*D; rng=np.random.default_rng(20261210)
t=np.arange(N)/SR

def band(n,lo,hi):
    x=sosfilt(butter(3,[lo,hi],btype='bandpass',fs=SR,output='sos'),rng.standard_normal(n)).astype('float32')
    return x/(np.std(x)+1e-9)
def envelope(points):return np.interp(t,*zip(*points)).astype('float32')
def event(out,at,dur,lo,hi,vol,decay=3):
    n=min(int(dur*SR),N-int(at*SR)); u=np.arange(n)/SR
    e=np.minimum(u/.045,1)*np.exp(-decay*u/dur)*np.minimum((dur-u)/.15,1)
    for c in range(2):out[int(at*SR):int(at*SR)+n,c]+=band(n,lo,hi)*e*vol

def write(name,x):
    peak=float(np.max(np.abs(x))); x*=min(1,.83/max(peak,1e-8));
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-ar','48000','-codec:a','libmp3lame','-b:a','128k',str(OUT/name)],input=x.astype('<f4').tobytes(),check=True)
    return x
weather=np.zeros((N,2),np.float32)
w=envelope([(0,0),(32,0),(35,.025),(45,.042),(57,.016),(67,.008),(77,.025),(89,.075),(100,.055),(120,.045),(134,.035),(136,0),(150,0)])
for c in range(2):weather[:,c]=w*(.6*band(N,220,3800)+.28*band(N,65,450)+.12*band(N,3500,8300))
for a,d,v in [(37.1,4,.055),(47.5,3.4,.042),(82,4.8,.073),(94,5,.085),(105,3.8,.047),(126,4,.035)]:event(weather,a,d,24,180,v,2.5)
weather=write('weather-review.mp3',weather)
amb=np.zeros((N,2),np.float32)
a=envelope([(0,.005),(7,.004),(14,.003),(20,.024),(30,.038),(34,.033),(45,.028),(57,.007),(67,.005),(79,.028),(89,.045),(100,.006),(111,.006),(120,.008),(135,.005),(145,0),(150,0)])
for c in range(2):amb[:,c]=a*(.72*band(N,45,165)+.20*band(N,165,700)+.08*band(N,800,2800))
amb=write('ambience-review.mp3',amb)
fx=np.zeros((N,2),np.float32)
for a in [34.05,45.03,57.03,79.03,111.03,120.03]:event(fx,a,.28,650,4500,.045,5)
for a,d,v in [(7.1,.8,.03),(28.5,3,.038),(88.8,2.0,.045),(99.1,.8,.10),(100,2.5,.07)]:event(fx,a,d,30,450,v,3.8)
fx=write('sound-effects-review.mp3',fx)
mix=weather*.55+amb*.52+fx*.65
# Sample uses same baseline track gains; no music/voices/human sounds.
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-ar','48000','-c:a','libmp3lame','-b:a','160k',str(OUT/'sound-design-mix-review.mp3')],input=mix.astype('<f4').tobytes(),check=True)
print('Rendered three independent 150 s draft stems and a combined audition.')
