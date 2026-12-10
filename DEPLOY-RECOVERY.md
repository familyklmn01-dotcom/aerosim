# SCN-01 — Media deployment recovery

This cumulative delta replaces the need to apply the previous eight packages individually. Extract **directly into the existing project root**, alongside `player.html`, `index.html` and `dashboard.html`. Do not upload the ZIP itself or an extra enclosing folder. Retain existing unrelated files, especially authentication, Firebase and hosting configuration. Review your Git diff before committing. This package is for the existing Admin Technical Preview, not public production release.

## Verification

1. On your local project root run `node tests/player-logic.test.cjs` and `node tests/verify-review-deployment.cjs`. Node is needed only for local verification, not runtime.
2. Ensure `assets/media/shot_09.png` and `assets/review/audio/ambience-review.mp3` are included in the Git commit. Check that the Netlify publish directory contains `player.html`, `js/`, `css/` and `assets/` at the same level.
3. On the deployed preview origin, open `/assets/media/shot_09.png` and `/assets/review/audio/ambience-review.mp3` directly (or use the corresponding subdirectory if the project is not hosted at the origin root). The first must show an image and the second must play audio, not return a 404 or HTML page. If using an SPA rewrite, verify it does not override existing static assets.
4. Hard reload the player (Ctrl+Shift+R). Log in as Admin and click Technical Preview. The status should report `15/15 visuals · 3/5 sound tracks · 0/12 dialogue files`. Seek to 01:22 and verify the cockpit picture. Check that Music & Sound is enabled, click Resume if paused, and verify browser/system audio is not muted.
5. If a count is lower, hover over the media status on standby to see failed requests. The missing-media screen now reports the affected path and probe/decode reason. In DevTools > Network, filter by shot_09.png or ambience-review.mp3 and record HTTP status and Content-Type. The latest deployed URL and log are needed to confirm hosting-specific problems.

## Known limitations

The expected three sound tracks are procedural ambience, weather and effects drafts. There are no recorded dialogue files, music score or human-atmosphere stem. Subtitles do not imply voice audio is available. The four MP4 review clips are not approved production footage. Production and scheduling gates remain closed (21 required production files absent). Static preview media are not secured by a client-side role check. No GitHub or Netlify settings have been altered.

Tests: mock HEAD-rejected/GET-success case, production gate, Guest and scheduler regression; Chromium decode and paused seeks for all 15 visual assets and actual simultaneous review video/three MP3 streams using in-memory media transport and mock authentication. This does not certify Netlify HTTP playback or live authentication.

## Media transport hotfix (after cumulative recovery)

If every asset is present in the project ZIP but the inventory shows `0/15` and `GET: TypeError`, the player may be opening from a `file://` URL or running where fetch requests are blocked. The exact cause depends on the browser address and network policy. The new player bypasses fetch on `file://` and attempts native browser loading after transport errors on HTTP(S). A true missing asset still fails. Apply the small hotfix over the supplied full project; no need to re-copy media.

For the most reliable local test, open a terminal at the extracted project root (the directory containing `index.html`), run `py -m http.server 8000` on Windows if Python is installed (or `python -m http.server 8000`), then open `http://localhost:8000/index.html`. Stop the local server with Ctrl+C when finished. Do not expose this local development server publicly. If using Netlify, check the browser address and directly open `assets/media/shot_13.png` and `assets/review/audio/ambience-review.mp3` relative to the player URL. If the direct media URLs fail, the hosting/publish configuration must be corrected; no player change can restore inaccessible files.

Regression: `node tests/player-logic.test.cjs`, `node tests/verify-review-deployment.cjs`, and `python tests/native-media-browser.test.py` (requires Chromium and Playwright). The new Chromium test forces fetch to throw TypeError for every request, uses the original media bytes via in-memory Blob URLs, and checks native media metadata, actual scene decoding, paused seeks and audio playback. It does not verify the deployed HTTP origin or native file URL navigation.
