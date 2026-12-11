/* Deterministic fictional flight visualization for Admin review only. No external libraries.
 * World units and staging are artistic, not operational aircraft performance or airport data.
 * All motion is sampled from the existing master timeline; the renderer owns no clock or RAF.
 */
(() => {
  'use strict';
  const PI=Math.PI, C=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), L=(a,b,t)=>a+(b-a)*t, S=t=>{t=C(t);return t*t*(3-2*t);};
  const add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]), mix=(a,b,t)=>a.map((x,i)=>L(x,b[i],t));
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), unit=a=>{const d=Math.hypot(...a)||1;return a.map(x=>x/d);};
  const random=n=>{const x=Math.sin(n*127.1+19.3)*43758.5453;return x-Math.floor(x);};
  const ids=new Set([4,5,6,9,10]);
  const pth='assets/review/flight/';
  function sample(id,t) {
    let pos=[0,0,160], cam=[60,-70,175], target=pos.slice(), pitch=0, yaw=0, roll=0, gear=false, terrain=false, airport=false, storm=false, phase='Cruise', cockpit=false, exteriorBlend=0, fov=39, tug=false, arrival=false, cameraHold=false, view='tracking';
    if(id===1||id===2){const q=C((id===1?t:7+t)/14);pos=[q*125,0,150];const a=L(-.87,-1.65,q);cam=add(pos,[Math.cos(a)*74,Math.sin(a)*74,12]);if(id===2){const ident=S(t/3.5);cam=add(pos,[Math.cos(a)*L(74,260,ident),Math.sin(a)*L(74,260,ident),L(12,38,ident)]);}target=add(pos,[1,0,-2]);roll=.025*Math.sin(q*PI);phase='Cruise';}
    if(id===4){terrain=true;airport=true;gear=true;phase='At gate';fov=43;
      if(t<2.6){pos=[-100,-115,4.63];cam=[-54,-68,14];target=pos;}
      else if(t<5.2){let q=S((t-2.6)/2.6);pos=[-100-32*q,-115,4.63];cam=[-48,-62,14];target=pos;tug=true;phase='Pushback';}
      else {let q=C((t-5.2)/8.8), travel=760*q*q;pos=[15+travel,0,4.63+108*S((q-.54)/.46)];pitch=.115*S((q-.52)/.2);gear=q<.82;phase=q<.54?'Take-off roll':'Climb';cam=add(pos,[L(43,-54,q),L(-55,-76,q),L(7,24,q)]);target=add(pos,[3,0,0]);}
    }
    if(id===5||id===6){storm=true;phase='Airborne';pos=[0,0,160];cam=[0,0,160];target=[100,0,158];cockpit=true;}
    if(id===9){
      // One continuous forward view until the last instant of approach. No pull-out camera.
      const q=C(t/10);storm=true;terrain=true;airport=true;arrival=true;cockpit=true;gear=true;phase='Final approach';view='cockpit';
      pos=[L(-980,-25,q),0,L(88,9,q)];cam=add(pos,[17.5,-.8,1.0]);target=add(cam,[120,0,L(-13,-3,q)]);fov=66;
    }
    if(id===10){
      // Editorial slow-motion release; longitudinal camera coordinate is held.
      // No camera chasing the aircraft. Staged fictional geometry, not actual CGK layout.
      storm=true;terrain=true;airport=true;arrival=true;gear=true;cameraHold=true;
      const release=C(t/3.4), late=C((t-3.4)/5.42);
      const x=t<3.4?-25+100*release:75+850*late+100*S((t-8.82)/2.18);
      pos=[x,0,L(9,4.63,S(t/3.8))];pitch=.035*(1-S(t/3.8));phase=t<3.8?'Landing':'Ground movement';
      if(t<4.8){
        view='stationary-release';
        // The cockpit view starts at the exact end of scene 09. A short masked lateral
        // reveal clears the airframe; after that the camera stays behind, panning only.
        const reveal=S(t/.72), pan=S((t-.72)/2.4);
        cam=[-7.5,L(-.8,-20,reveal),L(10,11.8,reveal)];
        target=mix(add(cam,[120,0,-3]),[L(12,135,pan),0,L(8,5,pan)],reveal);
        fov=L(66,51,reveal);exteriorBlend=t<.36?0:1;cockpit=t<.36;
      }else{
        view='stationary-wide';cam=[735,-118,22];
        // Pan from a fixed observation point; no follow translation. Keep the airframe
        // in frame through the stylized incident beat, with room ahead of its nose.
        target=[x+12,0,6.5];fov=L(48,30,C((Math.abs(x-735)-110)/240));exteriorBlend=1;
      }
      if(t>9){phase='Incident transition';pos[2]=4.63;}
    }
    return {pos,cam,target,pitch,yaw,roll,gear,terrain,airport,storm,phase,cockpit,exteriorBlend,fov,tug,arrival,cameraHold,view};
  }
  const paths={warm:pth+'cloud-warm.png',storm:pth+'cloud-storm.png',wing:pth+'window-05.png',copilot:'assets/media/shot_06.png',cockpit:pth+'window-09.png',apron:'assets/review/plates/departure-apron.jpg',aftermath:'assets/media/shot_11.png'};
  function loadImage(src){return new Promise((resolve,reject)=>{const im=new Image();const timer=setTimeout(()=>reject(Error(`Image timed out: ${src}`)),12000);im.onload=()=>{clearTimeout(timer);resolve(im);};im.onerror=()=>{clearTimeout(timer);reject(Error(`Image failed: ${src}`));};im.src=src;});}
  function data64(s){return new Float32Array(Uint8Array.from(atob(s),x=>x.charCodeAt(0)).buffer);}
  function surface(){
    const d=[]; const tri=(a,b,c,col)=>{const n=unit(cross(sub(b,a),sub(c,a)));for(const v of [a,b,c])d.push(...v,...n,...col);};
    const quad=(a,b,c,e,col)=>{tri(a,b,c,col);tri(a,c,e,col);};
    const flat=(x1,x2,y1,y2,z,col)=>quad([x1,y1,z],[x2,y1,z],[x2,y2,z],[x1,y2,z],col);
    const box=(x,y,z,w,l,h,col)=>{const a=[x-w/2,y-l/2,z],b=[x+w/2,y-l/2,z],c=[x+w/2,y+l/2,z],e=[x-w/2,y+l/2,z],A=add(a,[0,0,h]),B=add(b,[0,0,h]),C1=add(c,[0,0,h]),E=add(e,[0,0,h]);quad(a,b,B,A,col);quad(b,c,C1,B,col);quad(c,e,E,C1,col);quad(e,a,A,E,col);quad(A,B,C1,E,col);};
    return {d,tri,quad,flat,box};
  }
  function airportGeometry(arrival=false){
    const g=surface();g.flat(-3500,3500,-1700,1700,-.12,[.20,.28,.235]);
    // Arrival has a single marked runway. No adjacent strip or displaced-threshold slab in its view.
    if(!arrival)g.flat(-160,0,-27,27,-.01,[.25,.27,.29]);
    g.flat(0,870,-23,23,.01,[.235,.25,.265]);
    if(!arrival){g.flat(-220,240,-176,-56,.005,[.38,.39,.40]);g.flat(-95,60,-57,-23,.014,[.29,.31,.32]);}
    else {g.flat(80,330,-205,-105,.005,[.32,.35,.37]);g.flat(220,237,-105,-23,.014,[.27,.30,.32]);}
    for(const y of [-22,22])g.flat(0,870,y-.25,y+.25,.045,[.83,.86,.85]);
    for(let x=12;x<855;x+=36)g.flat(x,x+17,-.38,.38,.05,[.93,.93,.89]);
    for(let y=-16;y<=16;y+=4)if(Math.abs(y)>1)g.flat(4,16,y-.65,y+.65,.06,[.86,.88,.85]);
    for(const x of [90,690])for(const y of [-8,8])g.flat(x,x+17,y-1.5,y+1.5,.06,[.85,.87,.84]);
    if(!arrival){
      for(let x=-200;x<240;x+=28){g.box(x,-192,0,28,25,12,[.37,.42,.48]);g.box(x,-178,2,23,1,5,[.20,.31,.40]);g.box(x,-192,12,29,27,1,[.25,.29,.33]);}
      g.box(-75,-207,0,10,11,29,[.32,.37,.42]);g.box(-75,-207,29,17,16,6,[.18,.30,.41]);
    }else{
      // Service/terminal blocks remain separated from the runway by grass, with varied silhouettes.
      for(let i=0;i<12;i++){const x=80+i*61,y=i%2?163:-193,h=9+random(i+111)*9;g.box(x,y,0,43,28,h,[.39,.45,.52]);g.box(x,y,h,45,30,1,[.32,.36,.42]);}
      // Generic terminal concourse and apron equipment behind the airfield, visibly distinct from the runway.
      for(let i=0;i<5;i++){const x=510+i*66;g.box(x,198,0,65,39,15,[.43,.48,.54]);g.box(x,177,4,62,2,7,[.24,.39,.49]);g.box(x,198,15,67,41,1.8,[.34,.38,.43]);}
      for(let i=0;i<8;i++){const x=490+i*46,y=139+random(i+471)*10;g.box(x,y,0,8,3.8,2.8,[.52,.54,.49]);g.box(x+3,y,0,2.6,3.8,2.5,[.33,.40,.47]);}
      g.box(920,232,0,58,35,11,[.37,.42,.46]);g.box(920,232,11,60,37,1.5,[.29,.33,.37]);
      g.box(365,208,0,11,11,28,[.33,.39,.45]);g.box(365,208,28,17,17,6,[.31,.40,.49]);
      for(let i=0;i<9;i++){const x=505+i*43,y=105+random(i+8)*37;g.box(x,y,0,21,19,6+random(i+33)*5,[.30,.34,.38]);}
      // Illustrative Indonesian airport architecture: low terracotta pavilions, glass
      // concourses, planted grounds and jet bridges. Not an actual airport site plan.
      const roof=(x,y,z,w,d,h)=>{const a=[x-w/2,y-d/2,z],b=[x+w/2,y-d/2,z],c=[x+w/2,y+d/2,z],e=[x-w/2,y+d/2,z],r=[x-w*.28,y,z+h],q=[x+w*.28,y,z+h],col=[.48,.24,.18];g.quad(a,b,q,r,col);g.quad(e,r,q,c,col);g.tri(a,r,e,col);g.tri(b,c,q,col);};
      g.flat(365,915,120,172,.015,[.30,.32,.34]);
      for(let i=0;i<7;i++){const x=35+i*98,y=-154;g.box(x,y,0,60,32,10,[.46,.43,.38]);g.box(x,y+16,2,53,.5,5,[.27,.38,.44]);roof(x,y,10,66,38,7);roof(x,y,15,39,23,5);for(let j=0;j<8;j++)g.box(x-26+j*7,y+16.5,0,.65,1,8,[.53,.49,.43]);}
      for(let i=0;i<5;i++){const x=510+i*66;for(let j=0;j<10;j++)g.box(x-29+j*6.4,175,3,.8,.9,10,[.51,.55,.58]);g.box(x-14,157,4,5.5,39,3.2,[.48,.52,.55]);g.box(x-14,141,0,2,2,5,[.40,.43,.45]);g.box(x+12,155,0,7,3,2.5,[.62,.61,.54]);}
      for(let i=0;i<42;i++){const x=20+i*23,y=(i%2?1:-1)*(85+random(i+521)*23),h=3+random(i+522)*4;g.box(x,y,0,.65,.65,h,[.26,.25,.20]);g.box(x,y,h*.65,4.5,4.5,3.2,[.17,.30,.22]);}
      for(let i=0;i<12;i++){const x=405+i*41,y=135;g.box(x,y,0,.45,.45,15,[.44,.47,.49]);g.box(x,y,14.5,4,1,1,[.68,.69,.66]);}
      for(let i=0;i<4;i++){const x=420+i*110;g.flat(x,x+28,126,126.45,.055,[.77,.65,.28]);g.flat(x,x+.4,126,160,.055,[.77,.65,.28]);}
      // Parked aircraft silhouettes on the illustrated apron, separate from arrival runway.
      for(const x of [440,660,858]){const y=145,c=[.65,.69,.72],tail=[.20,.30,.43];
        for(let k=0;k<10;k++){const a=k*PI/5,b=(k+1)*PI/5;const p=(dy,r,ang)=>[x+r*Math.cos(ang),y+dy,3.2+r*Math.sin(ang)];g.quad(p(-11,1.7,a),p(12,1.7,a),p(12,1.7,b),p(-11,1.7,b),c);g.tri(p(-11,1.7,a),[x,y-15,3.2],p(-11,1.7,b),c);g.tri(p(12,1.7,a),p(12,1.7,b),[x,y+16,3.2],c);}
        g.quad([x-1,y-2,3.1],[x-13,y+4,3.0],[x-14,y+7,3.0],[x-1,y+5,3.1],c);g.quad([x+1,y-2,3.1],[x+13,y+4,3.0],[x+14,y+7,3.0],[x+1,y+5,3.1],c);g.tri([x,y+8,4.5],[x,y+14,4.5],[x,y+14,10.4],tail);
        for(const dx of [-5,5])g.box(x+dx,y+1,1.3,2.1,4,2,[.44,.49,.53]);
      }


    }
    for(let i=0;i<32;i++){const x=930+random(i+77)*350,y=(random(i+103)-.5)*350;g.box(x,y,0,9+random(i)*6,10,5,[.32,.29,.26]);g.box(x,y,5,12,12,1.8,[.20,.22,.23]);}
    return new Float32Array(g.d);
  }
  function tugGeometry(){const g=surface();g.box(0,0,0,5.2,3,1.4,[.85,.87,.86]);g.box(1.4,0,1.4,1.7,2.7,1.2,[.49,.58,.64]);for(const x of [-1.7,1.7])for(const y of [-1.4,1.4])g.box(x,y,0,1,.5,.8,[.12,.13,.14]);return new Float32Array(g.d);}
  class MeshRenderer {
    constructor(){
      const c=document.createElement('canvas');c.width=960;c.height=540;this.canvas=c;const gl=c.getContext('webgl',{alpha:true,antialias:true,premultipliedAlpha:false,preserveDrawingBuffer:true});if(!gl)throw Error('WebGL is unavailable');this.gl=gl;
      const vs=`attribute vec3 aPos,aNormal,aColor;uniform vec3 uCam,uRight,uUp,uForward,uOffset;uniform mat3 uRotation;uniform float uFocal,uAspect,uFar;varying vec3 vColor,vNormal,vWorld;varying float vDepth;void main(){vec3 p=uRotation*aPos+uOffset;vec3 r=p-uCam;float d=dot(r,uForward);float near=.3;gl_Position=vec4(dot(r,uRight)*uFocal/uAspect,dot(r,uUp)*uFocal,d*(uFar+near)/(uFar-near)-2.*uFar*near/(uFar-near),d);vColor=aColor;vNormal=uRotation*aNormal;vWorld=p;vDepth=d;}`;
      const fs=`precision mediump float;uniform float uStorm,uGround,uArrival;uniform vec3 uFog;varying vec3 vColor,vNormal,vWorld;varying float vDepth;float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}void main(){vec3 n=normalize(vNormal);float lit=max(0.,dot(n,normalize(vec3(.4,-.5,.7))));float ambient=mix(.56,mix(.47,.62,uArrival),uStorm);vec3 c=vColor*(ambient+lit*mix(.65,.52,uStorm));if(uGround>.5){float grain=hash(floor(vWorld.xy*3.));c*=.91+grain*.15;if(uStorm>.5)c*=vec3(.75,.80,.92);}else {c*=mix(vec3(1.06,1.01,.93),vec3(.74,.86,1.04),uStorm);float rim=pow(1.-abs(dot(n,normalize(vec3(.2,-.8,.5)))),3.);c+=rim*.06;}float fog=1.-exp(-max(0.,vDepth)*mix(.00042,mix(.0022,.00135,uArrival),uStorm));gl_FragColor=vec4(mix(c,uFog,min(.96,fog)),1.);}`;
      const compile=(type,source)=>{const sh=gl.createShader(type);gl.shaderSource(sh,source);gl.compileShader(sh);if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh));return sh;};const pg=gl.createProgram();gl.attachShader(pg,compile(gl.VERTEX_SHADER,vs));gl.attachShader(pg,compile(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pg);if(!gl.getProgramParameter(pg,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pg));gl.useProgram(pg);this.pg=pg;this.a={};this.u={};for(const n of ['aPos','aNormal','aColor'])this.a[n]=gl.getAttribLocation(pg,n);for(const n of ['uCam','uRight','uUp','uForward','uOffset','uRotation','uFocal','uAspect','uFar','uStorm','uGround','uFog','uArrival'])this.u[n]=gl.getUniformLocation(pg,n);
      const buffer=arr=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,arr,gl.STATIC_DRAW);return {b,count:arr.length/9};};this.aircraft=buffer(data64(window.AeroFlightGeometry.aircraft));this.gear=buffer(data64(window.AeroFlightGeometry.gear));this.ground=buffer(airportGeometry());this.arrivalGround=buffer(airportGeometry(true));this.tug=buffer(tugGeometry());gl.enable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);gl.clearColor(0,0,0,0);
      this.identity=new Float32Array([1,0,0,0,1,0,0,0,1]);
    }
    begin(s,w,h){const gl=this.gl;const f=unit(sub(s.target,s.cam)),r=unit(cross(f,[0,0,1])),u=cross(r,f);this.camera={f,r,u,eye:s.cam,focal:1/Math.tan(s.fov*PI/360),w,h};gl.viewport(0,0,this.canvas.width,this.canvas.height);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.useProgram(this.pg);for(const [name,v] of [['uCam',s.cam],['uForward',f],['uRight',r],['uUp',u],['uFog',s.storm?[.085,.13,.195]:[.49,.58,.69]]])gl.uniform3fv(this.u[name],v);gl.uniform1f(this.u.uFocal,this.camera.focal);gl.uniform1f(this.u.uAspect,w/h);gl.uniform1f(this.u.uFar,6500);gl.uniform1f(this.u.uStorm,s.storm?1:0);gl.uniform1f(this.u.uArrival,s.arrival?1:0);}
    draw(mesh,offset,rotation=this.identity,ground=false){const gl=this.gl;gl.uniform3fv(this.u.uOffset,offset);gl.uniformMatrix3fv(this.u.uRotation,false,rotation);gl.uniform1f(this.u.uGround,ground?1:0);gl.bindBuffer(gl.ARRAY_BUFFER,mesh.b);for(const [i,n] of ['aPos','aNormal','aColor'].entries()){gl.enableVertexAttribArray(this.a[n]);gl.vertexAttribPointer(this.a[n],3,gl.FLOAT,false,36,i*12);}gl.drawArrays(gl.TRIANGLES,0,mesh.count);}
    project(p){const c=this.camera,v=sub(p,c.eye),d=dot(v,c.f);if(d<.5)return null;return [c.w/2+dot(v,c.r)*c.focal*c.h/2/d,c.h/2-dot(v,c.u)*c.focal*c.h/2/d,d];}
    rotation(s){const a=Math.cos(s.pitch),b=Math.sin(s.pitch),c=Math.cos(s.yaw),d=Math.sin(s.yaw),e=Math.cos(s.roll),f=Math.sin(s.roll);return new Float32Array([a*c,a*d,b,-d*e-c*b*f,c*e-d*b*f,a*f,d*f-c*b*e,-c*f-d*b*e,a*e]);}
  }
  // CPU fallback uses the SAME 3D mesh, camera and staging. It does not fall back to old stills.
  // Near-plane clipping is needed for ground polygons when the camera is over the runway.
  class CanvasMeshRenderer {
    constructor(){const c=document.createElement('canvas');c.width=960;c.height=540;this.canvas=c;this.ctx=c.getContext('2d');if(!this.ctx)throw Error('Canvas is unavailable');this.backend='Canvas 3D';this.identity=new Float32Array([1,0,0,0,1,0,0,0,1]);this.aircraft=data64(window.AeroFlightGeometry.aircraft);this.gear=data64(window.AeroFlightGeometry.gear);this.ground=airportGeometry();this.arrivalGround=airportGeometry(true);this.tug=tugGeometry();}
    begin(s,w,h){const f=unit(sub(s.target,s.cam)),r=unit(cross(f,[0,0,1])),u=cross(r,f);this.camera={f,r,u,eye:s.cam,focal:1/Math.tan(s.fov*PI/360),w,h};this.storm=s.storm;this.arrival=s.arrival;this.list=[];this.ctx.clearRect(0,0,this.canvas.width,this.canvas.height);}
    project(p){const c=this.camera,v=sub(p,c.eye),d=dot(v,c.f);if(d<.5)return null;return [c.w/2+dot(v,c.r)*c.focal*c.h/2/d,c.h/2-dot(v,c.u)*c.focal*c.h/2/d,d];}
    rotation(s){return MeshRenderer.prototype.rotation.call(this,s);}
    draw(arr,offset,rotation=this.identity,ground=false){const c=this.camera,focal=c.focal*this.canvas.height/2,ww=this.canvas.width,hh=this.canvas.height,eye=c.eye,rot=rotation;const toCam=(x,y,z)=>{const p=[rot[0]*x+rot[3]*y+rot[6]*z+offset[0]-eye[0],rot[1]*x+rot[4]*y+rot[7]*z+offset[1]-eye[1],rot[2]*x+rot[5]*y+rot[8]*z+offset[2]-eye[2]];return [dot(p,c.r),dot(p,c.u),dot(p,c.f)];};const clip=poly=>{const out=[];for(let i=0;i<poly.length;i++){let a=poly[i],b=poly[(i+1)%poly.length],ia=a[2]>=.5,ib=b[2]>=.5;if(ia)out.push(a);if(ia!==ib)out.push(mix(a,b,(.5-a[2])/(b[2]-a[2])));}return out;};
      for(let i=0;i<arr.length;i+=27){let v=[toCam(arr[i],arr[i+1],arr[i+2]),toCam(arr[i+9],arr[i+10],arr[i+11]),toCam(arr[i+18],arr[i+19],arr[i+20])];if(v.every(p=>p[2]<.5))continue;
        if(!ground){let n=cross(sub(v[1],v[0]),sub(v[2],v[0]));if(dot(n,v[0])>=0)continue;}
        if(v.some(p=>p[2]<.5))v=clip(v);if(v.length<3)continue;const depth=v.reduce((d,p)=>d+p[2],0)/v.length;const points=v.map(p=>[ww/2+p[0]*focal/p[2],hh/2-p[1]*focal/p[2]]);if(points.every(p=>p[0]<0)||points.every(p=>p[0]>ww)||points.every(p=>p[1]<0)||points.every(p=>p[1]>hh))continue;
        const nx=arr[i+3],ny=arr[i+4],nz=arr[i+5],n=unit([rot[0]*nx+rot[3]*ny+rot[6]*nz,rot[1]*nx+rot[4]*ny+rot[7]*nz,rot[2]*nx+rot[5]*ny+rot[8]*nz]);const lit=Math.max(0,dot(n,[.4,-.5,.7]));const lighting=(this.storm?(this.arrival?.62:.47):.56)+lit*(this.storm?.52:.65);const fog=Math.min(.95,1-Math.exp(-Math.max(0,depth)*(this.storm?(this.arrival?.00135:.0022):.00042)));const haze=this.storm?[.085,.13,.195]:[.49,.58,.69];let color=[arr[i+6],arr[i+7],arr[i+8]].map((x,k)=>Math.round(C(L(x*lighting*(this.storm?(ground?[.75,.80,.92][k]:[.74,.86,1.04][k]):1),haze[k],fog))*255));const item={points,depth,fill:`rgb(${color.join(',')})`,seal:!ground&&this.arrival};if(ground){this.fill(item);}else this.list.push(item);
      }
    }
    fill(item){const ctx=this.ctx;ctx.fillStyle=item.fill;ctx.beginPath();ctx.moveTo(...item.points[0]);for(let i=1;i<item.points.length;i++)ctx.lineTo(...item.points[i]);ctx.closePath();ctx.fill();if(item.seal){ctx.strokeStyle=item.fill;ctx.lineWidth=.65;ctx.stroke();}}
    finish(){this.list.sort((a,b)=>b.depth-a.depth);for(const item of this.list)this.fill(item);this.list.length=0;}
  }
  function glow(ctx,x,y,r,color,strength=1){if(!Number.isFinite(x+y+r)||r<=0)return;const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${color},${strength})`);g.addColorStop(.24,`rgba(${color},${strength*.42})`);g.addColorStop(1,`rgba(${color},0)`);ctx.fillStyle=g;ctx.fillRect(x-r,y-r,r*2,r*2);}
  class FlightEngine {
    constructor(){this.ready=false;this.error='';this.images={};this.loading=this.init();}
    async init(){try{try{this.mesh=new MeshRenderer();this.mesh.backend='WebGL';}catch(_){this.mesh=new CanvasMeshRenderer();}await Promise.all(Object.entries(paths).map(async([k,v])=>{this.images[k]=await loadImage(v);}));this.ready=true;return true;}catch(e){this.error=e.message;return false;}}
    supports(id){return ids.has(id);}
    sky(ctx,w,h,s,t){const storm=s.storm;const g=ctx.createLinearGradient(0,0,0,h);g.addColorStop(0,storm?'#101b2e':'#254562');g.addColorStop(.48,storm?'#26374e':'#7790a3');g.addColorStop(.70,storm?'#3b4c62':'#d7a579');g.addColorStop(1,storm?'#1d2735':'#f1ca99');ctx.fillStyle=g;ctx.fillRect(0,0,w,h);const cloud=this.images[storm?'storm':'warm'];
      // Overscan the full-frame plate, never exposing a tile seam. Drift is independent of aircraft motion.
      const ww=w*1.35,hh=h*1.23,dx=-w*.175+Math.sin(t*.085+s.cam[0]*.001)*w*.135,dy=-h*.115+Math.sin(t*.062)*h*.08;
      ctx.drawImage(cloud,dx,dy,ww,hh);
      if(storm){ctx.fillStyle='rgba(9,20,37,.13)';ctx.fillRect(0,0,w,h);}
    }
    rain(ctx,w,h,t,count=230,weight=1){ctx.save();ctx.lineCap='round';for(let i=0;i<count;i++){const z=.35+random(i+99)*.65,v=(330+z*780)*weight,x=((random(i+21)*w-t*v*.24)%w+w)%w,y=(random(i+200)*h+t*v)%h;ctx.strokeStyle=`rgba(204,224,249,${(.12+.22*z)*weight})`;ctx.lineWidth=.45+z*1.1;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-14*z,y+36*z);ctx.stroke();}ctx.restore();}
    lightning(ctx,w,h,t,local){let flash=0;for(const v of [1.9,5.8,8.65,10.7])flash=Math.max(flash,Math.max(0,1-Math.abs(local-v)/.27));if(flash===0)return;const x=w*.77;glow(ctx,x,h*.13,h*.85,'184,208,255',flash*.48);ctx.save();ctx.strokeStyle=`rgba(226,237,255,${flash*.95})`;ctx.lineWidth=3.2;ctx.shadowBlur=15;ctx.shadowColor='#b5d2ff';ctx.beginPath();ctx.moveTo(x,h*.025);for(let i=1;i<7;i++)ctx.lineTo(x+(random(i+93)-.5)*w*.10,i*h*.056);ctx.stroke();ctx.restore();}
    runwayLights(ctx,s,w,h){if(!s.terrain)return;for(let x=0;x<=870;x+=25){for(const y of [-23,23,0]){const p=this.mesh.project([x,y,.18]);if(!p||p[0]<-30||p[0]>w+30||p[1]<0||p[1]>h)continue;const r=C(260/p[2],.8,7),color=s.storm?'220,235,255':'246,226,188';glow(ctx,p[0],p[1],r*3.7,color,s.storm?.56:.36);ctx.fillStyle='rgba(239,242,246,.9)';ctx.beginPath();ctx.arc(p[0],p[1],r*.43,0,PI*2);ctx.fill();if(s.storm){ctx.fillStyle='rgba(195,214,237,.12)';ctx.fillRect(p[0]-r*.35,p[1]+r*.5,r*.7,r*5);}}}}
    airportLights(ctx,s,w,h,t){
      if(!s.arrival)return;
      // Warm terminal windows, scattered operational lamps and neighborhood lights; no second runway pattern.
      const lights=[];
      for(let i=0;i<12;i++){const x=80+i*61,y=i%2?163:-193,h0=9+random(i+111)*9;for(let j=0;j<4;j++)lights.push([x-15+j*10,y+(y>0?-14.2:14.2),h0*.62,'244,205,153',.85]);lights.push([x,y+(y>0?-24:24),h0+3,'221,232,248',1.15]);}
      lights.push([365,199,33,'235,203,150',1.1],[365,208,35,'240,72,65',.9]);
      for(let i=0;i<5;i++){const x=510+i*66;for(let j=0;j<8;j++)lights.push([x-28+j*8,176,8.5,'238,209,173',1.1]);lights.push([x-23,143,13,'219,232,249',1.3],[x+23,146,13,'219,232,249',1.3]);}
      for(let i=0;i<8;i++){const x=490+i*46,y=139+random(i+471)*10;lights.push([x+4.5,y-1.3,1.4,'250,221,165',.8]);}
      for(let i=0;i<18;i++){const x=480+i*22,y=(i%2?1:-1)*(75+random(i+803)*60);lights.push([x,y,8+random(i+32)*5,'248,207,151',.75]);}
      for(let i=0;i<32;i++){const x=930+random(i+77)*350,y=(random(i+103)-.5)*350;lights.push([x,y-5.1,2.5,'242,179,104',.6]);}
      for(let i=0;i<12;i++){const x=405+i*41;lights.push([x-1.5,135,15,'235,242,255',1.6],[x+1.5,135,15,'235,242,255',1.6]);}
      for(let i=0;i<7;i++){const x=35+i*98;for(let j=0;j<7;j++)lights.push([x-24+j*8,-137.2,5,'252,214,158',1.1]);}
      for(const [x,y,z,color,power] of lights){const p=this.mesh.project([x,y,z]);if(!p||p[0]<-35||p[0]>w+35||p[1]<0||p[1]>h)continue;const r=C(500/p[2],1.1,6.5),strength=power*Math.exp(-p[2]*.0005);glow(ctx,p[0],p[1],r*5.5,color,C(strength*.78));ctx.fillStyle=`rgba(${color},${C(strength)})`;ctx.fillRect(p[0]-r*.5,p[1]-r*.38,r,r*.76);}
    }
    logo(ctx,w,h,t,s){const q=S(t/3.6);ctx.fillStyle=`rgba(8,18,34,${.8*q})`;ctx.fillRect(0,0,w,h);const fade=1-S((t-5.8)/1.2);ctx.save();ctx.globalAlpha=q*fade;ctx.fillStyle='#f2f5f8';ctx.font='italic 800 100px Arial, sans-serif';ctx.textAlign='left';const label='AERO-S';const m=ctx.measureText('AERO-SIM').width,x=(w-m)/2;ctx.fillText(label,x,h*.55);const ix=x+ctx.measureText(label).width+13;ctx.fillText('M',ix+ctx.measureText('I').width-10,h*.55);ctx.translate(ix,h*.49);ctx.fillStyle='#dceaf5';ctx.beginPath();ctx.moveTo(0,-40);ctx.lineTo(5,-5);ctx.lineTo(25,9);ctx.lineTo(25,17);ctx.lineTo(4,9);ctx.lineTo(4,32);ctx.lineTo(10,39);ctx.lineTo(10,44);ctx.lineTo(0,40);ctx.lineTo(-10,44);ctx.lineTo(-10,39);ctx.lineTo(-4,32);ctx.lineTo(-4,9);ctx.lineTo(-25,17);ctx.lineTo(-25,9);ctx.lineTo(-5,-5);ctx.closePath();ctx.fill();ctx.restore();ctx.save();ctx.globalAlpha=q*fade;ctx.textAlign='right';ctx.font='500 24px Arial';ctx.fillStyle='#e2e8ef';ctx.fillText('MF Studio',w*.94,h*.88);ctx.restore();}
    paint(ctx,sid,local,sec,force=false){if(!this.ready)return false;if(!force&&this.lastScene===sid&&sec>=this.lastSec&&sec-this.lastSec<1/24)return true;this.lastScene=sid;this.lastSec=sec;const w=ctx.canvas.width,h=ctx.canvas.height,s=sample(sid,local);ctx.save();ctx.clearRect(0,0,w,h);this.sky(ctx,w,h,s,sec);
      if(sid===3){const q=S(local/.9)*(1-S((local-5.1)/.9));ctx.fillStyle='rgba(5,12,24,.23)';ctx.fillRect(0,0,w,h);ctx.save();ctx.globalAlpha=q;ctx.textAlign='center';ctx.fillStyle='#fff';ctx.font='600 48px Arial';ctx.fillText('FAMILY ASSISTANCE CENTER',w/2,h*.46);ctx.font='400 42px Arial';ctx.fillText('SIMULATION',w/2,h*.54);ctx.font='400 24px Arial';ctx.fillText('EX 2026  |  DPS – CGK',w/2,h*.64);ctx.restore();ctx.globalAlpha=S((local-5.0)/1);ctx.drawImage(this.images.apron,0,0,w,h);ctx.globalAlpha=1;ctx.restore();return true;}
      if(sid===4&&local<2.6){ctx.drawImage(this.images.apron,0,0,w,h);}
      else if(sid===5||sid===6){
        if(sid===6||local>8.4){
          // Preserve original natural edges, skin, headset and window glass. Never cut a hole through the portrait.
          ctx.drawImage(this.images.copilot,0,0,w,h);
          ctx.save();ctx.beginPath();
          for(const [i,p] of [[0,[.625,.18]],[1,[.985,.163]],[2,[.985,.536]],[3,[.80,.54]],[4,[.718,.574]]]){if(i===0)ctx.moveTo(p[0]*w,p[1]*h);else ctx.lineTo(p[0]*w,p[1]*h);}
          ctx.closePath();ctx.clip();this.rain(ctx,w,h,sec,135,.53);this.lightning(ctx,w,h,sec,local);ctx.restore();
        }else{this.rain(ctx,w,h,sec,240,.92);this.lightning(ctx,w,h,sec,local);ctx.drawImage(this.images.wing,0,0,w,h);}
      }
      else {this.mesh.begin(s,w,h);if(s.terrain)this.mesh.draw(s.arrival?this.mesh.arrivalGround:this.mesh.ground,[0,0,0],this.mesh.identity,true);
        if(s.arrival){
          // Ground lights belong BEHIND the opaque aircraft. Never paint them over its skin.
          if(this.mesh.finish)this.mesh.finish();ctx.drawImage(this.mesh.canvas,0,0,w,h);this.runwayLights(ctx,s,w,h);this.airportLights(ctx,s,w,h,sec);
          if(!s.cockpit){this.mesh.begin(s,w,h);const rot=this.mesh.rotation(s);this.mesh.draw(this.mesh.aircraft,s.pos,rot);if(s.gear)this.mesh.draw(this.mesh.gear,s.pos,rot);if(this.mesh.finish)this.mesh.finish();ctx.drawImage(this.mesh.canvas,0,0,w,h);}
        }else{if(!s.cockpit){const rot=this.mesh.rotation(s);this.mesh.draw(this.mesh.aircraft,s.pos,rot);if(s.gear)this.mesh.draw(this.mesh.gear,s.pos,rot);if(s.tug)this.mesh.draw(this.mesh.tug,[s.pos[0]+23,s.pos[1],0]);}if(this.mesh.finish)this.mesh.finish();ctx.drawImage(this.mesh.canvas,0,0,w,h);this.runwayLights(ctx,s,w,h);this.airportLights(ctx,s,w,h,sec);}
        if(s.storm){this.rain(ctx,w,h,sec,sid===9?310:240);this.lightning(ctx,w,h,sec,local);}
        if((sid===9||(sid===10&&s.view==='stationary-release'))&&s.exteriorBlend<1){ctx.globalAlpha=1-s.exteriorBlend;ctx.drawImage(this.images.cockpit,0,0,w,h);ctx.globalAlpha=1;}
        if(sid===10&&s.view==='stationary-release'&&local<.72){const shadow=S(local/.28)*(1-S((local-.40)/.32));ctx.fillStyle=`rgba(7,12,21,${shadow})`;ctx.fillRect(0,0,w,h);}
        if(sid===10&&local>8.7){const origin=this.mesh.project(add(s.pos,[0,0,-1]));if(origin){const q=S((local-8.7)/1.1);glow(ctx,origin[0],origin[1],w*.14,'241,126,53',.42*q);for(let i=0;i<22;i++){const a=(random(i+41)+local*.26)%1;const x=origin[0]+(random(i+3)-.5)*w*.12-a*w*.07,y=origin[1]-a*h*.24;glow(ctx,x,y,h*(.035+.07*a),'34,39,48',q*.32*(1-a));}}}
        // One synchronized exposure bloom, not a repeated strobe. Impact cue: 97.82s.
        if(sid===10&&local>=8.82&&local<9.34){const a=local-8.82,q=a<.065?S(a/.065):1-S((a-.065)/.455);ctx.fillStyle=`rgba(255,231,199,${q*.64})`;ctx.fillRect(0,0,w,h);}
        // Dip through rain/darkness and CUT, rather than crossfade two airframes.
        // The aircraft is never made semi-transparent to transition between shots.
        if(sid===10&&local>9.35){const q=S((local-9.35)/.55);if(local<9.9){ctx.fillStyle=`rgba(7,13,24,${q})`;ctx.fillRect(0,0,w,h);}else{ctx.drawImage(this.images.aftermath,0,0,w,h);ctx.fillStyle=`rgba(7,13,24,${1-S((local-9.9)/1.1)})`;ctx.fillRect(0,0,w,h);}}
      }
      if(sid===2)this.logo(ctx,w,h,local,s);
      if(sid===4){ctx.textAlign='left';ctx.font='500 27px Arial';ctx.shadowColor='#000';ctx.shadowBlur=8;ctx.fillStyle='#f6f7fa';ctx.fillText('EX 2026  |  DPS – CGK',w*.045,h*.10);ctx.shadowBlur=0;}
      ctx.restore();return true;
    }
  }
  window.AeroFlight=FlightEngine;window.AeroFlightSample=sample;
})();
