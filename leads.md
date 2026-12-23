# Wholesaling leads — Riverside / Grand Terrace (free sources)

Updated 2026-12-23 19:50 UTC — 0 leads on file, 0 new this run.

Sources: Craigslist Inland Empire public RSS (free, no login) + Auction.com pre-foreclosure search pages (public, no login — usually blocked by bot protection; check by hand, see below). These are LEADS, not deals. Next step for each one: look up the ARV (Zillow/Redfin estimate, free), then run `python3 deal_screener.py --price <asking> --arv <ARV> --sqft <sqft> --repair-level <light|medium|heavy|full>` before you call anyone. Auction.com rows are pre-foreclosures: check the equity on Assigns.com first, then run the screener.

## Feed problems this run

- inland-empire-rea: HTTP 403
- inland-empire-owner: HTTP 403
- auction-riverside: blocked by bot protection (Incapsula) — no listings fetched; check Auction.com by hand (see setup.md)
- auction-riverside-county: blocked by bot protection (Incapsula) — no listings fetched; check Auction.com by hand (see setup.md)
- auction-san-bernardino-county: blocked by bot protection (Incapsula) — no listings fetched; check Auction.com by hand (see setup.md)

No leads on file yet. That usually means a feed was blocked or nothing in the area matched today — it does NOT mean there are no deals. Check Zillow FSBO by hand (Zillow blocks bots, so it is not in this script) and check Auction.com pre-foreclosures by hand too (it blocks bots as well) and log anything you find in manual_leads_template.csv.
