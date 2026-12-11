/* SCN-01: English training script; nominal 150-second visual and sound timeline. */
(() => {
  "use strict";
  const cues = [
  {
    "time": 0,
    "shot": "01 / Opening Flight",
    "channel": "AERIAL OPENING",
    "role": "narrator",
    "lang": "en-US",
    "critical": false,
    "audioFile": null,
    "text": "",
    "speechText": ""
  },
  {
    "time": 7,
    "shot": "02 / AERO-SIM Identity",
    "channel": "MF STUDIO",
    "role": "narrator",
    "lang": "en-US",
    "critical": false,
    "audioFile": null,
    "text": "",
    "speechText": ""
  },
  {
    "time": 14,
    "shot": "03 / Simulation Title",
    "channel": "NARRATOR",
    "role": "narrator",
    "lang": "en-US",
    "critical": false,
    "audioFile": "SCN01_03_NARRATOR_EN.wav",
    "text": "Family Assistance Center. An aviation emergency response simulation.",
    "speechText": "Family Assistance Center. An aviation emergency response simulation."
  },
  {
    "time": 20,
    "shot": "04 / Departure from DPS",
    "channel": "NARRATOR / EX 2026",
    "role": "narrator",
    "lang": "en-US",
    "critical": false,
    "audioFile": "SCN01_04_NARRATOR_EN.wav",
    "text": "Flight EX 2026 departs Denpasar for Jakarta. Departure proceeds normally.",
    "speechText": "Flight E X two zero two six departs Denpasar for Jakarta. Departure proceeds normally."
  },
  {
    "time": 34,
    "shot": "05 / Adverse Weather",
    "channel": "ATC / WEATHER",
    "role": "atc",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_05_ATC_EN.wav",
    "text": "EX 2026, adverse weather near your destination. Expect reduced visibility.",
    "speechText": "E X two zero two six, adverse weather near your destination. Expect reduced visibility."
  },
  {
    "time": 45,
    "shot": "06 / Cockpit Emergency",
    "channel": "COPILOT / MAYDAY",
    "role": "copilot",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_06_COPILOT_EN.wav",
    "text": "Mayday, Mayday, Mayday. EX 2026. Flight control difficulties in severe weather. Request emergency assistance.",
    "speechText": "Mayday, Mayday, Mayday. E X two zero two six. Flight control difficulties in severe weather. Request emergency assistance."
  },
  {
    "time": 57,
    "shot": "07 / ATC Response",
    "channel": "ATC / EMERGENCY ALERT",
    "role": "atc",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_07_ATC_EN.wav",
    "text": "EX 2026, roger Mayday. Emergency services are being alerted.",
    "speechText": "E X two zero two six, roger Mayday. Emergency services are being alerted."
  },
  {
    "time": 67,
    "shot": "08 / OCC Notification",
    "channel": "STATION OPERATIONS / OCC",
    "role": "station_ops",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_08_OPS_EN.wav",
    "text": "OCC, flight EX 2026 reports an emergency on approach. Airport coordination is underway.",
    "speechText": "O C C, flight E X two zero two six reports an emergency on approach. Airport coordination is underway."
  },
  {
    "time": 79,
    "shot": "09 / Final Approach",
    "channel": "COPILOT / FINAL APPROACH",
    "role": "copilot",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_09_COPILOT_EN.wav",
    "text": "EX 2026, we are still experiencing difficulties.",
    "speechText": "E X two zero two six, we are still experiencing difficulties."
  },
  {
    "time": 89,
    "shot": "10 / Exterior Sequence",
    "channel": "EXTERIOR CAMERA",
    "role": "narrator",
    "lang": "en-US",
    "critical": true,
    "audioFile": null,
    "text": "",
    "speechText": ""
  },
  {
    "time": 100,
    "shot": "11 / Community Impact",
    "channel": "NARRATOR / COMMUNITY IMPACT",
    "role": "narrator",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_11_NARRATOR_EN.wav",
    "text": "The aircraft overruns the runway, affecting nearby homes. Casualty information is being verified.",
    "speechText": "The aircraft overruns the runway, affecting nearby homes. Casualty information is being verified."
  },
  {
    "time": 111,
    "shot": "12 / Emergency Response",
    "channel": "ATC / EMERGENCY RESPONSE",
    "role": "atc",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_12_ATC_EN.wav",
    "text": "Emergency response units, aircraft accident reported. Coordinate immediate response.",
    "speechText": "Emergency response units, aircraft accident reported. Coordinate immediate response."
  },
  {
    "time": 120,
    "shot": "13 / Station Manager Report",
    "channel": "STATION MANAGER CGK / OCC",
    "role": "station_mgr",
    "lang": "en-US",
    "critical": true,
    "audioFile": "SCN01_13_STATION_MGR_EN.wav",
    "text": "OCC, this is the CGK Station Manager. Flight EX 2026 has crashed, affecting nearby residents. Request cross-functional support and immediate FAC activation.",
    "speechText": "O C C, this is the C G K Station Manager. Flight E X two zero two six has crashed, affecting nearby residents. Request cross-functional support and immediate F A C activation."
  },
  {
    "time": 135,
    "shot": "14 / ECC & FAC Activation",
    "channel": "EMERGENCY CONTROL CENTER",
    "role": "ecc",
    "lang": "en-US",
    "critical": false,
    "audioFile": "SCN01_14_ECC_EN.wav",
    "text": "Report received. The ERP is already active. Activate the FAC. Verify information and prepare family support.",
    "speechText": "Report received. The E R P is already active. Activate the F A C. Verify information and prepare family support."
  },
  {
    "time": 145,
    "shot": "15 / Exercise Begins",
    "channel": "NARRATOR",
    "role": "narrator",
    "lang": "en-US",
    "critical": false,
    "audioFile": "SCN01_15_NARRATOR_EN.wav",
    "text": "The response is now in your hands.",
    "speechText": "The response is now in your hands."
  }
];
  const modes = ["video","video","picture","video","picture","picture","picture","picture","picture","video","picture","picture","picture","picture","picture"];
  const effects = ["none","none","none","none","weather","weather","none","none","weather","none","aftermath","aftermath","weather","none","none"];
  const shots = cues.map((cue,i) => {
    const key = `shot_${String(i+1).padStart(2,"0")}`;
    return { ...cue, id: i+1, start: cue.time, end: cues[i+1]?.time ?? 150,
      media: i<2 ? "assets/media/aerosim-opening.mp4" : `assets/media/${key}.${modes[i] === "video" ? "mp4" : "png"}`,
      mediaOffset: i===1 ? 7 : 0,
      type: modes[i], effect: effects[i],
      reviewMedia: i===0 ? "assets/review/shot_01_opening_review.mp4" : i===1 ? "assets/review/shot_02_ident_review.mp4" : i===3 ? "assets/review/shot_04_departure_review.mp4" : i===9 ? "assets/review/shot_10_incident_review.mp4" : null,
      foreground: [5,6,9,13].includes(i+1) ? `assets/media/${key}_foreground.png` : null,
      voice: cue.audioFile ? `assets/audio/${cue.audioFile}` : null,
      reviewVoice: null, // Do not fall back to obsolete Indonesian/eSpeak dialogue.
      radio: ["atc","copilot","station_ops","station_mgr","ecc"].includes(cue.role) };
  });
  const tracks = [
    {id:"music",src:"assets/audio/music-score.mp3",reviewSrc:"assets/review/audio/music-score-review.mp3",gain:0.48,reviewGain:0.82},
    {id:"ambience",src:"assets/audio/ambience.mp3",reviewSrc:"assets/review/audio/ambience-review.mp3",gain:0.52,reviewGain:0.48},
    {id:"weather",src:"assets/audio/weather.mp3",reviewSrc:"assets/review/audio/weather-review.mp3",gain:0.55,reviewGain:0.72},
    {id:"effects",src:"assets/audio/sound-effects.mp3",reviewSrc:"assets/review/audio/sound-effects-review.mp3",gain:0.65,reviewGain:0.86},
    {id:"human",src:"assets/audio/human-atmosphere.mp3",reviewSrc:"assets/review/audio/human-atmosphere-review.mp3",gain:0.46,reviewGain:0.67}
  ];
  window.AeroTimeline = Object.freeze({duration:150, teaser:25, shots, tracks});
})();
