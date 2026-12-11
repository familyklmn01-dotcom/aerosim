/* Single master timeline: all visuals, effects, dialogue and controls derive from elapsed seconds. */
(async () => {
  "use strict";
  if (window.AeroAuth.ready) await window.AeroAuth.ready;
  const session = window.AeroAuth.requireAuth();
  if (!session) return;
  const admin = session.role === "admin";
  const member = admin || session.role === "user";
  const {duration, teaser, shots, tracks} = window.AeroTimeline;
  const limit = member ? duration : teaser;
  const $ = id => document.getElementById(id);
  const hide = (id, value = true) => $(id).classList.toggle("hidden", value);
  const text = (id, value) => { $(id).textContent = value; };
  const wrapper = $("cinemaWrapper"), seek = $("simSeek"), image = $("sceneImageLayer"), video = $("sceneVideoLayer"), fg = $("foregroundLayer");
  const canvas = $("fxOverlayCanvas"), ctx = canvas.getContext("2d");
  const available = new Set();
  const missing = new Set();
  const probeFailures = new Map();
  let previewSummary = "";
  let checked = false, ready = false, technical = false, state = "standby", elapsed = 0, origin = 0, frame = 0;
  let scrubbing = false, resumeAfterScrub = false, dialogueHold = null, mediaReady = false;
  let fullscreenTimer = 0, fullscreenState = "";
  seek.max = String(limit);
  let active = null, schedule = null, mode = "minutes", videoPending = false, videoEpoch = 0;
  const mixer = new window.AeroAudioMixer(tracks, message => {
    if(member) fault(message);
    else { mixer.musicEnabled=false; mixer.voiceEnabled=false; $("chkBacksound").checked=false; $("chkVoiceSynth").checked=false; text("assetStatus","Preview audio unavailable; subtitles remain available."); }
  });
  // Approved training renderer; Guest is limited to the same 25-second teaser.
  const flight = member && window.AeroFlight ? new window.AeroFlight() : null;
  const trackerScene = s => !!window.AeroFlightTracker && s.id===4;
  const flightScene = s => trackerScene(s) || (member && flight && flight.supports(s.id));
  const startButtons = [$("btnArmAndPlayNow"), $("btnArmStandbyOnly"), $("btnSetSchedule"), $("btnReplayTeaser")];
  const chapters = [...document.querySelectorAll(".chapter-btn")];
  const setStartEnabled = enabled => [...startButtons, ...chapters].forEach(b => b.disabled = !enabled);
  setStartEnabled(false);
  if (member) {
    text("playerRoleBadge", admin ? "ADMIN · FULL CONTROL" : "USER · FULL PLAYBACK"); if(admin) $("playerRoleBadge").classList.add("admin");
    hide("adminControlPanel", false); hide("btnArmStandbyOnly", false);
  } else {
    text("playerRoleBadge", "GUEST · 25S TEASER"); document.querySelector(".player-layout").classList.add("guest-full-width");
    text("standbySubtext", "Watch the first 25 seconds of EX 2026 with a preview watermark.");
    text("btnArmAndPlayNow", "▶ Play Preview");
  }
  const mediaFor = s => !available.has(s.media) && s.reviewMedia && available.has(s.reviewMedia) ? s.reviewMedia : s.media;
  const shotAt = sec => shots.find(s => sec >= s.start && sec < s.end) || shots.at(-1);
  const mmss = sec => `${String(Math.floor(sec/60)).padStart(2,"0")}:${String(Math.floor(sec%60)).padStart(2,"0")}`;
  const clamp = (x,a,b) => Math.min(b, Math.max(a,x));
  function showFullscreenControls() {
    clearTimeout(fullscreenTimer); fullscreenTimer=0;
    wrapper.classList.remove("fullscreen-controls-hidden");
    if (document.fullscreenElement!==wrapper || !["playing","paused"].includes(state)) return;
    fullscreenTimer=setTimeout(()=>{
      // Never hide a slider under the pointer during a drag or a keyboard-focused control.
      const footer=$("playerFooterBar");
      if(scrubbing || footer.matches?.(":hover") || footer.querySelector?.(":focus-visible")) return;
      wrapper.classList.add("fullscreen-controls-hidden");
    },3000);
  }
  function updateControls() {
    if (fullscreenState!==state) { fullscreenState=state; showFullscreenControls(); }
    $("btnTogglePlayPause").disabled = !["playing","paused"].includes(state);
    $("btnStopReset").disabled = state === "standby";
    text("btnTogglePlayPause", state === "playing" ? "Pause" : "Resume");
    text("hudElapsed", `${mmss(elapsed)} / ${mmss(limit)}`);
    seek.disabled = !["playing","paused","ended"].includes(state);
    seek.value = String(elapsed);
    seek.style.setProperty("--played", `${elapsed/limit*100}%`);
    seek.setAttribute("aria-valuetext", `${mmss(elapsed)} of ${mmss(limit)}`);
    hide("previewMediaStatus", !(member && technical));
    text("previewMediaStatus", previewSummary);
    text("currentShot", state === "standby" ? "Standby" : state === "ended" ? "Complete" : active ? `Scene ${String(active.id).padStart(2,"0")} · ${state === "paused" ? "Paused" : dialogueHold ? "Completing dialogue" : "Cinema"}` : "Complete");
  }
  // Media elements can load local files and some HTTP sources that fetch() cannot.
  // Do not let a CORS/network failure in the inventory block decodable media.
  function probeNative(src, kind) {
    return new Promise(resolve => {
      const el = document.createElement(kind === "image" ? "img" : kind);
      const event = kind === "image" ? "load" : "loadedmetadata";
      let done = false;
      const finish = (ok, reason) => {
        if (done) return;
        done = true; clearTimeout(timer);
        el.removeEventListener(event, onLoad); el.removeEventListener("error", onError);
        if (kind !== "image") { el.pause(); el.removeAttribute("src"); el.load(); }
        else el.removeAttribute("src");
        if (ok) probeFailures.delete(src);
        else probeFailures.set(src, `${probeFailures.get(src) || "Media check"}; ${reason}`);
        resolve(ok);
      };
      const onLoad = () => finish(kind === "image" ? el.naturalWidth > 0 : Number.isFinite(el.duration) && el.duration > 0, "Native media metadata invalid");
      const onError = () => finish(false, `Native ${kind} load failed${el.error ? ` (code ${el.error.code})` : ""}`);
      const timer = setTimeout(() => finish(false, `Native ${kind} load timed out`), 8000);
      el.addEventListener(event, onLoad); el.addEventListener("error", onError);
      if (kind !== "image") { el.preload = "metadata"; el.muted = true; }
      el.src = src;
    });
  }
  async function probe(src, kind) {
    if (window.location?.protocol === "file:") return probeNative(src, kind);
    let networkFailure = false;
    async function attempt(method) {
      const ac = new AbortController(); const timer = setTimeout(() => ac.abort(), 8000);
      try {
        const res = await fetch(src, {method, cache:"no-store", signal:ac.signal, ...(method === "GET" ? {headers:{Range:"bytes=0-63"}} : {})});
        const type = (res.headers.get("content-type") || "").toLowerCase();
        const valid = res.ok && (type.startsWith(kind + "/") || type.includes("octet-stream")) && res.headers.get("content-length") !== "0";
        if (!valid) probeFailures.set(src, `${method}: HTTP ${res.status ?? "unknown"}, ${type || "no content type"}`);
        if (method === "GET" && res.body) res.body.cancel().catch(()=>{});
        return valid;
      } catch (e) { networkFailure = true; probeFailures.set(src, `${method}: ${e.name || "request failed"}`); return false; }
      finally { clearTimeout(timer); }
    }
    const ok = await attempt("HEAD") || await attempt("GET");
    if (ok) { probeFailures.delete(src); return true; }
    // An HTTP response with missing/wrong media is still a failure; a transport
    // error is not proof of absence. Ask the native decoder in that case.
    return networkFailure ? probeNative(src, kind) : false;
  }
  async function inspectMedia() {
    const list = new Map();
    for (const s of shots.filter(s => s.start < limit)) {
      list.set(s.media, {kind:s.type === "video" ? "video" : "image", required:true});
      if (s.reviewMedia) list.set(s.reviewMedia,{kind:"video",required:false});
      if (s.foreground) list.set(s.foreground,{kind:"image",required:false});
      if (s.voice) list.set(s.voice,{kind:"audio",required:true});
      if (member && s.reviewVoice) list.set(s.reviewVoice,{kind:"audio",required:false});
    }
    for (const t of tracks) {
      list.set(t.src, {kind:"audio",required:true});
      if (t.reviewSrc) list.set(t.reviewSrc,{kind:"audio",required:false});
    }
    const queue = [...list];
    async function worker() { while (queue.length) {
      const [src, item] = queue.shift();
      if (await probe(src,item.kind)) available.add(src); else if (item.required) missing.add(src);
    }}
    await Promise.all(Array.from({length:6},worker));
    if (flight) await flight.loading;
    const visibleShots = shots.filter(s=>s.start<limit);
    const visualCount = visibleShots.filter(s=>flightScene(s)?(trackerScene(s)||flight.ready):available.has(mediaFor(s))).length;
    const stemCount = tracks.filter(t=>available.has(t.src)||(t.reviewSrc&&available.has(t.reviewSrc))).length;
    const voiceShots=visibleShots.filter(s=>s.voice);
    const voiceCount=voiceShots.filter(s=>available.has(s.voice)).length;
    previewSummary = `Media: ${visualCount}/${visibleShots.length} visuals · ${stemCount}/${tracks.length} sound tracks · ${voiceCount}/${voiceShots.length} recorded dialogue files.`;
    mediaReady = visualCount===visibleShots.length && (!member || stemCount===tracks.length);
    checked = true; mixer.configure(available);
    refreshReadiness();
    $("assetStatus").title = [...probeFailures].map(([path,reason])=>`${path}: ${reason}`).join("\n");
  }
  function refreshReadiness() {
    if (!checked) return;
    const voiceShots=shots.filter(s=>s.start<limit && s.voice);
    const voiceReady=voiceShots.every(s=>mixer.useBrowser(s)?!!mixer.browser.pick(s.role):!!mixer.voiceFor(s));
    ready=mediaReady && (!member || voiceReady);
    setStartEnabled(ready);
    hide("btnTechnicalPreview",true);
    if(!member){text("assetStatus",!mediaReady?"Preview visuals unavailable. Check deployment assets.":!voiceReady?"Preview ready. English voice unavailable; subtitles remain available.":"Preview ready.");return;}
    text("assetStatus",!mediaReady?"Required visual or sound media unavailable. Check deployment assets.":!voiceReady?"English voice unavailable. Enable an English voice on this device or provide recorded English dialogue.":"Simulation ready. Keep the tab active and test sound before the exercise.");
  }
  mixer.browser?.engine?.addEventListener?.("voiceschanged",refreshReadiness);
  function halt() { dialogueHold=null; cancelAnimationFrame(frame); frame = 0; mixer.stop(); videoEpoch++; videoPending = false; video.pause(); }
  function fault(message) {
    if (state !== "playing") return;
    elapsed = clamp((performance.now()-origin)/1000,0,limit);
    halt(); state = "paused"; updateControls(); text("currentShot", message);
  }
  // Shared pre-roll, independent of scenario duration and media offsets.
  function showScheduledCountdown(seconds) {
    const showing=seconds!==null;
    hide("scheduledCountdown",!showing);
    wrapper.classList.toggle("scheduled-countdown-active",showing);
    if(showing) text("scheduledCountdownNumber",String(seconds).padStart(2,"0"));
  }
  function clearSchedule(label="Manual Playback") {
    schedule = null; showScheduledCountdown(null); hide("countdownDisplay"); hide("btnCancelSchedule"); text("scheduleStatusText", label);
  }
  function reset() {
    halt(); scrubbing = false; resumeAfterScrub = false; clearSchedule(); state = "standby"; elapsed = 0; technical = false; active = null; if(checked) { mixer.setReviewMode(false); setStartEnabled(ready); }
    video.removeAttribute("src"); video.load(); image.removeAttribute("src"); fg.removeAttribute("src");
    ["sceneImageLayer","sceneVideoLayer","foregroundLayer","missingMedia","filmCaption","guestEndOverlay","guestWatermarkLayer"].forEach(id => hide(id));
    ctx.clearRect(0,0,canvas.width,canvas.height);
    text("standbyHeadline","Ready to Start"); text("standbyStatusLabel","SYSTEM STANDBY // EX 2026"); hide("standbyOverlay",false); updateControls();
  }
  function showMissing(s) {
    hide("sceneImageLayer"); hide("sceneVideoLayer"); hide("foregroundLayer");
    text("missingTitle",s.shot); text("missingPath",`${mediaFor(s)} — ${probeFailures.get(mediaFor(s)) || "Media unavailable or could not be decoded."}`); hide("missingMedia",false);
  }
  function setScene(s) {
    // The common opening spans two editorial cues but uses one continuous media element.
    const continuous = active && active.type==="video" && s.type==="video" && !flightScene(active) && !flightScene(s) && mediaFor(active)===mediaFor(s) && video.getAttribute("src")===mediaFor(s);
    active = s;
    if(continuous){updateControls();return true;}
    videoEpoch++; videoPending = false; video.pause();
    video.removeAttribute("src"); video.load(); image.removeAttribute("src"); fg.removeAttribute("src");
    for (const id of ["sceneImageLayer","sceneVideoLayer","foregroundLayer","missingMedia"]) hide(id);
    if (flightScene(s)) {
      if (!trackerScene(s) && !flight.ready) { text("missingTitle",s.shot); text("missingPath",`Flight reconstruction unavailable: ${flight.error || "renderer not ready"}`); hide("missingMedia",false); }
      updateControls(); return;
    }
    const source=mediaFor(s);
    if (!available.has(source)) { showMissing(s); return; }
    if (s.type === "video") { video.src = source; video.load(); hide("sceneVideoLayer",false); }
    else { image.src = source; hide("sceneImageLayer",false); }
    if (s.foreground && available.has(s.foreground)) { fg.src = s.foreground; hide("foregroundLayer",false); }
    updateControls();
  }
  image.addEventListener("error", () => { if (active && image.getAttribute("src") === mediaFor(active)) { showMissing(active); if (!technical) fault("Picture decode failed. Check production media."); } });
  video.addEventListener("error", () => { if (active && video.getAttribute("src") === mediaFor(active)) { showMissing(active); if (!technical) fault("Video decode failed. Check production media."); } });
  fg.addEventListener("error", () => hide("foregroundLayer"));
  video.addEventListener("loadedmetadata", () => {
    if (active && active.type === "video" && video.getAttribute("src") === mediaFor(active) && state !== "standby") {
      syncVideo(active, Math.max(0, Math.min(elapsed, limit-.001)-active.start), true);
    }
  });
  function syncVideo(s, offset, force) {
    if (flightScene(s) || s.type !== "video" || !available.has(mediaFor(s)) || !video.getAttribute("src")) return;
    if(mediaFor(s)===s.media)offset+=s.mediaOffset||0;
    if (video.readyState >= 1 && Number.isFinite(video.duration)) {
      const target = Math.min(offset, Math.max(0,video.duration-.04));
      if (force || Math.abs(video.currentTime-target) > .22) { try { video.currentTime = target; } catch (_) {} }
      if (offset >= video.duration) { video.pause(); return; }
    }
    if (state === "playing" && video.paused && !videoPending) {
      const epoch=videoEpoch; videoPending=true;
      video.play().then(() => { if (epoch !== videoEpoch) { if (state !== "playing") video.pause(); return; } videoPending=false; }).catch(e => { if (epoch !== videoEpoch) return; videoPending=false; if (e.name !== "AbortError") fault("Video playback blocked. Press Resume to retry."); });
    }
  }
  // Seeded effects are deterministic at every seek; foreground plates keep cockpit framing stable.
  const rand = n => {const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x);};
  function paintFX(s, sec, p) {
    const w=canvas.width,h=canvas.height; ctx.clearRect(0,0,w,h);
    if (!available.has(mediaFor(s)) || s.effect === "none") return;
    const aftermath=s.effect === "aftermath";
    ctx.lineCap="round";
    const rainCount=s.id===13 ? 245 : s.id===11 || s.id===12 ? 170 : 190;
    for (let i=0;i<rainCount;i++) {
      const depth=.35+rand(i+500)*.65, speed=330+depth*780;
      const x=((rand(i)*w-sec*speed*.20)%w+w)%w, y=(rand(i+300)*h+sec*speed)%h;
      ctx.strokeStyle=`rgba(205,220,235,${.075+depth*.22})`; ctx.lineWidth=.65+depth*1.25;
      ctx.beginPath(); ctx.moveTo(x,y); ctx.lineTo(x-13*depth,y+37*depth); ctx.stroke();
    }
    // Single soft light bloom, no rapid full-screen strobing.
    if (!aftermath) {
      const local=sec-s.start, pulse=Math.max(...[2.4,7.9,12.4].map(v=>Math.max(0,1-Math.abs(local-v)/.35)))*.25;
      if(pulse>0){const g=ctx.createRadialGradient(w*.72,h*.08,0,w*.72,h*.08,w*.78);g.addColorStop(0,`rgba(205,224,255,${pulse})`);g.addColorStop(1,"rgba(205,224,255,0)");ctx.fillStyle=g;ctx.fillRect(0,0,w,h);}
    }
    if (s.id===12 || s.id===13) {
      // Slow, localized emergency-light reflections. No full-screen strobe.
      for (const [x,rgb,phase] of [[.78,"178,52,45",0],[.92,"57,112,193",Math.PI]]) {
        const glow=ctx.createRadialGradient(w*x,h*.62,0,w*x,h*.62,w*.22);
        const strength=.055+.11*(.5+.5*Math.sin(sec*2.1+phase));
        glow.addColorStop(0,`rgba(${rgb},${strength})`);glow.addColorStop(1,`rgba(${rgb},0)`);ctx.fillStyle=glow;ctx.fillRect(0,0,w,h);
      }
    } else if (s.id===11) {
      const g=ctx.createRadialGradient(w*.78,h*.65,0,w*.78,h*.65,w*.5);
      g.addColorStop(0,`rgba(185,105,80,${.07+.035*Math.sin(sec*2.5)})`);g.addColorStop(1,"rgba(185,105,80,0)");ctx.fillStyle=g;ctx.fillRect(0,0,w,h);
    }
  }
  function render(sec, force=false) {
    const s=shotAt(sec), changed=active!==s;
    const continuous=changed&&setScene(s);
    const offset=sec-s.start, p=clamp(offset/(s.end-s.start),0,1), smooth=p*p*(3-2*p);
    if(!flightScene(s) && s.type === "picture") {
      const x=(smooth-.5)*1.4, y=(smooth-.5)*.6;
      image.style.transform=[3,15].includes(s.id) ? "none" : `translate(${x}%,${y}%) scale(${1.035+smooth*.025})`;
      fg.style.transform=`translate(${-x*.32}%,${-y*.32}%) scale(1.025)`;
      image.style.filter=s.id===11 ? `blur(${4.5*smooth}px)` : s.id===12 ? `blur(${4.5*(1-smooth)}px)` : "none";
      image.style.opacity=[3,15].includes(s.id) ? String(clamp(p/.13,0,1)) : "1";
    }
    if (flightScene(s)) {
      if (!(trackerScene(s) ? window.AeroFlightTracker.paint(ctx,offset) : flight.paint(ctx,s.id,offset,sec,force||changed))) ctx.clearRect(0,0,canvas.width,canvas.height);
    } else { syncVideo(s,offset,force||(changed&&!continuous)); paintFX(s,sec,p); }
    mixer.sync(sec,s,force);
    const v=mixer.voice.el, speaking=mixer.useBrowser(s)&&!!mixer.browser.pick(s.role)&&mixer.voiceEnabled&&state==="playing";
    const captionEnd=(mixer.voice.src===mixer.voiceFor(s)&&!!mixer.voice.src&&Number.isFinite(v.duration))?v.duration:Math.min(s.end-s.start,Math.max(2,(s.speechText||s.text).split(/\s+/).length/2.15));
    const subtitle=!!s.voice && $("chkSubtitles").checked && (speaking?mixer.browser.running:offset<captionEnd);
    text("filmCaption", subtitle?s.text:""); hide("filmCaption",!subtitle);
    updateControls();
  }
  function tick(now) {
    if(state!=="playing")return;
    const nextElapsed=clamp((now-origin)/1000,0,limit);
    // Preserve context and subtitles if a slow device voice overruns a scene. The
    // nominal film clock and backing stems hold; resume at the exact next frame.
    if(active && nextElapsed>=active.end && member && mixer.dialogueInProgress(active)) {
      if(!dialogueHold){dialogueHold={since:now,boundary:active.end};elapsed=active.end-.001;video.pause();mixer.suspendTracks();text("filmCaption",$("chkSubtitles").checked?active.text:"");hide("filmCaption",!$("chkSubtitles").checked);}
      origin=now-elapsed*1000;updateControls();
      if(now-dialogueHold.since>30000){fault("Dialogue stalled. Press Resume or select another English voice.");return;}
      frame=requestAnimationFrame(tick);return;
    }
    if(dialogueHold){elapsed=dialogueHold.boundary;dialogueHold=null;origin=now-elapsed*1000;}else elapsed=nextElapsed;
    if(elapsed>=limit) {
      halt(); state="ended"; updateControls();
      if(!member){hide("guestEndOverlay",false);hide("guestWatermarkLayer");}
      else {text("standbyHeadline","Simulation Complete");text("standbyStatusLabel","PLAYBACK COMPLETE");hide("standbyOverlay",false);}
      return;
    }
    render(elapsed); if(state==="playing") frame=requestAnimationFrame(tick);
  }
  function start(sec=0, qa=false, scheduled=false) {
    if(!checked||!ready)return;
    halt(); scrubbing = false; resumeAfterScrub = false; clearSchedule(scheduled?"Scheduled playback started":"Manual Playback");
    technical=false; mixer.setReviewMode(false); elapsed=clamp(sec,0,limit-.001); active=null; state="playing";
    hide("standbyOverlay");hide("guestEndOverlay");hide("guestWatermarkLayer",member);
    origin=performance.now()-elapsed*1000; mixer.start(); render(elapsed,true);
    if(state==="playing")frame=requestAnimationFrame(tick);
  }
  function toggle() {
    if(scrubbing)return;
    if(state==="playing") {elapsed=clamp((performance.now()-origin)/1000,0,limit);halt();state="paused";updateControls();}
    else if(state==="paused") {if(elapsed>=limit){start(0,technical);return;}origin=performance.now()-elapsed*1000;state="playing";mixer.start();render(elapsed,true);if(state==="playing")frame=requestAnimationFrame(tick);}
  }
  // Scrub from the same timeline as playback. No RAF or audio plays during a drag.
  function beginScrub() {
    if (seek.disabled || scrubbing) return;
    scrubbing = true; resumeAfterScrub = state === "playing";
    halt(); state = "paused";
    hide("standbyOverlay"); hide("guestEndOverlay"); hide("guestWatermarkLayer",member);
    updateControls();
  }
  function scrubTo(value) {
    if (seek.disabled || !Number.isFinite(Number(value))) return;
    const wasScrubbing = scrubbing;
    if (!wasScrubbing) beginScrub();
    elapsed = clamp(Number(value),0,limit);
    // At the exact endpoint, show the last permitted frame (never the next guest scene).
    render(Math.min(elapsed,limit-.001),true);
    if (!wasScrubbing) endScrub();
  }
  function endScrub(allowResume=true) {
    if (!scrubbing) return;
    scrubbing = false;
    const resume = resumeAfterScrub && allowResume; resumeAfterScrub = false;
    if (resume && elapsed < limit) toggle(); else updateControls();
  }
  seek.addEventListener("pointerdown",beginScrub);
  seek.addEventListener("input",e=>scrubTo(e.target.value));
  seek.addEventListener("change",()=>endScrub());
  window.addEventListener("pointerup",()=>endScrub());
  window.addEventListener("pointercancel",()=>endScrub());
  window.addEventListener("blur",()=>endScrub(false));
  seek.addEventListener("blur",()=>endScrub());
  $("btnArmAndPlayNow").onclick=()=>start(); $("btnTechnicalPreview").onclick=()=>start(0,true);
  $("btnReplayTeaser").onclick=()=>start(); $("btnTogglePlayPause").onclick=toggle; $("btnStopReset").onclick=reset;
  const fullscreenFooter=$("playerFooterBar");
  function measureFullscreenFooter() {
    if(document.fullscreenElement===wrapper) wrapper.style.setProperty("--fullscreen-footer-height",`${fullscreenFooter.offsetHeight}px`);
  }
  if(typeof ResizeObserver!=="undefined")new ResizeObserver(measureFullscreenFooter).observe(fullscreenFooter);
  for(const event of ["pointermove","pointerdown","focusin","keydown"])wrapper.addEventListener(event,showFullscreenControls);
  fullscreenFooter.addEventListener("pointerleave",showFullscreenControls);
  fullscreenFooter.addEventListener("focusout",showFullscreenControls);
  document.addEventListener("fullscreenchange",()=>{
    const full=document.fullscreenElement===wrapper;
    text("btnFullscreen",full?"Exit Fullscreen":"⛶ Fullscreen");
    measureFullscreenFooter();showFullscreenControls();
  });
  $("btnFullscreen").onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await wrapper.requestFullscreen();}catch(e){text("currentShot","Fullscreen unavailable in this browser.");}};
  document.addEventListener("keydown",e=>{if(document.fullscreenElement===wrapper&&e.code==="Space"&&!e.repeat&&!/^(INPUT|BUTTON|A|SELECT|TEXTAREA)$/.test(e.target?.tagName||"")){e.preventDefault();toggle();}});
  $("chkBacksound").onchange=e=>{mixer.musicEnabled=e.target.checked;if(state==="playing"&&!dialogueHold)mixer.sync(elapsed,shotAt(elapsed),false);};
  $("chkVoiceSynth").onchange=e=>{mixer.voiceEnabled=e.target.checked;if(!e.target.checked){mixer.browser?.stop();mixer.resetElement(mixer.voice);}if(state==="playing"&&!dialogueHold)mixer.sync(elapsed,shotAt(elapsed),false);};
  $("chkSubtitles").onchange=()=>{if(dialogueHold){text("filmCaption",$("chkSubtitles").checked?active.text:"");hide("filmCaption",!$("chkSubtitles").checked);}else if(active&&state!=="standby")render(elapsed);};
  if(member){
    if(mixer.browser && window.AeroVoiceRoles){
      const modeSelect=$("voiceMode"), voiceBox=$("roleVoices"), roleLabels={narrator:"Narrator",atc:"ATC",copilot:"Copilot",station_ops:"Station Operations",station_mgr:"Station Manager",ecc:"ECC"};
      mixer.voiceNotice=message=>text("voiceStatus",message);
      function refreshVoiceOptions(){
        voiceBox.replaceChildren();
        for(const [role,[lang,gender]] of Object.entries(window.AeroVoiceRoles)){
          const label=document.createElement("label"),select=document.createElement("select");label.textContent=`${roleLabels[role]} · ${lang.toUpperCase()} · ${gender} preferred`;label.htmlFor=`voice-${role}`;select.id=label.htmlFor;
          const list=mixer.browser.voices(role), preferred=mixer.browser.pick(role);const opt=document.createElement("option");opt.value="";opt.textContent=preferred?`Automatic — ${preferred.name}`:"No matching voice installed";select.append(opt);
          for(const v of list){const option=document.createElement("option");option.value=v.voiceURI;option.textContent=v.name;select.append(option);}select.value=list.some(v=>v.voiceURI===mixer.browser.selected[role])?mixer.browser.selected[role]:"";
          select.onchange=()=>{mixer.browser.selected[role]=select.value;mixer.browser.stop();refreshReadiness();if(state==="playing"&&!dialogueHold)mixer.sync(elapsed,shotAt(elapsed));};voiceBox.append(label,select);
        }
        text("voiceStatus",`English voices available: ${mixer.browser.voices("narrator").length}. Live speech follows the scene; seek resumes approximately. No synthetic draft is played.`);
      }
      modeSelect.value=mixer.voiceMode;modeSelect.onchange=()=>{mixer.setVoiceMode(modeSelect.value);refreshReadiness();if(state==="playing"&&!dialogueHold)mixer.sync(elapsed,shotAt(elapsed));};
      const prefRef=session.uid&&window.AeroFirebase?.db?.collection("voicePreferences").doc(session.uid);
      const save=$("btnSaveVoicePreferences");
      if(prefRef && save){
        hide("btnSaveVoicePreferences",false);save.disabled=true;
        try{const snap=await prefRef.get({source:"server"});if(snap.exists){const d=snap.data();if(["auto","browser","recorded"].includes(d.mode))mixer.setVoiceMode(d.mode);for(const role of Object.keys(window.AeroVoiceRoles)){if(typeof d[role]==="string"&&d[role].length<=500)mixer.browser.selected[role]=d[role];}modeSelect.value=mixer.voiceMode;}text("voicePreferenceStatus","Preferences loaded. Voice availability depends on this device.");}catch(_){text("voicePreferenceStatus","Online preferences unavailable. Device defaults are used.");}
        save.disabled=false;save.onclick=async()=>{save.disabled=true;try{const data={mode:mixer.voiceMode,updatedAt:window.firebase.firestore.FieldValue.serverTimestamp()};for(const role of Object.keys(window.AeroVoiceRoles))data[role]=mixer.browser.selected[role]||"";await prefRef.set(data);text("voicePreferenceStatus","Voice preferences saved.");}catch(_){text("voicePreferenceStatus","Could not save preferences. Check your connection and permissions.");}finally{save.disabled=false;}};
      }
      refreshVoiceOptions();mixer.browser.engine?.addEventListener?.("voiceschanged",refreshVoiceOptions);
    }
    document.querySelectorAll(".tab-btn").forEach(btn=>btn.onclick=()=>{mode=btn.dataset.mode;document.querySelectorAll(".tab-btn").forEach(b=>b.classList.toggle("active",b===btn));hide("modeMinutesBox",mode!=="minutes");hide("modeExactBox",mode!=="exact");});
    document.querySelectorAll(".pill-min").forEach(btn=>btn.onclick=()=>{$("inputMinutesDelay").value=btn.dataset.min;});
    $("btnArmStandbyOnly").onclick=()=>{text("standbyStatusLabel",schedule?"SCHEDULED · STANDBY":"READY · SET SCHEDULE");text("assetStatus","Keep this tab active. If the browser blocks scheduled audio, press Resume.");};
    $("btnSetSchedule").onclick=()=>{
      if(!ready)return; let target;
      if(mode==="minutes"){const m=Number($("inputMinutesDelay").value);if(!Number.isFinite(m)||m<=0){text("scheduleStatusText","Enter a positive delay.");return;}target=Date.now()+m*60000;}
      else {const time=$("inputExactTime").value;if(!time){text("scheduleStatusText","Select a start time.");return;}const [h,m,s=0]=time.split(":").map(Number);const d=new Date();d.setHours(h,m,s,0);if(d.getTime()<=Date.now())d.setDate(d.getDate()+1);target=d.getTime();}
      reset(); schedule=target; text("scheduleStatusText",`Scheduled for ${new Date(target).toLocaleString("en-GB")}`);text("standbyStatusLabel","SCHEDULED · STANDBY");text("standbyHeadline","Waiting for Scheduled Playback");hide("btnCancelSchedule",false);clock();
    };
    $("btnCancelSchedule").onclick=$("btnAbortCountdown").onclick=()=>{clearSchedule("Schedule cancelled");text("standbyStatusLabel","SYSTEM STANDBY");text("standbyHeadline","Ready to Start");};
    chapters.forEach(btn=>btn.onclick=()=>start(Number(btn.dataset.seek),!ready&&technical));
  }
  function clock(){
    text("playerLiveClock",new Date().toLocaleTimeString("en-GB"));
    if(schedule===null)return;
    const left=schedule-Date.now();
    if(left<=0){
      if(document.hidden||!ready){clearSchedule("Scheduled start missed: tab inactive or media not ready.");text("standbyStatusLabel","START MISSED");text("standbyHeadline","Start Playback Manually");}
      else start(0,false,true);
      return;
    }
    const n=Math.ceil(left/1000);
    showScheduledCountdown(left<=10000?n:null);
    hide("countdownDisplay",left<=10000);
    text("countdownDisplay",`${String(Math.floor(n/3600)).padStart(2,"0")}:${mmss(n%3600)}`);
  }
  document.addEventListener("visibilitychange",()=>{if(document.hidden){endScrub(false);if(state==="playing")toggle();}});
  window.addEventListener("pagehide",()=>{clearTimeout(fullscreenTimer);halt();});
  clock();setInterval(clock,250);updateControls();inspectMedia();
})();
