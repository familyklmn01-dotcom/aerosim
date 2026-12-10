/* Continuous training audio; approved R05 stems are used if final stems are absent. */
(() => {
  "use strict";
  class AudioMixer {
    constructor(tracks, onError) {
      this.onError = onError; this.musicEnabled = true; this.voiceEnabled = true;
      this.active = false; this.review = false; this.voiceMode = "auto"; this.browser = window.AeroBrowserVoice ? new window.AeroBrowserVoice(message => this.voiceNotice?.(message)) : null; this.epoch = 0; this.available = new Set();
      this.tracks = tracks.map(t => ({...t, el: new Audio(), wanted:false, pending:false, token:0}));
      this.voice = {el:new Audio(), wanted:false, pending:false, src:null, token:0};
      this.all = [...this.tracks,this.voice];
      for (const t of this.all) {
        t.el.preload = "metadata";
        t.el.addEventListener("error", () => { if (t.wanted) this.onError(`Audio unavailable: ${t.selectedSrc || t.src}`); });
      }
    }
    configure(available) { this.available = available; this.setReviewMode(false); }
    select(production, review) {
      return production && this.available.has(production) ? production : review && this.available.has(review) ? review : null;
    }
    useBrowser(shot) { return !!(this.browser && shot.voice && (this.voiceMode === "browser" || (this.voiceMode === "auto" && !this.available.has(shot.voice)))); }
    voiceFor(shot) { if(this.useBrowser(shot))return null; return this.select(shot.voice,null); }
    setVoiceMode(mode) { this.voiceMode=mode; this.browser?.stop(); this.resetElement(this.voice); this.voice.src=null;this.voice.el.removeAttribute("src");this.voice.el.load(); }
    resetElement(t) {
      t.token++; t.wanted=false; t.pending=false; t.el.pause(); t.el.playbackRate=1;
    }
    setReviewMode(review) {
      this.browser?.stop(); this.review=!!review;
      for (const t of this.tracks) {
        const selected=this.select(t.src,t.reviewSrc);
        if(t.selectedSrc===selected)continue;
        this.resetElement(t); t.selectedSrc=selected;
        if(selected)t.el.src=selected;else{t.el.removeAttribute("src");t.el.load();}
      }
      const v=this.voice;this.resetElement(v);v.src=null;v.el.removeAttribute("src");v.el.load();
    }
    stop() { this.browser?.stop(); this.active=false;this.epoch++;for(const t of this.all)this.resetElement(t); }
    start() { this.active=true; }
    syncElement(t, offset, wanted, volume, force) {
      const el=t.el, entering=wanted&&!t.wanted;t.wanted=wanted;
      el.volume=Math.max(0,Math.min(1,volume));
      if(!wanted){if(!el.paused)el.pause();el.playbackRate=1;return;}
      if(Number.isFinite(el.duration)&&offset>=el.duration){el.pause();return;}
      const delta=offset-el.currentTime;
      if(el.readyState>=1){
        if(force||entering||Math.abs(delta)>1.25){try{el.currentTime=Math.max(0,offset);}catch(_){}el.playbackRate=1;}
        // Small clock drift is corrected gently, not with a discontinuous seek at every cut.
        else el.playbackRate=Math.abs(delta)>.15?Math.max(.97,Math.min(1.03,1+delta*.08)):1;
      }
      if(el.paused&&!t.pending){
        const epoch=this.epoch,token=++t.token;t.pending=true;
        el.play().then(()=>{
          if(epoch!==this.epoch||token!==t.token){if(!t.wanted)el.pause();return;}
          t.pending=false;if(!t.wanted)el.pause();
        }).catch(err=>{
          if(epoch!==this.epoch||token!==t.token)return;
          t.pending=false;if(t.wanted&&err.name!=="AbortError")this.onError(`Audio playback blocked: ${t.selectedSrc||t.src}. Press Resume to retry.`);
        });
      }
    }
    // A scene boundary must not cancel an utterance that is still speaking.
    dialogueInProgress(shot) {
      if (!this.active || !this.voiceEnabled || !shot?.voice) return false;
      if (this.useBrowser(shot)) return this.browser?.key===shot.id && this.browser.running;
      const v=this.voice.el;
      return !!this.voice.src && this.voice.src===this.voiceFor(shot) && !v.ended && !v.paused && Number.isFinite(v.duration) && v.currentTime < v.duration-.04;
    }
    suspendTracks() { for(const t of this.tracks) this.resetElement(t); }
    sync(sec,shot,force=false) {
      if(!this.active)return;
      const v=this.voice,src=this.voiceFor(shot),changed=src!==v.src;
      if(changed){this.resetElement(v);v.src=src;if(src)v.el.src=src;else{v.el.removeAttribute("src");v.el.load();}}
      const offset=sec-shot.start;
      const browserMode=this.useBrowser(shot);
      const recordedActive=!browserMode&&!!src&&this.voiceEnabled&&(!Number.isFinite(v.el.duration)||offset<v.el.duration);
      this.syncElement(v,offset,recordedActive,.88,force||changed);
      const browserActive=this.browser?.sync(sec,shot,browserMode&&this.voiceEnabled) || false;
      const voiceActive=recordedActive||browserActive;
      for(const t of this.tracks){
        const duck=voiceActive?(t.id==="music"?.42:t.id==="effects"?.83:t.id==="human"?.61:.70):1;
        const base=t.selectedSrc===t.reviewSrc?(t.reviewGain??t.gain):t.gain;
        const target=base*duck;const gain=force?target:t.el.volume+(target-t.el.volume)*.10;
        this.syncElement(t,sec,this.musicEnabled&&!!t.selectedSrc,gain,force);
      }
    }
  }
  window.AeroAudioMixer=AudioMixer;
})();
