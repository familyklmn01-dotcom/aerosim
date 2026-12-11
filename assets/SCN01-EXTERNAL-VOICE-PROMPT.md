# AERO-SIM SCN-01 — voice production prompt (paste into another AI)

Create exactly twelve separate dry voice recordings for the fictional Family Assistance Center training simulation EX 2026 DPS–CGK. Use the exact script and filenames below; do not add, translate, or rewrite any dialogue. The Indonesian speakers must use native Indonesian pronunciation (not an English voice reading Indonesian). English speakers must sound natural in aviation communications. Six consistent characters, matching the role and preferred gender listed. Convey professional urgency, not exaggerated acting. Read EX 2026 in Indonesian as “EX dua nol dua enam”; read the English callsign exactly as written. No doubling, echo, reverb, background sound, music, compression effects or radio/HT processing: AERO-SIM will handle that separately. Output each file as WAV PCM mono 48 kHz 16-bit or 24-bit, clean peaks below -3 dBFS, short silence at head and tail (included in maximum duration), no clipped words, no overlap with next scene. If a take is too long, adjust delivery naturally and regenerate; do not shorten the script. Package the twelve WAVs at the ZIP root with exact names, plus optional source/voice/license manifest. No MP3-only substitutes, no combined narration file.

## Scene 03 — narrator
- File: `SCN01_03_NARRATOR_ID.wav`
- Timeline: 14–20 s; maximum 6 s including silence
- Language: id-ID | Male | Low, empathetic, measured
- Speak exactly: Family Assistance Center. Simulasi penanganan krisis penerbangan.

## Scene 04 — narrator
- File: `SCN01_04_NARRATOR_ID.wav`
- Timeline: 20–34 s; maximum 14 s including silence
- Language: id-ID | Male | Low, empathetic, measured
- Speak exactly: Penerbangan EX dua nol dua enam berangkat dari Denpasar menuju Jakarta. Persiapan dan keberangkatan berlangsung normal.

## Scene 05 — atc
- File: `SCN01_05_ATC_EN.wav`
- Timeline: 34–45 s; maximum 11 s including silence
- Language: en-US | Male | Firm, concise, professional
- Speak exactly: EX two zero two six, adverse weather reported near the destination. Expect reduced visibility.

## Scene 06 — copilot
- File: `SCN01_06_COPILOT_EN.wav`
- Timeline: 45–57 s; maximum 12 s including silence
- Language: en-US | Female | Professional, controlled urgency
- Speak exactly: Mayday, Mayday, Mayday. EX two zero two six. We are experiencing flight control difficulties in severe weather. Request emergency assistance.

## Scene 07 — atc
- File: `SCN01_07_ATC_EN.wav`
- Timeline: 57–67 s; maximum 10 s including silence
- Language: en-US | Male | Firm, concise, professional
- Speak exactly: EX two zero two six, roger Mayday. Emergency services are being alerted.

## Scene 08 — station_ops
- File: `SCN01_08_OPS_ID.wav`
- Timeline: 67–79 s; maximum 12 s including silence
- Language: id-ID | Female | Alert, clear, factual
- Speak exactly: OCC, EX 2026 melaporkan kondisi darurat menjelang pendaratan. Koordinasi dengan bandara sedang berlangsung.

## Scene 09 — copilot
- File: `SCN01_09_COPILOT_EN.wav`
- Timeline: 79–89 s; maximum 10 s including silence
- Language: en-US | Female | Professional, controlled urgency
- Speak exactly: EX two zero two six, we are still experiencing difficulties.

## Scene 11 — narrator
- File: `SCN01_11_NARRATOR_ID.wav`
- Timeline: 100–111 s; maximum 11 s including silence
- Language: id-ID | Male | Low, empathetic, measured
- Speak exactly: Pesawat keluar dari landasan dan berdampak pada permukiman warga. Kondisi korban masih dalam proses verifikasi.

## Scene 12 — atc
- File: `SCN01_12_ATC_EN.wav`
- Timeline: 111–120 s; maximum 9 s including silence
- Language: en-US | Male | Firm, concise, professional
- Speak exactly: Emergency response units, aircraft accident reported. Coordinate immediate response.

## Scene 13 — station_mgr
- File: `SCN01_13_STATION_MGR_ID.wav`
- Timeline: 120–135 s; maximum 15 s including silence
- Language: id-ID | Male | Controlled urgency; no shouting
- Speak exactly: Kantor Pusat, ini Station Manager CGK. EX 2026 mengalami kecelakaan dan berdampak pada warga sekitar. Kami memerlukan dukungan lintas fungsi dan aktivasi FAC segera.

## Scene 14 — ecc
- File: `SCN01_14_ECC_ID.wav`
- Timeline: 135–145 s; maximum 10 s including silence
- Language: id-ID | Female | Authoritative, composed, empathetic
- Speak exactly: Laporan diterima. Aktifkan koordinasi Emergency Response Plan dan Family Assistance Center. Lakukan verifikasi informasi dan siapkan dukungan bagi keluarga.

## Scene 15 — narrator
- File: `SCN01_15_NARRATOR_ID.wav`
- Timeline: 145–150 s; maximum 5 s including silence
- Language: id-ID | Male | Low, empathetic, measured
- Speak exactly: Kini, respons Anda menentukan.

Integration: place reviewed recordings in `assets/audio/` with the above filenames. Existing approved five music/effect stems remain unchanged. Do not overwrite the draft WAVs. The developer must confirm media rights and check timing, pronunciation and audio quality before production promotion.
