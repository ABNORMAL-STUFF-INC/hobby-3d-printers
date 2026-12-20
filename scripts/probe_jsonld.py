import hashlib, json, os, re, sys

RAW = "/home/hermes/projects/3d-printer-report/data/raw"

def load(url):
    key = hashlib.sha1(url.encode()).hexdigest()[:16] + ".html"
    return open(os.path.join(RAW, key), encoding="utf-8", errors="replace").read()

url = sys.argv[1]
h = load(url)
blocks = re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
print("json-ld blocks:", len(blocks))
for b in blocks:
    try:
        d = json.loads(b)
    except Exception as e:
        print("  bad json:", str(e)[:60]); continue
    items = d if isinstance(d, list) else d.get("@graph", [d])
    if isinstance(d, dict) and "offers" in d:
        items = [d]
    for it in items if isinstance(items, list) else [items]:
        t = it.get("@type")
        if t in ("Product", "AggregateOffer", "Offer"):
            pr = it.get("offers")
            print("TYPE", t, "| name:", str(it.get("name"))[:70])
            print("   brand:", it.get("brand"), "| sku:", it.get("sku"), "| mpn:", it.get("mpn"))
            print("   rating:", it.get("aggregateRating"))
            if isinstance(pr, dict) and pr.get("@type") == "AggregateOffer":
                print("   price range:", pr.get("lowPrice"), pr.get("priceCurrency"), "offers:", len(pr.get("offers", []) if isinstance(pr.get("offers"), list) else []))
                for o in (pr.get("offers") or [])[:4]:
                    print("      shop offer:", o.get("price"), o.get("priceCurrency"), o.get("availability"), str(o.get("seller"))[:40] if o.get("seller") else o.get("url"))
            elif isinstance(pr, dict):
                print("   price:", pr.get("price"), pr.get("priceCurrency"), pr.get("availability"))
            elif isinstance(pr, list) and pr:
                print("   offers list:", len(pr), pr[0])
