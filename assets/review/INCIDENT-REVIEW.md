# SCN-01 / Exterior & Incident Transition Review 01

**Admin Technical Preview only. Not production footage.** EX 2026 / DPS–CGK. No actual event or airline is depicted. Scene 10 runs 01:29–01:40; the original 150-second timeline and dialogue are unchanged.

| Scene 10 local time | Visual method |
|---|---|
| 0–4.4 s | Newly generated fictional exterior plate A; restrained camera drift. |
| 4.4–8.8 s | Cut to independently generated exterior plate B, followed by a gradual dip in luminance. |
| 8.8–11 s | Reveal the current Scene 11 aftermath plate, which continues at Scene 11. |

Both generated exterior plates are 1672×941 native pixels; aircraft shape and indigo/white livery are similar, not identical 3D geometry. The planes do not move physically; changes in camera framing and editorial cuts do not recreate the approved continuous orbit. The physical overrun and impact are omitted from this interim review, not represented as completed. No graphic casualties. Job 07 replaces Scene 11 with a native 1672×941 fictional review plate; Scene 12 remains low resolution. A rejected cockpit generation is excluded. No change to the existing GLB model, approved storyboard, runtime effects, seek controls, portal, authentication or scheduling.

The 11-second H.264 review video is silent, 1280×720, 24 fps. Use Admin → Technical Preview, seek to 01:29. Production path `assets/media/shot_10.mp4` remains absent. Technical Preview mapping is not security/access control of static files. Production and Guest readiness gates remain unchanged. All four required production videos and 17 required audio files remain missing.

Reproduce locally: `python tools/render-incident-review.py` (Pillow, FFmpeg). Optional `--context-output path.mp4` renders the 56-second visual-only editorial excerpt from master 01:19 to 02:15, with fictional dramatization disclaimer; it approximates player camera drift and defocus/refocus, not a recording of actual website playback. Existing stills and clips from earlier deltas are prerequisites. No paid APIs or network access needed.

Regression: `node tests/player-logic.test.cjs`, `python tests/opening-browser.test.py`, `python tests/seek-browser.test.py`. Chromium tests actual MP4 via in-memory transport, mocked authentication; HTTP deployment, audio, mobile touch, production security and final artistic acceptance remain open. Do not deploy publicly.
