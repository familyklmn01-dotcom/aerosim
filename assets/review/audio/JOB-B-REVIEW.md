# Job B / Audio Reconstruction R02 — Admin Technical Preview

## R02 — dialogue clarity
R01 music and all five source stems are frozen, byte-for-byte. R02 replaces the 12 draft WAVs with dry eSpeak synthesis: built-in stock voice echo disabled, lighter compression, and clearer channel filtering. Still synthetic review voices, not final acting. To reproduce without touching stems: `python tools/render-job-b-review.py --voice-only`. This also refreshes the optional offline reference mix. Apply R02 over R01; no player or configuration edits.

## R01 baseline
Apply this delta over Job A R02. Keep the existing repository and deploy configuration. The two original Job 03 opening clips (00:00–00:14) are restored by disabling the 3D route for scenes 01–02; Scene 03 uses its existing title PNG. The clips already in the baseline are byte-for-byte identical to Job 03. No opening video re-render required. Admin > Technical Preview. Enable Music & Sound and Dialogue. Expected inventory: 15/15 visuals, 5/5 sound tracks, 0/12 production dialogue files, 12/12 offline synthetic draft voices. Guest/production/scheduler gate unchanged.

## Audio cues
- 00:00–00:14: original instrumental score, soft cinematic identity whoosh and hit.
- 00:14–00:34: narrator, jet/airport ambience, continuing score.
- 00:34–00:57: changing weather, thunder and airframe ambience, rising low string/pulse tension; ATC and copilot radio.
- 00:57–01:19: ATC and OCC voices, lower rain level and operational room ambience, continuous tension bed.
- 01:19–01:40: heavy rain, lightning-associated thunder, build-up, then short editorial impact/score stop around 01:38.
- 01:40–02:15: rain, thunder, layered generic sirens, synthetic cries/sobs, narrator/ATC/Station Manager; no dominant triumphant music.
- 02:15–02:30: ECC, rain/sirens fade, solemn closing theme and narration.

Five stems are continuous 150-second stereo MP3s, independently seekable. Twelve WAV clips are from the unchanged script using six local eSpeak voice variants, filtered as radio/HT/telephone when appropriate. These are audible *synthetic review voices*, not neural speech, acted recordings or approved professional voice acting. Human-atmosphere is a formant/breath approximation, not real people crying. Music is an original digitally synthesized instrumental score, not an orchestral recording. The other effects are also synthesized and require subjective listening/approval. This is not a completed production master. Standalone mix is a separate offline preview, with approximate ducking rather than an exact capture of the browser's live mixer.

## Source and rights
All bundled audio was synthesized offline for this review; no third-party recordings or soundfont samples used. eSpeak executable is used only in the offline generation tool; no executable/model is shipped or required for playback. Free source candidates (CC0 per linked source pages, not downloaded or included):
- Thunder: https://freesound.org/people/LordFluffeh/sounds/812186/
- Rain/thunder: https://freesound.org/people/Alex_hears_things/sounds/376810/
- Real emergency vehicles: https://freesound.org/people/y3w_tree/sounds/392218/
- Dramatic acted crying: https://freesound.org/people/purplereptar/sounds/449439/
Download access was unavailable in the authoring environment. Review actual rights, recording context and suitability before using; avoid actual accident/distress recordings. Approved human/cleared neural voice and source effects can be processed using the existing `tools/prepare-audio.py` workflow. Do not rename drafts as production files.

## Reproduction and tests
Optional local authoring requires Python, NumPy, SciPy, FFmpeg and eSpeak on PATH: `python tools/render-job-b-review.py`. The website needs none of them. Run `node tests/player-logic.test.cjs`, `node tests/verify-review-deployment.cjs`, `python tests/job-b-browser.test.py` (requires Playwright + Chromium). Native decoding tests use actual review bytes with mock auth and in-memory transport. Netlify DP, final sound quality and artistic acceptance remain unverified. Audio effects can be intense; start review at moderate volume.
