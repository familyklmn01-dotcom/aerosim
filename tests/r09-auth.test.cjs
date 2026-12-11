const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const source=fs.readFileSync('js/auth.js','utf8');
const account={uid:'uid-1',email:'member@example.test',displayName:'Test User',emailVerified:true,providerData:[{providerId:'google.com'}]};
async function setup({data=null,user=null,loginUser=account,offline=false,form=true,sdk=true}={}){
 const elements={};if(form)for(const id of ['btnGuestLogin','btnAdminLogin','btnResetPassword','btnGoogleLogin','adminEmail','adminPassword','loginError','authModeHint','adminLoginForm'])elements[id]={value:'',classList:{remove(){}},setAttribute(){},addEventListener(n,fn){this[n]=fn;}};
 let record=data,creates=0,watch,resetEmail='',popup=0;
 const auth={currentUser:user,onAuthStateChanged(fn){queueMicrotask(()=>fn(this.currentUser));return ()=>{};},async setPersistence(v){assert.equal(v,'session');},async signOut(){this.currentUser=null;},async signInWithEmailAndPassword(){this.currentUser=loginUser;return {user:loginUser};},async signInWithPopup(provider){assert.equal(provider.params.prompt,'select_account');popup++;this.currentUser=loginUser;return {user:loginUser};},async sendPasswordResetEmail(e){resetEmail=e;}};
 const snapshot=()=>({exists:record!==null,data:()=>record,metadata:{fromCache:false}});
 const ref={async get(o){assert.equal(o.source,'server');if(offline)throw Error('offline');return snapshot();},onSnapshot(o,fn){watch=fn;return ()=>{};}};
 const db={collection(n){assert.equal(n,'users');return {doc(uid){assert.equal(uid,'uid-1');return ref;}};},async runTransaction(fn){await fn({get:async()=>snapshot(),set(r,d){assert.equal(r,ref);assert.equal(d.role,'user');record=d;creates++;}});}};
 class GoogleAuthProvider{setCustomParameters(params){this.params=params;}}
 const window={firebase:{auth:{Auth:{Persistence:{SESSION:'session'}},GoogleAuthProvider},firestore:{FieldValue:{serverTimestamp:()=>123}}},AeroFirebase:sdk?{auth,db}:null,location:{href:'',replace(v){this.href=v;}},sessionStorage:{removeItem(){}}};
 vm.runInNewContext(source,{window,document:{getElementById:id=>elements[id]||null},console,setTimeout,clearTimeout});await window.AeroAuth.ready;
 return {window,e:elements,auth,stats:()=>({record,creates,popup,resetEmail}),revoke(){record={role:'user',active:false};watch(snapshot());}};
}
(async()=>{
 let a=await setup();await a.e.btnGoogleLogin.onclick();assert.equal(a.window.AeroAuth.requireAuth().role,'user');assert.equal(a.stats().creates,1);assert.equal(a.stats().popup,1);assert.equal(a.window.location.href,'dashboard.html');console.log('PASS Google sign-in and first verified user enrollment');
 a=await setup({data:{role:'admin',active:true}});await a.e.btnGoogleLogin.onclick();assert.equal(a.window.AeroAuth.requireAuth().role,'admin');assert.equal(a.stats().creates,0);console.log('PASS existing admin role preserved');
 a=await setup({data:{role:'user',active:true}});await a.e.adminLoginForm.submit({preventDefault(){}});assert.equal(a.window.AeroAuth.requireAuth().role,'user');await a.window.AeroAuth.resetPassword('member@example.test');assert.equal(a.stats().resetEmail,'member@example.test');console.log('PASS email login and password reset');
 for(const opts of [{data:{role:'user',active:false}},{data:{role:'owner',active:true}},{offline:true},{loginUser:{...account,emailVerified:false}}]){a=await setup(opts);await a.e.btnGoogleLogin.onclick();assert.equal(a.window.AeroAuth.requireAuth().role,'guest');assert.equal(a.stats().creates,0);assert.equal(a.window.location.href,'');}
 console.log('PASS blocked inactive, invalid role, offline and unverified enrollment');
 a=await setup({user:account,data:{role:'user',active:true},form:false});assert.equal(a.window.AeroAuth.requireAuth().role,'user');a.revoke();assert.equal(a.window.location.href,'index.html');console.log('PASS server role-change listener invalidates active page');
 a=await setup({sdk:false});await a.e.btnGuestLogin.onclick();assert.equal(a.window.location.href,'dashboard.html');assert.equal(a.e.btnGoogleLogin.disabled,true);console.log('PASS guest remains available without Firebase SDK');
})().catch(e=>{console.error(e);process.exitCode=1;});
