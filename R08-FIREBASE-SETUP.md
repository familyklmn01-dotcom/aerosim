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
