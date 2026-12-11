"""Derive local preview geometry/plates from the existing fictional aircraft and image assets.
Requires numpy, trimesh and Pillow; no network or paid dependency. Geometry source remains the original GLB.
"""
from pathlib import Path
import base64
import numpy as np
import trimesh as tm
from PIL import Image, ImageDraw, ImageFilter
root=Path(__file__).resolve().parents[1];out=root/'assets/review/flight';out.mkdir(parents=True,exist_ok=True)
s=tm.load(root/'assets/review/aircraft-review.glb',force='scene')
def encode(meshes):
    data=[]
    for m in meshes:
        f=m.faces; v=m.vertices[f].reshape(-1,3); n=m.vertex_normals[f].reshape(-1,3)
        c=np.asarray(m.visual.vertex_colors)[f].reshape(-1,4)[:,:3]/255
        data.append(np.c_[v,n,c])
    a=np.concatenate(data).astype('<f4');return base64.b64encode(a.tobytes()).decode()
def part(m,c,pos):
    m.apply_translation(pos);m.visual.vertex_colors=np.tile([*c,255],(len(m.vertices),1));return m
gear=[]
for x,y in [(12,0),(-1,3.2),(-1,-3.2)]:
    gear.append(part(tm.creation.cylinder(radius=.13,height=1.6,sections=10),(142,153,167),(x,y,-3.15)))
    for side in [-1,1]:
        m=tm.creation.cylinder(radius=.58,height=.32,sections=16);m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,[1,0,0]));gear.append(part(m,(28,32,37),(x,y+side*.24,-4.05)))
(root/'js/flight-geometry.js').write_text('/* Generated from aircraft-review.glb; see tools/build-flight-assets.py. */\nwindow.AeroFlightGeometry=Object.freeze({aircraft:"'+encode(list(s.geometry.values()))+'",gear:"'+encode(gear)+'"});\n')
# Mask only the window apertures, retaining the photorealistic subject, wing, windshield frames and dashboard.
polys={5:[[(68,0),(780,0),(775,120),(744,306),(712,466),(514,466),(512,405),(476,372),(420,356),(306,337),(510,242),(585,201),(643,181),(617,173),(638,106),(619,104),(555,174),(435,198),(284,228),(89,259)]],6:[[(496,80),(816,68),(816,250),(655,255),(585,270)],[(440,100),(470,125),(540,296),(478,333),(449,334),(465,312),(462,290),(442,268),(453,245),(456,221),(466,204),(459,190),(448,168)]],9:[[(0,0),(448,0),(709,80),(747,88),(634,347),(592,354),(485,355),(457,373),(224,378),(180,390),(0,392)],[(830,95),(832,346),(773,350),(699,365)]]}
for i,regions in polys.items():
    im=Image.open(root/f'assets/media/shot_{i:02}.png').convert('RGBA');a=Image.new('L',im.size,255);d=ImageDraw.Draw(a)
    for p in regions:d.polygon(p,fill=0)
    im.putalpha(a.filter(ImageFilter.GaussianBlur(.65)));im.save(out/f'window-{i:02}.png',optimize=True)
# Use cropped existing fictional photograph plates, not generated tiles. No aircraft appears in these crops.
# Use an oversized moving image in the renderer so its edges never enter the film frame.
from PIL import ImageOps
warm=Image.open(root/'assets/review/plates/opening-aircraft.jpg').convert('RGB');W,H=1280,720
# The original aircraft occupies the middle of the plate. Top sky and bottom cloud deck are isolated.
w,h=warm.size;top=ImageOps.fit(warm.crop((0,0,w,round(h*.16))),(W,460),method=Image.Resampling.LANCZOS)
bottom=warm.crop((0,round(h*.66),w,h)).resize((W,465),Image.Resampling.LANCZOS)
canvas=Image.new('RGB',(W,H));canvas.paste(top,(0,0));canvas.paste(bottom,(0,255))
# Blend the seam instead of introducing a hard rectangular cloud layer.
a=np.clip((np.arange(205)/204),0,1);a=a*a*(3-2*a)
blend=Image.fromarray(np.broadcast_to((a*255).astype(np.uint8)[:,None],(205,W)).copy(),'L')
canvas.paste(top.crop((0,255,W,460)),(0,255),ImageOps.invert(blend))
canvas.save(out/'cloud-warm.png',optimize=True)
storm=Image.open(root/'assets/review/plates/exterior-storm-a.jpg').convert('RGB');w,h=storm.size
# Crop clouds above and to the right of the tail, but before the bright lightning branch.
storm=ImageOps.fit(storm.crop((round(w*.43),0,round(w*.70),round(h*.36))),(W,H),method=Image.Resampling.LANCZOS)
storm=Image.blend(storm,Image.new('RGB',storm.size,(14,23,39)),.17);storm.save(out/'cloud-storm.png',optimize=True)
