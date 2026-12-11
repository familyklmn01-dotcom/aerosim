"""Dashboard UI test with mocked Firebase; not a security-rules emulator."""
from pathlib import Path
import re, shutil
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
html=re.sub(r'<script\b[^>]*>.*?</script>','',(r/'dashboard.html').read_text(),flags=re.S)
html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>','',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':850});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for role in ['guest','user','admin']:
  page.set_content(html);page.add_style_tag(content=(r/'css/style.css').read_text());page.evaluate('''role=>{window.AeroAuth={ready:Promise.resolve(),requireAuth:()=>({role,uid:'owner',email:'owner@example.test',passwordProvider:true}),logout(){},resetPassword(){}};window.firebase={firestore:{FieldPath:{documentId:()=> '__name__'}}};window.records=[{id:'owner',role:'admin',active:true,email:'owner@example.test'},{id:'member',role:'user',active:true,email:'member@example.test'}];window.writes=[];window.AeroFirebase={db:{collection(){return {orderBy(){return this},limit(n){if(n!==50)throw Error('Limit');return this},startAfter(){return this},async get(o){if(o.source!=='server')throw Error('server only');return {docs:records.map(r=>({id:r.id,data:()=>({...r})}))}},doc(id){return {async update(data){writes.push({id,data});Object.assign(records.find(r=>r.id===id),data)}}}}}}};}''',role)
  page.add_script_tag(content=(r/'js/dashboard.js').read_text());page.wait_for_function('document.querySelector("#roleInstructionText").textContent!=="Checking access…"')
  assert page.locator('#adminManagementCard').is_visible()==(role=='admin')
  assert page.locator('#workspaceOverview').is_visible()==(role!='guest')
  if role=='admin':
   page.locator('#btnManageUsers').click();page.wait_for_function('document.querySelectorAll("#userRows tr").length===2');assert page.get_by_text('Console managed').count()==1
   page.once('dialog',lambda d:d.accept());page.get_by_role('button',name='Suspend').click();page.wait_for_function('writes.length===1');page.wait_for_function('document.querySelector("#userRows").textContent.includes("Inactive")');assert page.evaluate('writes[0]')=={'id':'member','data':{'active':False}}
   page.once('dialog',lambda d:d.accept());page.get_by_role('button',name='Activate',exact=True).click();page.wait_for_function('writes.length===2');page.wait_for_function('document.querySelector("#userRows").textContent.includes("Suspend")');page.locator('#btnCloseUsers').click();assert page.locator('#scenarioGrid').is_visible()
 assert not errors,errors
 print('PASS dashboard role separation, admin account list, suspend/reactivate user, library return');b.close()
