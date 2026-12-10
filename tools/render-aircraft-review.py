"""Offline 3D geometry/camera prototype. Requires numpy, trimesh, vtk, Pillow, FFmpeg. No network calls."""
import math, pathlib, subprocess
import numpy as np
import trimesh as tm
import vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
from PIL import Image,ImageDraw
out=pathlib.Path(__file__).resolve().parents[1]/'assets/review';out.mkdir(parents=True,exist_ok=True)
parts=[];white=(210,220,229);blue=(31,65,96);dark=(23,35,46);metal=(135,150,162)
def add(m,c,name):
 m.visual.face_colors=np.tile(np.array([*c,255],dtype=np.uint8),(len(m.faces),1));parts.append((m,c,name))
def loft(rings,c,name,cap=True):
 n=len(rings[0]);f=[]
 for i in range(len(rings)-1):
  for j in range(n):
   a=i*n+j;b=i*n+(j+1)%n;f.extend([(a,b,a+n),(b,b+n,a+n)])
 if cap:
  o=(len(rings)-1)*n
  for j in range(1,n-1):f.extend([(0,j+1,j),(o,o+j,o+j+1)])
 m=tm.Trimesh(vertices=np.concatenate(rings),faces=f,process=True);m.fix_normals();add(m,c,name)
a=np.linspace(0,2*np.pi,64,endpoint=False)
p=np.array([[-19.8,.04,.36],[-18.9,.46,.37],[-17.2,1.14,.27],[-15,1.64,.12],[-12,1.94,0],[-8,2.02,0],[9,2.02,0],[12,1.99,0],[14.5,1.85,0],[16.4,1.47,-.05],[18.2,.91,-.17],[19.5,.35,-.25],[20,.02,-.28]])
loft([np.c_[np.full_like(a,x),r*np.cos(a),z+r*.94*np.sin(a)] for x,r,z in p],white,'fuselage')
def foil(le,ch,th,y,z,vert=False):
 u=np.linspace(0,1,25);x=np.r_[u,u[-2:0:-1]];t=5*th*(.2969*np.sqrt(x)-.126*x-.3516*x*x+.2843*x**3-.1036*x**4);t[25:]*=-1
 return np.c_[le-ch*x,y+ch*t if vert else np.full_like(x,y),np.full_like(x,z) if vert else z+ch*t]
for side in [-1,1]:
 loft([foil(le,ch,t,side*y,z) for y,le,ch,t,z in [(1.5,4.3,7.8,.15,-.7),(3.7,3.7,6.5,.13,-.55),(9,.5,4,.11,-.2),(16.7,-4.1,1.55,.09,.55),(17.4,-4.45,.85,.08,.85)]],white,'wing')
 loft([foil(le,ch,t,side*y,z) for y,le,ch,t,z in [(.8,-13.6,4.6,.13,.36),(3,-14.3,3.4,.11,.55),(6.5,-16.4,1,.09,.8)]],white,'tailplane')
loft([foil(le,ch,t,0,z,True) for z,le,ch,t in [(1,-12.2,6,.13),(3,-13.5,4.8,.11),(6.3,-16.4,2.6,.09),(7.3,-17.1,1.9,.08)]],blue,'fin')
def tube(rings,y,z,c,name,cap=True):loft([np.c_[np.full_like(a,x),y+r*np.cos(a),z+r*np.sin(a)] for x,r in rings],c,name,cap)
for side in [-1,1]:
 y=side*5.7;z=-2.03
 tube([(3.5,.79),(3,1.08),(1.8,1.17),(.1,1.13),(-1.4,.78),(-1.85,.56)],y,z,white,'nacelle',False)
 tube([(3.5,.79),(3.25,.84),(3.05,.72),(3,.67)],y,z,metal,'intake',False)
 tube([(3.01,.67),(2.94,.02)],y,z,dark,'fan');tube([(3.09,.13),(2.94,.22)],y,z,metal,'spinner')
 m=tm.creation.box(extents=[2.3,.47,.7]);m.apply_translation([.55,y,-1.05]);add(m,white,'pylon')
def surf(x,angle,e=.055):
 r=np.interp(x,p[:,0],p[:,1]);z=np.interp(x,p[:,0],p[:,2]);return [x,(r+e)*math.cos(angle),z+(r*.94+e)*math.sin(angle)]
