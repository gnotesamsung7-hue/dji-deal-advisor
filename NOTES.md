# NOTES – dji-deal-advisor

Source of truth for decisions. Update on every change.

## What this repo is
- GabrielFPV DJI Deal Advisor: deal queue, pre-buy, pre-sell, ledger, 15-point checklist.
- `www/index.html` is the whole app (single file, works offline). Used by both the Android APK and the PC wrapper.
- `www/qr-card.html` is the printable QR card (A6).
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

## Benchmarks (used resale, standard kit, PHP) – checked 2026-12-16
| Model | Benchmark | Basis |
|---|---|---|
| Mini 4 Pro | 28,000 | Carousell PH: FMC 30–33k, aircraft + 1 batt 21k |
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
- 2.2.0 (2026-12-16): added Avata 360, Lito X1, Lito 1 (app + PC scanner).
- 2.1.0 (2026-12-16): first Android build. Tested in headless Chrome at phone size with a fake bridge (25/25). Java compile-checked against stand-in classes only. Not yet built on Actions or tried on a real phone.

## Open ideas (not built)
- Restore from backup file (needed to move a ledger between phone and PC).
- Edit benchmarks inside the app.
- Merge the scoring rules of the PC scanner and the Pre-Buy tab.
