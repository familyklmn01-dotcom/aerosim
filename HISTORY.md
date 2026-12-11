# AERO-SIM — HISTORY

## Current operational reference — R11 (2026-12-11)

**Priority: SCN-01 FAC operational acceptance.** Dynamic library, media upload and scenario builder are deferred. R11 adds browser branding and documentation cleanup only; no changes to runtime JS, CSS, Firebase, media, scheduling, voice or playback logic. Baseline reconstructed from owner-supplied `aerosim-main.zip` plus subsequent deltas through R09/R10; actual deployed repository may differ.

### Apply R11
- Extract the delta at the existing project root over R09/R10. Commit only the three updated HTML files, favicon assets and this cumulative HISTORY.md. Existing HTML changes are limited to tab titles and icon links.
- Manually remove the superseded documentation paths listed below, after confirming this HISTORY.md is in the same commit. ZIP extraction does not delete existing Git files. Do not remove JSON/CSV/SRT manifests, media, code, tests or rules. No direct GitHub or Firebase changes were made.
- Keep Netlify static settings: production branch `main`, blank base/build command, publish `.`, Deploy Previews enabled. Push to the existing development branch, not main. Hard refresh the DP if the old favicon persists; browsers may retain icons independently of page cache.

### Current Firebase and SCN-01 acceptance
- Firebase project `aero-sim-8ef01`: enable Google provider and Email/Password as needed, add the actual DP/production hostnames under Authorized domains. Review/publish the R09/R10 `firestore.rules` (merge with any unrelated existing rules). Do not overwrite existing profiles or data. See the archived R09-R10-SETUP.md below for the detailed owner configuration; its statement that dynamic library is next is superseded by SCN-01 priority.
- New verified users enroll as ordinary active users; owner assigns `admin` on the correct UID manually in Firebase Console. Admin/User can play the full exercise, choose voices and schedule playback; Guest preview is limited to 25 seconds in UI. Test actual Google OAuth, email login/reset if used, non-admin access, suspension, and online voice preference save/load on DP.
- Before the exercise, check the selected English voices on the actual device, five sound stems, opening, all 15 scenes, subtitles, dialogue completion, seek, fullscreen, manual play and both schedule modes (10-second countdown). Keep the tab active; browser autoplay and speech depend on device policy. Nominal film length 150 seconds; speech holds may extend it.
- The full static media URLs are not access-controlled by Firebase. Do not treat Guest limits as confidentiality protection; use controlled/private access and verify media rights before public release. Live Firebase/Netlify and operator acceptance remain outstanding.

### R11 verification
- All 20 legacy documentation files consolidated into this document; local reconstructed tree now contains only one Markdown/text documentation file. Original history retained. No external repository deletions performed.
- SVG, multi-size ICO (16/32/48/64/128/256), 180px Apple Touch Icon and relative head links on all three HTML pages verified. 111 baseline files unchanged by SHA-256; only four existing files modified (three HTML heads plus HISTORY.md) and three icon files added.
- Node JavaScript syntax checks, R09 mock authentication regression and media inventory (15/15 visuals, 5/5 stems, 0/12 recorded voices) passed. Chromium R10 dashboard role separation / suspend-reactivate and R09 User playback / opening / seek / voice selection / countdown tests passed with mocked auth/speech/transport. The legacy R03 tracker-voice test fails its Indonesian-language expectation against the English-only R06+ baseline; not a new runtime regression. It is left intact. Actual DP favicon, Firebase OAuth/rules and device-native speech/autoplay remain to be checked by owner.

### Permanent documentation rule
One cumulative `HISTORY.md` only. All development notes, setup instructions, release notes and deletion instructions belong here. Historical material below is retained for traceability, not current instructions. Older references to Technical Preview, earlier voice scripts, legacy credentials, asset readiness and setup rules are superseded by later releases. Follow the latest operational reference and current runtime/configuration, not old archived steps.

### Manual removal manifest (after applying R11)
- `DEPLOY-RECOVERY.md`
- `R04-REVIEW.md`
- `R05-REVIEW.md`
- `R06-RELEASE.md`
- `R08-FIREBASE-SETUP.md`
- `R09-R10-SETUP.md`
- `README-REVISI.md`
- `README_TAHAP_3.txt`
- `TRACKER-VOICE-REVIEW.md`
- `assets/SCN01-ASSET-SPEC.md`
- `assets/SCN01-AUDIO-PRODUCTION.md`
- `assets/SCN01-EXTERNAL-VOICE-PROMPT.md`
- `assets/SCN01-PRODUCTION-NOTES.md`
- `assets/review/DEPARTURE-REVIEW.md`
- `assets/review/INCIDENT-REVIEW.md`
- `assets/review/INTEGRATED-REVIEW.md`
- `assets/review/OPENING-REVIEW.md`
- `assets/review/README.md`
- `assets/review/audio/JOB-B-REVIEW.md`
- `assets/review/flight/README.md`

---

## Historical release log (R01–R10)

## 2026-12-10 | Cinematic Engine Foundation (SCN-01)

**Status:** implemented engine foundation; technical QA only. Film media and live browser validation remain outstanding. Owner-controlled manual deployment only. Baseline: `aero-sim-tahap-2-package.zip` / `aero-sim-stage2-v2`.

### Changes
- Rebuilt `js/player.js` to eliminate syntax error and legacy polygon/synthetic rendering, with one timeline and one requestAnimationFrame loop; preserve 150-second scenario, 25-second guest limit, chapter times, dialogues, manual play, pause/resume/reset, watermark, fullscreen and both schedule modes.
- Extracted existing 15 cues into `js/scn01-timeline.js`, and added explicit photo/video/optional foreground and audio mapping. Decisions: pre-rendered clips for shots 01, 02, 04, 10; stills for other shots. No source storyboard PDF was available for direct comparison. Shot plan is subject to Owner approval.
- Replaced `js/audio-engine.js` with file-backed 5 continuous sound stems + 1 dialogue channel, offset-based seek/resume, volume controls and ducking; no synthesized fallback. Embedded video is muted. Radio effects are expected in produced audio files.
- Reworked player composition only: removed telemetry/transcript overlays, added subtitle toggle and small fixed disclaimer, preserved 16:9 with letterboxing in fullscreen. Picture parallax, rain and restrained light effects are deterministic. Fullscreen Space toggles pause/resume.
- Media check detects missing files or HTML fallback responses. Required files absent: normal playback/scheduler blocked; admin can explicitly enter technical preview and seek between chapters. Guest cannot use technical preview. HTTP presence check does not prove asset content or duration is correct; media decode and artistic QC still required.
- Removed existing `!important` from shared `.hidden` declaration (specificity controlled centrally); no new storage/cache; portal login, dashboard, Firebase config and existing authentication logic otherwise left intact. No backend writes, no GitHub changes, no deployment.
- Added asset specification and reproducible mocked logic test. Existing README corrected so it no longer claims missing media are included.

### Verification
- Node syntax check for all JS files: PASS.
- Mocked DOM/audio/HTTP/clock logic tests: PASS (missing assets, admin technical preview, chapter seek, pause/resume/reset, single animation loop, audio cue routing, scheduled start/cancel, guest teaser limit and watermark, guest missing asset block).
- Chromium launch succeeded but actual navigations returned `ERR_BLOCKED_BY_ADMINISTRATOR`; full browser rendering, codecs, native audio timing, scheduler autoplay, full-screen behavior, and responsive visual QC are NOT verified. Mock tests do not validate visual/audible quality.
- 32 required production assets were absent in source: 15 visuals, 12 dialogue files, 5 sound stems. No temporary synthetic test media are included. Optional four foregrounds are separate. Run production QC against the real assets; videos must match exact shot durations, stems must be 150 seconds. The current clock follows elapsed wall time during active playback; buffering under poor network conditions requires browser/device testing. Scheduled playback requires the page to stay open and active; autoplay can be blocked by browser policies, in which case press Resume.
- Existing Firebase config is placeholder and local Admin credential fallback plus sessionStorage-based role checks are not security controls. Existing static media can be accessed directly if public. Authentication and protected media delivery must be addressed before public deployment. This delta intentionally does not redesign authentication without Owner approval.

### Apply / verify
1. Back up original working tree. Extract this delta at its project root, replacing only matching files; keep other files intact.
2. Use the existing local development environment for technical preview. Run `node tests/player-logic.test.cjs` from root. Supply files as specified in `assets/SCN01-ASSET-SPEC.md` for real playback.
3. Compare the original storyboard PDF with the shot plan before producing final assets; test all chapters, sound mix, real browser autoplay, guest rules, playback and device performance. Do not public deploy until production and security gates pass.

## 2026-12-10 | SCN-01 Visual Review 01 (Asset Delta)

**Status:** partial asset production; not release-ready.
- Recovered and checked the 10-page final storyboard PDF against the previous master timeline; preserve EX 2026 / DPS–CGK, 15 scenes and 150 seconds. Scene 05 begins with wing view; Scene 06 calls for female copilot close-up; Scene 15 ends on black with white title. Source also calls for Scene 11 defocus and Scene 12 refocus; these transitions remain pending.
- Added four fictional photographic review PNGs (05/06/09/13, 816×459) and a full-HD closing title PNG (15). No upscaled detail or foreground layer claims. Rejected irrelevant infographic generations; no actual footage or audio is included.
- Added exact dialogue cue JSON, media status JSON, production notes and offline media audit. 5 of 32 required files supplied for review; 27 still missing. Four delivered images are below Full HD; Scene 06 composition is provisional. Closing fade and browser QC are outstanding.
- No changes to existing HTML, CSS, runtime JS, authentication, portal configuration, GitHub or deployment. Apply after Cinematic Engine Foundation; Admin Technical Preview only. Production security and media gates remain open.

## 2026-12-10 | SCN-01 Visual Review 02 (Asset Delta)

