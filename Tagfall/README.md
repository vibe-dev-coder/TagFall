# Tagfall: AR Arena

## Get the app (no Android Studio needed)
1. Make a GitHub repository and upload everything in this folder, including the hidden `.github` folder.
2. Open the **Actions** tab and wait for "Build Android app" to finish. If it did not start, press **Run workflow**.
3. Download `tagfall-android`. Install `app-debug.apk` on your phones to test.

## Before the Play Store
1. Create your upload key once, and back it up safely. Never commit it:
   `keytool -genkeypair -v -keystore upload.jks -alias upload -keyalg RSA -keysize 2048 -validity 10000`
2. In the repository settings, add these Actions secrets: `KEYSTORE_BASE64` (output of `base64 -w0 upload.jks`),
   `KEYSTORE_PASSWORD`, `KEY_ALIAS` (`upload`). Run the workflow again to get a signed `.aab`.
3. Put your email in `privacy.html` and host it at a public link (GitHub Pages works).
4. In Play Console: upload the `.aab`, add `store/icon-512.png`, `store/feature-1024x500.png`, phone screenshots,
   the privacy link, and fill in the content rating and Data safety forms.
5. New personal accounts need a closed test with at least 12 testers for 14 days in a row before going public.

## Store listing draft
**Name:** Tagfall: AR Arena
**Short description:** Turn your room into a neon arena. Share a code and tag your friends.
**Full description:**
Tagfall puts a neon blaster in your hands and your own room on the battlefield.
- 2 to 5 players join with a 4 letter room code
- Three blasters: Pulse, Scatter and Rail
- Charge your Nova strike, climb from Rookie to Legend
- Train alone against hovering drones
Each player wears a different bright shirt. Play only where you have space to move safely.

## Before you grow
Multiplayer uses the free public PeerJS server. It is fine for testing, but it has no uptime promise.
For real traffic, run your own PeerServer with a TURN server, or move to a service such as Firebase.
