#!/usr/bin/env python3
"""Crawl Botland 3D-printer category pages -> data/botland_scan.json (printers <= 5000 PLN)."""
import json, os, re, sys, time, unicodedata
from bs4 import BeautifulSoup
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from fetch import fetch

CAT = "https://botland.com.pl/842-drukarki-3d"
out = {}
for page in range(1, 25):
    url = CAT if page == 1 else f"{CAT}?page={page}"
    try:
        h = fetch(url)
    except Exception as e:
        print("fail", page, e); break
    soup = BeautifulSoup(h, "lxml")
    tiles = soup.select(".product-miniature, article.product-miniature")
    if not tiles:
        print("no tiles on page", page); break
    found = 0
    for t in tiles:
        a = t.find("a", href=True)
        if not a:
            continue
        img = t.find("img")
        name = (img.get("alt") if img and img.get("alt") else "") or a.get_text(" ", strip=True)
        pel = t.select_one(".js-edge-product-price-final, .product-miniature__price")
        ptxt = pel.get_text(" ", strip=True) if pel else t.get_text(" ", strip=True)
        m = re.search(r"(\d[\d\s\xa0]*[.,]\d\d)\s*zł", ptxt)
        price = None
        if m:
            s = m.group(1).replace("\xa0", "").replace(" ", "").replace(",", ".")
            try:
                price = float(s)
            except ValueError:
                price = None
        if not name.lower().startswith("drukarka 3d") and "drukarka 3d" not in name.lower():
            continue
        if "pakiet" in name.lower() or "filament" in name.lower():
            continue
        if price is None or price > 5000:
            continue
        key = re.sub(r"\s+", " ", name).strip()
        out[key] = {"name": key[:140], "price": price, "url": a["href"].split("?")[0][:200]}
        found += 1
    print(f"page {page}: tiles={len(tiles)} kept={found} total={len(out)}")
    time.sleep(0.4)

json.dump(sorted(out.values(), key=lambda x: x["price"]),
          open(os.path.join(ROOT, "data", "botland_scan.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
for v in sorted(out.values(), key=lambda x: x["price"]):
    print(f"{v['price']:>7.2f}  {v['name'][:90]}")