**Status:** review media only; not production-ready. Zero paid API dependency.
- Replaced shot 06 with the storyboard's female copilot close-up; added fictional photorealistic review frames 07, 08, 14 (816 × 459).
- Added reference-only preview assets 03, 11, 12 from the original storyboard's embedded images; no claim of native 1080p quality. Rejected infographic generations. All 11 still slots populated for technical preview; four clips and 17 audio files remain missing.
- Updated asset status and cumulative production notes. No runtime JS, CSS, HTML, authentication, scheduling, GitHub or deployment changes. Prior deltas are prerequisites.
- Remaining: high-resolution visual replacement, FAC preparation cutaway, transitions, actual moving footage and audio, real browser playback, security, artistic and operational acceptance.

## 2026-12-10 | SCN-01 Seek Control & Aircraft Camera Review 01

**Status:** working seek control; offline 3D prototype only. No paid API, no production footage or audio approval.
- Replaced passive playback progress with one native, accessible range input (0.1-second steps). Admin limit 150s; Guest limit 25s. Click, drag, keyboard seek, rewind, and paused preview use the single master timeline. During pointer scrubbing, stop RAF/video/audio; resume from the selected position only if playing before scrub. On focus loss, remain paused. End-point rendering stays inside the authorized interval. Video metadata callback seeks the active clip at the selected offset. Stop/reset and scheduled standby disable seeking. Fullscreen includes the footer controls outside the 16:9 film frame.
- Native Chromium test with actual DOM/CSS, mouse drag, keyboard seek and fullscreen: PASS with mocked authentication and unavailable media responses. Expanded Node mocked logic/regression test: PASS for seek, paused state, video/dialogue offsets, single RAF, reset, scheduler and Guest restriction. Real media playback, native audio sync, production auth and mobile touch remain unverified. Guest restrictions in this static player are not authorization for media URLs.
- Added original generic twin-engine 3D aircraft mesh (GLB; 24 parts, 8,188 triangles) and offline reproducible Python/VTK renderer. 7-second H.264 camera review (640 × 360, 24 fps, silent; verified with FFprobe). Uses independent aircraft and camera transforms, no 3D runtime dependency. Model materials, shape refinement, livery, sky, logo transition, departure and incident footage remain pending. Review files are deliberately outside `assets/media/`; the production readiness gate is not bypassed. Four production clips and 17 audio files still missing. No portal/authentication/backend changes or GitHub/deployment actions.
- Apply after Visual Review 02 by extracting only matching delta paths into project root. Run `node tests/player-logic.test.cjs`; optional `python tests/seek-browser.test.py` requires Playwright and Chromium. Offline review regeneration: `python tools/render-aircraft-review.py` requires Python packages numpy, trimesh, vtk, Pillow and FFmpeg on PATH; not required for website playback.

## 2026-12-10 — Job 03 / Opening & Environmental Compositing Review 01
- Added a fictional unbranded aircraft photo plate and reproducible local opening compositor. Two silent 7-second H.264 review clips (1280x720, 24fps) use photographic camera drift, independent lower-cloud drift, and a graphic aircraft-silhouette transition into the I of AERO-SIM. MF Studio appears lower-right. Review only; the prior GLB and its 3D camera test are unchanged. This does not provide articulated aircraft motion or a realistic 3D model refinement.
- Replaced the low-resolution storyboard reference for Scene 03 with a 720p title composite; cloud crop is resampled, not native Full HD. Scene timing/dialogue unchanged.
- Admin Technical Preview can select these two review clips only when corresponding required production clips are absent. Production readiness, scheduler gate and Guest restriction are unchanged; review media are not access-controlled by the static website.
- Reduced redundant rain overlays on photographed cockpit/window scenes; localized emergency light blooms in Scenes 12/13, deterministic clear-to-blur and blur-to-clear in Scenes 11/12, and title/closing fade-in. No fast full-screen flashing. No unrelated portal, CSS, authentication, hosting or backend changes.
- Node syntax and regression tests PASS (including review isolation, seek, scheduler, Guest and deterministic transitions). Chromium actual H.264 review playback, paused seek and resume PASS using mocked authentication and in-memory media transport; native range drag, keyboard and fullscreen also PASS. HTTP deployment behavior, audio and complete production playback remain unverified. Browser HTTP test navigation was blocked in review environment; no public deployment performed.
- Remaining: four approved production clips (01/02 have review-only alternatives), 12 dialogue files, five sound stems, final visual QA including remaining reference-only scenes, 3D refinement, departure and exterior accident footage, security and end-to-end production QA. No paid API or service connection.
- Apply after Seek & Aircraft Review 01 delta. Review in Admin Technical Preview. Run `node tests/player-logic.test.cjs`, `python tests/seek-browser.test.py`, and `python tests/opening-browser.test.py` (Playwright/Chromium). Offline rendering: `python tools/render-opening-review.py` (Pillow, numpy, FFmpeg and local fonts; fonts not distributed).

## 2026-12-10 — Job 04 / Departure Review 01
- Added fictional Bali-inspired apron photo (native 1672×941), 14-second silent Scene 04 review MP4, offline photo compositor and three review stills. Aircraft color scheme approximates opening; airborne section reuses the exact opening cutout with independently moving sky/cloud background. Camera crops and cutout animation do not reproduce actual boarding, pushback, runway rotation or articulated 3D climb. The apron does not represent verified DPS infrastructure. Rejected generated storyboard poster rather than using it as footage.
- Added Scene 04 reviewMedia mapping to the existing Admin Technical Preview mechanism. No changes to production paths, 15-scene timing, dialogue, seek engine, CSS/HTML, scheduler, authentication, Firebase, or deployment. Three Admin-only review clips; four production MP4s and 17 audio files still missing. No new 3D model refinement or Scene 10 exterior footage. No paid API dependency.
- FFprobe verifies 14.000 seconds, H.264/yuv420p, 1280×720, 24 fps, 336 frames, no audio. Node syntax and mocked regression tests PASS (including review seek offset, scheduler and Guest). Chromium actual MP4 decode, paused seek to Scene 04 at 8.5 seconds and resume PASS using in-memory media and mock authentication; native mouse/keyboard seek and fullscreen PASS. Production HTTP/auth/audio and mobile touch remain unverified. No GitHub or deployment action taken.
- Apply after Job 03 delta. See assets/review/DEPARTURE-REVIEW.md. Next: complete actual departure motion and exterior visual, audio assets and final QC before public deployment.

## 2026-12-10 — Job 05 / Exterior & Incident Transition Review 01
- Added two fictional exterior storm plates (native 1672×941) and a reproducible 11-second silent Scene 10 photo montage (1280×720, 24 fps). Camera drift, cut between distinct viewpoints, gradual darkening and reveal of the existing aftermath reference support continuity review. No claim of actual aircraft movement, continuous 3D orbit, runway overrun or impact rendering; the approved storyboard remains the target. The original GLB remains unchanged. Rejected unrelated cockpit generation. Scene 11/12 still low-resolution storyboard references; no graphic casualties.
- Scene 10 now has an Admin Technical Preview fallback. Production paths, all 15 scene boundaries, all dialogue, player/seek implementation, CSS, HTML, scheduler, authentication, Firebase, GitHub and hosting settings are unchanged. All four planned video scenes now have review alternatives; all four production MP4s and seventeen audio files remain missing. Review assets do not pass the production gate. No paid API or third-party subscription.
- Node syntax, mocked player regression, actual H.264 Chromium decode and paused seek to 01:33.5 (4.5s local) with resume PASS; native range mouse drag, keyboard and fullscreen PASS. Existing scheduler, Guest and deterministic blur regressions pass in mock. Authentication simulated; in-memory media transport, not HTTP deployment. Audio quality, mobile touch, production security, and final artistic quality remain unverified.
- Apply after Job 04. See assets/review/INCIDENT-REVIEW.md. Offline render: python tools/render-incident-review.py. Next: offline voice production and sound design, then address remaining visual motion and quality gaps, full integration and deployment security before release.

## 2026-12-10 — Job 06 / Sound Design Review 01
- Added three 150-second original procedural filtered-noise sketches for cabin/environment ambience, rain/thunder-like weather and broad radio/transition effects. File-backed MP3 only, no browser oscillator, voice synthesis or claimed field recording; artistic review only. No music, human atmosphere or dialogue substitute.
- Added reviewSrc mapping to three stem slots, optional probing for Admin, and mixer selection with production file precedence. Technical Preview only; reset removes review sources; production readiness, Guest, scheduling, master scene timings, HTML/CSS and authentication unchanged. Static media paths are not access-controlled.
- Added a local FFmpeg mastering utility, source placement cues and licensing template. It accepts approved recordings or role-specific local Piper models and stages twelve voice WAVs and five 150s MP3 stems; it refuses missing approval and overlength dialog. No automatic production promotion, online calls or model downloads. Neural models and recorded source material unavailable here; no actual voice produced.
- Node syntax and regression tests PASS. Actual Chromium MP3 decode, paused scrub, seek to 82.5s, resume, mute/unmute and reset PASS with mock auth and in-memory media. Offline 17-output pipeline and missing-rights gate PASS using disposable synthetic fixtures only. Final sound, licensed source selection, neural synthesis, HTTP deployment and full artistic QC pending.
- Apply after Job 05. Four production videos and seventeen production audio files still missing. No GitHub/deployment action, no paid API dependency.

