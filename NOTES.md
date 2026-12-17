# NOTES – dji-deal-advisor

Source of truth for decisions. Update on every change.

## What this repo is
- GabrielFPV DJI Deal Advisor: deal queue, pre-buy, pre-sell, ledger, 15-point checklist.
- `www/index.html` is the whole app (single file, works offline). Used by both the Android APK and the PC wrapper.
- `www/qr-card.html` is the printable QR card (A6).
- Web version: GitHub Pages from `www/` via `.github/workflows/pages.yml` → https://gnotesamsung7-hue.github.io/dji-deal-advisor/ (needs Settings → Pages → Source: GitHub Actions, once).
- `android/` is a minimal Java WebView wrapper. No AndroidX app-compat, only `androidx.webkit` (asset loader).
- `desktop/` holds the PC-only parts: Playwright Marketplace scanner and the pywebview wrapper.

## Key facts
- Package name: `com.gabrielfpv.dealadvisor`. Changing it later means uninstalling the old app once, which deletes its data.
- Version: `const VERSION` in `www/index.html` is the only place. Gradle reads it for `versionName`. The QR card has its own copy (`cardVersion`); the build fails if they differ.
- `versionCode` = GitHub Actions run number. Do not rename `build.yml`, or the run number restarts and phones refuse the "older" build.
- QR / download link: `https://github.com/gnotesamsung7-hue/dji-deal-advisor/releases/latest/download/dji-deal-advisor.apk`. Works only because the workflow uploads the asset under exactly that name to the latest release.
- `minSdk 26` (Android 8), `targetSdk 34` (avoids Android 15 forced edge-to-edge), `compileSdk 35`.
- Built with AGP 8.7.3, Gradle 8.11.1 (installed by the workflow, no wrapper jar in the repo), Java 17.
- Uses the Android SDK already on GitHub's ubuntu-latest runner. `android-actions/setup-android@v3` was removed: it asks sdkmanager for the old 'tools' package, which cmdline-tools 16 no longer has (build failed 2026-12-16).
- `settings.gradle` tries Google's Maven Central mirror before mavenCentral(): the 2026-12-16 build could not download kotlin-stdlib-jdk8 1.9.20 (an AGP 8.7.3 dependency) from Maven Central.

## Android bridge (`window.AndroidBridge`)
- `saveFile(name, content)` → Downloads/GabrielFPV (.json / .csv only). Android 8–9: app's own Downloads folder.
- `openUrl(url)` → opens http/https links in the Facebook app or browser.
- `getSharedText()` → text shared into the app from Facebook / Carousell (Share → DJI Deal Advisor).
- The page hides PC-only buttons (`.pc-only`: scan, load from app folder) and **Capture screen** when there is no `getDisplayMedia`.

## v2.5.0 additions
- **Batteries + hub (Pre-Buy):** battery count 0–6 with a cycle box each; value per battery × `batFactor` (≤50 cycles 100%, ≤100 90%, ≤200 75%, ≤300 55%, more 35%), extra batteries at 70%; hub value by class (`HUB_PHP`). Kit choice only presets these.
- **Goggles models:** Goggles 3 20k, N3 8.5k, Integra 14k, Goggles 2 12k, FPV Goggles V2 8k (used PH estimates; new PH: Goggles 3 ₱29,990, N3 ₱12,190). `KIT_BASE[...].goggles` → priced as sold, no kit/battery/parts.
- **Parts-out:** `PART_LIST` per class (mini, neo, avata, air, mavic) + `PART_MODEL` overrides (gimbals). Each motor/arm is its own line. Controller, batteries and hub are added as lines. Bound = core board worth 0; verdict "BUY - PARTS-OUT TARGET (bound: parts only)" if recovery > 1.3 × cost.
- **Scam check:** `SCAM_FLAGS` (points) + auto from text (`scamFromText`: mailing only, deposit/GCash first, brand new below used value, pressure story) + price under 55% of kit value (+2). ≥4 points → PASS - SCAM RISK.
- **Price log:** `priceLog` (per-record sync, kept 180 days): scanner imports, photo reads. Market = median of last 30 days, normalized to standard kit; suggested = median × 0.95 when ≥3 listings.
- **Price editor:** `prices` = { bench, bat, rc, hub, parts: { model: { key } } } (whole-copy sync, `pricesT`). `applyPrices()` puts edits over `DEFAULT_PRICES`.
- **Parts inventory (tab 6):** `parts` per-record sync. Teardown creates a PARTS-OUT ledger entry (`donor: true`); `recomputeDonor` keeps its value = sold prices + asking prices and marks it SOLD when every part is sold.
- **Unit record:** `entry.unit` = serial, seller, place, cycles, unbound (+date), checklist, notes, photo count. Photos: IndexedDB `gfpv/photos/<entryId>` + Firebase `/photos/<uid>/<entryId>` (outside the main sync; rules updated). Duplicate serial warning.
- **Alerts:** `alerts` per-record sync; made from STRONG BUY deals when scanner results load (manual or hourly auto-scan, headless). Dismiss = tomb `alerts~<id>`, so it never re-alerts. Phone: toast + `AndroidBridge.notify` (POST_NOTIFICATIONS, asked via `askNotify`). Only while the app process is alive; otherwise shown on next open. Real push (FCM) not built.
- **Desktop bridge:** `trigger_playwright_scan(headless)`, `scan_status()`.
- **Model detection:** the model named first in the text wins; ties → longer name (app and scanner).
- **Neo 3D:** Three.js r149 (`www/lib/three.min.js`, MIT, loaded on demand). Replaced in v2.6.0 by the 3D scan (see below).

