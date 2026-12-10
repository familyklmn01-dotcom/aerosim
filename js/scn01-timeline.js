/* SCN-01: preserve the existing script and the approved 150-second sequence. */
(() => {
  "use strict";
  const cues = [
    {
      time: 0,
      shot: "01 / IDENT PEMBUKA",
      channel: "AERO-SIM // WIDE AERIAL TRACKING",
      role: "narrator",
      lang: "id-ID",
      critical: false,
      audioFile: null,
      text: "[Tanpa dialog — 00:00–00:07 Wide aerial tracking di atas awan, cahaya hangat]"
    },
    {
      time: 7,
      shot: "02 / AERO-SIM",
      channel: "MF STUDIO -> PRESENT",
      role: "narrator",
      lang: "id-ID",
      critical: false,
      audioFile: null,
      text: "[Tanpa dialog — 00:07–00:14 Pesawat bertransisi menjadi elemen huruf I pada AERO-SIM]"
    },
    {
      time: 14,
      shot: "03 / JUDUL SIMULASI",
      channel: "NARATOR (L)",
      role: "narrator",
      lang: "id-ID",
      critical: false,
      audioFile: "SCN01_03_NARRATOR_ID.wav",
      text: "Family Assistance Center. Simulasi penanganan krisis penerbangan."
    },
    {
      time: 20,
      shot: "04 / KEBERANGKATAN DPS",
      channel: "NARATOR (L) // EX 2026 | DPS-CGK",
      role: "narrator",
      lang: "id-ID",
      critical: false,
      audioFile: "SCN01_04_NARRATOR_ID.wav",
      text: "Penerbangan EX dua nol dua enam berangkat dari Denpasar menuju Jakarta. Persiapan dan keberangkatan berlangsung normal."
    },
    {
      time: 34,
      shot: "05 / PERUBAHAN CUACA",
      channel: "ATC (L) // APPROACH / WEATHER",
      role: "atc",
      lang: "en-US",
      critical: true,
      audioFile: "SCN01_05_ATC_EN.wav",
      text: "EX two zero two six, adverse weather reported near the destination. Expect reduced visibility."
    },
    {
      time: 45,
      shot: "06 / KENDALA DI KOKPIT",
      channel: "KOPILOT (P) // MAYDAY",
      role: "copilot",
      lang: "en-US",
      critical: true,
      audioFile: "SCN01_06_COPILOT_EN.wav",
      text: "Mayday, Mayday, Mayday. EX two zero two six. We are experiencing flight control difficulties in severe weather. Request emergency assistance."
    },
    {
      time: 57,
      shot: "07 / RESPONS ATC",
      channel: "ATC (L) // EMERGENCY ALERT",
      role: "atc",
      lang: "en-US",
      critical: true,
      audioFile: "SCN01_07_ATC_EN.wav",
      text: "EX two zero two six, roger Mayday. Emergency services are being alerted."
    },
    {
      time: 67,
      shot: "08 / PEMBERITAHUAN AWAL HO",
      channel: "STATION OPERATIONS (P) -> OCC",
      role: "station_ops",
      lang: "id-ID",
      critical: true,
      audioFile: "SCN01_08_OPS_ID.wav",
      text: "OCC, EX 2026 melaporkan kondisi darurat menjelang pendaratan. Koordinasi dengan bandara sedang berlangsung."
    },
    {
      time: 79,
      shot: "09 / SUDUT PANDANG KOKPIT",
      channel: "KOPILOT (P) // FINAL APPROACH",
      role: "copilot",
      lang: "en-US",
      critical: true,
      audioFile: "SCN01_09_COPILOT_EN.wav",
      text: "EX two zero two six, we are still experiencing difficulties."
    },
    {
      time: 89,
      shot: "10 / KAMERA TERTINGGAL (CGI)",
      channel: "VIRTUAL ORBIT CAMERA // OUTSIDE RUNWAY",
      role: "narrator",
      lang: "id-ID",
      critical: true,
      audioFile: null,
      text: "[Tanpa dialog — 01:29–01:40 Kamera mengorbit, pesawat keluar landasan ke area sekitar permukiman]"
    },
    {
      time: 100,
      shot: "11 / DAMPAK INSIDEN",
      channel: "NARATOR (L) // PERIMETER IMPACT",
      role: "narrator",
      lang: "id-ID",
      critical: true,
      audioFile: "SCN01_11_NARRATOR_ID.wav",
      text: "Pesawat keluar dari landasan dan berdampak pada permukiman warga. Kondisi korban masih dalam proses verifikasi."
    },
    {
      time: 111,
      shot: "12 / RESPONS AWAL",
      channel: "ATC (L) // EMERGENCY UNITS",
      role: "atc",
      lang: "en-US",
      critical: true,
      audioFile: "SCN01_12_ATC_EN.wav",
      text: "Emergency response units, aircraft accident reported. Coordinate immediate response."
    },
    {
      time: 120,
      shot: "13 / LAPORAN STATION MANAGER",
      channel: "STATION MANAGER CGK (L) -> KANTOR PUSAT",
      role: "station_mgr",
      lang: "id-ID",
      critical: true,
      audioFile: "SCN01_13_STATION_MGR_ID.wav",
      text: "Kantor Pusat, ini Station Manager CGK. EX 2026 mengalami kecelakaan dan berdampak pada warga sekitar. Kami memerlukan dukungan lintas fungsi dan aktivasi FAC segera."
    },
    {
      time: 135,
      shot: "14 / AKTIVASI ECC DAN FAC",
      channel: "EMERGENCY CONTROL CENTER (P)",
      role: "ecc",
      lang: "id-ID",
      critical: false,
      audioFile: "SCN01_14_ECC_ID.wav",
      text: "Laporan diterima. Aktifkan koordinasi Emergency Response Plan dan Family Assistance Center. Lakukan verifikasi informasi dan siapkan dukungan bagi keluarga."
    },
    {
      time: 145,
      shot: "15 / EXERCISE BEGINS",
      channel: "NARATOR (L) // EXERCISE BEGINS",
      role: "narrator",
      lang: "id-ID",
      critical: false,
      audioFile: "SCN01_15_NARRATOR_ID.wav",
      text: "Kini, respons Anda menentukan."
    }
  ];
  const modes = ["video","video","picture","video","picture","picture","picture","picture","picture","video","picture","picture","picture","picture","picture"];
  const effects = ["none","none","none","none","weather","weather","none","none","weather","none","aftermath","aftermath","weather","none","none"];
  const shots = cues.map((cue,i) => {
    const key = `shot_${String(i+1).padStart(2,"0")}`;
    return { ...cue, id: i+1, start: cue.time, end: cues[i+1]?.time ?? 150,
      media: `assets/media/${key}.${modes[i] === "video" ? "mp4" : "png"}`,
      type: modes[i], effect: effects[i],
      reviewMedia: i===0 ? "assets/review/shot_01_opening_review.mp4" : i===1 ? "assets/review/shot_02_ident_review.mp4" : i===3 ? "assets/review/shot_04_departure_review.mp4" : i===9 ? "assets/review/shot_10_incident_review.mp4" : null,
      foreground: [5,6,9,13].includes(i+1) ? `assets/media/${key}_foreground.png` : null,
      voice: cue.audioFile ? `assets/audio/${cue.audioFile}` : null,
      reviewVoice: cue.audioFile ? `assets/review/audio/dialogue/${cue.audioFile}` : null,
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
