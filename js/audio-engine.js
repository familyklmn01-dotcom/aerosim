/* File-backed, timeline-synchronized audio. No oscillator or browser voice fallback. */
(() => {
  "use strict";
  class AudioMixer {
    constructor(tracks, onError) {
      this.onError = onError;
      this.musicEnabled = true;
      this.voiceEnabled = true;
      this.active = false;
      this.epoch = 0;
      this.tracks = tracks.map(t => ({...t, el: new Audio(), wanted: false, pending: false}));
      this.voice = {el: new Audio(), wanted:false, pending:false, src:null};
      this.all = [...this.tracks, this.voice];
      for (const t of this.all) {
        t.el.preload = "metadata";
        t.el.addEventListener("error", () => { if (t.wanted) this.onError(`Audio unavailable: ${t.selectedSrc || t.src}`); });
      }
    }
    configure(available) {
      this.available = available;
      this.setReviewMode(false);
    }
    setReviewMode(review) {
      for (const t of this.tracks) {
        const selected = this.available.has(t.src) ? t.src : review && t.reviewSrc && this.available.has(t.reviewSrc) ? t.reviewSrc : null;
        if (t.selectedSrc === selected) continue;
        t.el.pause(); t.wanted = false; t.pending = false; t.selectedSrc = selected;
        if (selected) t.el.src = selected; else { t.el.removeAttribute("src"); t.el.load(); }
      }
    }
    stop() {
      this.active = false; this.epoch++;
      for (const t of this.all) { t.wanted = false; t.pending = false; t.el.pause(); }
    }
    start() { this.active = true; }
    syncElement(t, offset, wanted, volume, force) {
      const el = t.el;
      t.wanted = wanted;
      el.volume = Math.max(0, Math.min(1, volume));
      if (!wanted) { el.pause(); return; }
      if (!Number.isFinite(el.duration) || offset < el.duration) {
        if (el.readyState && (force || Math.abs(el.currentTime - offset) > .30)) {
          try { el.currentTime = offset; } catch (_) { /* metadata is still loading */ }
        }
        if (el.paused && !t.pending) {
          const epoch = this.epoch;
          t.pending = true;
          el.play().then(() => {
            if (epoch !== this.epoch) { if (!t.wanted) el.pause(); return; }
            t.pending = false;
            if (!t.wanted) el.pause();
          }).catch(err => {
            if (epoch !== this.epoch) return;
            t.pending = false;
            if (t.wanted && err.name !== "AbortError") this.onError(`Audio playback blocked: ${t.selectedSrc || t.src}. Press Resume to retry.`);
          });
        }
      } else { el.pause(); }
    }
    sync(sec, shot, force = false) {
      if (!this.active) return;
      const v = this.voice;
      const src = shot.voice && this.available.has(shot.voice) ? shot.voice : null;
      if (src !== v.src) {
        v.wanted = false; v.el.pause(); v.src = src; v.pending = false;
        if (src) v.el.src = src; else { v.el.removeAttribute("src"); v.el.load(); }
      }
      const offset = sec - shot.start;
      const voiceActive = !!src && this.voiceEnabled && (!Number.isFinite(v.el.duration) || offset < v.el.duration);
      this.syncElement(v, offset, voiceActive, .90, force);
      for (const t of this.tracks) {
        const duck = voiceActive ? (t.id === "music" ? .38 : .66) : 1;
        const target = t.gain * duck;
        const gain = force ? target : t.el.volume + (target - t.el.volume) * .12;
        this.syncElement(t, sec, this.musicEnabled && !!t.selectedSrc, gain, force);
      }
    }
  }
  window.AeroAudioMixer = AudioMixer;
})();
