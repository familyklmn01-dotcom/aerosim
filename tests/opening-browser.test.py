"""Real MP4 decode/seek in Chromium, with in-memory media transport and mock authentication.
Network navigation is restricted in the review environment; deployment HTTP behavior is not tested.
"""
from pathlib import Path
import re, os, shutil, base64
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
html=(r/'player.html').read_text();html=re.sub(r'<script\b[^>]*>.*?</script>','',html,flags=re.S);html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
clips={f'assets/review/{n}':base64.b64encode((r/'assets/review'/n).read_bytes()).decode() for n in ['shot_01_opening_review.mp4','shot_02_ident_review.mp4','shot_04_departure_review.mp4','shot_10_incident_review.mp4']}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1280,'height':900});page.set_default_timeout(8000)
 page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
 page.evaluate('''clips=>{window.AeroAuth={requireAuth:()=>({role:"admin"})};const urls=Object.fromEntries(Object.entries(clips).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:'video/mp4'}))]));window.fetch=async src=>({ok:src in urls,headers:{get:k=>k==='content-type'?'video/mp4':'100'}});const v=document.getElementById('sceneVideoLayer');const desc=Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype,'src');const get=v.getAttribute.bind(v),remove=v.removeAttribute.bind(v);let logical=null;Object.defineProperty(v,'src',{get:()=>logical||'',set:src=>{logical=src;desc.set.call(v,urls[src]||src)}});v.getAttribute=k=>k==='src'?logical:get(k);v.removeAttribute=k=>{if(k==='src')logical=null;remove(k)};}''',clips)
 for n in ['scn01-timeline.js','audio-engine.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 page.locator('#btnTechnicalPreview').click();page.wait_for_function('document.querySelector("#sceneVideoLayer").readyState>=2');page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>.25');page.locator('#btnTogglePlayPause').click()
 bar=page.locator('#simSeek');bar.evaluate("e=>{e.value='9.5';e.dispatchEvent(new Event('input',{bubbles:true}));}")
 page.wait_for_function('document.querySelector("#sceneVideoLayer").readyState>=2 && Math.abs(document.querySelector("#sceneVideoLayer").currentTime-2.5)<.15');assert 'shot_02_ident_review' in page.evaluate('document.querySelector("#sceneVideoLayer").getAttribute("src")');assert page.locator('#btnSetSchedule').is_disabled();assert page.locator('#btnArmAndPlayNow').is_disabled();print('PASS actual H.264 playback and paused seek to Scene 02 at 2.5s; production gate preserved')
 page.locator('#btnTogglePlayPause').click();page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>2.7');print('PASS actual clip resume')
 page.locator('#btnTogglePlayPause').click()
 bar.evaluate("e=>{e.value='28.5';e.dispatchEvent(new Event('input',{bubbles:true}));}")
 page.wait_for_function('document.querySelector("#sceneVideoLayer").readyState>=2 && Math.abs(document.querySelector("#sceneVideoLayer").currentTime-8.5)<.15');assert 'shot_04_departure_review' in page.evaluate('document.querySelector("#sceneVideoLayer").getAttribute("src")');assert page.locator('#btnSetSchedule').is_disabled();assert page.locator('#btnArmAndPlayNow').is_disabled();print('PASS actual H.264 departure clip and paused seek to 8.5s; gates preserved')
 page.locator('#btnTogglePlayPause').click();page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>8.8');print('PASS actual departure resume')
 page.locator('#btnTogglePlayPause').click()
 bar.evaluate("e=>{e.value='93.5';e.dispatchEvent(new Event('input',{bubbles:true}));}")
 page.wait_for_function('document.querySelector("#sceneVideoLayer").readyState>=2 && Math.abs(document.querySelector("#sceneVideoLayer").currentTime-4.5)<.15');assert 'shot_10_incident_review' in page.evaluate('document.querySelector("#sceneVideoLayer").getAttribute("src")');assert page.locator('#btnSetSchedule').is_disabled();assert page.locator('#btnArmAndPlayNow').is_disabled();print('PASS actual H.264 Scene 10 and paused seek to 4.5s; production gates preserved')
 page.locator('#btnTogglePlayPause').click();page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>4.8');print('PASS actual incident review resume')
 b.close()