## 2026-12-10 — Job 07 / Integrated Cinematic Review 01
- Replaced Scene 11 PDF reference with a fictional non-graphic aftermath plate (native 1672×941, still below Full HD); regenerated the existing 11-second Scene 10 review cutaway for continuity. Scene 12 still uses the low-resolution PDF reference. Rejected generated poster instead of introducing a wrong frame. No claim of continuous 3D orbit or actual impact/aircraft motion.
- Added reproducible offline integrated export from the single 15-scene, 150-second master timeline, four review MP4s and eleven stills, approximate camera drift/defocus and closing fade, original persistent disclaimer and three procedural audio stems. No recorded dialogue, music or human atmosphere; optional subtitle track and separate SRT are unrecorded storyboard text. Offline export is separate from website delta, not actual browser capture; browser FX not reproduced.
- Node syntax and mocked player regression PASS. Native Chromium actual-media test PASS for all 15 paused scene seeks, simultaneous H.264 and three MP3 streams after seeking, schedule/production gates and reset, using mock auth and in-memory transport. HTTP production, mobile touch and artistic acceptance remain unverified. Production asset audit: 1 format OK (not artistic approval), 10 below target, 21 missing (four clips and seventeen audio files). Release remains blocked; no review media promoted.
- No runtime/HTML/CSS/authentication/Firebase/Netlify changes, no paid API, no GitHub/deployment action. Apply after Job 06. See assets/review/INTEGRATED-REVIEW.md; regenerate with `python tools/render-integrated-review.py --output ../SCN01-integrated-review.mp4` and test with `python tests/integrated-browser.test.py`. Production audio/aircraft motion, remaining picture refinement and operational validation/security remain open.

## 2026-12-10 — Deployment media recovery / cumulative delta
- Investigated user screenshot showing Scene 09 missing-media fallback with subtitles and no audible sound. This proves player is active but media loading failed for the scene; exact live HTTP cause is unconfirmed without deployment URL/network log.
- Replaced HEAD-only media probing with HEAD followed by ranged GET on failure. Rejects HTML responses and empty content, records per-path HTTP/type errors. Admin standby and Technical Preview footer show visual/sound/dialogue file counts; missing-media screen reports path and failure reason. No change to scene content, timing, audio engine, scheduler, Guest limit, authentication, Firebase or hosting configuration.
- Cumulative delta contains all changed/new files since the supplied original package, including all 15 review visuals and three review sound stems. No voice, music or human-atmosphere file invented; production gate unchanged. Added deployment instructions and offline package completeness check. No paid dependency or deployment action.
- Node mock regression PASS including HEAD rejection with GET recovery, 15/15 visuals, 3/5 stems, 0/12 voices, scheduler and Guest. Chromium actual in-memory media decode, all 15 seeks and three MP3s after seek PASS with mock authentication. Live Netlify root, HTTP headers, playback and credentials not validated.

## 2026-12-10 — Media transport recovery (Job 07 hotfix)
- Baseline: user-supplied `aerosim-main.zip` (archive commit 0d7c1d61a4b8091d4024fd130e898eacca4eca38). All 11 PNG, 4 review MP4 and 3 review MP3 files are present; no asset replacements needed.
- Fixed the media inventory dependency on fetch(): use native image/media loading directly on file URLs; retry via native browser media elements when HTTP probes throw a transport error. Retain production readiness and Guest/scheduler gates; failed native loads remain unavailable. No change to timeline, audio mixer, styles or authentication.
- New regression: Chromium actual image/MP4/MP3 bytes with all fetch requests deliberately throwing TypeError; all 15 visual seeks and three simultaneous MP3 tracks at 02:04 passed. Native loads and errors are real; test transport is in-memory and authentication simulated. Direct file:// and localhost browser navigation blocked by test environment; real deployment still unverified.
- Existing Node player regression and review inventory checks passed. Recorded dialogue, music and human atmosphere still absent.

## 2026-12-10 — Job A / Flight Visual Reconstruction R01
- Baseline: user-supplied complete repository `aerosim-main.zip`, with the last Media Transport Hotfix applied. Netlify Deploy Preview reported working by owner. All fifteen original timecodes, EX 2026 DPS–CGK, script, disclaimer and production filenames retained. No new portal features or unrelated changes.
- Replaced the active Admin Technical Preview photo/MP4 path for scenes 01–06, 09 and 10 with a self-contained WebGL/Canvas 3D renderer driven solely by the existing master timeline. The existing fictional GLB is packaged as reusable mesh data, with simple landing gear, runway/terminal/terrain, tug, independent aircraft and camera transforms, and bounded frame rate. Canvas CPU projection is used if WebGL initialization is unavailable. Prior review MP4s remain in the repository but are bypassed for these scenes during Admin review. Production and Guest gates remain unchanged.
- Scene 04 now stages apron, pushback, takeoff roll and climb; scenes 05/06 retain wing/pilot interior while removing the old baked window exterior and animating the replacement weather. Scene 09 descends toward a fictional runway from above ground; the camera transitions to a continuous exterior pose at the Scene 10 boundary. Scene 10 uses moving aircraft and camera, then a localized haze/glow and aftermath transition. This is stylized illustrative animation, not validated flight dynamics, a photorealistic CGI crash or a model of the real airport. Boarders, final asset quality and the FAC preparation cutaway remain outstanding; do not count as accepted production.
- Increased visible rain and emergency-light intensity; replaced the small Scene 12 PDF reference with a new fictional non-graphic emergency response plate. The proposed FAC cutaway generation did not match the requested format and was excluded. Original narration and captions remain unchanged.
- Tests: Node legacy player regression passed; Chromium native-media regression exercises the actual Canvas 3D fallback, deterministic time sampling, scene seeks, phase movement, real draft MP3 resume and production/scheduler protection. WebGL was unavailable in the test environment, so its path and live Netlify performance remain unverified. No production media promotion or actual DP deployment performed. Existing three draft sound stems and missing 12 dialogue/2 review stem slots are unchanged: audio reconstruction belongs to Job B. Manual deployment only; no paid API; no CSS overrides.


## 2026-12-11 — Job A / Flight Visual Reconstruction R02
- Baseline: Job A R01, reported working on owner Netlify DP. Scope restricted to arrival/incident continuity and fullscreen. Scene 07 remains the fictional ATC controller; original story, timings, opening, departure and other picture assets are unchanged.
- Scene 09 uses a single arrival runway with consistent cockpit view through the end of approach. Separate arrival mesh removes the extra slab and separates apron/service area from the runway; generic terminal structures, tower, windows, apron equipment and neighborhood lights add airport context. Arrival-only fog/lighting refinement is shared by WebGL and Canvas 3D; departure geometry is preserved.
- Scene 10 begins at exactly the last cockpit camera world position, holds that position and viewing direction while the aircraft advances, and uses a short occlusion dissolve to avoid near-plane interior geometry. The next shot cuts to a second stationary camera and pans (no chase). Existing aftermath plate retained; collision remains stylized and not a physical simulation.
- Fullscreen now fills the viewport; controls overlay the film, auto-hide after 3 seconds idle, and return on interaction. Active seek/keyboard controls protected; caption/disclaimer reposition with footer height. Landscape covers while preserving aspect ratio; portrait contains. No additional CSS cascade overrides or !important rules.
- Node syntax and existing player-logic regression passed. Actual Chromium Canvas 3D/native media regression passed all scene seeks, held-camera assertions, deterministic rendering, fullscreen viewport/overlay/idle-hide/reveal/keyboard seek/exit, real draft audio resume and schedule guard. Mock auth and in-memory media; WebGL and live Netlify are not verified. Audio engine, existing audio files, auth, Firebase, timeline, seek logic, scheduler and deployment configuration untouched. No paid APIs; no GitHub action. Review-only, not production approval.

## 2026-12-11 — Job B / Audio Reconstruction R01
- Baseline Job A R02. Restored the exact original Job 03 MP4s for opening scenes 01–02 (SHA-256 matched original source); Scene 03 retains its title picture. Reconstruction renderer now owns only scenes 04, 05, 06, 09 and 10; the R02 approach, stationary camera and fullscreen CSS are unchanged. No new visual assets or unrelated portal changes.
- Replaced review ambience/weather/SFX and added original synthesized instrumental score and human-atmosphere approximations, all 150-second file-backed stereo MP3s. Cue-driven emphasis: music at opening, tension build-up, thunder, generic layered sirens, editorial impact, radio clicks, distant synthetic cries/sobs and solemn ending. All effects are synthesized locally, not field recordings or actual human distress. Added offline 12-clip eSpeak dialogue in six voice variants (ID/EN) with channel filters and validated clip duration against original cue; not neural or human acting. All remain Admin review-only. No production assets promoted. No paid API or external runtime dependency.
- Fixed scene boundary audio interruption: scene changes no longer force a seek on continuous stems. Hard resync only on explicit start/seek or large drift; small drift uses bounded playback-rate correction. Dialogue switches independently. Separate sound/dialogue mute, pause, seek, reset and ducking retained. Review voice paths are inventoried separately from production files; production/scheduler/Guest gate unchanged. Expected 15/15 visuals, 5/5 review stems, 0/12 production voice files, 12/12 synthetic draft voices.
- Verified 12 WAV durations fit their cue and 5 MP3 decode to 150 seconds. Node regression and package inventory passed; native Chromium test passed five real stems, original opening MP4s, zero stem seek events across 7s cut, all 12 draft voice seeks/playback, independent mute toggles, reset and scheduler gate, with mock auth and in-memory transport. Listening/artistic approval, actual DP and replacement with approved professional voices/recorded Foley remain outstanding. Freesound CC0 candidates found but DNS/network download unavailable; none bundled. Manual deployment; delta only; single HISTORY.md; no HTML/CSS/auth/Netlify config change.

## 2026-12-11 — Job B / Dialogue Clarity R02
- Owner accepted R01 music and effects, reported a doubled/echo-like dialogue. Inspected installed eSpeak variants: m2 uses echo 130/15, f3 120/10, f2 140/10 and f4 130/15. Isolated temporary copies of all six variants now explicitly disable echo. Regenerated all twelve mono synthetic review WAVs with slightly wider radio/HT and hotline filters and lighter compression. Role, text, cue, duration limits and file paths unchanged. Voice synthesis is still eSpeak, not neural or human speech; listening acceptance pending.
- SHA-256 checks confirmed all five approved R01 source stems are byte-identical. No runtime mixer, visual, opening, timeline, UI, fullscreen, scheduler, authentication or deployment changes. Optional offline review mix regenerated from existing stems and new WAVs; never used by player. Generator supports --voice-only; system eSpeak install is not altered.
- Node player regression and media inventory passed; all twelve new WAV files fit original cue durations, mono 32 kHz, and are changed vs R01. Chromium passed actual original opening playback, continuous stems at 7s boundary, inventory/gate and dialogue playback for scenes 03–08; browser run then reached tool timeout, remaining dialogue browser assertions not completed. Actual DP and listening evaluation remain pending. No paid dependency; no direct GitHub action. Delta only; single HISTORY.md.

