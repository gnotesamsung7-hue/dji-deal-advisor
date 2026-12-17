"""
GabrielFPV - DJI Deal Advisor desktop app (Windows 10/11, pywebview + Edge WebView2).

Installed app:  GitHub Actions builds DJI-Deal-Advisor-Setup.exe (see .github/workflows/build.yml).
Run from code:  python dji_advisor_desktop.py
Self-test:      "DJI Deal Advisor.exe" --selftest result.txt   (checks the bundled files, then exits)

Requires: pip install pywebview playwright
Scanning uses Microsoft Edge, which every Windows PC has, so no browser download is needed.
"""

import os
import sys
import threading
import time
import webbrowser
from pathlib import Path

FROZEN = getattr(sys, "frozen", False)
APP_DIR = Path(sys.executable).resolve().parent if FROZEN else Path(__file__).resolve().parent
RESOURCE_DIR = Path(getattr(sys, "_MEIPASS", APP_DIR))
# Installed app: www/ is bundled. From code: the HTML next to this file, or www/index.html in the repo.
HTML_FILE = next((p for p in (RESOURCE_DIR / "www" / "index.html",
                              RESOURCE_DIR / "dji_deal_advisor_v2.html",
                              RESOURCE_DIR.parent / "www" / "index.html") if p.exists()),
                 RESOURCE_DIR / "www" / "index.html")


def documents_dir():
    """The real Documents folder, also when Windows moved it into OneDrive."""
    if os.name == "nt":
        try:
            import ctypes
            buf = ctypes.create_unicode_buffer(260)
            if ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, buf) == 0 and buf.value:  # 5 = My Documents
                return Path(buf.value)
        except Exception:
            pass
    return Path.home() / "Documents"


# Installed app: scan results and backups go to Documents, where you can find them.
# The program folder is replaced on every update, so nothing is kept there.
DATA_DIR = documents_dir() / "GabrielFPV DJI Deal Advisor" if FROZEN else APP_DIR
# The page's own saved data (deals, ledger, settings). Kept between restarts.
STORAGE_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home() / ".local" / "share")) / "GabrielFPV" / "DJI Deal Advisor" / "WebView"
DEALS_JSON = DATA_DIR / "dji_marketplace_deals.json"
DEALS_CSV = DATA_DIR / "dji_marketplace_deals.csv"
SCAN = {"running": False, "finished": 0, "count": 0, "error": ""}   # shared with the page via scan_status()


class DesktopBridge:
    """Exposed to the page as window.pywebview.api."""

    def load_latest_deals(self):
        """Return the watcher's JSON text, or an empty string if no file exists."""
        if not DEALS_JSON.exists():
            return ""
        return DEALS_JSON.read_text(encoding="utf-8")

    def trigger_playwright_scan(self, headless=False):
        """Start the Marketplace scan in a background daemon thread. Hourly auto-scans pass headless=True."""
        if SCAN["running"]:
            return "A scan is already running."
        try:
            import dji_marketplace_watcher as watcher
        except Exception as exc:
            return f"Scanner not available: {exc}"
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        watcher.OUT_JSON, watcher.OUT_CSV = DEALS_JSON, DEALS_CSV
        watcher.PROFILE_DIR = STORAGE_DIR.parent / "ScanBrowser"   # keeps the Facebook login, away from Documents

        def worker():
            SCAN.update(running=True, error="")
            try:
                SCAN["count"] = watcher.run_scan(headless=bool(headless))
            except Exception as exc:
                SCAN["error"] = str(exc)
                print(f"Scan failed: {exc}", file=sys.stderr)
            finally:
                SCAN.update(running=False, finished=time.time())

        threading.Thread(target=worker, daemon=True).start()
        return "Scan started in the background." if headless else "Scan started. A browser window will open."

    def scan_status(self):
        """Lets the page know when a scan has finished."""
        return dict(SCAN)

    def save_backup_to_disk(self, filename, content):
        """Write a JSON or CSV backup into the data folder. Only plain file names are allowed."""
        safe = Path(str(filename)).name
        if not safe or safe in (".", "..") or Path(safe).suffix.lower() not in (".json", ".csv"):
            return "Refused: only .json or .csv names are allowed."
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        target = DATA_DIR / safe
        target.write_text(str(content), encoding="utf-8")
        return f"Saved {safe} to {DATA_DIR}"

    def open_url(self, url):
        """Open a web link in the normal browser (Facebook listings, portfolio, FPV Sim)."""
        url = str(url)
        if not url.startswith(("https://", "http://")):
            return "Refused: only web links can be opened."
        webbrowser.open(url)
        return "Opened"


def selftest(report):
    """Check that the bundled page, 3D files, window library and scanner are all there. Exit code 0 = all good."""
    checks = []

    def check(name, fn):
        try:
            detail = fn()
            checks.append((True, name, detail or ""))
        except Exception as exc:
            checks.append((False, name, repr(exc)))

    def exists(p):
        if not p.exists():
            raise FileNotFoundError(str(p))
        return f"{p.stat().st_size // 1024} kB"

    www = HTML_FILE.parent
    check("App page", lambda: exists(HTML_FILE))
    check("3D library", lambda: exists(www / "lib" / "three.min.js"))
    check("DJI Neo 3D scan", lambda: exists(www / "models" / "dji-neo.js"))
    check("Window library (pywebview)", lambda: __import__("webview").__name__)
    check("Scanner module", lambda: str(__import__("dji_marketplace_watcher").match_model("dji neo 2 fly more combo")))

    def driver():
        from playwright._impl._driver import compute_driver_executable
        exe = compute_driver_executable()
        exe = exe[0] if isinstance(exe, tuple) else exe
        return exists(Path(exe))
    check("Scanner engine (Playwright)", driver)
    check("Data folder", lambda: str(DATA_DIR))
    ok = all(c[0] for c in checks)
    lines = [f"{'PASS' if c[0] else 'FAIL'}  {c[1]}  {c[2]}" for c in checks] + ["ALL PASS" if ok else "SOME CHECKS FAILED"]
    Path(report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0 if ok else 1


def main():
    if "--selftest" in sys.argv:
        i = sys.argv.index("--selftest")
        sys.exit(selftest(sys.argv[i + 1] if len(sys.argv) > i + 1 else "selftest.txt"))
    if not HTML_FILE.exists():
        print(f"Missing {HTML_FILE}. Reinstall the app.", file=sys.stderr)
        sys.exit(1)
    import webview
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    webview.create_window(
        "GabrielFPV DJI Deal Advisor",
        url=HTML_FILE.as_uri(),
        js_api=DesktopBridge(),
        width=1380,
        height=880,
        min_size=(960, 640),
    )
    # private_mode=False keeps the page's saved data between restarts (pywebview's default forgets it).
    webview.start(gui="edgechromium", debug=False, private_mode=False, storage_path=str(STORAGE_DIR))


if __name__ == "__main__":
    main()
