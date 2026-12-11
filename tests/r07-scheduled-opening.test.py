"""R07: Chromium real media decoding with blob transport; mocked auth/speech. Local navigation restricted. Run from project root."""
from pathlib import Path
import re, os, shutil, base64, json, subprocess
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
t=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./js/scn01-timeline.js');console.log(JSON.stringify(window.AeroTimeline))"],cwd=r))
paths=[s['reviewMedia'] if s['type']=='video' else s['media'] for s in t['shots']]+[a['reviewSrc'] for a in t['tracks']]
paths += ["assets/media/aerosim-opening.mp4"]
paths += [str(f.relative_to(r)) for f in (r/'assets/review/flight').glob('*') if f.is_file()]+['assets/review/plates/departure-apron.jpg']
assets={n:base64.b64encode((r/n).read_bytes()).decode() for n in set(paths)}
html=re.sub(r'<script\b[^>]*>.*?</script>','',(r/'player.html').read_text(),flags=re.S);html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']);page=b.new_page(viewport={'width':1280,'height':900});page.set_default_timeout(16000);errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 def setup(role):
  page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
  page.evaluate('''({assets,role})=>{window.AeroAuth={requireAuth:()=>({role})};const mime=s=>s.endsWith('.mp4')?'video/mp4':s.endsWith('.png')?'image/png':s.endsWith('.jpg')?'image/jpeg':'audio/mpeg';const urls=Object.fromEntries(Object.entries(assets).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:mime(k)}))]));window.fetch=async src=>({ok:src in urls,headers:{get:k=>k==='content-type'?mime(src):'100'}});for(const proto of [HTMLImageElement.prototype,HTMLMediaElement.prototype]){const d=Object.getOwnPropertyDescriptor(proto,'src');Object.defineProperty(proto,'src',{...d,set(src){this.logicalSource=src;d.set.call(this,urls[src]||'data:application/octet-stream;base64,AA==')}});}for(const id of ['sceneVideoLayer','sceneImageLayer']){const el=document.getElementById(id),get=el.getAttribute.bind(el),remove=el.removeAttribute.bind(el);el.getAttribute=k=>k==='src'?el.logicalSource||null:get(k);el.removeAttribute=k=>{if(k==='src')el.logicalSource=null;remove(k);};}const Native=window.Audio;window.testAudio=[];window.Audio=function(){const a=new Native();a.seekCount=0;a.addEventListener('seeking',()=>a.seekCount++);window.testAudio.push(a);return a;};window.spoken=[];window.cancels=0;const voices=[{name:'Indonesian Female',voiceURI:'id2',lang:'id-ID'},{name:'English Female',voiceURI:'en2',lang:'en-US'},{name:'English Male',voiceURI:'en1',lang:'en-US'}];Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{getVoices:()=>voices,speak:u=>{spoken.push(u);setTimeout(()=>u.onend?.(),200)},cancel:()=>cancels++,addEventListener(){}}});window.SpeechSynthesisUtterance=class{constructor(text){this.text=text;}};}''',{'assets':assets,'role':role})
  for n in ['scn01-timeline.js','browser-voice.js','audio-engine.js','flight-geometry.js','flight-engine.js','flight-tracker.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 setup('admin')
 page.wait_for_function('!document.querySelector("#btnArmAndPlayNow").disabled',timeout=30000)
 page.locator('#inputMinutesDelay').fill('0.2');page.locator('#btnSetSchedule').click()
 assert page.locator('#scheduledCountdown').is_hidden()
 page.wait_for_function('!document.querySelector("#scheduledCountdown").classList.contains("hidden")',timeout=5000)
 assert page.locator('#scheduledCountdownNumber').inner_text()=='10'
 assert page.locator('#simSeek').is_disabled()
 page.locator('#btnFullscreen').click();page.wait_for_function('!!document.fullscreenElement');page.wait_for_function('getComputedStyle(document.querySelector("#playerFooterBar")).visibility==="hidden"')
 page.screenshot(path=str(r.parent/'countdown.png'))
 page.wait_for_function('document.querySelector("#scheduledCountdownNumber").textContent==="01"',timeout=12000)
 page.wait_for_function('document.querySelector("#scheduledCountdown").classList.contains("hidden") && document.querySelector("#currentShot").textContent.includes("Scene 01")',timeout=5000)
 page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>.2 && !document.querySelector("#sceneVideoLayer").paused')
 assert page.evaluate('document.querySelector("#sceneVideoLayer").logicalSource')=='assets/media/aerosim-opening.mp4'
 page.evaluate('window.openingLoads=0;document.querySelector("#sceneVideoLayer").addEventListener("loadstart",()=>openingLoads++)')
 page.wait_for_function('document.querySelector("#currentShot").textContent.includes("Scene 02")',timeout=10000)
 assert page.evaluate('openingLoads')==0
 assert page.evaluate('document.querySelector("#sceneVideoLayer").currentTime')>6.5
 print('PASS relative countdown 10→1, fullscreen, scheduled start, real MP4 continuity without reload',flush=True)
 page.evaluate('document.exitFullscreen()');page.locator('#btnStopReset').click();page.locator('.tab-btn[data-mode=exact]').click()
 page.evaluate('''()=>{let d=new Date(Date.now()+5000);document.querySelector('#inputExactTime').value=[d.getHours(),d.getMinutes(),d.getSeconds()].map(v=>String(v).padStart(2,'0')).join(':')}''')
 page.locator('#btnSetSchedule').click();assert page.locator('#scheduledCountdown').is_visible();page.locator('#btnAbortCountdown').click();assert page.locator('#scheduledCountdown').is_hidden()
 page.wait_for_timeout(5200);assert page.locator('#currentShot').inner_text()=='Standby'
 page.evaluate('''()=>{let d=new Date(Date.now()+3000);document.querySelector('#inputExactTime').value=[d.getHours(),d.getMinutes(),d.getSeconds()].map(v=>String(v).padStart(2,'0')).join(':')}''');page.locator('#btnSetSchedule').click();page.wait_for_function('document.querySelector("#currentShot").textContent.includes("Scene 01")',timeout=6000)
 print('PASS exact-time countdown, cancellation, no delayed restart, exact-time playback',flush=True)
 page.locator('#btnTogglePlayPause').click();bar=page.locator('#simSeek')
 def seek(v):bar.evaluate('(e,v)=>{e.value=String(v);e.dispatchEvent(new Event("input",{bubbles:true}));}',v)
 seek(8.5);page.wait_for_function('Math.abs(document.querySelector("#sceneVideoLayer").currentTime-8.5)<.2');assert page.evaluate('document.querySelector("#sceneVideoLayer").paused')
 seek(50);page.wait_for_timeout(200);page.screenshot(path=str(r.parent/'cockpit.png'));assert 'Scene 06' in page.locator('#currentShot').inner_text()
 seek(97.885);page.wait_for_timeout(200);page.screenshot(path=str(r.parent/'impact.png'));assert 'Scene 10' in page.locator('#currentShot').inner_text()
 assert not errs,errs
 print('PASS opening seek offset, cockpit and impact rendering, no page errors',flush=True);b.close()
