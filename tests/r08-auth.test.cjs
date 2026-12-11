const assert=require('node:assert/strict');const fs=require('node:fs');const vm=require('node:vm');
const source=fs.readFileSync('js/auth.js','utf8');
async function setup({user=null,role='admin',active=true,loginUser={uid:'uid-1',email:'owner@example.test'},offline=false,login=true,sdk=true}={}){
 const elements={};for(const id of ['btnGuestLogin','btnAdminLogin','btnResetPassword','adminEmail','adminPassword','loginError','authModeHint','adminLoginForm']) if(login)elements[id]={value:'',classList:{remove(){}},setAttribute(){},addEventListener(n,fn){this[n]=fn;}};
 if(login){elements.adminEmail.value='owner@example.test';elements.adminPassword.value='test-only';}
 let deleted=0,serverReads=0,resetEmail='',signedOut=0;const auth={currentUser:user,onAuthStateChanged(fn){queueMicrotask(()=>fn(this.currentUser));return ()=>{};},async setPersistence(v){assert.equal(v,'session');},async signOut(){signedOut++;this.currentUser=null;},async signInWithEmailAndPassword(){this.currentUser=loginUser;return {user:loginUser};},async sendPasswordResetEmail(e){resetEmail=e;}};
 const db={collection(name){assert.equal(name,'users');return {doc(uid){assert.equal(uid,'uid-1');return {async get(o){assert.equal(o.source,'server');serverReads++;if(offline)throw Error('offline');return {exists:!!role,data:()=>({role,active})};}};}};}};
 const window={firebase:{auth:{Auth:{Persistence:{SESSION:'session'}}}},AeroFirebase:sdk?{auth,db}:null,location:{href:'',replace(v){this.href=v;}},sessionStorage:{removeItem(k){assert.equal(k,'aerosim_user_session');deleted++;}}};
 vm.runInNewContext(source,{window,document:{getElementById:id=>elements[id]||null},console,setTimeout,clearTimeout});await window.AeroAuth.ready;
 return {window,e:elements,auth,get:()=>({deleted,serverReads,resetEmail,signedOut})};
}
(async()=>{
 let a=await setup();assert.equal(a.window.AeroAuth.requireAuth().role,'guest');assert.equal(a.get().deleted,1);await a.e.adminLoginForm.submit({preventDefault(){}});assert.equal(a.window.AeroAuth.requireAuth().role,'admin');assert.equal(a.window.location.href,'dashboard.html');assert.equal(a.e.adminPassword.value,'');assert.equal(a.get().serverReads,1);await a.window.AeroAuth.resetPassword('owner@example.test');assert.equal(a.get().resetEmail,'owner@example.test');console.log('PASS authorized login, server allowlist, reset email');
 for(const opts of [{role:'guest'},{role:null},{active:false},{offline:true}]){a=await setup(opts);await a.e.adminLoginForm.submit({preventDefault(){}});assert.equal(a.window.AeroAuth.requireAuth().role,'guest');assert.equal(a.window.location.href,'');assert.equal(a.auth.currentUser,null);}
 console.log('PASS reject non-admin, missing/inactive role, offline');
 a=await setup({user:{uid:'uid-1',email:'owner@example.test'},login:false});assert.equal(a.window.AeroAuth.requireAuth().role,'admin');await a.window.AeroAuth.logout();assert.equal(a.window.location.href,'index.html');assert.equal(a.auth.currentUser,null);
 a=await setup({sdk:false});assert.equal(a.window.AeroAuth.requireAuth().role,'guest');await a.e.btnGuestLogin.onclick();assert.equal(a.window.location.href,'dashboard.html');assert.equal(a.e.btnAdminLogin.disabled,true);console.log('PASS authenticated reload, logout, SDK failure keeps guest available');
})().catch(e=>{console.error(e);process.exitCode=1;});
