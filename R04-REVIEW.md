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