for side in [-1,1]:
 angle=.32 if side==1 else math.pi-.32;v=[];f=[]
 for x in np.arange(-13.6,13.8,.94):
  o=len(v);v.append(surf(x,angle));v.extend(surf(x+.16*math.cos(t),angle+.085*math.sin(t)) for t in np.linspace(0,2*np.pi,16,endpoint=False));f.extend((o,o+1+i,o+1+(i+1)%16) for i in range(16))
 add(tm.Trimesh(vertices=v,faces=f,process=False),dark,'cabin windows')
 for xa,xb in [(15.35,16.35),(16.48,17.45),(17.58,18.05)]:
  v=[surf(x,t if side==1 else math.pi-t,.075) for x in np.linspace(xa,xb,8) for t in np.linspace(.43,.90,8)];f=[]
  for i in range(7):
   for j in range(7):
    o=i*8+j;f.extend([(o,o+1,o+8),(o+1,o+9,o+8)])
  add(tm.Trimesh(vertices=v,faces=f,process=False),dark,'cockpit glazing')
s=tm.Scene()
for i,(m,c,n) in enumerate(parts):s.add_geometry(m,node_name=f'{n}_{i}')
(out/'aircraft-review.glb').write_bytes(s.export(file_type='glb'))
r=vtk.vtkRenderer();r.SetBackground(.105,.16,.235);r.SetBackground2(.38,.49,.62);r.GradientBackgroundOn();r.AutomaticLightCreationOff()
W,H,FPS=640,360,24;w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetMultiSamples(0);w.SetSize(W,H);w.AddRenderer(r)
assembly=vtk.vtkAssembly();r.AddActor(assembly)
for m,c,n in parts:
 pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.asarray(m.vertices,dtype=np.float64),deep=True));cells=vtk.vtkCellArray()
 for f in m.faces:
  cells.InsertNextCell(3)
  for k in f:cells.InsertCellPoint(int(k))
 poly=vtk.vtkPolyData();poly.SetPoints(pts);poly.SetPolys(cells);norm=vtk.vtkPolyDataNormals();norm.SetInputData(poly);norm.ConsistencyOn();norm.SplittingOff();norm.ComputePointNormalsOn()
 mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(norm.GetOutputPort());actor=vtk.vtkActor();actor.SetMapper(mapper);prop=actor.GetProperty();prop.SetColor(*[v/255 for v in c]);prop.SetAmbient(.23);prop.SetDiffuse(.75);prop.SetSpecular(.29);prop.SetSpecularPower(23);assembly.AddPart(actor)
for pos,color,intensity in [((70,-30,90),(1,.91,.79),1.0),((-30,60,35),(.65,.79,1),.55),((-45,-35,8),(.9,.94,1),.24)]:
 l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*pos);l.SetFocalPoint(0,0,0);l.SetColor(*color);l.SetIntensity(intensity);r.AddLight(l)
cam=r.GetActiveCamera();cam.SetViewUp(0,0,1);cam.SetViewAngle(34)
proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'shot_01_camera_review.mp4')],stdin=subprocess.PIPE)
grab=vtk.vtkWindowToImageFilter();grab.SetInput(w);grab.ReadFrontBufferOff()
for i in range(7*FPS):
 t=i/(7*FPS-1);q=t*t*(3-2*t);assembly.SetPosition(-9+18*t,0,.4*math.sin(t*math.pi));assembly.SetOrientation(0,-2.2,3*math.sin(t*math.pi));angle=math.radians(-56-52*q);rad=70-8*q
 cam.SetPosition(rad*math.cos(angle)-7+14*t,rad*math.sin(angle),16-5*q);cam.SetFocalPoint(-6+12*t,0,0);r.ResetCameraClippingRange();w.Render();grab.Modified();grab.Update()
 arr=vtk_to_numpy(grab.GetOutput().GetPointData().GetScalars()).reshape(H,W,3)[::-1].copy();img=Image.fromarray(arr);draw=ImageDraw.Draw(img);draw.rectangle((0,H-22,W,H),fill=(12,19,29));draw.text((10,H-18),'AERO-SIM | AIRCRAFT / CAMERA REVIEW | NOT FINAL FOOTAGE',fill=(199,212,224));proc.stdin.write(img.tobytes())
 if i==72:img.save(out/'aircraft-camera-still.jpg',quality=93)
proc.stdin.close();assert proc.wait()==0;w.Finalize();print('Exported GLB and 7-second camera test')
