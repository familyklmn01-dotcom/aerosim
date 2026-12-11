/* Firebase identity and server-verified Firestore role. No application role cache. */
(() => {
  'use strict';
  const guest=Object.freeze({role:'guest',email:''}), service=window.AeroFirebase, auth=service?.auth;
  const $=id=>document.getElementById(id), form=$('adminLoginForm');
  let session=guest, initialized=false, status='', busy=false, stopProfile=null;
  const validRoles=['admin','user'];
  function notice(message,error=false){const el=$('loginError')||$('accountStatus');if(el){el.textContent=message;el.classList.remove('hidden');el.setAttribute('role',error?'alert':'status');}else if(error)console.warn(message);}
  const profile=uid=>service.db.collection('users').doc(uid);
  const stamp=()=>window.firebase.firestore.FieldValue.serverTimestamp();
  async function resolveProfile(user, enroll=false){
    if(!user||!service?.db)return guest;
    let snap=await profile(user.uid).get({source:'server'});
    if(!snap.exists&&enroll){
      if(!user.email||!user.emailVerified)throw new Error('Verify your email before registering.');
      // Transaction preserves pre-existing roles even when sign-ins race.
      await service.db.runTransaction(async tx=>{const ref=profile(user.uid), current=await tx.get(ref);if(!current.exists)tx.set(ref,{email:user.email,displayName:(user.displayName||'').slice(0,120),role:'user',active:true,createdAt:stamp()});});
      snap=await profile(user.uid).get({source:'server'});
    }
    const data=snap.exists?snap.data():null;
    if(!validRoles.includes(data?.role)||data.active!==true)throw new Error('This account is inactive or not authorized. Contact the administrator.');
    return Object.freeze({role:data.role,uid:user.uid,email:user.email||'',displayName:user.displayName||data.displayName||'',passwordProvider:user.providerData?.some(p=>p.providerId==='password')===true});
  }
  function firstAuthState(){return new Promise((resolve,reject)=>{let unsub=()=>{};const timer=setTimeout(()=>{unsub();reject(new Error('Authentication timed out'));},12000);unsub=auth.onAuthStateChanged(user=>{clearTimeout(timer);unsub();resolve(user);},e=>{clearTimeout(timer);unsub();reject(e);});});}
  function invalidate(){session=guest;stopProfile?.();stopProfile=null;window.location.replace('index.html');}
  function monitor(){if(form||session.role==='guest'||!auth)return;const uid=session.uid,role=session.role;auth.onAuthStateChanged(u=>{if(!u||u.uid!==uid)invalidate();});stopProfile=profile(uid).onSnapshot({includeMetadataChanges:true},snap=>{if(snap.metadata.fromCache)return;const d=snap.exists?snap.data():null;if(d?.active!==true||d.role!==role)invalidate();},invalidate);}
  async function initialize(){
    try{window.sessionStorage.removeItem('aerosim_user_session');}catch(_){}
    if(!auth){status='Authentication service unavailable. Guest access remains available.';return;}
    try{const user=await firstAuthState();await auth.setPersistence(window.firebase.auth.Auth.Persistence.SESSION);if(user)session=await resolveProfile(user,false);}
    catch(e){session=guest;status='Account access could not be verified. Sign in again or contact the administrator.';try{if(auth.currentUser)await auth.signOut();}catch(_){}}
  }
  const ready=initialize().finally(()=>{initialized=true;if($('authModeHint'))$('authModeHint').textContent=status||'Sign in to your assigned workspace.';for(const id of ['btnAdminLogin','btnResetPassword','btnGoogleLogin'])if($(id))$(id).disabled=!auth;monitor();});
  async function logout(){try{stopProfile?.();if(auth?.currentUser)await auth.signOut();session=guest;window.location.replace('index.html');}catch(_){notice('Sign out failed. Please retry.',true);}}
  async function resetPassword(email){await ready;if(!auth){notice('Authentication service unavailable.',true);return;}if(!email||!/^\S+@\S+\.\S+$/.test(email)){notice('Enter a valid email address.',true);return;}try{await auth.sendPasswordResetEmail(email);notice('If this email is registered, a password reset link will be sent.');}catch(e){if(e.code==='auth/user-not-found')notice('If this email is registered, a password reset link will be sent.');else notice('Password reset could not be requested. Please try again later.',true);}}
  function signInError(e){const messages={'auth/popup-closed-by-user':'Google sign-in was cancelled.','auth/popup-blocked':'Allow sign-in popups in your browser and retry.','auth/unauthorized-domain':'This domain is not authorized in Firebase Authentication.','auth/operation-not-allowed':'Enable this sign-in provider in Firebase Authentication.','auth/account-exists-with-different-credential':'Sign in using the existing account method. Account linking is not enabled.','permission-denied':'Account access denied. Check Firestore rules or contact the administrator.'};return messages[e.code]||(e.message?.startsWith('This account')||e.message?.startsWith('Verify your email')?e.message:'Sign in failed. Check your credentials, connection and account access.');}
  async function signIn(method){if(busy||!initialized||!auth)return;busy=true;for(const id of ['btnAdminLogin','btnGoogleLogin','btnGuestLogin'])if($(id))$(id).disabled=true;try{
    const cred=await method();session=await resolveProfile(cred.user,true);window.location.href='dashboard.html';
  }catch(e){session=guest;try{if(auth.currentUser)await auth.signOut();}catch(_){}notice(signInError(e),true);}finally{busy=false;if($('adminPassword'))$('adminPassword').value='';for(const id of ['btnAdminLogin','btnGoogleLogin','btnGuestLogin'])if($(id))$(id).disabled=false;}}
  window.AeroAuth={ready,getSession:()=>initialized?session:null,requireAuth:()=>initialized?session:null,logout,resetPassword};
  if($('btnGuestLogin'))$('btnGuestLogin').onclick=async()=>{if(busy)return;try{await ready;if(auth?.currentUser)await auth.signOut();session=guest;window.location.href='dashboard.html';}catch(_){notice('Could not end the existing session. Retry sign out.',true);}};
  if($('btnResetPassword'))$('btnResetPassword').onclick=()=>resetPassword($('adminEmail').value.trim());
  if(form){form.addEventListener('submit',e=>{e.preventDefault();return signIn(()=>auth.signInWithEmailAndPassword($('adminEmail').value.trim(),$('adminPassword').value));});$('btnGoogleLogin').onclick=()=>signIn(()=>{const provider=new window.firebase.auth.GoogleAuthProvider();provider.setCustomParameters({prompt:'select_account'});return auth.signInWithPopup(provider);});}
})();
