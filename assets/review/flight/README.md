# Job A — Flight Visual Reconstruction R02

## Apply the delta
Extract into the root of the latest AERO-SIM development branch, preserving all existing directories and assets. Replace only paths in the ZIP; `HISTORY.md` is cumulative. Commit/push manually to the existing pull request and test the Netlify Deploy Preview. Hard-refresh if needed. Open Admin → Technical Preview (Incomplete Media). No new Netlify settings, npm dependencies, CDN, paid API or cache storage are introduced. The earlier offline integrated MP4 does **not** represent this new runtime renderer.

## What to review

| Master time | Expected visual |
|---|---|
| 00:02 | Aircraft moving above clouds; independent camera |
| 00:11 | AERO-SIM graphic ident |
| 00:23.5 | Fictional pushback staging |
| 00:27.2 | Runway roll |
| 00:32.7 | Climb, runway below aircraft |
| 00:39 | Wing view with moving cloud/rain, no airport surface |
| 00:50.8 | Female copilot with animated storm outside windshield |
| 01:19.5 / 01:26.5 | Runway seen from different approach heights |
| 01:28.7 / 01:29.8 | Cockpit view stays until release; fixed world camera and aircraft moving away |
| 01:33 / 01:37.5 | Held first viewpoint, then separate fixed wide observation point with pan and airport lights |
| 01:54 | New response plate with rain, emergency lights and refocus |
| 02:04 | Station Manager, rain and emergency lighting |

The media indicator should show `Visual reconstruction active (8 scenes) — WebGL` or `Canvas 3D`. If the renderer cannot initialize or the new plates fail, it displays an explicit error rather than reverting silently to the old incorrectly staged pictures. Use the original seek bar, fullscreen, pause, reset and Admin controls as before. Production playback, scheduling and Guest gates remain unchanged. The new path is review-only, and the three existing audio sketches are unchanged; no voice or music has been produced by Job A.

## Source and quality limits
`js/flight-geometry.js` derives from the existing fictional `aircraft-review.glb`. `tools/build-flight-assets.py` rebuilds the bundled vertex data and masked window/photo sky plates from earlier assets using numpy, trimesh and Pillow. The two cloud images are cropped composites of previously generated fictional plates; the cockpit/wing layers are masked versions of the previous images. Scene 12 is a new AI-generated fictional review picture. `js/flight-engine.js` is the single owner of the reconstructed visual engine, driven by the player timeline. Model/terrain/camera staging is illustrative, not aircraft performance simulation or verified airport geography. Photo-backed closeups do not animate lips. Boarding is not shown distinctly, and FAC room preparation remains unfilled. The incident sequence uses a stylized landing/ground-motion/haze/aftermath transition rather than a physically simulated crash. Do not mark final visual quality approved.

## Validation
- `node tests/player-logic.test.cjs` — unchanged legacy timing, production gating, mock controls.
- `python tests/flight-reconstruction-browser.test.py` — real Chromium Canvas 3D (WebGL when available), native media bytes, mock auth, in-memory transport; optionally set `AERO_CAPTURE_DIR`.
- Actual Netlify HTTP playback, WebGL rendering and hardware-dependent frame rate require owner validation. No actual deployment is performed by this package.

## R02 acceptance scope
- Apply after Job A R01. Scenes 09–10 use one arrival runway, with separate arrival-only airport geometry. The camera retains its world position at the cockpit boundary; a brief interior/occlusion dissolve avoids rendering through the airframe, then an editorial cut to another stationary camera pans toward the aftermath. Generic airport terminal blocks and lights provide context, not actual CGK geography. The existing Scene 11 photo and opening/departure are unchanged.
- Fullscreen film fills the viewport, with an overlay footer; controls hide after 3 seconds without interaction (unless dragging, hovering over controls or keyboard-focused), and return on pointer/keyboard/touch. Landscape uses aspect-preserving cover (some edge crop on non-16:9 screens); portrait contains the film rather than stretching. Disclaimer/subtitles stay visible, and move above controls when shown. Press Escape to leave fullscreen.
- Tested in headless Chromium with Canvas 3D fallback, native media bytes and mock authentication; fixed-camera sampling, all scene seeks, overlay viewport bounds, auto-hide, reveal, keyboard seek and exit passed. WebGL/actual Netlify, mobile touch, and artistic acceptance remain pending. Audio/voice remains Job B.
