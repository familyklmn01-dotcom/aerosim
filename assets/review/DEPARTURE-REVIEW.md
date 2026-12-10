# SCN-01 Departure Review 01

**Admin Technical Preview only.** Scene 04 (00:20–00:34), EX 2026 / DPS–CGK. Silent H.264, 1280×720, 24 fps, 14 seconds. No production approval.

| Local time | Visual | Method |
|---|---|---|
| 0–5 s | Fictional Bali-inspired apron and aircraft at gate | Photographic plate and restrained camera motion; route caption |
| 5–8.5 s | Ground-handling detail | Tighter crop of same plate |
| 8.5–14 s | Aircraft airborne | Original opening aircraft isolated from its photographic plate; independent movement over composited sky/clouds |

The apron is a fictional visual, not an accurate depiction of DPS infrastructure. Similar generic white/silver fuselage and indigo tail, no real airline logo. The airborne segment uses the actual opening cutout for consistency; perspective is fixed and there is no articulated 3D movement. Actual boarding, pushback, runway take-off and climb footage remain outstanding. No audio included; no new 3D model refinement or Scene 10 exterior footage. Do not place the review MP4 in `assets/media/shot_04.mp4` or bypass the production gate. The website adds its existing disclaimer; the separate standalone review copy has the disclaimer burned in.

Apply after Job 03. `python tools/render-departure-review.py` regenerates the review with Pillow, numpy, FFmpeg, the prior opening renderer and plate, and a local DejaVu Sans font (font not distributed). No API, external account or online assets required for rendering/playback. Run `node tests/player-logic.test.cjs`, `python tests/opening-browser.test.py`, `python tests/seek-browser.test.py` from project root. Tests use mock authentication; browser uses in-memory review video rather than deployment HTTP. Static media URLs are not protected by the client-side Guest gate.