## v2.6.0: DJI Neo 3D scan + AR
- Source: the user's STL scan "DJI_Neo_3d_Scan_vereinfacht_12MB.stl" (250,236 triangles, mm, Z-up). Simplified to 48,000 triangles (fast-simplification), centred, sat on the ground, turned Y-up and scaled to metres (153 × 49 × 126 mm). Saved as `www/models/dji-neo.glb` (1.1 MB, positions + normals + grey PBR material).
- `www/models/dji-neo.js` holds the same GLB as base64 in a `<script>`, because the PC app opens the page from a file and `fetch()` of local files is blocked there. The viewer reads the GLB itself (tiny parser, one mesh) because GLTFLoader is not in the core three.min.js.
- Look: rim-glow shader (brighter at the outline), additive on dark themes, normal blending on Daylight; flicker + spin only in FX Full. Camera steps back on portrait screens so the drone fits.
- **AR:** Google Scene Viewer with `mode=ar_preferred`, model from GitHub Pages (`NEO_GLB_URL`). App: `AndroidBridge.openAR(url, title)`, explicit intent to the Google app, then to `com.google.ar.core` with `ar_only`, else a toast. Chrome on Android: `intent://arvr.google.com/scene-viewer/1.0...` link. PC/iPhone: message only (no USDZ for iPhone Quick Look).
- Links: FPV portfolio `https://gnotesamsung7-hue.github.io/gabrielfpv/`, FPV Sim `https://github.com/gnotesamsung7-hue/fpv-motion-sim/releases/latest`.
- Removed: procedural parts, exploded view, tap-to-pick. The Neo parts list stays as a read-only price list.
- Sync: tombs key = id (ledger) or `<collection>~<id>`.

## v2.7.0: Windows desktop app
- `desktop/dji_advisor_desktop.py` is packaged by PyInstaller (one folder, `--windowed`) with `www/` bundled, then Inno Setup (`desktop/installer.iss`) makes `DJI-Deal-Advisor-Setup.exe`: per-user install in `%LOCALAPPDATA%\Programs\GabrielFPV DJI Deal Advisor`, no admin, Start-menu shortcut, optional desktop shortcut, uninstall in Windows Settings. AppId `C3101A47-2455-4195-86D2-0EC4741F9875` must never change (in-place updates).
- Built in the `desktop` job of `build.yml` on windows-latest (pinned in `desktop/requirements.txt`). The job runs `--selftest` on the built app, opens the window for 25 s (checks the WebView saved-data folder appears, takes a screenshot artifact), compiles the installer, installs it silently and self-tests the installed copy. The `release` job publishes the APK and the installer together; it still publishes the APK if the Windows job fails.
- Download link: `releases/latest/download/DJI-Deal-Advisor-Setup.exe`. Unsigned, so Windows SmartScreen shows "More info → Run anyway".
- **Saved data fix:** pywebview's default `private_mode=True` threw the page's localStorage away on every restart. Now `private_mode=False`, `storage_path=%LOCALAPPDATA%\GabrielFPV\DJI Deal Advisor\WebView`.
- Scan results and backups (installed app): `Documents\GabrielFPV DJI Deal Advisor` (real Documents, also when OneDrive moved it). Running from code still uses the `desktop` folder.
- Scanner: Microsoft Edge (`channel="msedge"`), falls back to Playwright Chromium. Persistent profile (`...\GabrielFPV\DJI Deal Advisor\ScanBrowser`) keeps a Facebook login; a visible scan waits up to 3 minutes for a login first (`wait_for_login`).
- Page links in the PC app go through `pywebview.api.open_url` (normal browser, http/https only).
- Tests: browser suites 53/38/30/25 + models; bridge unit test; scan flow against fake Facebook pages (Edge fallback, saved login, login wait); frozen Linux build self-test; Windows self-test, window and installer checks in Actions.

