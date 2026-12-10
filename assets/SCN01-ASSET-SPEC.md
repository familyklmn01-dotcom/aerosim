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

