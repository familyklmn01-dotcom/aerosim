(async function () {
  if (window.AeroAuth.ready) await window.AeroAuth.ready;
  const session = window.AeroAuth.requireAuth();
  if (!session) return;

  const isAdmin = session.role === "admin";

  const roleBadge = document.getElementById("userRoleBadge");
  const emailDisplay = document.getElementById("userEmailDisplay");
  const instructionText = document.getElementById("roleInstructionText");
  const durationBadge = document.getElementById("scn01DurationBadge");
  const btnLaunch = document.getElementById("btnLaunchScn01");

  if (isAdmin) {
    const reset = document.getElementById("btnAccountReset");
    reset.classList.remove("hidden");
    reset.onclick = () => window.AeroAuth.resetPassword(session.email);
    roleBadge.textContent = "ADMIN // COMMAND";
    roleBadge.classList.add("admin");
    emailDisplay.textContent = session.email;
    instructionText.textContent =
      "Admin access: schedule and play the full simulation without a watermark.";
    durationBadge.textContent = "FULL ACCESS • NO WATERMARK";
    btnLaunch.textContent = "Open Simulation →";
  } else {
    roleBadge.textContent = "GUEST // PREVIEW";
    emailDisplay.textContent = "Limited Access";
    instructionText.textContent =
      "Guest access: watch a watermarked 25-second preview.";
    durationBadge.textContent = "TEASER PREVIEW • WATERMARKED";
    btnLaunch.textContent = "Watch Preview →";
  }

  function updateClock() {
    const now = new Date();
    document.getElementById("liveSystemClock").textContent = now.toLocaleTimeString("en-GB", {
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
