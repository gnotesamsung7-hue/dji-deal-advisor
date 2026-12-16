"""
GabrielFPV - DJI Deal Advisor desktop wrapper (Windows 11, pywebview + Edge WebView2).

Run:            python dji_advisor_desktop.py
Build (.exe):   pyinstaller --noconsole --onefile --add-data "dji_deal_advisor_v2.html;." dji_advisor_desktop.py

Requires: pip install pywebview
Scanning also needs: pip install playwright && playwright install chromium
"""

import sys
import threading
from pathlib import Path

import webview

APP_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent
RESOURCE_DIR = Path(getattr(sys, "_MEIPASS", APP_DIR))
# Works with the HTML next to this file, or with www/index.html in the repo.
HTML_FILE = next((p for p in (RESOURCE_DIR / "dji_deal_advisor_v2.html",
                              RESOURCE_DIR.parent / "www" / "index.html") if p.exists()),
                 RESOURCE_DIR / "dji_deal_advisor_v2.html")
DEALS_JSON = APP_DIR / "dji_marketplace_deals.json"


class DesktopBridge:
    """Exposed to the page as window.pywebview.api."""

    def load_latest_deals(self):
        """Return the watcher's JSON text, or an empty string if no file exists."""
        if not DEALS_JSON.exists():
            return ""
        return DEALS_JSON.read_text(encoding="utf-8")

    def trigger_playwright_scan(self):
        """Start the Marketplace scan in a background daemon thread."""
        try:
            import dji_marketplace_watcher as watcher
        except Exception as exc:
            return f"Scanner not available: {exc}"

        def worker():
            try:
                watcher.run_scan(headless=False)
            except Exception as exc:
                print(f"Scan failed: {exc}", file=sys.stderr)

        threading.Thread(target=worker, daemon=True).start()
        return "Scan started. A browser window will open. Load results when it finishes."

    def save_backup_to_disk(self, filename, content):
        """Write a JSON or CSV backup into the app folder. Only plain file names are allowed."""
        safe = Path(str(filename)).name
        if not safe or safe in (".", "..") or Path(safe).suffix.lower() not in (".json", ".csv"):
            return "Refused: only .json or .csv names are allowed."
        target = APP_DIR / safe
        target.write_text(str(content), encoding="utf-8")
        return f"Saved {safe} to {APP_DIR}"


def main():
    if not HTML_FILE.exists():
        print(f"Missing {HTML_FILE.name}. Put it in the same folder as this program.", file=sys.stderr)
        sys.exit(1)
    webview.create_window(
        "GabrielFPV DJI Deal Advisor",
        url=HTML_FILE.as_uri(),
        js_api=DesktopBridge(),
        width=1380,
        height=880,
        min_size=(960, 640),
    )
    webview.start(gui="edgechromium", debug=False)


if __name__ == "__main__":
    main()
