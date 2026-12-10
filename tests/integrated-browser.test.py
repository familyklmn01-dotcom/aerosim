"""Actual review assets in Chromium, all 15 scene seeks + simultaneous sound.
In-memory media transport and mock admin authentication; not a deployment test.
"""
from pathlib import Path
import re, os, shutil, base64, json, subprocess
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
t=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./js/scn01-timeline.js');console.log(JSON.stringify(window.AeroTimeline))"],cwd=r))
paths=[s['reviewMedia'] if s['type']=='video' else s['media'] for s in t['shots']]+[a['reviewSrc'] for a in t['tracks'] if a.get('reviewSrc')]
assets={n:base64.b64encode((r/n).read_bytes()).decode() for n in paths}
html=re.sub(r'<script\b[^>]*>.*?</script>','',(r/'player.html').read_text(),flags=re.S);html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1280,'height':900});page.set_default_timeout(12000)
 page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
 page.evaluate('''assets=>{window.AeroAuth={requireAuth:()=>({role:'admin'})};const mime=s=>s.endsWith('.mp4')?'video/mp4':s.endsWith('.png')?'image/png':'audio/mpeg';const urls=Object.fromEntries(Object.entries(assets).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:mime(k)}))]));window.fetch=async src=>({ok:src in urls,headers:{get:k=>k==='content-type'?mime(src):'100'}});const Native=window.Audio;const md=Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype,'src');window.testAudio=[];window.Audio=function(){const a=new Native();window.testAudio.push(a);Object.defineProperty(a,'src',{get:()=>md.get.call(a),set:src=>md.set.call(a,urls[src]||src)});return a;};for(const [id,proto] of [['sceneVideoLayer',HTMLMediaElement.prototype],['sceneImageLayer',HTMLImageElement.prototype]]){const el=document.getElementById(id),d=Object.getOwnPropertyDescriptor(proto,'src'),get=el.getAttribute.bind(el),remove=el.removeAttribute.bind(el);let logical=null;Object.defineProperty(el,'src',{get:()=>logical||'',set:src=>{logical=src;d.set.call(el,urls[src]||src)}});el.getAttribute=k=>k==='src'?logical:get(k);el.removeAttribute=k=>{if(k==='src')logical=null;remove(k)};}}''',assets)
 for n in ['scn01-timeline.js','audio-engine.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 page.locator('#btnTechnicalPreview').click();page.wait_for_function('document.querySelector("#sceneVideoLayer").readyState>=2 && testAudio.slice(1,4).every(a=>a.readyState>=2 && !a.paused)');page.locator('#btnTogglePlayPause').click();bar=page.locator('#simSeek')
 for s in t['shots']:
  sec=s['start']+.7;src=s['reviewMedia'] if s['type']=='video' else s['media'];bar.evaluate('(e,v)=>{e.value=String(v);e.dispatchEvent(new Event("input",{bubbles:true}));}',sec)
  page.wait_for_function('''p=>{const el=document.querySelector(p.video?'#sceneVideoLayer':'#sceneImageLayer');return el.getAttribute('src')===p.src && (p.video?el.readyState>=2 && Math.abs(el.currentTime-.7)<.2:el.complete && el.naturalWidth>0);}''',arg={'src':src,'video':s['type']=='video'});assert page.evaluate('testAudio.every(a=>a.paused)');print(f'PASS scene {s["id"]:02} actual media decode + paused seek',flush=True)
 bar.evaluate("e=>{e.value='93.5';e.dispatchEvent(new Event('input',{bubbles:true}));}");page.locator('#btnTogglePlayPause').click();page.wait_for_function('document.querySelector("#sceneVideoLayer").currentTime>4.5 && testAudio.slice(1,4).every(a=>!a.paused && Math.abs(a.currentTime-93.5)<.9)');print('PASS simultaneous H.264 and three MP3 stems after seek',flush=True)
 assert page.locator('#btnSetSchedule').is_disabled();assert page.locator('#btnArmAndPlayNow').is_disabled();page.locator('#btnStopReset').click();assert page.evaluate('testAudio.every(a=>a.paused)');print('PASS production gate and reset',flush=True);b.close()
