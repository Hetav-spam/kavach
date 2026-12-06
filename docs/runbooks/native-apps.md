# Native apps and screenshot protection

<!-- doc-log:updated -->_Last updated 2026-12-07 03:35 IST. Dated history in the Log at the end._<!-- /doc-log:updated -->

Owner decision (6 Dec 2026): the downloads are real apps, not installable web apps. Feature #11 in
`docs/research/commercial-features-2026-12.md`.

| App | Folder | Shell | Builds in CI | Can ship |
|---|---|---|---|---|
| Android phone + tablet | `apps/mobile/android` | Capacitor 9 | APK (`Native apps` workflow) | Yes: Google Play account exists. Needs an upload key (LAUNCH_CHECKLIST §6) |
| iPhone + iPad | `apps/mobile/ios` | Capacitor 9 | Simulator build, unsigned | After the Apple Developer account ($99/year, after revenue) |
| Windows | `apps/desktop` | Tauri 2 | NSIS + MSI installers | Yes, unsigned (SmartScreen warns until a code-signing certificate) |
| macOS | `apps/desktop` | Tauri 2 | .app + DMG, unsigned | After the Apple account (notarisation), Gatekeeper warns until then |
| Linux | `apps/desktop` | Tauri 2 | AppImage, .deb, .rpm | Yes |

All of them bundle `apps/web/dist` (the same React app). One install per company, so on first start the app asks for the
company's address (`ConnectServer`), checks `/api/health`, and stores it. HTTPS only (`http://localhost` for development).
The API allows the apps' origins by CORS (bearer tokens, no cookies).

## Identity (rename here)

App ID **`com.vaqard.app`** (owner, 6 Dec) and display name **Vaqard**. The ID can never change after the first store upload.

| What | File |
|---|---|
| Android + Capacitor ID and name | `apps/mobile/identity.json` (Gradle and `capacitor.config.ts` read it) |
| iOS bundle ID | `PRODUCT_BUNDLE_IDENTIFIER` in `apps/mobile/ios/App/App.xcodeproj/project.pbxproj` |
| iOS display name | `CFBundleDisplayName` in `apps/mobile/ios/App/App/Info.plist` |
| Desktop ID, name, window title | `identifier`, `productName`, `title` in `apps/desktop/src-tauri/tauri.conf.json` |
| App origins the server trusts | `capacitor.config.ts` `server.hostname` and `APP_ORIGINS` in `apps/api/vaqard/capture.py` (change together) |

## Screenshot protection by platform

| Platform | What the app does | In a screenshot or recording | Strength |
|---|---|---|---|
| Android | `FLAG_SECURE` set in `MainActivity` before any content, never cleared. Also hides the recent-apps preview and blocks casting | Black; Android says it can't take a screenshot | Real block |
| iPhone + iPad | Banking-app method: the web view sits in the secure canvas of a password field (`CapacitorView.swift`), which iOS leaves out of captures. A cover hides the screen while it is recorded or mirrored and in the app switcher. Screenshots and recording starts are audited | Blank | Strong, not guaranteed: private iOS behaviour, retest on every iOS release |
| Windows | `contentProtected` → `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` | Window black or missing | Real block for normal tools |
| macOS | `contentProtected` → window not shared (older tools), running recorders hide the document, blur on focus loss, audit | Older tools: blank. ScreenCaptureKit (macOS 15.4+): captured | Best effort |
| Linux | Running recorders hide the document, blur on focus loss, audit | Captured | Deterrent |
| Browser (`screen_protect` flag) | Blur on focus loss, PrintScreen and Ctrl/Cmd+P hide the document and are audited, printing prints a blank page, no right-click save, PDFs drawn in-page (no viewer save/print buttons) | Captured | Deterrent |

Nothing stops a second phone photographing the screen; the watermark on downloads stays.

Recorder list: `RECORDERS` in `apps/desktop/src-tauri/src/lib.rs` (OBS, Loom, ShareX, Snagit, QuickTime is not
included because it is a player too). Meeting apps are left out on purpose: open is not sharing.

## Server side (`VAQARD_FEATURES=screen_protect`)

- **Where documents open** (admin, People page): `anywhere` (default), `apps` (any Vaqard app, no browser), `strong`
  (Android, iPhone/iPad, Windows only). Views and downloads from elsewhere get 403 and a `view_denied`/`download_denied`
  row saying why. The app is known by its Origin, which no browser page can send (Capacitor uses the reserved `.invalid`
  host, Tauri its own scheme). A script with a stolen token can fake an Origin, so this keeps documents out of the
  browser; it is not app attestation (Play Integrity / App Attest would be the next step).
- **Capture attempts** (`POST /api/capture-events`) become `capture_attempt` audit rows, at most 20 per user per minute.

## Build locally

```bash
# Android / iOS (Node 24 for the Capacitor CLI; Android Studio or Xcode)
pnpm --filter @vaqard/mobile sync     # builds apps/web and copies it into both projects
pnpm --filter @vaqard/mobile android  # opens Android Studio (Run, or Build > Generate Signed Bundle)
pnpm --filter @vaqard/mobile ios      # opens Xcode (needs a Mac)

# Desktop (Rust; on Linux also libwebkit2gtk-4.1-dev, see the workflow)
pnpm --filter @vaqard/desktop dev     # window on the Vite dev server
pnpm --filter @vaqard/desktop app     # installers in apps/desktop/src-tauri/target/release/bundle
```

Point a dev build at a local API: start it with `VAQARD_CORS_ORIGINS=http://localhost:5173` and enter `http://localhost:8000`.

## Test on real devices before a release

1. Android: screenshot and screen record in a document: both black. Recents preview blank.
2. iPhone and iPad (latest iOS): screenshot shows a blank screen and a `capture_attempt` row appears; start a recording:
   cover shown, row written; app switcher shows the cover. If a screenshot shows content, the secure canvas trick broke
   on that iOS version: file it and rely on the cover + audit until fixed.
3. Windows: PrintScreen, Snipping Tool, OBS, Teams share: window black or missing.
4. macOS and Linux: open OBS with a document open: the document hides and one row is written.

<!-- doc-log:start -->
## Log

- 2026-12-07 03:35 IST · Docs: time-stamp every md, production-readiness audit, next features
- 2026-12-07 03:07 IST · Rename code identifiers to Vaqard (package, settings, workspace packages, image, service)
- 2026-12-06 22:52 IST · Native apps with screenshot protection (feature #11)
<!-- /doc-log:end -->
