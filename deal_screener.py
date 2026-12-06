#!/usr/bin/env python3
"""
deal_screener.py — the math that decides whether a lead is worth an offer.

The 70% rule (the standard wholesaler screen):
    Max Allowable Offer (MAO) = 70% of ARV - repair cost - your assignment fee
    End-buyer price          = MAO + your assignment fee
    (so the end buyer is in at 70% of ARV minus repairs — the deal works for them)

Repair levels (rough per-sqft, Inland Empire single-family — verify on the walkthrough):
    light   $10/sqft  — paint, carpet, cleanup
    medium  $25/sqft  — kitchen/bath refresh, flooring, fixtures
    heavy   $45/sqft  — roof, HVAC, plumbing, major systems
    full    $65/sqft  — down-to-the-studs

Verdict:
    PASS     asking price is at or below MAO — make the offer
    CONSIDER asking price is above MAO but the end buyer is still under
             80% of ARV minus repairs — thin, only if the seller will move
    SKIP     no spread. Do not chase it.

This is MATH, not a promise. It cannot see the house. Walk the property (or get
photos/video) before you sign anything, and get a real ARV from sold comps —
a Zillow Zestimate alone is not an ARV. And the ARV is not an equity check:
verify the mortgage balance and equity on Propwire.com (free) or Assigns.com
before you call anyone — if the owner owes more than the house is worth,
there is no deal.

Usage:
  python3 deal_screener.py --price 105000 --arv 250000 --sqft 1200 --repair-level medium
  python3 deal_screener.py --price 105000 --arv 250000 --sqft 1200 --repairs 30000 --fee 8000
  python3 deal_screener.py --batch leads_with_arv.csv   # needs price,arv,sqft columns
"""

import argparse
import csv
import sys

REPAIR_PER_SQFT = {"light": 10, "medium": 25, "heavy": 45, "full": 65}
DEFAULT_FEE = 8000  # the reel's fee size; change it with --fee


def screen(price, arv, sqft, repairs, fee):
    mao = round(0.70 * arv - repairs - fee)
    buyer_price = mao + fee
    buyer_pct = (buyer_price / arv * 100) if arv else 0
    spread = price - mao  # how far over MAO the asking price sits (negative = room)
    if price <= mao:
        verdict = "PASS"
        why = "asking price is at or below your max offer — the numbers work"
    elif buyer_price + (price - mao) <= 0.80 * arv - repairs:
        verdict = "CONSIDER"
        why = "thin — only worth it if the seller comes down toward the max offer"
    else:
        verdict = "SKIP"
        why = "no spread — the end buyer would be in too deep"
    return {
        "mao": mao,
        "buyer_price": buyer_price,
        "buyer_pct_of_arv": round(buyer_pct, 1),
        "over_mao_by": spread,
        "verdict": verdict,
        "why": why,
    }


def fmt(n):
    return f"${n:,}"


def print_result(label, price, arv, sqft, repairs, fee, r):
    print(f"--- {label} ---")
    print(f"Asking price:      {fmt(price)}")
    print(f"ARV:               {fmt(arv)}")
    print(f"Repairs:           {fmt(repairs)} ({sqft} sqft)")
    print(f"Your fee target:   {fmt(fee)}")
    print(f"Max offer (MAO):   {fmt(r['mao'])}  = 70% of ARV - repairs - fee")
    print(f"End-buyer price:   {fmt(r['buyer_price'])} ({r['buyer_pct_of_arv']}% of ARV)")
    print(f"Asking vs MAO:     {fmt(r['over_mao_by'])} over" if r["over_mao_by"] > 0
          else f"Asking vs MAO:     {fmt(-r['over_mao_by'])} under")
    print(f"Verdict:           {r['verdict']} — {r['why']}")
    print("Equity check:    verify the mortgage balance + equity on Propwire.com (free) or Assigns.com before you call — never call on a lead whose equity you have not checked.")
    print()


def main():
    p = argparse.ArgumentParser(description="Screen a wholesale deal with the 70% rule")
    p.add_argument("--price", type=int, help="seller asking / list price")
    p.add_argument("--arv", type=int, help="after-repair value (from sold comps)")
    p.add_argument("--sqft", type=int, default=0, help="living sqft")
    p.add_argument("--repairs", type=int, default=None, help="repair cost in dollars")
    p.add_argument("--repair-level", choices=REPAIR_PER_SQFT,
                   default="medium", help="used when --repairs is not given")
    p.add_argument("--fee", type=int, default=DEFAULT_FEE,
                   help="assignment fee you want (default 8000)")
    p.add_argument("--batch", help="CSV with price,arv,sqft columns (repairs optional)")
    args = p.parse_args()

    if args.batch:
        with open(args.batch, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        out = []
        for row in rows:
            try:
                price = int(str(row.get("price", "")).replace(",", "").replace("$", ""))
                arv = int(str(row.get("arv", "")).replace(",", "").replace("$", ""))
                sqft = int(str(row.get("sqft", "") or 0).replace(",", ""))
            except ValueError:
                print(f"skip row (bad numbers): {row}")
                continue
            repairs = row.get("repairs")
            repairs = int(repairs) if repairs else sqft * REPAIR_PER_SQFT[args.repair_level]
            r = screen(price, arv, sqft, repairs, args.fee)
            out.append({**row, "mao": r["mao"], "buyer_price": r["buyer_price"],
                        "verdict": r["verdict"]})
            print_result(row.get("title", row.get("link", "deal"))[:60],
                         price, arv, sqft, repairs, args.fee, r)
        with open("screened.csv", "w", newline="", encoding="utf-8") as f:
            if out:
                w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
                w.writeheader()
                w.writerows(out)
        print(f"wrote screened.csv ({len(out)} deals)")
        return 0

    if args.price is None or args.arv is None:
        p.error("--price and --arv are required (or use --batch)")
    repairs = args.repairs if args.repairs is not None else args.sqft * REPAIR_PER_SQFT[args.repair_level]
    r = screen(args.price, args.arv, args.sqft, repairs, args.fee)
    print_result("deal", args.price, args.arv, args.sqft, repairs, args.fee, r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
