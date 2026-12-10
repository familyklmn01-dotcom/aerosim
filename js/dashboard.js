(function () {
  const session = window.AeroAuth.requireAuth();
  if (!session) return;

  const isAdmin = session.role === "admin";

  const roleBadge = document.getElementById("userRoleBadge");
  const emailDisplay = document.getElementById("userEmailDisplay");
  const instructionText = document.getElementById("roleInstructionText");
  const durationBadge = document.getElementById("scn01DurationBadge");
  const btnLaunch = document.getElementById("btnLaunchScn01");

  if (isAdmin) {
    roleBadge.textContent = "ADMIN // COMMAND";
    roleBadge.classList.add("admin");
    emailDisplay.textContent = session.email;
    instructionText.textContent =
      "Mode Admin Aktif: Anda dapat mengatur jadwal tayang otomatis dan memutar video penuh tanpa watermark.";
    durationBadge.textContent = "FULL ACCESS • NO WATERMARK";
    btnLaunch.textContent = "Buka Panel Kontrol & Putar Full →";
  } else {
    roleBadge.textContent = "GUEST // PREVIEW";
    emailDisplay.textContent = "Akses Terbatas";
    instructionText.textContent =
      "Mode Guest Aktif: Anda dapat menonton cuplikan pratinjau (teaser) skenario dengan watermark.";
    durationBadge.textContent = "TEASER PREVIEW • WATERMARKED";
    btnLaunch.textContent = "Lihat Cuplikan Pratinjau →";
  }

  function updateClock() {
    const now = new Date();
    document.getElementById("liveSystemClock").textContent = now.toLocaleTimeString("id-ID", {
      hour12: false
    });
  }
  updateClock();
  setInterval(updateClock, 1000);

  document.getElementById("btnLogout").addEventListener("click", window.AeroAuth.logout);

  btnLaunch.addEventListener("click", function () {
    window.location.href = "player.html?scenario=scn-01";
  });
})();
