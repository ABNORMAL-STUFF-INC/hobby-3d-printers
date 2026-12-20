import hashlib, json, os, re, sys
from bs4 import BeautifulSoup

RAW = "/home/hermes/projects/3d-printer-report/data/raw"
def load(url):
    key = hashlib.sha1(url.encode()).hexdigest()[:16] + ".html"
    return open(os.path.join(RAW, key), encoding="utf-8", errors="replace").read()

url = sys.argv[1]
h = load(url)
soup = BeautifulSoup(h, "lxml")
# JSON-LD offers / itemList
for tag in soup.find_all("script", type="application/ld+json"):
    try:
        d = json.loads(tag.string or "")
    except Exception:
        continue
    if isinstance(d, dict) and d.get("@type") == "ItemList":
        els = d.get("itemListElement", [])
        print("ItemList:", len(els))
        for e in els[:40]:
            it = e.get("item") or e
            off = it.get("offers") or {}
            pr = off.get("price") or off.get("lowPrice")
            print(f"  {str(pr):>9} | {str(it.get('name'))[:70]}")
        break
else:
    print("no ItemList; product tiles:")
    # generic: find product links with price text
    items = soup.select("li.product-miniature, .product-miniature, article")
    print("tiles", len(items))
    for it in items[:30]:
        a = it.find("a")
        pr = it.select_one(".price")
        print("  ", (it.get_text(" ", strip=True)[:100]))
