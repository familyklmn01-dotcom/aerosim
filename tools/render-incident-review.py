"""Offline non-graphic fictional exterior transition review. Photo montage, NOT true aircraft motion or orbit. Requires Pillow and FFmpeg. No network or paid API."""
from pathlib import Path
import argparse, subprocess, math, os
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'assets/review'; MEDIA=ROOT/'assets/media'; W,H,FPS=1280,720,24
R=Image.Resampling.LANCZOS

def read(path):return ImageOps.fit(Image.open(path).convert('RGB'),(W,H),method=R)
A=read(OUT/'plates/exterior-storm-a.jpg');B=read(OUT/'plates/exterior-storm-b.jpg'); pics={i:read(MEDIA/f'shot_{i:02}.png') for i in (9,11,12,13)}
BLACK=Image.new('RGB',(W,H));
def clamp(x):return min(1,max(0,x))
def smooth(x):x=clamp(x);return x*x*(3-2*x)
def drift(im,scale,cx=.5,cy=.5):
 w,h=W/scale,H/scale; x=min(W-w,max(0,W*cx-w/2)); y=min(H-h,max(0,H*cy-h/2));return im.resize((W,H),Image.Resampling.BICUBIC,box=(x,y,x+w,y+h))
def incident(t):
 # Two separate camera angles are editorial cuts, not a geometrically reconstructed orbit.
 if t<4.4:
  q=smooth(t/4.4);im=drift(A,1.13-.10*q,.49-.025*q,.52);return im
 if t<8.8:
  q=smooth((t-4.4)/4.4);im=drift(B,1.035+.06*q,.50+.015*q,.52);return Image.blend(im,BLACK,.82*smooth((t-7.95)/.85))
 # Deliberate cutaway: the physical accident is not animated in this review.
 q=smooth((t-8.8)/2.2);return Image.blend(BLACK,pics[11],q)
def context(sec):
 if sec<89:
  q=smooth((sec-79)/10);return drift(pics[9],1.035+.025*q,.5+.007*q,.5)
 if sec<100:return incident(sec-89)
 if sec<111:
  q=smooth((sec-100)/11);return drift(pics[11],1.035+.025*q,.5,.5).filter(ImageFilter.GaussianBlur(4.5*q*W/832))
 if sec<120:
  q=smooth((sec-111)/9);return drift(pics[12],1.035+.025*q,.5,.5).filter(ImageFilter.GaussianBlur(4.5*(1-q)*W/832))
 q=smooth((sec-120)/15);return drift(pics[13],1.035+.025*q,.5+.007*q,.5)
def encode(path,frames,make,disclaimer=False):
 overlay=None
 if disclaimer:
  overlay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(overlay);font=ImageFont.truetype(os.environ.get('AERO_REGULAR_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),16)
  d.rectangle((0,H-48,W,H),fill=(0,0,0,180));d.text((W//2,H-24),'Dramatisasi fiktif untuk simulasi dan pelatihan. Tidak merepresentasikan kejadian penerbangan sebenarnya.',font=font,fill='white',anchor='mm')
 p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 try:
  for i in range(frames):
   im=make(i/FPS)
   if overlay is not None:im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
   p.stdin.write(im.tobytes())
 finally:p.stdin.close()
 if p.wait():raise RuntimeError('FFmpeg failed')
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--context-output',type=Path);args=parser.parse_args()
 encode(OUT/'shot_10_incident_review.mp4',11*FPS,incident)
 for n,t in [('exterior-angle-a',2),('exterior-angle-b',6),('incident-transition',10.5)]:incident(t).save(OUT/f'{n}-still.jpg',quality=92)
 if args.context_output:encode(args.context_output,56*FPS,lambda t:context(t+79),True)
if __name__=='__main__':main()
