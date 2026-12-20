#!/usr/bin/env python3
"""Independent price re-check.

For each model in data/printers.json, re-fetch every URL in `price_url` (Ceneo product
page or shop page), extract the lowest/primary price from JSON-LD, and compare with the
price stored in the dataset. Writes data/price_checks.json and prints a diff table.
"""
import json, os, re, sys
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from fetch import fetch

def extract(url):
    h = fetch(url, refresh=True)
    soup = BeautifulSoup(h, "lxml")
    prices, names = [], []
    for tag in soup.find_all("script", type="application/ld+json"):
        try:
            d = json.loads(tag.string or "")
        except Exception:
            continue
        items = d if isinstance(d, list) else d.get("@graph", [d]) if isinstance(d, dict) else []
        if isinstance(d, dict):
            items = [d]
        for it in items:
            if not isinstance(it, dict):
                continue
            if it.get("@type") == "Product":
                names.append(it.get("name"))
            off = it.get("offers")
            if isinstance(off, dict):
                if off.get("@type") == "AggregateOffer" and off.get("lowPrice"):
                    prices.append(("low", float(off["lowPrice"])))
                elif off.get("price"):
                    prices.append(("offer", float(off["price"])))
            if it.get("@type") == "AggregateOffer" and it.get("lowPrice"):
                prices.append(("low", float(it["lowPrice"])))
    if not prices:
        # fallback 1: Open Graph product meta (Botland and similar stores)
        m = re.search(r'product:price:amount"\s+content="([\d.,]+)"', h)
        if m:
            prices.append(("meta", float(m.group(1).replace(",", "."))))
    if not prices:
        # fallback: first price-looking string near "zł"
        m = re.search(r'(\d[\d\s]{2,6},\d{2})\s*zł', h)
        if m:
            prices.append(("regex", float(m.group(1).replace(" ", "").replace(",", "."))))
    return names, prices

def main():
    ds = json.load(open(os.path.join(ROOT, "data", "printers.json"), encoding="utf-8"))
    out = []
    for p in ds:
        urls = p.get("price_url") or []
        rec = {"model": p["model"], "dataset_price_pln": p["price_pln"], "checks": []}
        best = ""
        for u in urls[:3]:
            try:
                names, prices = extract(u)
            except Exception as e:
                rec["checks"].append({"url": u, "error": f"{type(e).__name__}: {e}"[:80]})
                continue
            low = min([v for _, v in prices], default=None) if prices else None
            rec["checks"].append({"url": u, "names": names[:2], "prices": prices[:6], "min": low})
            if low is not None and not best:
                best = u
        vals = [v for c in rec["checks"] for _, v in c.get("prices", [])]
        if vals:
            rec["min_seen"] = min(vals)
            rec["delta_pct"] = round((rec["min_seen"] / p["price_pln"] - 1) * 100, 1)
        out.append(rec)
    json.dump(out, open(os.path.join(ROOT, "data", "price_checks.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{'model':<34} {'data':>8} {'seen':>8} {'Δ%':>6}")
    for r in out:
        print(f"{r['model'][:34]:<34} {r['dataset_price_pln']:>8.0f} "
              f"{r.get('min_seen', 0):>8.0f} {r.get('delta_pct', 0):>6.1f}")
    print("wrote data/price_checks.json")

if __name__ == "__main__":
    main()
