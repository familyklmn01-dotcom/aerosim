(function () {
  const SESSION_KEY = "aerosim_user_session";

  function saveSession(role, email) {
    sessionStorage.setItem(
      SESSION_KEY,
      JSON.stringify({ role: role, email: email, loginAt: Date.now() })
    );
  }

  function getSession() {
    const raw = sessionStorage.getItem(SESSION_KEY);
    return raw ? JSON.parse(raw) : null;
  }

  function clearSession() {
    sessionStorage.removeItem(SESSION_KEY);
  }

  window.AeroAuth = {
    getSession,
    requireAuth: function () {
      const session = getSession();
      if (!session) {
        window.location.href = "index.html";
        return null;
      }
      return session;
    },
    logout: async function () {
      if (typeof isFirebaseConfigured !== "undefined" && isFirebaseConfigured && firebase.auth().currentUser) {
        await firebase.auth().signOut();
      }
      clearSession();
      window.location.href = "index.html";
    }
  };

  const btnGuest = document.getElementById("btnGuestLogin");
  const adminForm = document.getElementById("adminLoginForm");
  const loginError = document.getElementById("loginError");
  const authModeHint = document.getElementById("authModeHint");

  if (authModeHint && typeof isFirebaseConfigured !== "undefined") {
    authModeHint.textContent = isFirebaseConfigured
      ? "Terhubung ke Firebase Authentication"
      : "Mode Uji Lokal Aktif (Default: admin@aerosim.id / admin123)";
  }

  if (btnGuest) {
    btnGuest.addEventListener("click", function () {
      saveSession("guest", "guest@observer");
      window.location.href = "dashboard.html";
    });
  }

  if (adminForm) {
    adminForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      loginError.classList.add("hidden");

      const email = document.getElementById("adminEmail").value.trim();
      const password = document.getElementById("adminPassword").value;

      try {
        if (typeof isFirebaseConfigured !== "undefined" && isFirebaseConfigured) {
          const cred = await firebase.auth().signInWithEmailAndPassword(email, password);
          saveSession("admin", cred.user.email);
          window.location.href = "dashboard.html";
        } else {
          if (email === LOCAL_DEV_ADMIN.email && password === LOCAL_DEV_ADMIN.password) {
            saveSession("admin", email);
            window.location.href = "dashboard.html";
          } else {
            throw new Error("Email atau kata sandi Admin salah.");
          }
        }
      } catch (err) {
        loginError.textContent = err.message || "Gagal melakukan autentikasi Admin.";
        loginError.classList.remove("hidden");
      }
    });
  }
})();
