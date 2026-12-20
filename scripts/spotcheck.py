import json, os, re, sys
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import fetch

for p in json.load(open("/home/hermes/projects/3d-printer-report/data/research/premium.json")):
    print("==", p["model"], f"dataset={p['price_pln']}")
    for u in p.get("price_url", [])[:2]:
        try:
            h = fetch(u, refresh=True)
        except Exception as e:
            print("  FAIL", u[:70], e); continue
        soup = BeautifulSoup(h, "lxml")
        found = []
        for tag in soup.find_all("script", type="application/ld+json"):
            try:
                d = json.loads(tag.string or "")
            except Exception:
                continue
            items = d if isinstance(d, list) else ([d] if isinstance(d, dict) else [])
            for it in items:
                if isinstance(it, dict) and it.get("@type") in ("Product", "Offer", "AggregateOffer"):
                    off = it.get("offers") if it.get("@type") == "Product" else it
                    if isinstance(off, dict):
                        found.append((it.get("@type"), off.get("price") or off.get("lowPrice"), off.get("availability")))
                    elif isinstance(off, list) and off:
                        found.append((it.get("@type"), off[0].get("price"), off[0].get("availability")))
        print("  ", u[:78], "->", found[:3], "| title:", (soup.title.string or "")[:60])
