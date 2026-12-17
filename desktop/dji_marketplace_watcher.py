"""
GabrielFPV - DJI Marketplace Watcher
Scans Quezon City Facebook Marketplace for DJI listings, scores them against
reference benchmarks, and exports dji_marketplace_deals.json and .csv.

Run standalone:   python dji_marketplace_watcher.py
Run from wrapper: run_scan(headless=False)

NOTE: Facebook changes its page layout often. The selectors below are isolated
in SELECTORS so they are easy to update. Scraping may break; the desktop app
still works with the last saved JSON file.
"""

import csv
import json
import re
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

APP_DIR = Path(__file__).resolve().parent
OUT_JSON = APP_DIR / "dji_marketplace_deals.json"
OUT_CSV = APP_DIR / "dji_marketplace_deals.csv"
# The scan browser's own profile. A Facebook login made in the scan window is kept here for the next scans.
PROFILE_DIR = APP_DIR / "scan-browser-profile"

SEARCH_LOCATION = "Quezon City"
SEARCH_TERMS = [
    "DJI Mini 4 Pro", "DJI Mini 3 Pro", "DJI Mini 3", "DJI Neo 2", "DJI Neo",
    "DJI Avata 2", "DJI Avata 1", "DJI Air 3", "DJI Mavic 3",
    "DJI Avata 360", "DJI Lito X1", "DJI Lito 1",
    "DJI Goggles 3", "DJI Goggles N3", "DJI Goggles Integra", "DJI Goggles 2", "DJI FPV Goggles V2",
]

# Used secondhand resale value in PHP, standard kit (drone + basic RC + 1 battery).
# Avata 1/2 are priced as the goggles + motion-controller combo, the usual PH bundle.
# Avata 360 is priced as its base kit (drone + DJI RC 2), the cheapest PH bundle.
# Checked 2026-12-16 against Carousell PH listings and PH launch prices.
# Keep in step with MODELS in www/index.html. Re-check every month.
BENCHMARKS_PHP = {
    "DJI Mini 4 Pro": 25000,
    "DJI Mini 3 Pro": 24000,
    "DJI Mini 3": 17000,
    "DJI Neo 2": 9500,
    "DJI Neo": 7000,
    "DJI Avata 2": 34000,
    "DJI Avata 1": 24000,
    "DJI Air 3": 45000,
    "DJI Mavic 3": 60000,
    "DJI Avata 360": 29000,
    "DJI Lito X1": 15000,
    "DJI Lito 1": 12000,
    # Goggles, priced as sold (used PH estimates, Dec 2026)
    "DJI Goggles 3": 20000,
    "DJI Goggles N3": 8500,
    "DJI Goggles Integra": 14000,
    "DJI Goggles 2": 12000,
    "DJI FPV Goggles V2": 8000,
}

# Selectors kept in one place for easy updates when Facebook changes.
SELECTORS = {
    "listing_link": 'a[href*="/marketplace/item/"]',
    "login_field": 'input[name="email"], input[name="pass"]',
}

RUSH_WORDS = re.compile(r"\b(urgent|rush|asap|today only|need cash|must sell)\b", re.I)
ISSUE_WORDS = re.compile(r"\b(bound|locked|account|parts only|for parts|crash(ed)?|water|error|as is|sira|defect)\b", re.I)
PRICE_RE = re.compile(r"₱\s?([\d,]+)")


def parse_price(text):
    m = PRICE_RE.search(text or "")
    if not m:
        return None
    try:
        return int(m.group(1).replace(",", ""))
    except ValueError:
        return None


def match_model(title):
    """The model named first in the title wins ("Goggles N3 for Neo" is goggles);
    on a tie the longer name wins ("Mini 3 Pro" over "Mini 3")."""
    t = title.lower()
    best = None
    for name in BENCHMARKS_PHP:
        m = re.search(re.escape(name.lower().replace("dji ", "")) + r"\b", t)
        if m and (best is None or (m.start(), -len(name)) < (best[0], -len(best[1]))):
            best = (m.start(), name)
    return best[1] if best else None


