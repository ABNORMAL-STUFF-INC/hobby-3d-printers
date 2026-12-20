#!/usr/bin/env python3
"""Fetch every Ceneo product listed in data/ceneo_listing.json and record price/rating."""
import json, os, re, sys, time
from bs4 import BeautifulSoup
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from fetch import fetch

lst = json.load(open(os.path.join(ROOT, "data", "ceneo_listing.json"), encoding="utf-8"))
out = []
for i, p in enumerate(lst):
    url = p.get("url")
    if not url or "ceneo.pl" not in url:
        continue
    try:
        h = fetch(url)
    except Exception as e:
        print("fail", url, e); continue
    rec = {"name": p["name"], "url": url, "listed_price": p.get("price_low"),
           "listed_rating": p.get("rating"), "listed_reviews": p.get("reviews")}
    soup = BeautifulSoup(h, "lxml")
    for tag in soup.find_all("script", type="application/ld+json"):
        try:
            d = json.loads(tag.string or "")
        except Exception:
            continue
        if isinstance(d, dict) and d.get("@type") == "Product":
            off = d.get("offers") or {}
            rec["price"] = off.get("lowPrice") or off.get("price")
            rec["currency"] = off.get("priceCurrency")
            rec["offer_count"] = off.get("offerCount")
            rt = d.get("aggregateRating") or {}
            rec["rating"] = rt.get("ratingValue")
            rec["reviews"] = rt.get("reviewCount") or rt.get("ratingCount")
            rec["ceneo_name"] = d.get("name")
            break
    out.append(rec)
    time.sleep(0.4)

json.dump(out, open(os.path.join(ROOT, "data", "market_scan.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("scanned", len(out))
for r in sorted(out, key=lambda x: x.get("price") or 0):
    print(f"{r.get('price') or 0:>8.0f} | {str(r.get('rating')):>4} ({r.get('reviews')}) | offers {str(r.get('offer_count')):>3} | {r['name'][:55]}")
