"""R04 real Chromium render and actual media decode; mock auth and transport.
AEROSIM_BACKEND=webgl requests SwiftShader, canvas disables WebGL.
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
 mode=os.environ.get('AEROSIM_BACKEND','canvas');args=['--no-sandbox','--disable-dev-shm-usage']+(['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'] if mode=='webgl' else ['--disable-webgl'])
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=args);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(12000)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
 page.evaluate('''assets=>{
 window.AeroAuth={requireAuth:()=>({role:'admin'})};const mime=s=>s.endsWith('.mp4')?'video/mp4':s.endsWith('.png')?'image/png':s.endsWith('.jpg')?'image/jpeg':'audio/mpeg';
 const urls=Object.fromEntries(Object.entries(assets).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:mime(k)}))]));window.fetch=async()=>{throw new TypeError('mock fetch failure');};
 for(const proto of [HTMLImageElement.prototype,HTMLMediaElement.prototype]){const d=Object.getOwnPropertyDescriptor(proto,'src');Object.defineProperty(proto,'src',{...d,set(src){this.logicalSource=src;d.set.call(this,urls[src]||'data:application/octet-stream;base64,AA==');}});}
 for(const id of ['sceneVideoLayer','sceneImageLayer']){const el=document.getElementById(id),get=el.getAttribute.bind(el),remove=el.removeAttribute.bind(el);el.getAttribute=k=>k==='src'?el.logicalSource||null:get(k);el.removeAttribute=k=>{if(k==='src')el.logicalSource=null;remove(k);};}
 const Native=window.Audio;window.testAudio=[];window.Audio=function(){const a=new Native();testAudio.push(a);return a;};Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[],cancel(){},speak(){},addEventListener(){}}});
 }''',assets)
 for n in ['scn01-timeline.js','browser-voice.js','audio-engine.js','flight-geometry.js','flight-engine.js','flight-tracker.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 page.locator('#btnTechnicalPreview').wait_for(state='visible');status=page.locator('#assetStatus').inner_text();print(status,flush=True);assert '15/15 visuals' in status and '5/5 sound tracks' in status and 'Visual reconstruction active' in status
 page.locator('#btnTechnicalPreview').click();page.wait_for_function('testAudio.filter(a=>a.logicalSource?.endsWith(".mp3")&&!a.paused).length===5');page.locator('#btnTogglePlayPause').click();bar=page.locator('#simSeek');page.locator('#chkSubtitles').uncheck();capture_dir=os.environ.get('AERO_CAPTURE_DIR');
 def seek(v):
  bar.evaluate('(e,v)=>{e.value=String(v);e.dispatchEvent(new Event("input",{bubbles:true}));}',v);assert page.locator('#missingMedia').is_hidden()
 def capture(v,tag):
  seek(v);data=page.evaluate('document.querySelector("#fxOverlayCanvas").toDataURL("image/png")');
  if capture_dir:
   dest=Path(capture_dir);dest.mkdir(parents=True,exist_ok=True);page.locator('#filmFrame').screenshot(path=str(dest/f'{tag}.png'))
  return hashlib.sha256(data.encode()).hexdigest()
 for v in [84,88.9,89.15,89.4,89.7,90.2,91,92,93.6,94.2,96.5,97.82,99.1,102,113,124]:capture(v,str(v));print('PASS scene seek',v,flush=True)
 assert capture(90.2,'repeat-a')==capture(90.2,'repeat-b')
 assert page.evaluate('''()=>{const f=window.AeroFlightSample,d=(a,b)=>Math.hypot(...a.map((v,i)=>v-b[i]));const a=f(9,10),b=f(10,0),c=f(10,.72),e=f(10,4.7),v=f(10,4.8),w=f(10,8.8);return d(a.cam,b.cam)<.001&&b.cam[0]===c.cam[0]&&d(c.cam,e.cam)<.001&&e.pos[0]>c.pos[0]&&d(v.cam,w.cam)<.001&&!c.cockpit&&c.exteriorBlend===1&&e.pos[2]<b.pos[2]}''')
 seek(103);page.locator('#btnTogglePlayPause').click();page.wait_for_function('testAudio.filter(a=>a.logicalSource?.endsWith(".mp3")&&!a.paused&&Math.abs(a.currentTime-103)<2).length===5');page.locator('#btnTogglePlayPause').click();assert page.evaluate('testAudio.every(a=>a.paused)');assert page.locator('#btnSetSchedule').is_disabled();assert not errors,errors
 print('PASS five native audio stems, deterministic frame, camera hand-off and hold, pause and scheduler gate',flush=True);b.close()
