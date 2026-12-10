"""Native Chromium MP3 playback, seek and mute tests; mock auth and in-memory assets."""
from pathlib import Path
import re, os, shutil, base64
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
html=re.sub(r'<script\b[^>]*>.*?</script>','',(r/'player.html').read_text(),flags=re.S);html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
paths=['assets/review/audio/'+n+'-review.mp3' for n in ['ambience','weather','sound-effects']]
assets={n:base64.b64encode((r/n).read_bytes()).decode() for n in paths}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1280,'height':900});page.set_default_timeout(12000)
 page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text())
 page.evaluate('''assets=>{window.AeroAuth={requireAuth:()=>({role:'admin'})};const urls=Object.fromEntries(Object.entries(assets).map(([k,v])=>[k,URL.createObjectURL(new Blob([Uint8Array.from(atob(v),c=>c.charCodeAt(0))],{type:'audio/mpeg'}))]));window.fetch=async src=>({ok:src in urls,headers:{get:k=>k==='content-type'?'audio/mpeg':'100'}});const Native=window.Audio;const desc=Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype,'src');window.testAudio=[];window.Audio=function(){const a=new Native();window.testAudio.push(a);Object.defineProperty(a,'src',{get:()=>desc.get.call(a),set:src=>desc.set.call(a,urls[src]||src)});return a;};}''',assets)
 for n in ['scn01-timeline.js','audio-engine.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 page.locator('#btnTechnicalPreview').click();page.wait_for_function('testAudio.slice(1,4).every(a=>a.readyState>=2 && a.currentTime>.2 && !a.paused)');print('PASS actual 3 MP3 stems decode/play')
 page.locator('#btnTogglePlayPause').click();assert page.evaluate('testAudio.every(a=>a.paused)');bar=page.locator('#simSeek');bar.evaluate("e=>{e.value='82.5';e.dispatchEvent(new Event('input',{bubbles:true}));}");assert page.evaluate('testAudio.every(a=>a.paused)');page.locator('#btnTogglePlayPause').click();page.wait_for_function('testAudio.slice(1,4).every(a=>Math.abs(a.currentTime-82.5)<.8 && !a.paused)');print('PASS audio seek to 82.5s and resume; paused scrub silent')
 page.locator('#chkBacksound').uncheck();page.wait_for_function('testAudio.every(a=>a.paused)');page.locator('#chkBacksound').check();page.wait_for_function('testAudio.slice(1,4).every(a=>!a.paused && a.currentTime>82)');print('PASS backsound mute/unmute synchronization')
 assert page.locator('#btnSetSchedule').is_disabled();page.locator('#btnStopReset').click();assert page.evaluate('testAudio.every(a=>a.paused)');print('PASS production schedule gate and reset')
 b.close()
