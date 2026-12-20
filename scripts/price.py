import hashlib, json, os, re, sys

RAW = "/home/hermes/projects/3d-printer-report/data/raw"

def load(url):
    key = hashlib.sha1(url.encode()).hexdigest()[:16] + ".html"
    return open(os.path.join(RAW, key), encoding="utf-8", errors="replace").read()

def lds(h):
    out = []
    for b in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S):
        try:
            out.append(json.loads(b.strip()))
        except Exception:
            pass
    return out

def walk(o, depth=0):
    if isinstance(o, dict):
        t = o.get("@type")
        if t in ("Product",) or (isinstance(t, list) and "Product" in t):
            offers = o.get("offers")
            ag = o.get("aggregateRating")
            print("  NAME:", o.get("name"))
            print("  offers:", json.dumps(offers, ensure_ascii=False)[:600])
            print("  rating:", json.dumps(ag, ensure_ascii=False))
            print("  brand:", json.dumps(o.get("brand"), ensure_ascii=False)[:200])
            print("  sku:", o.get("sku"), "| gtin:", o.get("gtin13") or o.get("gtin"))
        for v in o.values():
            walk(v, depth + 1)
    elif isinstance(o, list):
        for v in o:
            walk(v, depth + 1)

if __name__ == "__main__":
    for url in sys.argv[1:]:
        h = load(url)
        print("==", url, len(h))
        for d in lds(h):
            walk(d)