## 2026-12-11 — Job B / Browser Dialogue & Departure Tracker R03
- Owner reported persistent dialogue echo; approved R01 music and sound effects and original opening MP4s remain frozen. Baseline Job B Dialogue Clarity R02. Replaced Scene 04 only in Admin Technical Preview with an original, offline Canvas flight-tracking display. Schematic hand-drawn Java/Bali map, DPS–CGK route, deterministic aircraft marker, compressed fictional telemetry (phase, altitude, FL, ground speed, track, remaining time). Scene 04 remains 20–34s, transition to existing Scene 05 storm at 34s. Route remains incomplete at the weather cut; no actual flight tracking, navigational accuracy, or real airport movement claimed. No changes to approach/incident camera or original opening.
- Added optional native browser speech in Admin review. Automatic chooses production WAV when present, otherwise matching-language browser voice. Browser-only, recorded-only and existing draft options; six independently selectable roles filtered strictly by Indonesian/English language. Preferred gender guessed from voice names and manually selectable; actual installed voices vary. No simultaneous WAV and browser dialogue. Stop/mute/seek cancel utterances; resume/seek estimate a word offset (native Web Speech has no time-seek API). No browser speech export, captured WAV, storage, radio filtering or caching promised. Some device-provided voices can require internet; no paid integration. Production, Guest and scheduler gates unchanged. External voice prompt and CSV now match all 12 canonical source cue filenames, exact texts, languages and maximum durations; they supersede the earlier informal prompt.
- Node syntax, existing player regression, new tracker/voice unit tests and Chromium Canvas/controls tests passed. Browser speech, auth and media transport were mocked; no real installed voice listening test or live DP verification. Frozen opening MP4s, five review stems and R02 dialogue WAVs byte-identical; no new audio files. UI voice settings are outside the film; existing fullscreen CSS and seek logic preserved. No authentication, Firebase, deployment or timeline changes. Delta only, manual deployment, single HISTORY.md.