def score_listing(title, price, model):
    """Return dict with discount, flags, and verdict."""
    bench = BENCHMARKS_PHP.get(model)
    flags = []
    if RUSH_WORDS.search(title):
        flags.append("RUSH_SELLER")
    if ISSUE_WORDS.search(title):
        flags.append("ISSUE/BOUND/PARTS")

    discount = None
    if bench and price:
        discount = round((bench - price) / bench * 100, 1)
        if discount >= 25:
            flags.append("25%+_DISCOUNT")
        elif discount >= 20:
            flags.append("20%+_DISCOUNT")

    if not bench or not price:
        verdict = "PASS"
    elif "ISSUE/BOUND/PARTS" in flags:
        verdict = "BUY - PARTS-OUT TARGET" if price < bench * 0.45 else "PASS"
    elif discount is not None and discount >= 20:
        verdict = "STRONG BUY - RTF FLIP"
    elif discount is not None and discount >= 8:
        counter = int(price * 0.9 // 500 * 500)
        verdict = f"COUNTER @ PHP {counter:,}"
    else:
        verdict = "PASS"

    return {"discount_pct": discount, "flags": flags, "verdict": verdict, "benchmark_php": bench}


def scrape(headless=False, status=print):
    """Collect raw listings from Facebook Marketplace using Playwright."""
    from playwright.sync_api import sync_playwright  # imported here so the module loads without it

    results = {}
    with sync_playwright() as p:
        # Microsoft Edge is on every Windows PC, so the installed app needs no browser download.
        # Falls back to Playwright's own Chromium (after "playwright install chromium").
        PROFILE_DIR.mkdir(parents=True, exist_ok=True)
        opts = dict(headless=headless, viewport={"width": 1280, "height": 900})
        try:
            context = p.chromium.launch_persistent_context(str(PROFILE_DIR), channel="msedge", **opts)
        except Exception:
            context = p.chromium.launch_persistent_context(str(PROFILE_DIR), **opts)
        page = context.new_page()
        if not headless:
            wait_for_login(page, status)
        for term in SEARCH_TERMS:
            url = (f"https://www.facebook.com/marketplace/search/?query={quote(term)}"
                   f"&locale=en_US&exact=false")
            status(f"Scanning: {term}")
            try:
                page.goto(url, timeout=45000)
                page.wait_for_timeout(3000)
                for _ in range(4):  # scroll to load more cards
                    page.mouse.wheel(0, 2400)
                    page.wait_for_timeout(1200)
                links = page.locator(SELECTORS["listing_link"])
                for i in range(min(links.count(), 60)):
                    el = links.nth(i)
                    href = el.get_attribute("href") or ""
                    m = re.search(r"/marketplace/item/(\d+)", href)
                    if not m:
                        continue
                    item_id = m.group(1)
                    text = (el.inner_text() or "").strip()
                    if item_id not in results:
                        results[item_id] = {
                            "id": item_id,
                            "url": f"https://www.facebook.com/marketplace/item/{item_id}/",
                            "raw_text": text,
                            "search_term": term,
                        }
            except Exception as exc:  # keep scanning other models
                status(f"  skipped {term}: {exc}")
            time.sleep(1.5)
        context.close()
    return list(results.values())


def wait_for_login(page, status, minutes=3):
    """If Facebook asks to log in, give the user time to log in in the scan window. The login is kept."""
    try:
        page.goto("https://www.facebook.com/marketplace/", timeout=45000)
        page.wait_for_timeout(2500)
        login = page.locator(SELECTORS["login_field"])
        if login.count() == 0:
            return
        status(f"Facebook wants a login. Log in in the scan window (you have {minutes} minutes).")
        end = time.time() + minutes * 60
        while time.time() < end and login.count() > 0:
            page.wait_for_timeout(3000)
    except Exception as exc:
        status(f"  login check skipped: {exc}")


def build_deals(raw_items):
    deals = []
    for item in raw_items:
        lines = [l.strip() for l in item["raw_text"].splitlines() if l.strip()]
        title = lines[0] if lines else item.get("search_term", "")
        price = parse_price(item["raw_text"])
        model = match_model(title + " " + item.get("search_term", "")) or item.get("search_term")
        scored = score_listing(title, price, model)
        deals.append({
            "id": item["id"],
            "title": title,
            "model": model,
            "price_php": price,
            "location": SEARCH_LOCATION,
            "url": item["url"],
            "scraped_at": datetime.now().isoformat(timespec="seconds"),
            **scored,
        })
    deals.sort(key=lambda d: (d["discount_pct"] is None, -(d["discount_pct"] or 0)))
    return deals


def export(deals):
    OUT_JSON.write_text(json.dumps(deals, indent=2, ensure_ascii=False), encoding="utf-8")
    fields = ["id", "title", "model", "price_php", "benchmark_php", "discount_pct",
              "flags", "verdict", "location", "url", "scraped_at"]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for d in deals:
            row = dict(d)
            row["flags"] = "; ".join(d["flags"])
            w.writerow(row)


def run_scan(headless=False, status=print):
    """Entry point used by the desktop wrapper. Returns the number of deals saved."""
    raw = scrape(headless=headless, status=status)
    deals = build_deals(raw)
    export(deals)
    status(f"Saved {len(deals)} listings to {OUT_JSON.name}")
    return len(deals)


if __name__ == "__main__":
    run_scan(headless=False)
