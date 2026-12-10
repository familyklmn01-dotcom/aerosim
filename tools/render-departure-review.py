"""Offline Scene 04 review, silent photo composites, not actual boarding/pushback/take-off footage. Requires Pillow, numpy, FFmpeg and prior opening review."""
from pathlib import Path
import importlib.util, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'assets/review'; W,H,FPS=1280,720,24
R=Image.Resampling.LANCZOS
spec=importlib.util.spec_from_file_location('opening',Path(__file__).with_name('render-opening-review.py')); opening=importlib.util.module_from_spec(spec);spec.loader.exec_module(opening)
apron=ImageOps.fit(Image.open(OUT/'plates/departure-apron.jpg').convert('RGB'),(W,H),method=R)
photo=opening.photo
plane=photo.convert('RGBA');plane.putalpha(opening.mask);plane=plane.crop(opening.mask.getbbox())
# Preserve cloud aspect; create low-frequency sky between independent photo bands.
# The broad gradient is a review composite, not a real aerial background.
sky_band=photo.crop((0,0,W,123)).resize((W,235),R)
cloud_band=photo.crop((0,465,W,H)).resize((W,345),R)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); xf=X/W;yf=Y/H
left=np.array([230,160,100]);right=np.array([63,102,145]);top=np.array([85,118,155])
horizon=left[None,None,:]*(1-xf[:,:,None])+right[None,None,:]*xf[:,:,None];blend=np.clip(yf/.64,0,1)[:,:,None]
arr=(top[None,None,:]*(1-blend)+horizon*blend).clip(0,255).astype('uint8');base=Image.fromarray(arr,'RGB')
# Feather both plates; the gradient hides any hard join.
for plate,offset,alpha in [(sky_band,0,1-np.clip((np.arange(235)-100)/135,0,1)),(cloud_band,H-345,np.clip(np.arange(345)/90,0,1))]:
 m=Image.fromarray(np.repeat((alpha[:,None]*255).astype('uint8'),W,axis=1),'L');base.paste(plate,(0,offset),m)
font=ImageFont.truetype(os.environ.get('AERO_REGULAR_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),24)
def smooth(x):return opening.smooth(x)
def cropzoom(im,scale,cx,cy):
 w,h=round(W/scale),round(H/scale);x=max(0,min(W-w,round(cx-w/2)));y=max(0,min(H-h,round(cy-h/2)));return im.crop((x,y,x+w,y+h)).resize((W,H),R)
def frame(i):
 t=i/FPS
 if t<5:
  q=smooth(t/5);im=cropzoom(apron,1.015+.075*q,W*.5+12*q,H*.5)
 elif t<8.5:
  q=smooth((t-5)/3.5);im=cropzoom(apron,1.32+.10*q,W*.61-20*q,H*.64-8*q)
 else:
  q=smooth((t-8.5)/5.5);im=cropzoom(base,1.04+.055*q,W*.5-12*q,H*.5+5*q).convert('RGBA')
  s=.74+.06*q;p=plane.resize((round(plane.width*s),round(plane.height*s)),R).rotate(4+3*q,expand=True,resample=Image.Resampling.BICUBIC)
  cx=W*(.46+.13*q);cy=H*(.56-.13*q);im.alpha_composite(p,(round(cx-p.width/2),round(cy-p.height/2)));im=im.convert('RGB')
 if t<5:
  layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer);d.rounded_rectangle((40,42,335,93),radius=5,fill=(10,19,31,170));d.text((55,67),'EX 2026  |  DPS – CGK',font=font,fill=(246,248,251,255),anchor='lm');im=Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
 return im
def encode():
 path=OUT/'shot_04_departure_review.mp4'
 p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 try:
  for i in range(14*FPS):p.stdin.write(frame(i).tobytes())
 finally:p.stdin.close()
 if p.wait():raise RuntimeError('FFmpeg failed')
 for name,t in [('departure-apron',2),('departure-detail',6.5),('departure-airborne',11)]:frame(round(t*FPS)).save(OUT/f'{name}-still.jpg',quality=92)
if __name__=='__main__':encode()
