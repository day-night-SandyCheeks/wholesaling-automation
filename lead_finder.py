#!/usr/bin/env python3
"""
lead_finder.py — free distressed-seller lead finder for Riverside / Grand Terrace, CA.

What it does:
  Pulls public, free RSS feeds (Craigslist Inland Empire "real estate for sale")
  and tries the public Auction.com pre-foreclosure search pages for the
  Riverside area, and keeps only listings that look like for-sale-by-owner /
  distressed houses in Jessica's area. Writes leads.csv + leads.md, deduped
  against seen.json.

  Auction.com serves an Incapsula bot-block page to automated requests
  (verified Dec 5, 2026: HTTP 200 but an empty body with an Incapsula
  script), so the Auction.com source usually logs "blocked" and finds
  nothing — that is expected, not a failure. The real Auction.com path is
  manual: check it by hand in a browser and log what you find in
  manual_leads_template.csv (see setup.md). The parser below is best-effort
  for the day a page ever loads properly — it never invents a listing.

  Auction.com rows are PRE-FORECLOSURES. Their equity is NOT checked by
  this script: verify it on Assigns.com (free lookup) before running the
  screener on one.

What it does NOT do:
  - It does not scrape Zillow, Redfin, PropStream or any paid site (they block
    bots and/or cost money). Zillow FSBO is a manual check, not automated here.
  - It does not contact anyone, make offers, or close deals.
  - A listing here is a LEAD, not a deal. Most will not close. That is normal.

Run:
  python3 lead_finder.py            # uses feeds in FEEDS, writes next to this file
  python3 lead_finder.py --no-fetch # rebuild leads.md from leads.csv without fetching

Free, no API keys, no sign-up. Uses only the `requests` library (requirements.txt).
"""

import argparse
import csv
import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
SEEN_FILE = HERE / "seen.json"
LEADS_CSV = HERE / "leads.csv"
LEADS_MD = HERE / "leads.md"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}
TIMEOUT = 20

# Free public RSS feeds. Craigslist RSS is public and needs no login.
FEEDS = [
    ("https://inlandempire.craigslist.org/search/rea?format=rss", "inland-empire-rea"),
    ("https://inlandempire.craigslist.org/search/rea?query=owner&format=rss", "inland-empire-owner"),
]

# Cities Jessica can realistically work (she has no car — Riverside/Grand Terrace
# first; the rest of the Inland Empire only if the deal is worth the trip).
PRIORITY_CITIES = ["riverside", "grand terrace"]
AREA_CITIES = [
    "riverside", "grand terrace", "moreno valley", "san bernardino", "colton",
    "rialto", "redlands", "loma linda", "fontana", "rancho cucamonga",
    "ontario", "corona", "norco", "jurupa valley", "perris", "hemet",
    "san jacinto", "beaumont", "banning", "yucaipa", "highland",
]

DISTRESS_WORDS = [
    "as-is", "as is", "needs work", "fixer", "handyman", "investor special",
    "motivated", "estate sale", "probate", "foreclosure", "must sell",
    "distressed", "tlc", "tear down", "teardown", "foundation", "roof",
    "cash only", "cash buyers", "investors", "fixer-upper", "fixer upper",
    "needs tlc", "priced to sell", "below market",
]
FSBO_WORDS = ["by owner", "fsbo", "no agents", "owner", "for sale by owner"]

PRICE_RE = re.compile(r"\$\s?([\d,]{4,})")
BEDS_RE = re.compile(r"(\d+)\s*(?:br|bed|bdrm|bedroom)", re.I)
BATHS_RE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:ba|bath|baths|bathroom)", re.I)
SQFT_RE = re.compile(r"([\d,]{3,})\s*(?:sq\s?ft|sqft|sf\b)", re.I)


def load_seen():
    if SEEN_FILE.exists():
        try:
            return set(json.loads(SEEN_FILE.read_text()))
        except (json.JSONDecodeError, OSError):
            return set()
    return set()


def save_seen(seen):
    SEEN_FILE.write_text(json.dumps(sorted(seen), indent=1))


