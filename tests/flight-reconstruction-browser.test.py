"""Actual WebGL and native media regression in Chromium; mock auth and in-memory transport.
Set AERO_CAPTURE_DIR to save review frames. Does not verify live Netlify deployment.
"""
from pathlib import Path
import re, os, shutil, base64, json, subprocess, hashlib
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
t=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./js/scn01-timeline.js');console.log(JSON.stringify(window.AeroTimeline))"],cwd=r))
paths=[s['reviewMedia'] if s['type']=='video' else s['media'] for s in t['shots']]+[a['reviewSrc'] for a in t['tracks'] if a.get('reviewSrc')]
paths += [str(p.relative_to(r)) for p in (r/'assets/review/flight').glob('*.png')]+['assets/review/plates/departure-apron.jpg']
assets={n:base64.b64encode((r/n).read_bytes()).decode() for n in paths}
html=re.sub(r'<script\b[^>]*>.*?</script>','',(r/'player.html').read_text(),flags=re.S);html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);page=b.new_page(viewport={'width':1440,'height':1000});page.set_default_timeout(20000)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
 page.evaluate('''assets=>{
 window.AeroAuth={requireAuth:()=>({role:'admin'})};
 const mime=s=>s.endsWith('.mp4')?'video/mp4':s.endsWith('.png')?'image/png':s.endsWith('.jpg')?'image/jpeg':'audio/mpeg';
 const urls=Object.fromEntries(Object.entries(assets).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:mime(k)}))]));
 window.fetch=async()=>{throw new TypeError('Deliberate transport failure');};
 for(const proto of [HTMLImageElement.prototype,HTMLMediaElement.prototype]){const d=Object.getOwnPropertyDescriptor(proto,'src');Object.defineProperty(proto,'src',{...d,set(src){this.logicalSource=src;d.set.call(this,urls[src]||'data:application/octet-stream;base64,AA==');}});}
 for(const id of ['sceneVideoLayer','sceneImageLayer']){const el=document.getElementById(id),get=el.getAttribute.bind(el),remove=el.removeAttribute.bind(el);el.getAttribute=k=>k==='src'?el.logicalSource||null:get(k);el.removeAttribute=k=>{if(k==='src')el.logicalSource=null;remove(k);};}
 const Native=window.Audio;window.testAudio=[];window.Audio=function(){const a=new Native();testAudio.push(a);return a;};
 }''',assets)
 for n in ['scn01-timeline.js','audio-engine.js','flight-geometry.js','flight-engine.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 page.locator('#btnTechnicalPreview').wait_for(state='visible');status=page.locator('#assetStatus').inner_text();assert 'Visual reconstruction active (5 scenes); original opening video restored' in status,status;assert '15/15 visuals · 5/5 sound tracks · 0/12 dialogue files' in status,status
 assert page.locator('#btnSetSchedule').is_disabled();print('PASS actual flight renderer initialization:',status.split('Visual reconstruction active (5 scenes); original opening video restored — ')[-1],'; native inventory and production/scheduler gate',flush=True)
 page.locator('#btnTechnicalPreview').click();page.wait_for_function('testAudio.slice(1,4).every(a=>a.readyState>=2 && !a.paused)');page.locator('#btnTogglePlayPause').click();bar=page.locator('#simSeek')
 assert page.evaluate('testAudio.every(a=>a.paused)');capture_dir=os.environ.get('AERO_CAPTURE_DIR');shots=[]
 def seek(v):
  bar.evaluate('(e,v)=>{e.value=String(v);e.dispatchEvent(new Event("input",{bubbles:true}));}',v)
  assert page.locator('#missingMedia').is_hidden(),page.locator('#missingPath').inner_text()
 def capture(v,tag):
  seek(v);data=page.evaluate('document.querySelector("#fxOverlayCanvas").toDataURL("image/png")');hashval=hashlib.sha256(data.encode()).hexdigest()
  if capture_dir:
   dest=Path(capture_dir);dest.mkdir(parents=True,exist_ok=True);page.locator('#filmFrame').screenshot(path=str(dest/f'{tag}.png'))
  return hashval
 for sec,tag in [(2,'01-opening'),(11,'02-ident'),(17,'03-title'),(23.5,'04-pushback'),(27.2,'04-roll'),(32.7,'04-climb'),(39,'05-wing'),(50.8,'06-copilot'),(79.5,'09-approach-early'),(86.5,'09-approach-late'),(88.7,'09-last-cockpit'),(89.3,'10-airframe-pass'),(89.8,'10-airframe-clear'),(90.4,'10-stationary-hold'),(93,'10-camera'),(95.3,'10-wide'),(96.6,'10-wide-mid'),(97.5,'10-exterior'),(98.8,'10-edge'),(100.7,'11-aftermath'),(114,'12-response'),(124,'13-manager'),(138,'14-ecc'),(148,'15-close')]:
  shots.append(capture(sec,tag));print('PASS seek',sec,tag,flush=True)
 # Opening is native MP4 again; its empty FX canvas is intentionally shared.
 assert len(set(shots[3:16]))==13
 a=capture(84.5,'09-repeat-a');bhash=capture(84.5,'09-repeat-b');assert a==bhash,'deterministic canvas seek'
 assert page.evaluate('''()=>{const f=window.AeroFlightSample,dist=(a,b)=>Math.hypot(...a.map((x,i)=>x-b[i]));const a=f(9,10),b=f(10,0),c=f(10,4.7),d=f(10,4.8),e=f(10,8.8);return f(4,4).pos[0]<f(4,2.6).pos[0]&&f(4,12).pos[2]>f(4,6).pos[2]&&f(9,0).pos[2]>a.pos[2]&&b.pos[2]>f(10,3).pos[2]&&!f(5,3).terrain&&!f(6,3).terrain&&a.cockpit&&f(9,9.9).cockpit&&dist(a.cam,b.cam)<.001&&dist(b.cam,c.cam)<.001&&c.pos[0]>b.pos[0]&&dist(d.cam,e.cam)<.001&&e.pos[0]>d.pos[0]&&dist(d.target,e.target)>1;}'''), 'R02 stationary camera and approach continuity'
 # Real Fullscreen API; verify the film itself owns viewport, controls overlay rather than reserve height.
 seek(62);page.locator('#btnFullscreen').click();page.wait_for_function('document.fullscreenElement?.id === "cinemaWrapper"');page.mouse.move(550,220)
 page.wait_for_function('''()=>{const f=document.querySelector('#filmFrame').getBoundingClientRect(),s=document.querySelector('#cinemaWrapper').getBoundingClientRect();return Math.abs(f.width-s.width)<1&&Math.abs(f.height-s.height)<1&&Math.abs(f.y-s.y)<1&&Math.abs(f.x-s.x)<1;}''')
 assert page.evaluate("getComputedStyle(document.querySelector('#playerFooterBar')).position === 'absolute'")
 page.locator('#btnFullscreen').evaluate('e=>e.blur()');page.mouse.move(560,230);page.wait_for_function("document.querySelector('#cinemaWrapper').classList.contains('fullscreen-controls-hidden')",timeout=6500)
 page.wait_for_function("getComputedStyle(document.querySelector('#playerFooterBar')).opacity === '0'");assert page.evaluate("document.querySelector('#playerFooterBar').getBoundingClientRect().top >= document.querySelector('#cinemaWrapper').getBoundingClientRect().bottom - 1");
 if capture_dir:page.screenshot(path=str(Path(capture_dir)/'fullscreen-clean.png'))
 page.mouse.move(565,240);page.wait_for_function("!document.querySelector('#cinemaWrapper').classList.contains('fullscreen-controls-hidden')")
 page.wait_for_function("getComputedStyle(document.querySelector('#playerFooterBar')).opacity === '1'");assert page.evaluate("document.querySelector('#playerFooterBar').getBoundingClientRect().bottom <= document.querySelector('#cinemaWrapper').getBoundingClientRect().bottom+1");
 if capture_dir:page.screenshot(path=str(Path(capture_dir)/'fullscreen-controls.png'))
 page.locator('#simSeek').focus();page.keyboard.press('ArrowRight');assert float(page.locator('#simSeek').input_value())>62
 page.locator('#btnFullscreen').click();page.wait_for_function('document.fullscreenElement===null');print('PASS fullscreen viewport coverage, overlay, idle hide, pointer reveal, keyboard seek and exit',flush=True)
 seek(124);page.locator('#btnTogglePlayPause').click();page.wait_for_function('testAudio.slice(1,4).every(a=>!a.paused && Math.abs(a.currentTime-124)<1.5)');page.locator('#btnStopReset').click();assert page.locator('#simSeek').is_disabled();assert page.locator('#btnSetSchedule').is_disabled();assert not errors,errors
 print('PASS deterministic frame, flight phases, real audio resume, reset and schedule guard; no runtime exceptions',flush=True);b.close()
