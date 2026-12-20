#!/usr/bin/env python3
"""Crawl Ceneo category listing (sorted by popularity) -> data/ceneo_listing.json"""
import json, os, re, sys, time
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import fetch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "ceneo_listing.json")
CAT = "https://www.ceneo.pl/Drukarki_3D"

items = {}
pages = list(range(1, 13))
for p in pages:
    url = CAT if p == 1 else f"{CAT}/{p}"
    try:
        h = fetch(url)
    except Exception as e:
        print("fail", p, e); continue
    blocks = re.findall(r'type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
    got = 0
    for b in blocks:
        try:
            d = json.loads(b)
        except Exception:
            continue
        if isinstance(d, dict) and d.get("@type") == "ItemList":
            for e in d.get("itemListElement", []):
                it = e.get("item") or {}
                name = it.get("name")
                if not name:
                    continue
                offers = it.get("offers") or {}
                rt = it.get("aggregateRating") or {}
                pid = (it.get("url") or "").split("?")[0].rstrip("/").split("/")[-1]
                items[pid or name] = {
                    "name": name, "price_low": offers.get("lowPrice"),
                    "offers": offers.get("offerCount"), "currency": offers.get("priceCurrency"),
                    "rating": rt.get("ratingValue"), "reviews": rt.get("reviewCount") or rt.get("ratingCount"),
                    "url": (it.get("url") or "").split("?")[0], "page": p,
                }
                got += 1
    print(f"page {p}: {got} items (total {len(items)})")
    time.sleep(0.5)

json.dump(list(items.values()), open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved", OUT, len(items))