## Kits (v2.4.0)
- Benchmarks are for each model's base kit. `KIT_BASE[model]` says which controller that includes (none / basic / screen / goggles) and the used value of one battery.
- `kitValue(model, kit)` = drone alone (benchmark − base controller − 1 battery) + chosen controller (`RC_PHP`, Avata 2 goggles override) + batteries (extra ones at 70%) + PHP 1,000 hub/bag for Fly More kits.
- Pre-Buy discount and resale use the kit value, so a cheap "drone only" no longer looks like a STRONG BUY.
- Goggles kits only for FPV-capable models (Neo, Neo 2, Avata 1/2/360); screen-RC kits off for Avata 1/2 and Neo.
- `detectKit(text)` guesses the kit from share text and photos. Checked against Carousell: Mini 4 Pro drone + 1 battery = 21,500 (listing 21,000); Fly More with RC 2 = 33,020 (listings 30–33k).
- Accessory values (`RC_PHP`, battery values) are rough. Tune them like the benchmarks.

## Themes (v2.4.0)
- `data-theme` = dark (OSD Dark), light (Daylight), amber, phosphor, midnight. Same variable names in each. All text colours ≥ 4.5:1 on bg, surface and surface2 (checked by script).
- Android status bar still follows only the phone's light/dark setting.

## Dashboard (v2.4.0, tab 5)
- Plain HTML bars (no chart library, works offline). Uses the (synced) ledger. Sold date = `soldOn`, set when an entry is toggled to SOLD (cleared if toggled back); older entries fall back to `added`.
- Tiles: realized profit, units sold, avg profit/unit, avg days to sell. Charts: profit by month (12 months, losses below the baseline), by deal type, by model (top 7 + Other), unsold stock age with a 30-day line. Month table as the text view.

