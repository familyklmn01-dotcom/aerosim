/* Native speech is a live English dialogue, not an exported recording. */
(()=>{
 'use strict';
 const roles={narrator:['en','Male'],atc:['en','Male'],copilot:['en','Female'],station_ops:['en','Female'],station_mgr:['en','Male'],ecc:['en','Female']};
 class BrowserVoice {
  constructor(notify){this.engine=window.speechSynthesis;this.notify=notify;this.selected={};this.key=null;this.utterance=null;this.running=false;this.serial=0;this.activeShot=null;this.spokenText="";}
  voices(role){const lang=roles[role]?.[0];return (this.engine?.getVoices()||[]).filter(v=>v.lang?.toLowerCase().split(/[-_]/)[0]===lang);}
  pick(role){const list=this.voices(role), chosen=list.find(v=>v.voiceURI===this.selected[role]);if(chosen)return chosen;const female=roles[role]?.[1]==='Female', match=female?/female|zira|susan|samantha|aria|gadis|siti|jenny|linda|sonia|natasha/i:/male|david|mark|daniel|bima|andika|ardi|guy|ryan|james/i;return list.find(v=>match.test(v.name)&&!( !female && /female/.test(v.name.toLowerCase())))||list[0];}
  stop(){this.serial++;this.running=false;this.key=null;this.activeShot=null;this.spokenText="";if(this.utterance){this.utterance=null;this.engine?.cancel();}}
  sync(sec,shot,wanted){if(!wanted||!shot.voice){this.stop();return false;}if(this.key===shot.id)return this.running;this.stop();this.key=shot.id;
   const voice=this.pick(shot.role);if(!voice||!window.SpeechSynthesisUtterance){this.notify(`Browser voice unavailable (${shot.lang}). Select an installed voice or recorded audio.`);return false;}
   // SpeechSynthesis cannot seek by time. On resume/seek, approximate the remaining text.
   const words=(shot.speechText||shot.text).split(/\s+/), offset=Math.max(0,sec-shot.start), duration=shot.end-shot.start, remaining=duration-offset;
   const estimate=Math.min(duration,Math.max(1,words.length/2.25));if(remaining<.6||offset>=estimate)return false;
   const from=Math.min(words.length-1,Math.floor(offset/estimate*words.length)), rest=words.slice(from).join(' ');
   const u=new window.SpeechSynthesisUtterance(rest);u.voice=voice;u.lang=shot.lang;u.rate=Math.max(.92,Math.min(1.16,(words.length-from)/Math.max(.6,remaining-.22)/2.25));u.volume=1;u.pitch=1;
   const token=++this.serial;this.utterance=u;this.running=true;this.activeShot=shot;this.spokenText=rest;u.onend=()=>{if(token===this.serial){this.running=false;this.utterance=null;}};u.onerror=e=>{if(token===this.serial){this.running=false;this.utterance=null;this.notify(`Browser speech: ${e.error||'unavailable'}. Check device voice settings.`);}};
   try{this.engine.speak(u);}catch(e){this.running=false;this.utterance=null;this.notify(`Browser speech unavailable: ${e.message}`);}return this.running;
  }
 }
 window.AeroBrowserVoice=BrowserVoice;window.AeroVoiceRoles=roles;
})();
