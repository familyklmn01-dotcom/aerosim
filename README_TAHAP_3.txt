# AERO-SIM Tahap 3 — Integrasi Aset Audio & Visual (EX 2026 DPS-CGK)

Letakkan file aset asli Anda ke folder berikut agar otomatis terbaca oleh player:

1. Gambar per Shot (`assets/media/`):
   - shot_01.png s.d. shot_15.png (atau .jpg — sesuaikan dengan SHOT_FX_CONFIG di js/player.js)

2. File Audio Narasi & Dialog (`assets/audio/`):
   - SCN01_03_NARRATOR_ID.wav
   - SCN01_04_NARRATOR_ID.wav
   - SCN01_05_ATC_EN.wav
   - SCN01_06_COPILOT_EN.wav
   - SCN01_07_ATC_EN.wav
   - SCN01_08_OPS_ID.wav
   - SCN01_09_COPILOT_EN.wav
   - SCN01_11_NARRATOR_ID.wav
   - SCN01_12_ATC_EN.wav
   - SCN01_13_STATION_MGR_ID.wav
   - SCN01_14_ECC_ID.wav
   - SCN01_15_NARRATOR_ID.wav
   - opening.mp3 (opsional, untuk backsound pembuka 00:00-00:14)

Catatan: Jika file audio/gambar belum ada di folder, player tetap berjalan menggunakan Web Audio / SpeechSynthesis dan kanvas fallback.
