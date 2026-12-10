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