## Camera listing reader
- **Camera** opens a live view (getUserMedia, back camera). **Snap & read** grabs a grey, high-contrast frame and runs the same Tesseract OCR as screenshots (CDN, needs internet).
- `readListing(text)`: model via `detectModel` (same rule as quick-paste), price via `findPrice` (₱ / PHP / P / # then 1,000–500,000; falls back to the first amount with thousands commas), FMC, flags (BOUND?, ISSUE/BOUND/PARTS, RUSH_SELLER).
- Android: CAMERA permission; `onPermissionRequest` grants the camera only to our own page (appassets host), after the runtime permission.

## Cloud sync (Firebase Realtime Database, REST, no SDK)
- User's own Firebase project. Email/Password auth via identitytoolkit REST; tokens refreshed via securetoken. Password never stored; refresh token + uid kept in localStorage (`gfpv_sync`).
- Firebase Web API key and DB URL are typed into the app per device, not stored in this repo. Kept in `Documents\Secrets\dji-deal-advisor\secrets.txt`.
- Data at `/users/<uid>/`: `deals {t,json}` and `checks {t,json}` (newest whole copy wins; local times in `gfpv_dealsT` / `gfpv_checksT`), `ledger/<id>` (per entry, newest `t` wins), `tombs/<id>` (delete time; a delete wins over older edits).
- Uploads are multi-path PATCHes. Entries are compared in Firebase's form (sorted keys, no nulls) so syncing settles and doesn't loop.
- Live: EventSource on the user node; any put/patch triggers a sync. Also syncs on app start, 1.5 s after local changes, and when the app comes back to the foreground.
- Rules in `firebase-rules.json`: each user can read/write only `/users/<own uid>`. Turn off sign-ups after the first account.

## Benchmarks (used resale, standard kit, PHP) – checked 2026-12-16
| Model | Benchmark | Basis |
|---|---|---|
| Mini 4 Pro | 25,000 | Carousell PH: FMC 30–33k, aircraft + 1 batt 21k (+ basic RC ~3.5k). Was 28,000 until v2.4.0 |
| Mini 3 Pro | 24,000 | Carousell PH: FMC 25k, with DJI RC 28k asking |
| Mini 3 | 17,000 | Carousell PH: with RC-N1 ~15k fixed; FMC + DJI RC 25.5k |
| Neo 2 | 9,500 | New PH 12,390; brand-new drone-only 10,800 on Carousell |
| Neo | 7,000 | New PH 10,799; used 8–9.5k asking |
| Avata 2 | 34,000 | New PH 47,900 (goggles + RC Motion 3 combo); no PH used data, from US/MY used ratios |
| Avata 1 | 24,000 | Launched 59,800 (2022); no PH used data – low confidence |
| Air 3 | 45,000 | No PH used data; US used ~US$980–1,030 – medium/low confidence |
| Mavic 3 | 60,000 | No PH used data; US used Classic ~US$1,400 – low confidence |
| Avata 360 | 29,000 | Base kit (drone + RC 2). New PH 38,290; combos 47,890. Out Apr 2026; US used Motion combo ~90% of new, EU used RC 2 kit €569 – medium confidence |
| Lito X1 | 15,000 | New PH 22,690 (Lazada sale 19,690). Out Apr 2026; MY used ~RM1,000 – medium confidence |
| Lito 1 | 12,000 | New PH 17,390–18,390 (Lazada sale 15,651); EU used €269 – medium confidence |

Kept in two places: `MODELS` in `www/index.html` and `BENCHMARKS_PHP` in `desktop/dji_marketplace_watcher.py`. Change both.
Known limit: the Avata "Drone only" kit (−12%) is far too high; the drone alone sells for well under half the combo.

## Signing (one-time setup)
Secrets live only in `Documents\Secrets\dji-deal-advisor\` on the personal laptop and in GitHub Secrets. Never in this repo.

GitHub Secrets (Repo → Settings → Secrets and variables → Actions → New repository secret):
- `KEYSTORE_BASE64`
- `KEYSTORE_PASSWORD`
- `KEY_ALIAS`
- `KEY_PASSWORD`

Losing the keystore means phones must uninstall the app to get updates (and lose their data). Keep the USB backup.

## Status
- 2.7.0 (2026-12-17): Windows desktop app with installer; PC data kept between restarts; scanner uses Edge and keeps the Facebook login.
- 2.6.0 (2026-12-16): DJI Neo 3D scan replaces the parts hologram; AR button; FPV portfolio and FPV Sim links. Tests: features 53/53, kits/dashboard 38/38, sync+camera 30/30, phone 25/25, models pass.
- 2.5.0 (2026-12-16): batteries+hub, goggles, itemized parts-out, scam check, price log + editor, parts inventory, unit records, STRONG BUY alerts, Neo 3D. Tests: features 43/43, kits/dashboard 38/38, sync+camera 30/30, phone 25/25, models pass.
- 2.4.0 (2026-12-16): 9 kits with per-model kit values, 5 colour themes, Dashboard tab, Mini 4 Pro benchmark 25,000. Tests: kits/dashboard 38/38, sync+camera 30/30, phone 25/25, models all pass.
- 2.3.0 (2026-12-16): camera listing reader, web version (GitHub Pages), Firebase cloud sync. Two-device sync tested against a fake Firebase (30/30); not yet against real Firebase or on a real phone camera.
- 2.2.0 (2026-12-16): added Avata 360, Lito X1, Lito 1 (app + PC scanner).
- 2.1.0 (2026-12-16): first Android build. Tested in headless Chrome at phone size with a fake bridge (25/25). Java compile-checked against stand-in classes only. Not yet built on Actions or tried on a real phone.

## Open ideas (not built)
- Edit benchmarks inside the app.
- Merge the scoring rules of the PC scanner and the Pre-Buy tab.
