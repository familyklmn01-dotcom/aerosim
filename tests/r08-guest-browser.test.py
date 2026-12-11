"""R08: guest preview with actual opening, mocked guest identity, no installed voices or sound stems. Run from project root."""
from pathlib import Path
import re, os, shutil, base64, json, subprocess
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
t=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./js/scn01-timeline.js');console.log(JSON.stringify(window.AeroTimeline))"],cwd=r))
paths=['assets/media/aerosim-opening.mp4','assets/media/shot_03.png']
assets={n:base64.b64encode((r/n).read_bytes()).decode() for n in set(paths)}
html=re.sub(r'<script\b[^>]*>.*?</script>','',(r/'player.html').read_text(),flags=re.S);html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']);page=b.new_page(viewport={'width':1280,'height':900});page.set_default_timeout(16000);errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 def setup(role):
  page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
  page.evaluate('''({assets,role})=>{window.AeroAuth={requireAuth:()=>({role})};const mime=s=>s.endsWith('.mp4')?'video/mp4':s.endsWith('.png')?'image/png':s.endsWith('.jpg')?'image/jpeg':'audio/mpeg';const urls=Object.fromEntries(Object.entries(assets).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:mime(k)}))]));window.fetch=async src=>({ok:src in urls,headers:{get:k=>k==='content-type'?mime(src):'100'}});for(const proto of [HTMLImageElement.prototype,HTMLMediaElement.prototype]){const d=Object.getOwnPropertyDescriptor(proto,'src');Object.defineProperty(proto,'src',{...d,set(src){this.logicalSource=src;d.set.call(this,urls[src]||'data:application/octet-stream;base64,AA==')}});}for(const id of ['sceneVideoLayer','sceneImageLayer']){const el=document.getElementById(id),get=el.getAttribute.bind(el),remove=el.removeAttribute.bind(el);el.getAttribute=k=>k==='src'?el.logicalSource||null:get(k);el.removeAttribute=k=>{if(k==='src')el.logicalSource=null;remove(k);};}const Native=window.Audio;window.testAudio=[];window.Audio=function(){const a=new Native();a.seekCount=0;a.addEventListener('seeking',()=>a.seekCount++);window.testAudio.push(a);return a;};window.spoken=[];window.cancels=0;const voices=[];Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{getVoices:()=>voices,speak:u=>{spoken.push(u);setTimeout(()=>u.onend?.(),200)},cancel:()=>cancels++,addEventListener(){}}});window.SpeechSynthesisUtterance=class{constructor(text){this.text=text;}};}''',{'assets':assets,'role':role})
  for n in ['scn01-timeline.js','browser-voice.js','audio-engine.js','flight-geometry.js','flight-engine.js','flight-tracker.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 setup('guest')
 page.wait_for_function('!document.querySelector("#btnArmAndPlayNow").disabled',timeout=30000)
 assert page.locator('#btnArmAndPlayNow').inner_text().endswith('Play Preview')
 assert page.locator('#adminControlPanel').is_hidden()
 assert 'subtitles remain available' in page.locator('#assetStatus').inner_text()
 assert page.locator('#simSeek').get_attribute('max')=='25'
 page.locator('#btnArmAndPlayNow').click()
 page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>.2 && !document.querySelector("#sceneVideoLayer").paused')
 assert page.locator('#guestWatermarkLayer').is_visible()
 page.locator('#btnTogglePlayPause').click()
 def seek(v):page.locator('#simSeek').evaluate('(e,v)=>{e.value=String(v);e.dispatchEvent(new Event("input",{bubbles:true}));}',v)
 seek(14.5);page.wait_for_function('!document.querySelector("#filmCaption").classList.contains("hidden")');assert 'Family Assistance Center' in page.locator('#filmCaption').inner_text()
 seek(24.8);page.locator('#btnTogglePlayPause').click();page.wait_for_function('!document.querySelector("#guestEndOverlay").classList.contains("hidden")')
 assert page.locator('#hudElapsed').inner_text()=='00:25 / 00:25'
 page.locator('#btnReplayTeaser').click();page.wait_for_function('!document.querySelector("#sceneVideoLayer").paused')
 assert not errs,errs
 print('PASS guest real opening, no sound/English voices required, subtitles, watermark, hidden scheduler, 25s limit, replay',flush=True);b.close()
