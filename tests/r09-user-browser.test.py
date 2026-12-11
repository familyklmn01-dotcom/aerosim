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
 setup('user')
 page.wait_for_function('!document.querySelector("#btnArmAndPlayNow").disabled',timeout=30000)
 assert page.locator('#playerRoleBadge').inner_text()=='USER · FULL PLAYBACK'
 assert page.locator('#simSeek').get_attribute('max')=='150'
 assert page.locator('#adminControlPanel').is_visible()
 assert page.locator('#voice-narrator').is_visible()
 page.locator('#voice-narrator').select_option('en1')
 page.locator('#btnArmAndPlayNow').click()
 page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>.2 && !document.querySelector("#sceneVideoLayer").paused')
 assert page.locator('#guestWatermarkLayer').is_hidden()
 page.locator('#btnTogglePlayPause').click()
 page.locator('#simSeek').evaluate('(e)=>{e.value="124";e.dispatchEvent(new Event("input",{bubbles:true}));}')
 assert 'Scene 13' in page.locator('#currentShot').inner_text()
 page.locator('#btnStopReset').click()
 page.locator('#inputMinutesDelay').fill('0.1');page.locator('#btnSetSchedule').click()
 assert page.locator('#scheduledCountdown').is_visible()
 page.locator('#btnAbortCountdown').click();assert page.locator('#scheduledCountdown').is_hidden()
 assert not errs,errs
 print('PASS User full playback, real opening, 150s seek, voice controls, schedule countdown and cancellation',flush=True);b.close()
