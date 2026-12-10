from pathlib import Path
import re, os, shutil
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
html=(r/'player.html').read_text();html=re.sub(r'<script\b[^>]*>.*?</script>','',html,flags=re.S);html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1280,'height':900});page.set_default_timeout(4000)
 page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text()+'\n'+(r/'css/player.css').read_text());page.evaluate('window.AeroAuth={requireAuth:()=>({role:"admin"})}; window.fetch=async()=>({ok:false,headers:{get:()=>""}})')
 for n in ['scn01-timeline.js','audio-engine.js','player.js']:page.add_script_tag(content=(r/'js'/n).read_text())
 page.locator('#btnTechnicalPreview').click();bar=page.locator('#simSeek');assert bar.is_enabled();box=bar.bounding_box();assert box
 page.mouse.move(box['x']+box['width']*.1,box['y']+box['height']/2);page.mouse.down();page.mouse.move(box['x']+box['width']*.55,box['y']+box['height']/2,steps=10);page.mouse.up();v=float(bar.input_value());assert 70<v<95,v
 page.locator('#btnTogglePlayPause').click();bar.focus();before=float(bar.input_value());page.keyboard.press('ArrowRight');after=float(bar.input_value());assert after>before,(before,after)
 page.locator('#btnFullscreen').click();page.wait_for_timeout(300);print('Native range drag and keyboard passed; fullscreen element:',page.evaluate('document.fullscreenElement?.id'));print('Seek time',after)
 b.close()
