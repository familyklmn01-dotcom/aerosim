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
