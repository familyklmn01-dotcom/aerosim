# SCN-01 Audio Production — Job B R02

## Current review audio
R02: all 12 draft voices regenerated with eSpeak stock echo disabled and more intelligible channel filters. All five approved R01 source stems remain byte-identical. Use `python tools/render-job-b-review.py --voice-only` to regenerate voice drafts and optional reference mix without replacing source stems.

Five independently mixed 150-second MP3 stems and twelve offline eSpeak draft WAVs are now available in Admin Technical Preview. See `assets/review/audio/JOB-B-REVIEW.md` for current cues, provenance, limitations and deployment. This replaces Job 06's three-stem-only review. Production media remains missing. No approved neural voice or human recordings are bundled.

## Offline mastering workflow (no paid API)
1. Install Python 3.10+ and FFmpeg (including FFprobe), with both FFmpeg executables on PATH. No Python packages needed for mastering. The optional original sketch generator requires NumPy and SciPy. The website does not require either script.
2. Create a separate input folder, e.g. `D:\FAC-Audio\inputs`. Place approved dialogue WAVs under `voice/` using the exact basename from `SCN01-VOICE-CUES.json`. Record each line with the designated character and language, including natural pronunciation and all words. No automatic truncation. Alternatively install a local Piper neural engine and select cleared role-specific ONNX models/configs. Use an explicit `--voice-map` JSON (see example); model licenses and training data rights must permit the intended use. No model is distributed in this delta. The official Indonesian news_tts medium voice model card lists CC BY-NC-SA 4.0 dataset licensing; do not assume corporate use is permitted. Confirm rights or choose approved recordings instead.
3. Place approved field recordings and music under `recordings/` with the names from `SCN01-SOUND-CUES.json`. The JSON defines proposed editing timecodes, fades, gain, loop and source offset; tune after listening. Long source tracks must cover their event duration when loop is false. Human atmosphere should be acted with consent, never taken from real accident recordings. The script does not download or hotlink files.
4. Copy the rights template to `inputs/rights.json` and populate each source and license; change approval to true only after checking actual rights. These declarations are operator responsibility, not automatic license verification.
5. Run from project root: `python tools/prepare-audio.py --inputs "D:\FAC-Audio\inputs" --output "D:\FAC-Audio\staged-v1"`. Optional `--voice-map "D:\FAC-Audio\voices.json"`. Output directory must not exist. Outputs are staged, not deployed. The tool normalizes voice, applies radio bandpass to ATC/copilot/Station Manager, refuses overlength clips, and builds five independent 150s stems from recordings.
6. Listen through the entire output, confirm language, acting, source rights, timing, levels, ducking, and silence after incident. Re-record if duration or pronunciation fails. Only after explicit quality approval copy the 17 production files into `assets/audio/`. Never copy the procedural review sketches into production names. Do not deploy until visuals, audio, security and integrated playback pass.

## Source candidates (not downloaded or bundled)
- Rain and thunder: RyanKingArt, CC0 per source page: https://freesound.org/people/RyanKingArt/sounds/714582/
- Cabin field recording: KaleidacousticsAudio, CC0 per source page: https://freesound.org/people/KaleidacousticsAudio/sounds/627056/
- Piper neural engine and per-model license instructions: https://github.com/OHF-Voice/piper1-gpl ; https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md
- Indonesian model card: https://huggingface.co/datasets/rhasspy/piper-checkpoints/blob/main/id/id_ID/news_tts/medium/MODEL_CARD

## Validation
`node tests/player-logic.test.cjs` and `python tests/audio-browser.test.py` verify review isolation and native playback with mock auth/in-memory transport. `python tests/audio-production.test.py` tests 17 output files and source-rights validation with disposable noise fixtures, not speech. Neural generation and production HTTP playback untested. Final mixing and loudness across devices remain pending. Audio review tracks are not final or substitutes for approved sources.