def fetch_feed(url, label):
    """Fetch one RSS feed. Returns (items, error). Never raises."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    except requests.RequestException as exc:
        return [], f"{label}: request failed ({exc.__class__.__name__})"
    if resp.status_code != 200:
        return [], f"{label}: HTTP {resp.status_code}"
    try:
        root = ET.fromstring(resp.content)
    except ET.ParseError:
        return [], f"{label}: not valid RSS/XML"
    items = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        desc = (item.findtext("description") or "").strip()
        pub = (item.findtext("pubDate") or "").strip()
        if title and link:
            items.append({"title": title, "link": link, "desc": desc, "pub": pub})
    return items, ""


def clean_text(html):
    text = re.sub(r"<[^>]+>", " ", html or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


# ---------------------------------------------------------------- Auction.com
# Public pre-foreclosure search pages (no login, no paid account). The reel's
# method starts here: pre-foreclosures on Auction.com, equity on Assigns.com.
# Verified Dec 5, 2026: Auction.com answers automated requests with an
# Incapsula bot-block page (HTTP 200, empty body, Incapsula script), so this
# source usually finds nothing. That is logged, never hidden, and the run
# carries on — the manual path in setup.md is the real one for Auction.com.
AUCTION_URLS = [
    ("https://www.auction.com/residential/foreclosures/ca/riverside/",
     "auction-riverside"),
    ("https://www.auction.com/residential/foreclosures/ca/riverside-county/",
     "auction-riverside-county"),
    ("https://www.auction.com/residential/foreclosures/ca/san-bernardino-county/",
     "auction-san-bernardino-county"),
]

AUCTION_LINK_RE = re.compile(r'href="([^"]*(?:foreclosure|property)[^"]*)"', re.I)
AUCTION_SLUG_RE = re.compile(r"[0-9].*[a-z]", re.I)


def fetch_auction(url, label):
    """Fetch one Auction.com search page. Returns (leads, error). Never raises.

    A block page, an unparseable page, or a page with no listings all come
    back as an error string — the caller logs it and the run continues.
    """
    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    except requests.RequestException as exc:
        return [], f"{label}: request failed ({exc.__class__.__name__})"
    if resp.status_code != 200:
        return [], f"{label}: HTTP {resp.status_code}"
    html = resp.text or ""
    low = html.lower()
    if "_incapsula_" in low or "incapsula" in low or len(html) < 500:
        return [], (f"{label}: blocked by bot protection (Incapsula) — "
                    "no listings fetched; check Auction.com by hand "
                    "(see setup.md)")
    leads = parse_auction_page(html, url)
    if not leads:
        return [], (f"{label}: page loaded but no listings parsed "
                    "(format changed or blocked)")
    return leads, ""


def parse_auction_page(html, page_url):
    """Best-effort parse of an Auction.com search page.

    Keeps only links that look like a property listing (a URL slug with a
    number and letters, e.g. an address slug) and takes a starting bid from
    the text near the link, if one is shown. Returns lead dicts in the same
    shape as parse_lead(). Empty list = nothing usable found. Never invents
    an address, a price, or a listing.
    """
    leads = []
    seen_links = set()
    for m in AUCTION_LINK_RE.finditer(html):
        href = m.group(1).strip()
        if href.startswith("/"):
            link = "https://www.auction.com" + href
        elif href.lower().startswith("http"):
            link = href
        else:
            continue
        if link in seen_links or link.rstrip("/") == page_url.rstrip("/"):
            continue
        slug = link.rstrip("/").split("/")[-1]
        if not AUCTION_SLUG_RE.search(slug):
            continue
        seen_links.add(link)
        window = html[m.end():m.end() + 800]
        pm = PRICE_RE.search(window)
        price = int(pm.group(1).replace(",", "")) if pm else ""
        title = slug.replace("-", " ").strip()[:200]
        city = find_city(f"{title} {link}")
        leads.append({
            "date_found": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            "title": title,
            "price": price,
            "beds": "",
            "baths": "",
            "sqft": "",
            "city": city,
            "link": link,
            "distress_score": 1,  # pre-foreclosure counts as distress
            "fsbo": "",
            "notes": ("Pre-foreclosure (Auction.com). Equity NOT checked — "
                      "verify on Assigns.com before screening."),
        })
        if len(leads) >= 20:
            break
    return leads


def find_city(text):
    low = text.lower()
    for city in AREA_CITIES:
        if city in low:
            return city.title()
    return ""


def score(text):
    low = text.lower()
    distress = sum(1 for w in DISTRESS_WORDS if w in low)
    fsbo = any(w in low for w in FSBO_WORDS)
    return distress, fsbo


def parse_price(title, desc):
    for blob in (title, desc):
        m = PRICE_RE.search(blob)
        if m:
            try:
                return int(m.group(1).replace(",", ""))
            except ValueError:
                continue
    return ""


def parse_lead(item):
    title = clean_text(item["title"])
    desc = clean_text(item["desc"])
    blob = f"{title} {desc}"
    price = parse_price(title, desc)
    beds = BEDS_RE.search(blob)
    baths = BATHS_RE.search(blob)
    sqft = SQFT_RE.search(blob)
    distress, fsbo = score(blob)
    return {
        "date_found": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "title": title[:200],
        "price": price,
        "beds": beds.group(1) if beds else "",
        "baths": baths.group(1) if baths else "",
        "sqft": sqft.group(1).replace(",", "") if sqft else "",
        "city": find_city(blob),
        "link": item["link"],
        "distress_score": distress,
        "fsbo": "yes" if fsbo else "",
        "notes": "",
    }


def main():
    parser = argparse.ArgumentParser(description="Free FSBO/distressed lead finder")
    parser.add_argument("--no-fetch", action="store_true",
                        help="rebuild leads.md from leads.csv without fetching")
    args = parser.parse_args()

    seen = load_seen()
    new_leads = []
    errors = []

    if not args.no_fetch:
        for url, label in FEEDS:
            items, err = fetch_feed(url, label)
            if err:
                errors.append(err)
                continue
            for item in items:
                if item["link"] in seen:
                    continue
                lead = parse_lead(item)
                # Keep only: in her area AND (looks FSBO or distressed or priced).
                if not lead["city"]:
                    continue
                if not (lead["fsbo"] or lead["distress_score"] > 0 or lead["price"]):
                    continue
                seen.add(item["link"])
                new_leads.append(lead)
            time.sleep(2)  # be polite to a free public feed
        # Auction.com pre-foreclosures (the reel's method). Usually blocked
        # by bot protection — fetch_auction logs that and the run continues.
        for url, label in AUCTION_URLS:
            a_leads, err = fetch_auction(url, label)
            if err:
                errors.append(err)
                continue
            for lead in a_leads:
                if lead["link"] in seen:
                    continue
                seen.add(lead["link"])
                new_leads.append(lead)
            time.sleep(2)
        save_seen(seen)
    else:
        print("no-fetch: rebuilding leads.md from leads.csv only")

    # Merge with existing leads.csv, deduped by link.
    rows = []
    if LEADS_CSV.exists():
        with open(LEADS_CSV, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    have = {r.get("link", "") for r in rows}
    rows.extend(r for r in new_leads if r["link"] not in have)
    # Newest first, priority cities (Riverside / Grand Terrace) first.
    rows.sort(key=lambda r: r.get("date_found", ""), reverse=True)
    rows.sort(key=lambda r: (r.get("city") or "").lower() in PRIORITY_CITIES, reverse=True)

    fields = ["date_found", "title", "price", "beds", "baths", "sqft", "city",
              "link", "distress_score", "fsbo", "notes"]
    with open(LEADS_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    lines = [
        "# Wholesaling leads — Riverside / Grand Terrace (free sources)",
        "",
        f"Updated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} — "
        f"{len(rows)} leads on file, {len(new_leads)} new this run.",
        "",
        "Sources: Craigslist Inland Empire public RSS (free, no login) + "
        "Auction.com pre-foreclosure search pages (public, no login — "
        "usually blocked by bot protection; check by hand, see below). "
        "These are LEADS, not deals. Next step for each one: look up the ARV "
        "(Zillow/Redfin estimate, free), then run "
        "`python3 deal_screener.py --price <asking> --arv <ARV> --sqft <sqft> "
        "--repair-level <light|medium|heavy|full>` before you call anyone. "
        "Auction.com rows are pre-foreclosures: check the equity on "
        "Assigns.com first, then run the screener.",
        "",
    ]
    if errors:
        lines += ["## Feed problems this run", ""]
        lines += [f"- {e}" for e in errors]
        lines.append("")
    if not rows:
        lines += [
            "No leads on file yet. That usually means a feed was blocked or "
            "nothing in the area matched today — it does NOT mean there are no "
            "deals. Check Zillow FSBO by hand (Zillow blocks bots, so it is "
            "not in this script) and check Auction.com pre-foreclosures by "
            "hand too (it blocks bots as well) and log anything you find in "
            "manual_leads_template.csv.",
            "",
        ]
    else:
        lines += ["| Date | City | Price | Beds | Sqft | Distress | FSBO | Link |",
                  "|---|---|---|---|---|---|---|---|"]
        for r in rows:
            price = f"${int(r['price']):,}" if str(r.get("price", "")).isdigit() else ""
            lines.append(
                f"| {r.get('date_found','')} | {r.get('city','')} | {price} | "
                f"{r.get('beds','')} | {r.get('sqft','')} | {r.get('distress_score','')} | "
                f"{r.get('fsbo','')} | [listing]({r.get('link','')}) |"
            )
        lines.append("")
        for r in rows:
            price = f"${int(r['price']):,}" if str(r.get("price", "")).isdigit() else "?"
            lines.append(f"### {r.get('title','')[:100]}")
            lines.append(f"- City: {r.get('city','')} | Price: {price}")
            lines.append(f"- Link: {r.get('link','')}")
            if r.get("notes"):
                lines.append(f"- Note: {r.get('notes','')}")
            lines.append("")
    LEADS_MD.write_text("\n".join(lines), encoding="utf-8")

    print(f"leads: {len(rows)} on file, {len(new_leads)} new")
    if errors:
        print("feed problems:")
        for e in errors:
            print(f"  - {e}")
    print(f"wrote {LEADS_CSV.name} and {LEADS_MD.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
