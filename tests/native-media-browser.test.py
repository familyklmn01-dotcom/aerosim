"""Regression: all fetch calls fail; real Chromium decoders receive original media bytes.
In-memory transport only; file:// and localhost navigation may be restricted by host policy.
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
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1280,'height':900});page.set_default_timeout(15000)
 page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
 page.evaluate('''assets=>{
  window.AeroAuth={requireAuth:()=>({role:'admin'})};
  const mime=s=>s.endsWith('.mp4')?'video/mp4':s.endsWith('.png')?'image/png':'audio/mpeg';
  const urls=Object.fromEntries(Object.entries(assets).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:mime(k)}))]));
  window.fetchCount=0;window.fetch=async()=>{fetchCount++;throw new TypeError('Failed to fetch');};
  // Route only the bytes, never mock metadata/load/error or media availability.
  for(const proto of [HTMLImageElement.prototype,HTMLMediaElement.prototype]){
    const d=Object.getOwnPropertyDescriptor(proto,'src');
    Object.defineProperty(proto,'src',{...d,set(src){this.logicalSource=src;d.set.call(this,urls[src]||'data:application/octet-stream;base64,AA==');}});
  }
  for(const id of ['sceneVideoLayer','sceneImageLayer']){
   const el=document.getElementById(id),get=el.getAttribute.bind(el),remove=el.removeAttribute.bind(el);
   el.getAttribute=k=>k==='src'?el.logicalSource||null:get(k);
   el.removeAttribute=k=>{if(k==='src')el.logicalSource=null;remove(k);};
  }
  const Native=window.Audio;window.testAudio=[];window.Audio=function(){const a=new Native();testAudio.push(a);return a;};
 }''',assets)
 for n in ['scn01-timeline.js','audio-engine.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 page.locator('#btnTechnicalPreview').wait_for(state='visible');status=page.locator('#assetStatus').inner_text();assert '15/15 visuals · 3/5 sound tracks · 0/12 dialogue files' in status,status;print('PASS all fetch requests failed; native decoders recover 15 visuals and 3 stems',flush=True)
 assert page.evaluate('fetchCount>0');assert page.locator('#btnSetSchedule').is_disabled()
 page.locator('#btnTechnicalPreview').click();page.wait_for_function('document.querySelector("#sceneVideoLayer").readyState>=2 && testAudio.slice(1,4).every(a=>a.readyState>=2 && !a.paused)');page.locator('#btnTogglePlayPause').click();bar=page.locator('#simSeek')
 for s in t['shots']:
  sec=s['start']+.7;src=s['reviewMedia'] if s['type']=='video' else s['media'];bar.evaluate('(e,v)=>{e.value=String(v);e.dispatchEvent(new Event("input",{bubbles:true}));}',sec)
  page.wait_for_function('''p=>{const el=document.querySelector(p.video?'#sceneVideoLayer':'#sceneImageLayer');return el.getAttribute('src')===p.src && (p.video?el.readyState>=2 && Math.abs(el.currentTime-.7)<.2:el.complete && el.naturalWidth>0);}''',arg={'src':src,'video':s['type']=='video'});assert page.evaluate('testAudio.every(a=>a.paused)');print(f'PASS scene {s["id"]:02} native media decode + seek',flush=True)
 bar.evaluate("e=>{e.value='124';e.dispatchEvent(new Event('input',{bubbles:true}));}");page.locator('#btnTogglePlayPause').click();page.wait_for_function('testAudio.slice(1,4).every(a=>!a.paused && Math.abs(a.currentTime-124)<1)');assert page.locator('#missingMedia').is_hidden();print('PASS scene 13 at 02:04 + simultaneous real MP3 playback',flush=True)
 page.screenshot(path=str(r.parent/'scene13-recovery.png'));b.close()
