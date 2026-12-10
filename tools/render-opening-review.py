"""Offline, silent photo-composite opening review. Requires Pillow, numpy, FFmpeg.
Not an articulated 3D render or approved production footage. No paid API.
"""
from pathlib import Path
import os, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'assets/review'
W,H,FPS=1280,720,24; R=Image.Resampling.LANCZOS
photo=Image.open(OUT/'plates/opening-aircraft.jpg').convert('RGB').resize((W,H),R)
# Outline traced against the generated plate at normalized 1648x928 coordinates.
points=[(94,322),(104,328),(132,390),(150,405),(195,416),(448,436),(590,445),(607,427),(592,420),(390,393),(404,389),(609,402),(583,394),(593,381),(607,372),(591,174),(609,165),(620,181),(658,315),(674,345),(694,358),(795,342),(932,324),(1034,310),(1082,303),(1085,286),(1090,287),(1103,307),(1164,309),(1203,323),(1230,346),(1265,386),(1287,423),(1288,437),(1364,429),(1510,405),(1543,395),(1520,323),(1526,320),(1538,324),(1567,375),(1573,391),(1567,404),(1552,414),(1402,442),(1382,452),(1340,453),(1294,460),(1275,479),(1250,497),(1256,521),(1250,546),(1234,564),(1209,576),(1168,579),(1132,572),(1109,554),(1093,529),(1092,517),(995,526),(951,531),(946,538),(851,534),(790,522),(777,538),(766,558),(744,574),(718,581),(685,580),(655,568),(637,545),(629,523),(635,499),(642,481),(597,475),(546,467),(527,470),(514,475),(502,471),(501,462),(375,449),(362,458),(349,459),(342,454),(343,443),(176,427),(137,418),(122,404),(111,385),(94,329)]
mask=Image.new('L',(W,H));ImageDraw.Draw(mask).polygon([(round(x*W/1648),round(y*H/928)) for x,y in points],fill=255);mask=mask.filter(ImageFilter.GaussianBlur(.7))
font=lambda sz,b=True:ImageFont.truetype(os.environ.get('AERO_BOLD_FONT' if b else 'AERO_REGULAR_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),sz)
def smooth(t):t=min(1,max(0,t));return t*t*(3-2*t)
def mix(a,b,t):return a+(b-a)*t
def zoom(im,s,dx=0,dy=0):
 ww,hh=round(W/s),round(H/s);x=round((W-ww)/2+dx);y=round((H-hh)/2+dy);return im.crop((x,y,x+ww,y+hh)).resize((W,H),R)
def overlay(base,layer,xy=(0,0),alpha=1):
 if alpha<=0:return
 if alpha<.999:
  layer=layer.copy();layer.putalpha(layer.getchannel('A').point(lambda x:round(x*alpha)))
 base.alpha_composite(layer,tuple(map(round,xy)))
Y,X=np.mgrid[0:H,0:W].astype(np.float32);g=np.clip(1-np.sqrt(((X-W*.53)/(W*.78))**2+((Y-H*.42)/(H*.8))**2),0,1)**2
navy=Image.fromarray(np.stack([8+13*g,16+25*g,26+37*g],axis=-1).astype(np.uint8),'RGB');black=Image.new('RGB',(W,H))
logo=font(104);d=ImageDraw.Draw(Image.new('RGB',(1,1)));x0=(W-d.textlength('AERO-SIM',font=logo))/2;ix=x0+d.textlength('AERO-S',font=logo);iw=d.textlength('I',font=logo);center=(ix+iw/2,H*.5);y0=H*.5-60
letters=Image.new('RGBA',(W,H));dr=ImageDraw.Draw(letters);dr.text((x0,y0),'AERO-S',font=logo,fill=(242,246,250,255));dr.text((ix+iw,y0),'M',font=logo,fill=(242,246,250,255))
glyph=Image.new('RGBA',(W,H));ImageDraw.Draw(glyph).text((ix,y0),'I',font=logo,fill=(242,246,250,255))
credit=Image.new('RGBA',(W,H));ImageDraw.Draw(credit).text((W-66,H-71),'MF Studio',font=font(24,False),fill=(222,228,235,255),anchor='rs')
cloud_mask=Image.fromarray(np.broadcast_to((np.clip((Y-H*.65)/(H*.20),0,1)*255).astype(np.uint8),(H,W)).copy(),"L")
def frame01(i):
 p=smooth(i/(7*FPS-1));base=zoom(photo,1.022+.045*p,4*p,-3*p)
 # Independent lower cloud plate motion, feathered below the aircraft silhouette.
 clouds=zoom(photo,1.025+.057*p,-7*p,-3*p);return Image.composite(clouds,base,cloud_mask)
end=frame01(7*FPS-1);m=zoom(mask,1.067,4,-3);bbox=m.getbbox();plane=end.convert('RGBA');plane.putalpha(m);plane=plane.crop(bbox);white=Image.new('RGBA',plane.size,(238,242,246,255));white.putalpha(plane.getchannel('A'));start=((bbox[0]+bbox[2])/2,(bbox[1]+bbox[3])/2)
def frame02(i):
 t=i/FPS;bg=Image.blend(end,navy,smooth(t/1.25)).convert('RGBA');q=smooth((t-.45)/2.4);fade=smooth((t-.2)/1.1)
 layer=Image.blend(plane,white,fade);s=mix(1,.075,q);layer=layer.resize((max(1,round(layer.width*s)),max(1,round(layer.height*s))),R).rotate(-85*q,expand=True,resample=Image.Resampling.BICUBIC)
 cx=mix(start[0],center[0],q);cy=mix(start[1],center[1],q);overlay(bg,layer,(cx-layer.width/2,cy-layer.height/2),1-smooth((t-2.55)/.55));overlay(bg,letters,alpha=smooth((t-1.25)/1.25));overlay(bg,glyph,alpha=smooth((t-2.55)/.55));overlay(bg,credit,alpha=smooth((t-2.55)/.8));return Image.blend(bg.convert('RGB'),black,smooth((t-5.75)/1.2))
def encode(path,frame):
 proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 try:
  for i in range(7*FPS):proc.stdin.write(frame(i).convert('RGB').tobytes())
 finally:proc.stdin.close()
 if proc.wait():raise RuntimeError('encoding failed')
if __name__=='__main__':
 encode(OUT/'shot_01_opening_review.mp4',frame01);encode(OUT/'shot_02_ident_review.mp4',frame02)
 # Crop below the aircraft; title plate is an upscaled cloud crop, not native Full HD.
 cloud=ImageOps.fit(photo.crop((0,458,520,H)),(W,H),method=R);cloud=Image.blend(cloud,navy,.55);d=ImageDraw.Draw(cloud)
 d.text((W/2,H*.41),'FAMILY ASSISTANCE CENTER',font=font(51),fill=(247,249,252),anchor='mm');d.text((W/2,H*.51),'SIMULATION',font=font(51),fill=(247,249,252),anchor='mm');d.line((W*.43,H*.59,W*.57,H*.59),fill=(231,209,167),width=2);d.text((W/2,H*.65),'EX 2026  |  DPS – CGK',font=font(25,False),fill=(235,237,242),anchor='mm');cloud.save(ROOT/'assets/media/shot_03.png',optimize=True)
 for name,im in [('opening',frame01(84)),('ident-transition',frame02(48)),('ident-hold',frame02(105))]:im.convert('RGB').save(OUT/f'{name}-still.jpg',quality=91)
 print('Rendered two 7-second review clips at 720p/24fps.')
