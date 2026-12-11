/* Firebase Auth is the sole identity source. Firestore is the sole admin allowlist. */
(() => {
  "use strict";
  const guest = Object.freeze({role:"guest",email:""});
  const service = window.AeroFirebase;
  const auth = service?.auth;
  const $ = id => document.getElementById(id);
  const form = $("adminLoginForm");
  let session = guest;
  let initialized = false;
  let status = "";
  function notice(message, error = false) {
    const el = $("loginError") || $("accountStatus");
    if (el) { el.textContent = message; el.classList.remove("hidden"); el.setAttribute("role",error?"alert":"status"); }
    else if (error) console.warn(message);
  }
  async function allowed(user) {
    if (!user || !service?.db) return false;
    // Server-only read: stale/offline cached role documents never grant access.
    const snap = await service.db.collection("users").doc(user.uid).get({source:"server"});
    const data = snap.exists ? snap.data() : null;
    return data?.role === "admin" && data?.active === true;
  }
  function firstAuthState() {
    return new Promise((resolve,reject) => {
      let unsubscribe = () => {};
      const timer = setTimeout(() => {unsubscribe(); reject(new Error("Authentication timed out"));}, 12000);
      unsubscribe = auth.onAuthStateChanged(user => {clearTimeout(timer);unsubscribe();resolve(user);}, error => {clearTimeout(timer);unsubscribe();reject(error);});
    });
  }
  async function initialize() {
    // Remove the obsolete app-defined role token, never trust it.
    try { window.sessionStorage.removeItem("aerosim_user_session"); } catch (_) {}
    if (!auth) {status="Authentication service unavailable. Guest access remains available.";return;}
    try {
      const user = await firstAuthState();
      // Session-scoped Firebase credentials, not an application role/password cache.
      await auth.setPersistence(window.firebase.auth.Auth.Persistence.SESSION);
      if (user && await allowed(user)) session = Object.freeze({role:"admin",email:user.email||"",uid:user.uid});
      else if (user) {status="This account is not authorized for Admin access.";await auth.signOut();}
    } catch (_) {session=guest;status="Admin access could not be verified. Check the connection and Firebase settings.";}
  }
  const ready = initialize().finally(() => {
    initialized=true;
    if ($("authModeHint")) $("authModeHint").textContent=status||"Firebase Authentication · Authorized administrators only.";
    if ($("btnAdminLogin")) $("btnAdminLogin").disabled=!auth;
    if ($("btnResetPassword")) $("btnResetPassword").disabled=!auth;
    // If the authenticated identity disappears while an Admin page is open, stop that page.
    if (!form && auth && session.role==="admin") auth.onAuthStateChanged(user => {if(!user || user.uid!==session.uid){session=guest;window.location.replace("index.html");}});
  });
  async function logout() {
    try {if(auth?.currentUser) await auth.signOut();session=guest;window.location.replace("index.html");}
    catch (_) {notice("Sign out failed. Please retry.",true);}
  }
  async function resetPassword(email) {
    await ready;
    if(!auth) {notice("Authentication service unavailable.",true);return;}
    if(!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){notice("Enter a valid email address.",true);return;}
    try {await auth.sendPasswordResetEmail(email);notice("If this email is registered, a password reset link will be sent.");}
    catch (e) {
      if(e.code==="auth/user-not-found") notice("If this email is registered, a password reset link will be sent.");
      else notice("Password reset could not be requested. Please try again later.",true);
    }
  }
  window.AeroAuth = {ready, getSession:()=>initialized?session:null, requireAuth:()=>initialized?session:null, logout, resetPassword};
  if ($("btnGuestLogin")) $("btnGuestLogin").onclick=async()=>{
    try {await ready;if(auth?.currentUser)await auth.signOut();session=guest;window.location.href="dashboard.html";}
    catch (_) {notice("Could not end the existing Admin session. Retry sign out.",true);}
  };
  if ($("btnResetPassword")) $("btnResetPassword").onclick=()=>resetPassword($("adminEmail").value.trim());
  if(form) {
    $("btnAdminLogin").disabled=true;
    $("btnResetPassword").disabled=true;
    form.addEventListener("submit",async e=>{
      e.preventDefault();await ready;
      const button=$("btnAdminLogin");button.disabled=true;
      try {
        if(!auth) throw new Error("Unavailable");
        await auth.setPersistence(window.firebase.auth.Auth.Persistence.SESSION);
        const cred=await auth.signInWithEmailAndPassword($("adminEmail").value.trim(),$("adminPassword").value);
        if(!await allowed(cred.user)) {await auth.signOut();notice("This account is not authorized for Admin access.",true);return;}
        session=Object.freeze({role:"admin",email:cred.user.email||"",uid:cred.user.uid});
        window.location.href="dashboard.html";
      } catch (_) {
        session=guest;try{if(auth?.currentUser)await auth.signOut();}catch(_){}
        notice("Sign in failed. Check your credentials, Admin authorization and connection.",true);
      } finally {$("adminPassword").value="";button.disabled=!auth;}
    });
  }
})();