## 2026-12-11 — Integrated Landing & Sound Effects Refinement R04
- Baseline Job B R03. Owner accepted improved browser dialogue; original opening, departure tracker, dialogue source/voices, music, ambience, rain stem, controls, fullscreen, authentication, scheduler and deployment configuration frozen. No timeline duration change or production asset promotion.
- Arrival renderer: ground and projected runway/airport lights are composited first, then opaque airframe/gear. This fixes the previous screen-space lights overlay through fuselage; Canvas arrival triangles use seam sealing. Short masked lateral camera reveal begins at final cockpit pose, keeps longitudinal position fixed, then holds all coordinates while the aircraft advances; second fixed camera pans and adjusts lens to maintain framing. Body, wing and tail are progressively visible; no chase translation or transparent aircraft dissolve. Stylized approach/incident continuity retained; after impact a dip to darkness cuts to existing aftermath plate. Fictional timing and geometry, not a physically validated crash.
- Arrival airport gains illustrative low terracotta-roof pavilions, tropical planting, glazed concourses, jet bridges, apron aircraft silhouettes, service equipment and high-mast lamps. General architectural inspiration: AKDN Landscaping of Soekarno-Hatta Airport (https://the.akdn/akdn/en/how-we-work/our-agencies/aga-khan-trust-culture/akaa/landscaping-soekarno-hatta-airport) and publicly described terminal architectural character; no actual airfield layout represented. Departure tracker and opening unaffected. Visuals still simulator-style.
- Rebuilt two 150-second review stems, SFX and human atmosphere, with separated wail/yelp/two-tone siren passes and gaps, sharper thunder crack and rolling bass, landing contact and layered editorial impact, separated synthesized screams, sobs and breaths. Offline review mix includes stems only (not browser dialogue). Original eSpeak WAVs, voice engine, music, ambience and rain stems byte-identical. Original SFX intro waveform reused before 34s with re-encoding/limiting. All new sounds are original synthesized Foley, not recordings; natural human sound acceptance remains pending. Verified CC0 candidate siren/scream/cry sources but download failed (DNS). No external runtime dependency or paid API.
- Tests: Node player/voice/tracker regression and review inventory passed. Actual Chromium Canvas 3D, five native stems, scene seeks, deterministic frame, camera hand-off/hold, pause and scheduler gate passed with mock authentication and transport. WebGL initialization failed in test environment and used fallback, so WebGL and actual Netlify DP need owner validation. Audio waveform measurements: SFX RMS at 36–39s +2.5 dB, 81–84s +1.5 dB, 97.82–100s +5.8 dB; siren gap 104.9–105.3s silent in SFX stem; human atmosphere RMS 99.9–111s +4.0 dB. Sum of five stems at configured review gains peaks below 0.73 (excluding voice). Measurements do not establish perceived sound quality. Delta only; single HISTORY.md; manual deployment.

## 2026-12-11 — R05 / Owner-supplied sound effects
- Baseline R04. Owner supplied 14 MP3 effects and reported no usable external AI voice recordings; browser dialogue remains unchanged. Audited all fourteen files with FFmpeg decoding, duration, RMS/envelope and spectral-band analysis; used ten source files in 33 cue placements. The supplied thunder file contains audible material primarily in the first approximately 16 seconds. Short fire truck and other siren clips selected instead of using the five-minute police siren loop. Original asset provenance and redistribution rights not established; confirm before public release.
- Rebuilt the existing 150-second `sound-effects-review.mp3` and `human-atmosphere-review.mp3` using excerpts from supplied thunder, impact, sirens, screams and crying files. Main fire truck siren passes have fades and gaps; layered other sirens used for spatial variation. Screams begin after the existing editorial impact cue (97.82s); crying and siren presence fade toward the Station Manager/ECC dialogue. Prior synthetic sirens, thunder, impact and human vocal effects are not mixed underneath the replacements. Existing early SFX waveform retained (lossy re-encode), short radio clicks and landing contact regenerated. Music, ambience and weather/rain stem files remain byte-identical. No change to existing gains, browser voice, original opening, flight tracker, visual engine, fullscreen, seek bar, scheduler, authentication, or Netlify settings.
- Replaced optional offline mix with the five-stem R05 review (without browser speech). Added reproducible offline mix tool and cue/source manifest; original MP3 source files not duplicated into repository. All output stems decode to exactly 150 seconds, 48 kHz stereo encoded MP3; analysis resampled to 32 kHz. Combined five-stem peak before offline limiter ~0.829; excludes live dialogue. Node player and tracker/browser-voice mock regressions and media inventory passed (15 visuals, 5 sound stems, 12 draft voice files, 0 recorded production voices). No new browser/live Netlify or subjective listening acceptance claimed. No production gate change. Delta only; single HISTORY.md; manual deployment.

## 2026-12-11 — R06 English Exercise Playback & Opening Identity Handoff
- Baseline R05. All twelve dialogue cues rewritten in concise English; English-only browser voice selection by character, spoken acronym forms separated from display captions. Removed obsolete synthetic draft playback from the current dialogue selection. OCC replaces Head Office/HO labels; ERP is already active, FAC activation requested separately. English subtitles, disclaimer, portal and scenario descriptions. Authentication changes limited to wording; no change to authentication mechanism.
- Normal Play Simulation and scheduler now use the existing approved R05 media and reconstructed flight renderer; readiness requires usable visuals/stems and matching English voices or recordings. Guest 25-second UI limit retained. Technical Preview is hidden. Browser voice timing follows actual speech completion; if a line overruns, hold the outgoing scene and caption, pause backing stems, then resume the nominal timeline. The actual exercise may exceed 150 seconds. Stalled speech is stopped with a visible pause notice. Explicit seek/pause/reset remain intentional interruption controls. Browser voice quality and scheduled autoplay depend on the device.
- Opening Creative Pack delivered separately: 14-second six-frame brand-only storyboard, vector and transparent PNG marks, AERO-SIM / Aviation Simulation Platform and MF Studio, external silent MP4 handoff. Original opening video remains unchanged pending replacement. No change to music, supplied R05 sound effects, existing visual assets, tracker, camera, CSS/fullscreen or Netlify configuration.
- Verification: JavaScript syntax checks and Chromium actual file decoding/playback of original opening and five stems, normal playback/scheduler availability, delayed English speech completing without scene-boundary cancellation, English OCC/ERP captions, seek/pause/reset and exclusive voice source. Authentication/transport/speech were mocked; native spoken audio, actual scheduler start and DP/WebGL not certified. Existing legacy tests encode old technical-preview/Indonesian behavior and are not evidence of R06 compatibility. New R06 browser test supplied. No claim of secure public production; validate licensing of supplied effects. Delta only, one HISTORY.md, manual deployment.

## 2026-12-11 — R07 Scheduled Countdown, Common Opening & Supplied Audio Refinement
- Baseline R06 + all previous approved deltas. Generic scheduled pre-roll overlay for both Relative Delay and Exact Time: at T-10 seconds display a large second counter, 10 through 01, replacing standby on the cinema stage. Countdown is outside the film timeline; fullscreen controls hidden during count, cancel available, manual start unchanged. Shorter delays show their actual remaining seconds; scheduled start missed if tab inactive or readiness lost. No automatic fullscreen request outside user interaction. Reusable player component for later scenarios, not a separate scenario timer.
- Owner supplied `gemini_generated_video_230d0847.mp4` (10.0267s including audio, 1280x720, 24fps). Retimed picture to 14 seconds, preserving the complete supplied animation and MF Studio credit; encoded one silent H.264 MP4 at `assets/media/aerosim-opening.mp4`. Existing approved music/SFX remain the soundtrack. Two editorial cues share one source and continuous video playback; scene 02 uses a 7-second offset and no reload on normal boundary. Original fallback clips remain available. Nominal 150s and Guest 25s preserved.
- Scene 06 (and same copilot cutaway in Scene 05) now draws the original intact photo, retaining the native windshield edges, face and headset; animated rain/lightning are constrained to an interior glass region. Removed hard hole from the copilot portrait only. Existing approach/aircraft geometry and camera motion unchanged. One warm exposure bloom begins at existing impact cue 97.82s, peaks after 65ms and fades by 98.34s; no repeated strobe.
- R07 effects stem generated from owner-supplied files. BOA is first emergency siren, starts 100.6s, complete decoded 14.952-second recording including tail, only brief anti-click fades; subsequent fire/police passes follow. Existing manual pauses and R06 dialogue hold may pause the continuous timeline; no clip truncation at normal scene cuts. Added quiet filtered background layer from supplied Mayday file at 44.75–56.5s; browser dialogue and English script unchanged. Reinforced supplied impact with controlled low-frequency emphasis and limiting; effects RMS +3.03 dB over 97.82–99.8s vs R05. Measured combined five-stem peak ~0.9303 before offline limiter, excluding live speech. Music, ambience, weather, human atmosphere, tracker, browser voice, auth and Netlify settings byte-identical. Sound rights unverified.
- Chromium test with real decoded assets through blob transport, mock auth and speech: relative 10→01 countdown/fullscreen, scheduled opening, no reload at 7s, exact-time start/cancel, opening seek at 8.5s, Scene 06 and impact rendering, no page errors. Local HTTP navigation blocked by environment policy; actual WebGL/DP, device autoplay policy and subjective mix quality pending. Test and source cue manifest included. Delta only; single HISTORY.md; no direct GitHub changes.

## 2026-12-11 — R08 Firebase Authentication & Guest Preview
- Baseline R07. Configured supplied Firebase web project via existing compat SDK plus Firestore. Removed hardcoded Admin credentials and application-defined session role; legacy role token is cleared. Firebase Email/Password with SDK session persistence, server-only `users/{uid}` role check (`role=admin`, `active=true`) on Admin login and page initialization, rejection of missing/inactive roles or failed verification, sign-out and password reset email controls. No Analytics or new build dependency. Firestore role rules provided for owner review/publish; no Firebase resources changed remotely. Role recheck on page load/login, not immediate live role revocation.
- Guest preview no longer requires English speech or all five sound stems; visuals still required. Subtitles remain visible without an installed voice, optional audio errors do not halt Guest, and Guest uses a strict nominal 25-second playback limit without dialogue hold, watermark and replay. Admin media/voice readiness, full playback and scheduler retained. No change to approved media, audio, CSS, opening, camera, flight tracker, countdown, timeline, or Netlify build configuration.
- Static full media remains publicly retrievable if hosted on a public Netlify deployment. UI role/preview controls are not a security boundary for files; private server-authorized media delivery is a separate requirement before confidential public access. Firebase and reset email not tested live. Owner setup guide and focused mock/Chromium tests supplied. Delta only, single HISTORY.md, manual deployment.
- Verification: R08 authentication VM mock tests passed (authorized login, wrong/missing/inactive role, server-read failure, reset request, authenticated reload, logout and missing SDK); R08 actual Chromium guest preview with no audio/English voice passed (opening, subtitle, watermark, hidden scheduler, strict 25-second stop and replay); R07 Chromium regression passed (relative/exact schedule, countdown, cancellation, original continuous opening, fullscreen, seek, cockpit and impact). Browser transport/auth/speech mocked; live Firebase/Netlify acceptance pending.

## 2026-12-11 — R09/R10 Google Login & Role Workspaces
- Replaced Admin-only login with common Google popup / email sign-in and server-verified Admin/User/Guest role resolution. New verified users enroll transactionally as active ordinary users; existing roles retained. Live server profile observer invalidates affected open pages on role/status changes.
- Added role-specific dashboard overview and Admin user management (paged list, activate/suspend ordinary users); role assignment remains owner-managed in Firebase Console. No destructive operations.
- User now shares approved full playback controls, scheduler and personal voice selection with Admin. Guest remains limited to watermarked 25-second preview. Explicit online save/load for per-user voice preferences. No app local cache.
- Added restrictive Firestore rules for enrollment, admin user status changes and private preferences. Owner must review and publish rules; live Firebase authorization and OAuth not verified. Public static media remains outside this security boundary.
- No changes to media, opening, timeline, audio engine, flight geometry, countdown or deployment settings. Delta only. Tests: mocked identity/roles and browser dashboard, User/Guest playback using real media and mocked speech/auth. See R09-R10-SETUP.md.


---

## Archived development and setup documents

The following documents are retained in full as historical records. Original file paths are identifiers only; the files are to be removed from the repository. Use current guidance at the top of this document.

---

### Archived source: `DEPLOY-RECOVERY.md`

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

---

### Archived source: `R04-REVIEW.md`

# AERO-SIM R04 — Integrated landing & sound effects refinement
Apply files from this delta to the root of the Job B R03 repository, replacing only matching paths. Commit and push to the existing development branch. No Netlify settings changes. Use Admin Technical Preview and Browser voices as before.

Review points: 01:24 and 01:28 final approach; 01:29–01:33 cockpit reveal and receding aircraft; 01:34–01:39 fixed-position exterior pan; 01:37.82 editorial impact; 01:40–02:00 separated cries and siren passes; 02:00–02:15 HT dialogue and background sirens. Start with moderate volume. Music and browser voice settings unchanged. Opening is still the original two MP4s.

Scope: one renderer JS, two live review audio stems, optional offline mix, reproducible audio tool, one browser test, this note and existing cumulative HISTORY.md. No new production audio or flight validation. Browser test runs using Playwright/Chromium with mocked auth and in-memory transport; actual WebGL DP must be verified. No additional CSS, external runtime dependency or paid API.

## Known limitations
- CGK-inspired buildings are fictional illustrative geometry, not actual airport layout. Canvas and WebGL styling differ. Collision remains a stylized editorial transition. No claim of photorealism.
- Human distress sounds are synthetic approximations; not recordings. If naturalness still fails, these CC0 candidate sources can be downloaded manually and supplied for editing (not bundled, not linked from the runtime):
  - https://freesound.org/people/theblockofsound235/sounds/350949/ (ambulance passing wail/yelp)
  - https://freesound.org/people/analogchill/sounds/35716/ (studio scream)
  - https://freesound.org/people/ShangusBurger/sounds/764188/ (crowd sobbing)
  - https://freesound.org/people/galora/sounds/319019/ (crying)
- Download attempt in production environment failed due to DNS. Verify asset license and suitability before replacing. R04 stays in review; browser speech cannot be captured through standard Web Speech API. The offline review mix does not include dialogue.

---

### Archived source: `R05-REVIEW.md`

# R05 — Owner-supplied sound effects

Apply the ZIP to the root of the existing R04 repository. Commit and push to the same development branch, then use Admin → Technical Preview with Browser voices. Do not change Netlify build settings. The source MP3s are not needed during playback.

## Review points (master timeline)
- 00:35.95 onward: supplied thunder excerpts, with different intensity and fades.
- 01:21–01:29: stronger thunder excerpts in final approach.
- 01:37.82: supplied boom impact with its decay.
- 01:40–01:45: supplied screams; initial fire truck siren.
- 01:43–02:00: overlapping distinct crying excerpts, separated siren passes.
- 02:00–02:15: quieter background sirens and intermittent crying under Station Manager. ECC transition remains as before.

Files changed: two live review stems, optional offline mix, cue manifest, offline source processing tool, HISTORY.md and this note. No production promotion or runtime code changes. The five-stem audio review does not include browser TTS. Clear browser cache if DP still serves prior MP3s.

Source sounds were supplied by the owner. The individual license terms and original recording/generation method are unknown. Verify rights before publishing or distributing; the manifest records filenames, hashes, and excerpt placements. Four redundant/less suitable sources were not used. The original source files are not copied into the delta. Keep them separately if future offline regeneration is required.

The mix was validated by signal analysis and decoding, not a complete subjective listening test. Browser speech is device-dependent and can affect perceived relative volume.

---

### Archived source: `R06-RELEASE.md`

# R06 — English dialogue and exercise playback

Apply this delta over the complete R05 deployment, preserving every existing asset. No build or Netlify configuration change. The 150-second scenario is now available through Play Simulation when media and English voices are available. The Guest experience remains limited to 25 seconds in the UI. Schedule playback only after a successful manual sound check on the actual device; browsers may block automatic media or speech. Keep the tab active during the exercise.

## Opening replacement
The Creative Pack is a separate production handoff, not footage. Keep the current opening until the new two 7-second silent clips are ready. Place the new H.264 files in `assets/media/shot_01.mp4` and `assets/media/shot_02.mp4`; the normal media selection prefers them over the existing opening clips. Use 1920 x 1080 at 24 fps. Do not embed music, dialogue or a second disclaimer. The master timeline supplies audio and the English disclaimer.

## English dialogue
Use Automatic or Browser voices. English voices are selected per character; availability and naturalness depend on the device. No old synthetic dialogue is used. The optional replacement recording names, lines and nominal durations are listed in `assets/SCN01-EN-VOICE-MANIFEST.csv`. Place clean English WAV recordings in `assets/audio/` using those names. The companion SRT uses nominal timing and is for offline editing only; the player displays English captions based on its active speech. If a slow utterance crosses a scene boundary, the player holds the outgoing scene, pauses the backing tracks and resumes at the next boundary after speech finishes. A stalled utterance triggers a pause rather than an indefinite hold. The real running time can exceed 150 seconds; the fixed Guest preview cutoff still applies. Seek resumes live browser speech approximately.

## Release gate
Native Chromium media playback and controls were checked with mocked authentication, transport and speech callbacks. Actual device English voices, scheduled autoplay, WebGL and live Netlify Deploy Preview still need acceptance testing. The existing client-side authentication and static media hosting are not a secure production access-control system. This release is suitable for controlled exercise testing, not verified for public production deployment. Check the licenses for supplied sound effects before publication. No direct GitHub or Netlify changes.

---

### Archived source: `R08-FIREBASE-SETUP.md`

# R08 — Firebase Authentication and Guest Preview

Apply this delta over R07. Netlify remains a static site: production branch `main`, base and build command blank, publish directory `.`, no Functions directory. No npm install is required for this revision; the existing pinned Firebase compat SDK is used, now including Firestore. Analytics is not enabled in this revision.

## Owner setup (before deploying the delta)

1. In Firebase Console open the `aero-sim-8ef01` project. Under Build → Authentication → Get started / Sign-in method, enable Email/Password (not email link). Under Users, add the intended administrator with an accessible email and a new unique password. Do not reuse the old bundled development password; it was visible in source history.
2. Copy that user's UID from Authentication → Users. In Build → Firestore Database, create the database if not present (production mode; choose location appropriate for your project). Create a collection named `users`, then a document whose ID is the exact UID. Set `role` (string) to `admin` and `active` (boolean) to `true`.
3. In Firestore → Rules, review `firestore.rules` in this delta. If this is an empty dedicated database, publish it. If the database already has other collections/rules, merge the `users/{uid}` rule carefully; do not replace or delete existing data/rules blindly. Remove any overlapping permissive rules that allow users to write their own role. The included standalone rules deny all other client data access. No Firestore write is performed by this app.
4. Authentication → Settings → Authorized domains: add `deploy-preview-1--aerosim-1.netlify.app` (or the actual DP hostname), `aerosim-1.netlify.app` if used, and your production/custom hostname when applicable. Enter hostnames without scheme/path; localhost only if testing locally. No need to share account credentials or a service-account key.
5. Authentication → Templates: review Password reset email; the default hosted reset flow is sufficient. The administrator can use Forgot Password on login or Reset Password in the dashboard; the email link opens the password reset flow.
6. Apply the delta to the existing development branch and push to DP. Reload (Ctrl+Shift+R). Test a registered administrator, a registered account without an active Admin role (denied), wrong password, sign out, reset email, and passwordless Guest preview. Check that only Admin can see the scheduler and that Guest replay/seek stops at the nominal 25-second limit.

## Important boundaries

- No password or role claim is stored by application code. Firebase SDK persists its own authentication state for the tab/browser session. An Admin role must be confirmed by a server-only Firestore read on page load and login; role changes take effect when access is rechecked (reload/sign in). This is not real-time role revocation or server-side media authorization.
- Firebase web configuration is public client metadata; never expose service-account private keys. Restrict API usage appropriately and maintain restrictive Firestore rules. The old default password is removed from runtime configuration, not from existing Git history.
- Guest has no Firebase account requirement. The preview uses the first 25 seconds of the timeline and watermark, and can play with subtitles if English speech is unavailable or sound media is missing. Admin readiness remains strict.
- Existing media, audio stems, full scenario scripts and renderer are still static files served by Netlify. Guest duration/watermark/scheduler restrictions are application UI controls, NOT an access-control boundary for those files. Do not expose confidential exercise assets in a public deployment. A separate public teaser and server-authorized private media delivery are necessary if access to full content must be technically restricted. This delta does not implement these services.
- The supplied Firebase project has not been accessed or modified. The owner must enable Auth, add the user and role document, and publish appropriate rules; live login and reset email delivery have not been tested.
- The player and Firebase login require network availability on initial access; browser voice availability is device-dependent. No paid API has been added.

## Verification

`node tests/r08-auth.test.cjs` exercises mocked sign-in, role allowlist, fail-closed authorization, reset request, guest availability and sign-out. `python tests/r08-guest-browser.test.py` exercises actual opening decoding, Guest playback without speech/stems, subtitles, watermark, replay and the nominal 25-second limit in Chromium with mocked transport/auth. Actual Firebase Console setup and Netlify DP acceptance remain owner tasks.

---

### Archived source: `R09-R10-SETUP.md`

# R09/R10 — Google Sign-In & Role Workspaces

Apply over R08. Static Netlify settings remain unchanged (main, blank base/build command, publish `.`, DP enabled). Uses the same pinned Firebase compat SDK. No paid API, Storage, Functions, or billing change is required.

## Owner configuration before deployment
1. Firebase Console → `aero-sim-8ef01` → Authentication → Sign-in method → enable Google, choose a project support email and public-facing project name AERO-SIM. Keep Email/Password enabled if needed.
2. Authentication → Settings → Authorized domains: add actual DP and production hostnames, e.g. `deploy-preview-1--aerosim-1.netlify.app` and `aerosim-1.netlify.app`. Use hostnames only. Allow Google sign-in popups. If an existing identity has a different credential, sign in using its existing method; this release does not implement account linking.
3. Firestore → Rules: review the supplied `firestore.rules`. For a dedicated empty database, publish the new rules. If you have other data/rules, merge carefully, retaining unrelated permissions and removing overlapping permissive rules for users and voicePreferences. Do not delete documents. Existing users/{uid} role/active fields remain valid. R08 rules no longer suffice: they prohibit enrollment and account management.
4. Deploy R09/R10 to your development branch. Sign in with Google. New verified identities are enrolled as `user`, `active: true` with their UID; existing profiles are never overwritten. For your owner account, obtain its UID from Authentication → Users, then in Firestore `users/{UID}` set `role` (string) to `admin` and `active` (boolean) to `true`. Sign out and back in. Existing Admin accounts retain their role; Google identities with a different UID need their own owner-approved Admin profile. Never share passwords, service-account keys or OAuth secrets.
5. Admin dashboard → Manage Users: list registered profiles (50 per page), suspend or activate ordinary users. No account deletion, role promotion or changes to other admins via the web. The owner changes admin roles in Firebase Console. Suspension restricts application access; it does not disable Firebase Auth credentials themselves. Connected pages observe server-confirmed role changes and return to login; offline immediate revocation is not guaranteed.
6. Admin and User can open SCN-01, play 150 seconds, select browser voices, save voice preferences in Firestore, schedule and seek. Guest gets 25 seconds and watermark, no scheduler or voice management. Device-specific voice IDs may be unavailable on another device; automatic matching is used in that case. Google-only accounts do not need AERO-SIM password reset; email/password accounts keep reset. Existing scenario library remains static until R11.

## Scope / security boundaries
- Auto-enrollment of verified accounts as active users follows the approved public registration model. If access should become invitation-only, implement that policy before publishing confidential exercises. No new user can promote themselves via the supplied rules. Admin activation/suspension is limited to ordinary user records; role assignment is Console-only.
- Firestore rules restrict profile reads and preference writes. Rules must be published by the owner. No project access, writes or deployment were performed by the assistant. The browser login and role tests use mocks; the security rules have not been tested in an emulator or deployed. Verify Google OAuth, real Firestore permissions, profile creation and preference persistence on DP. Do not grant public write permissions as a workaround.
- All full simulation assets remain publicly served static files. Guest limits and role gating in the player are not server-side media security. Do not publish sensitive content publicly; private media delivery is a later job. Upload, media library, simulation builder, dynamic publication, playback history, and audit log are not implemented in this release.
- No localStorage or app-defined credential/role cache. Firebase SDK uses its own session persistence; server-only reads verify profiles and preferences. Online authorization listeners are not an offline security boundary.

## Tests
`node tests/r09-auth.test.cjs` (replaces R08 auth behavior test); `python tests/r10-dashboard-browser.test.py`; `python tests/r09-user-browser.test.py`; `python tests/r08-guest-browser.test.py`. Browser player tests decode actual media using blob transport and mocked speech/auth. Old tests that assert admin-only access or Technical Preview reflect earlier releases and are not current acceptance tests. Verify actual Netlify DP and Firebase separately.

---

### Archived source: `README-REVISI.md`

# AERO-SIM Portal — Cinematic Engine Revision

Apply only the files in the delta archive to the existing project root. This is an engine revision, not a complete production film. See `HISTORY.md` for scope, tests and known blockers; `assets/SCN01-ASSET-SPEC.md` for production media. No deploy is performed by this package. Do not publish the existing insecure local-development authentication configuration.

---

### Archived source: `README_TAHAP_3.txt`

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

---

### Archived source: `TRACKER-VOICE-REVIEW.md`

# Job B R03 — review instructions
Apply this delta over Job B Dialogue Clarity R02 at the repository root. Commit/push to the same development branch; retain current Netlify build settings. Hard refresh the Deploy Preview and start Admin Technical Preview.

- 00:00–00:14: original opening MP4s, unchanged.
- 00:20–00:34: new original schematic flight monitor, fictional data, compressed time. At 00:32 expect en-route and FL340. At 00:34 the existing storm sequence begins.
- Review Dialogue Source (Admin panel): Automatic prefers the production WAV for each cue, otherwise matching-language browser speech. Browser voices forces native speech. Recorded files only never uses draft voices. Recorded / previous draft restores the prior source selection. These settings only affect Admin Technical Preview. No wrong-language fallback: missing matching voice is reported in Voice Status; subtitles still available.
- Select each role's preferred actual device voice from its language-filtered dropdown. Gender inference from names is heuristic; preview by playing the appropriate cue. Indonesian voices may need installation via Windows Settings > Time & language > Speech or another browser/OS language pack. Some browser-provided voices require internet; availability and quality vary. Browser speech cannot be precisely seeked, captured as WAV or filtered using the standard Web Speech interface. Seeking restarts estimated remaining text, and pause/mute/scene cuts cancel the current utterance. Avoid simultaneous playback in multiple tabs.
- Music/sound mix is unchanged. Browser dialogue still triggers the existing music ducking. No echo filter is applied to browser speech; no old WAV plays concurrently.
- External AI: use assets/SCN01-EXTERNAL-VOICE-PROMPT.md and assets/SCN01-EXTERNAL-VOICE-MANIFEST.csv, not the informal filenames in the conversation. Review the 12 returned dry WAVs and place them under assets/audio/ with exact filenames. Automatic will prefer them on the next page load. Production media completeness gate is not relaxed; voice replacement alone does not enable production/scheduling.

Tests: Node logic + mock speech integration, actual Chromium Canvas/controls with mocked speech/auth/transport. Real native speech quality, HTTP playback and Netlify DP remain owner acceptance tasks. No direct GitHub action.

---

### Archived source: `assets/SCN01-ASSET-SPEC.md`

# SCN-01 — Cinematic asset production specification

Status: asset intake specification, not a rendered film. The original ZIP contains no production images, clips or audio. All filenames below match `js/scn01-timeline.js`. Keep the source package's flight, sequence, timings and dialogue unchanged unless the Owner approves a revised storyboard. The final storyboard PDF has not been independently compared in this revision.

## Visual production

16:9, preferably 1920 × 1080, consistent fictional aircraft livery, no unrelated airline identity, no baked-in portal UI. MP4: H.264 / yuv420p, 24 or 30 fps, web-optimized (fast start), no embedded audio. PNG: full-frame, consistent grading. Optional foreground PNG: transparent RGBA aligned exactly to the background plate; supply the clean background without that same foreground subject when separating layers. Opening, departure and the complex accident camera movement are pre-rendered rather than simulated by moving a single photograph.

| Shot | Time | Required asset | Production direction |
|---|---|---|---|
| 01 | 00:00–00:07 | `shot_01.mp4` | Photorealistic wide aerial aircraft tracking above clouds; warm light. |
| 02 | 00:07–00:14 | `shot_02.mp4` | Match continuity from 01; aircraft transitions into I of AERO-SIM; MF Studio small lower-right; leave disclaimer safe area. |
| 03 | 00:14–00:20 | `shot_03.png` | Finished cinematic title Family Assistance Center Simulation over atmospheric still; no portal HUD. |
| 04 | 00:20–00:34 | `shot_04.mp4` | Fictional EX 2026 departure from DPS; natural aviation motion, consistent aircraft. |
| 05 | 00:34–00:45 | `shot_05.png` | Cockpit windshield toward worsening weather, clean plate for JS rain and light bloom. |
| 06 | 00:45–00:57 | `shot_06.png` | Photorealistic cockpit perspective, restrained movement and weather; no lip-sync required. |
| 07 | 00:57–01:07 | `shot_07.png` | Air traffic control work position, rear view, realistic screens without legible private data. |
| 08 | 01:07–01:19 | `shot_08.png` | Station operations / HO coordination, rear or over-shoulder framing. |
| 09 | 01:19–01:29 | `shot_09.png` | Forward cockpit approach, consistent lighting and aircraft; clean plate for weather effects. |
| 10 | 01:29–01:40 | `shot_10.mp4` | Approved fictional accident sequence: independent camera movement from cockpit to exterior, broad depiction of overrun and emergency aftermath; no graphic injuries. Match cut from shot 09. |
| 11 | 01:40–01:51 | `shot_11.png` | Non-graphic distant aftermath and community impact, haze, rain and shallow focus. |
| 12 | 01:51–02:00 | `shot_12.png` | Initial emergency response, distant vehicles and personnel, atmospheric rather than graphic. |
| 13 | 02:00–02:15 | `shot_13.png` | Station Manager CGK seen from behind holding HT, heavy rain, distant response lights; no diagram. |
| 14 | 02:15–02:25 | `shot_14.png` | ECC / HO personnel coordinating FAC activation, realistic professional operations setting. |
| 15 | 02:25–02:30 | `shot_15.png` | Cinematic closing plate with “Exercise Begins” and clear safe area for disclaimer. |

All files above go in `assets/media/`. Optional separately aligned transparent foregrounds: `shot_05_foreground.png`, `shot_06_foreground.png`, `shot_09_foreground.png`, `shot_13_foreground.png`. Without these, stills render as single-layer pictures with subtle movement; multi-layer depth is not automatic. JS rain and light blooms are overlays, not a photorealistic weather simulation by themselves.

## Sound production

All files go in `assets/audio/`. Deliver five continuous 150-second timeline stems, starting at 00:00, with silence in unused sections; no looped oscillator, browser speech synthesis, or duplicated audio baked into MP4. Target consistent perceived loudness; mix and listen on actual playback speakers; leave headroom. The mixer applies a moderate per-track level and dialogue ducking; master limiting and artistic mix are offline responsibilities.

| Stem | Required file | Direction |
|---|---|---|
| Music | `music-score.mp3` | AERO-SIM ident, restrained tension, transition toward humane response and closing. |
| Environment | `ambience.mp3` | Airport, aircraft interior, control rooms and site ambience as appropriate. |
| Weather | `weather.mp3` | Rain, wind and thunder from worsening weather; match visual light cues. |
| Effects | `sound-effects.mp3` | Engine, radio static, emergency transitions and sirens timed to picture. |
| Human | `human-atmosphere.mp3` | Non-graphic distant distress, responders; balance against spoken information. |

Dialogue: one WAV per cue, trimmed to the exact shot length or shorter. Use recorded voices or professionally licensed generated speech; Indonesian and English as in the original script. Radio filtering must be baked into radio voice assets and checked for intelligibility. Do not use silence files as production substitutes. Exact voice filenames and verbatim dialogue are in `js/scn01-timeline.js`.

---

### Archived source: `assets/SCN01-AUDIO-PRODUCTION.md`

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

---

### Archived source: `assets/SCN01-EXTERNAL-VOICE-PROMPT.md`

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

---

### Archived source: `assets/SCN01-PRODUCTION-NOTES.md`

# SCN-01 | Asset Production — Visual Review 01

Source of truth: FAC_SCN01_Storyboard_Naskah_Final.pdf (10 pages), checked against the existing engine timeline. EX 2026, DPS–CGK, 150 seconds, 16:9. No changes to dialogue or scene boundaries. This is an incremental review package, not production-ready media.

## Delivered visual review assets

- `shot_05.png`: wing view under storm conditions; the existing timeline cuts to cockpit at Scene 06. Final grade and any earlier within-scene cockpit cut remain for editorial review.
- `shot_06.png`: cockpit two-shot from behind; female copilot visible. The storyboard specifies a close-up of the female copilot, so this is a provisional composition, not the locked final frame.
- `shot_09.png`: forward cockpit approach, rain and runway lights.
- `shot_13.png`: rear view of Station Manager with HT, wet jacket, rain and emergency light bokeh.
- `shot_15.png`: full-HD white closing typography on black, matching the storyboard wording. Fade timing must still be implemented and verified in the player.

The four generated photographic frames are split from one 16:9 contact sheet, each at 816 × 459 native cropped pixels (not 1080p). They depict fictional scenes, not actual incidents. Full-HD independent generation and visual continuity QC remain necessary. Rain is already visible in the plates; review existing JS rain overlays for double rain, inappropriate foreground streaks, and lightning over cockpit surfaces. No fake alpha foregrounds are supplied. The two rejected generated infographics are excluded; they do not represent scene timing, branding or status.

## Missing visual assets

| Scene | Direction |
|---|---|
| 01 | Warm wide aerial tracking of a consistent fictional aircraft above clouds. Actual moving footage. |
| 02 | Continuation of 01, aircraft becomes the I in AERO-SIM, MF Studio small at lower right, logo dissolves. |
| 03 | FAMILY ASSISTANCE CENTER SIMULATION title over sky footage, dissolve toward airport. Existing engine expects a PNG; final transition needs editorial alignment. |
| 04 | Apron, boarding, pushback, takeoff and climb. EX 2026 / DPS–CGK. |
| 07 | Medium shot of male ATC with headset, generic screens. |
| 08 | Female Station Operations with headset at operational control position; not an FAC room. |
| 10 | Non-graphic fictional incident cinematic clip, consistent aircraft and weather. Match the approved storyboard; no real incident footage. |
| 11 | Distant non-graphic aftermath, affected homes, smoke and fire, gradually defocus. |
| 12 | Focus gradually clears onto emergency vehicles and personnel, no specific evacuation point. |
| 14 | HO control room receiving report, brief glimpse of FAC preparation, not completed response. |

Scenes 01/02/04/10 require real rendered moving clips; a slideshow converted to MP4 is not a substitute. Four optional aligned transparent foreground layers are not included.

## Dialogue recording

`SCN01-VOICE-CUES.json` includes the 12 original verbatim lines, roles, language, acting direction, exact asset names and maximum cue durations. Use six distinct consistent voices. Generate or record at 48 kHz, mono PCM WAV, with headroom; natural pauses, no clipping. The max duration is a ceiling, not a target. Keep the operational identifiers and wording unchanged. Check pronunciation of EX 2026, DPS, CGK, OCC, ECC and FAC with the exercise owner. Flight Operations, ATC and Emergency Response validation is required. No actual recordings are included in this package.

## Sound-stem production

Five separate 150-second MP3 stems aligned from 00:00, silence where inactive; use original or appropriately licensed sound recordings/music. No audio baked in the video clips. The following timings are editorial cue windows from the final storyboard, not a completed sound mix.

| Timeline | Music | Environment / Weather / Effects / Human |
|---|---|---|
| 00:00–00:14 | Warm piano and orchestral strings, gently rising | Soft ident whoosh and low accent at transition |
| 00:14–00:34 | Warm calm score | Terminal ambience, engine; no alarms |
| 00:34–00:45 | Transition to low pulse | Wind, rain, distant thunder |
| 00:45–01:19 | Restrained tension, duck under speech | Cockpit rain, light radio static/clicks, then clean operational hotline and room ambience |
| 01:19–01:29 | Hold tension | Rain, engine and radio |
| 01:29–01:40 | Short crescendo then cut at incident | Broad cinematic incident effects, not excessive or graphic |
| 01:40–01:51 | Music absent or very subdued | Rain, thunder, distant sirens, faint non-graphic human distress |
| 01:51–02:00 | Ambience dominates | Sirens, layered radio and responders |
| 02:00–02:15 | Minimal | Heavy rain, thunder, distant emergency response; Station Manager remains intelligible |
| 02:15–02:25 | Return slowly, serious and empathetic | Quiet control-room ambience and clear ECC dialogue |
| 02:25–02:30 | One closing note then silence | Keep closing narration intelligible |

Use the exact track names in the existing spec: `music-score.mp3`, `ambience.mp3`, `weather.mp3`, `sound-effects.mp3`, `human-atmosphere.mp3`. Avoid oscillator-based placeholders and browser TTS. Keep radio treatment only on appropriate communication channels; check ducking and final playback on actual speakers. All five stems are still missing.

## Integration and QC

Apply this delta after the Cinematic Engine Foundation delta. Use Admin Technical Preview, then chapter buttons for delivered shots. Production playback and scheduling stay blocked while required media are missing. Keep the existing portal controls/authentication unchanged. The asset audit script in `tests/verify-media.cjs` checks file presence and basic format/duration; it is a development utility, not browser code. Run from the merged project root with Node and FFprobe available. A nonzero result is expected while assets are missing or under full-HD target. Browser playback, sound, transition timing, security and artistic acceptance are not validated by this package. Existing production authentication blockers remain.

## Visual Review 02 — incremental update

Supersedes the missing-still list above for review only. New fictional photo plates: 06 (female copilot close-up; replaces provisional rear two-shot), 07 (male ATC headset), 08 (female Station Operations headset), 14 (ECC room). Each is a crop from a generated 1648 × 928 contact sheet, output 816 × 459. Scene 14 still lacks the brief FAC preparation cutaway. Scene 03/11/12 are original embedded storyboard illustrations, framed with a dark blurred matte at 832 × 468 for Admin review. Their native source resolution is explicitly recorded in the asset-status JSON. These three are not final assets, and the backdrop is not a clean plate. No infographic or unrelated airline branding is included. All 11 picture slots are now populated for technical preview, but stills require review and high-resolution replacements as appropriate. Four moving clips (01/02/04/10), 12 voices and five stems are absent. No video, audio, foreground layer or new rendering engine included.

No paid API: FFmpeg and eSpeak are present in the production environment; Blender, Piper and Kokoro models are not confirmed available here. eSpeak is not an acceptable final voice substitute. Obtain locally runnable neural models and license-approved recordings before audio production. Preserve the approved storyboard and validate all timing/voice pronunciation with exercise owner. No public deployment.

## Sound Design Review 01

Three original noise/filter-based draft stems are available in `assets/review/audio/`, only as Admin review alternatives. They are not field recordings and are not production-approved. There is no narration, music, siren recording, or human distress recording included. Keep all 17 production audio paths missing until cleared recordings or neural voices are supplied and approved. See `assets/SCN01-AUDIO-PRODUCTION.md`.

---

### Archived source: `assets/review/DEPARTURE-REVIEW.md`

# SCN-01 Departure Review 01

**Admin Technical Preview only.** Scene 04 (00:20–00:34), EX 2026 / DPS–CGK. Silent H.264, 1280×720, 24 fps, 14 seconds. No production approval.

| Local time | Visual | Method |
|---|---|---|
| 0–5 s | Fictional Bali-inspired apron and aircraft at gate | Photographic plate and restrained camera motion; route caption |
| 5–8.5 s | Ground-handling detail | Tighter crop of same plate |
| 8.5–14 s | Aircraft airborne | Original opening aircraft isolated from its photographic plate; independent movement over composited sky/clouds |

The apron is a fictional visual, not an accurate depiction of DPS infrastructure. Similar generic white/silver fuselage and indigo tail, no real airline logo. The airborne segment uses the actual opening cutout for consistency; perspective is fixed and there is no articulated 3D movement. Actual boarding, pushback, runway take-off and climb footage remain outstanding. No audio included; no new 3D model refinement or Scene 10 exterior footage. Do not place the review MP4 in `assets/media/shot_04.mp4` or bypass the production gate. The website adds its existing disclaimer; the separate standalone review copy has the disclaimer burned in.

Apply after Job 03. `python tools/render-departure-review.py` regenerates the review with Pillow, numpy, FFmpeg, the prior opening renderer and plate, and a local DejaVu Sans font (font not distributed). No API, external account or online assets required for rendering/playback. Run `node tests/player-logic.test.cjs`, `python tests/opening-browser.test.py`, `python tests/seek-browser.test.py` from project root. Tests use mock authentication; browser uses in-memory review video rather than deployment HTTP. Static media URLs are not protected by the client-side Guest gate.

---

### Archived source: `assets/review/INCIDENT-REVIEW.md`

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

---

### Archived source: `assets/review/INTEGRATED-REVIEW.md`

# SCN-01 — Integrated Cinematic Review 01

**Technical review only. Not production approval.** EX 2026 / DPS–CGK, 15 scenes, 150 seconds. The offline MP4 is distributed separately from the website delta to avoid duplicate deployment media. It is a review of continuity, not a recording of actual browser rendering. Use Admin Technical Preview for the interactive player.

## Changes
- Scene 11: replace low-resolution PDF reference with fictional, non-graphic photorealistic 1672×941 source; not native Full HD. Scene 10 review cutaway regenerated to match.
- Scene 12: retain existing low-resolution reference; attempted replacement did not meet requirements. No false resolution claim.
- Offline 720p/24 fps review export uses exact scene boundaries from `js/scn01-timeline.js`, the existing four review clips and eleven stills, slow reframing, blur transitions, and closing fade. Browser particles and dynamic lighting are not reproduced by this exporter.
- Continuous original disclaimer; optional script subtitles (MP4 text track and SRT sidecar). No recorded voice in the export. Existing three-track procedural draft mix only; music and human atmosphere absent.
- No changes to runtime, authentication, Firebase, seek, scheduler or deployment settings. No paid API dependency.

## Reproduce
Apply after Job 06. From project root, with Python, Node, FFmpeg/FFprobe and local TrueType font available:

```
python tools/render-integrated-review.py --output ../SCN01-integrated-review.mp4
node tests/player-logic.test.cjs
node tests/verify-media.cjs
```

`verify-media.cjs` is expected to report missing production files and review-resolution assets; nonzero status is correct until release requirements are met. If needed set `AERO_REGULAR_FONT` to a local font path. No font is distributed.

## Release blockers / artistic acceptance
| Area | Status |
| --- | --- |
| 15-scene duration, EX 2026, DPS–CGK, original dialogue | preserved |
| Opening / aircraft-to-I | editorial composite, not true aircraft motion |
| Departure | no actual boarding, pushback or rotation |
| Scene 05 | wing view; cockpit cutaway still needs refinement |
| Scene 10 | no actual 3D camera orbit/aircraft motion; editorial cutaway only |
| Scene 11 | improved review plate; still below native Full HD |
| Scene 12 | low-resolution PDF reference |
| Scene 14 | FAC preparation cutaway absent |
| 12 dialogue files | missing; subtitles not a substitute |
| Music and human atmosphere | missing; three procedural stems require replacement/approval |
| 4 production MP4s + 17 production audio files | missing |
| Netlify HTTP playback, production authorization, mobile touch | unverified |
| Static media paths | not protected by client-side Guest timer; server-side access control required before publishing sensitive full media |
| Flight Operations / ATC / Emergency Response validation | pending |

No production files promoted. No public deployment.

---

### Archived source: `assets/review/OPENING-REVIEW.md`

# Opening & Environmental Compositing Review 01

Apply this delta after Seek & Aircraft Review 01. Use **Admin → Technical Preview**, then scrub to 00:00, 00:07 and 00:14. The preview labels the two review clips and cannot satisfy production media readiness. All four required production MP4s remain absent. No paid service dependency.

- 00:00–00:07: generated aircraft plate, slow camera motion, separate lower-cloud drift (not 3D flight).
- 00:07–00:14: matched start frame, aircraft silhouette reduces into the I of AERO-SIM; MF Studio credit, fade to black.
- 00:14–00:20: FAC title on a cloud crop. This 720p composition is a resampled crop, not native Full HD.
- Scenes 05/06/09: retain photographed droplets rather than drawing rain over faces/instruments. Scene 13: foreground rain with localized lighting; Scene 11 blurs, Scene 12 clears; Scene 15 fades into title.

These clips are silent; the approved disclaimer remains the website film overlay. Do not move review clips into the production media directory as a substitute for artistic approval. The 3D GLB model is unchanged; no actual departure or exterior incident clip in this delta. Source plate is an AI-generated fictional scene, not a real event. No new user or real airline identity. Production auth/hosting unchanged.

---

### Archived source: `assets/review/README.md`

# Aircraft & camera review 01 — SCN-01

Internal technical review, not a release visual. The silent 7-second MP4 demonstrates a fictional generic twin-engine jet and independent camera/aircraft motion. It is not the approved opening, logo, departure or incident scene. Geometry and colors are original procedural assets generated offline; no actual airline marks, external asset licenses or paid API dependencies. Background is a neutral gradient intentionally used to inspect geometry; no photorealism claim. GLB is editable in compatible 3D tools. The Python source is included for regeneration. Do not rename review media into production paths merely to satisfy the availability check.

---

### Archived source: `assets/review/audio/JOB-B-REVIEW.md`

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

---

### Archived source: `assets/review/flight/README.md`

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
