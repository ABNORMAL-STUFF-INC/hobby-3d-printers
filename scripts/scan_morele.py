#!/usr/bin/env python3
"""Independent PLN price scan on Morele.net for every shortlisted model.

Searches Morele, picks the best-matching product page, reads JSON-LD (price,
availability, rating) and stores data/morele_scan.json. Used to cross-check prices
collected during research.
"""
import json, os, re, sys, time, unicodedata
from bs4 import BeautifulSoup
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from fetch import fetch

QUERIES = [
    "bambu lab a1 mini", "bambu lab a1 mini combo", "bambu lab a1", "bambu lab a1 combo",
    "bambu lab a2l", "bambu lab a2l combo", "bambu lab p1s", "bambu lab p1s combo",
    "bambu lab p2s", "bambu lab p2s combo", "bambu lab x2d", "bambu lab x2d combo",
    "prusa core one plus", "snapmaker u1", "creality ender-3 v3 se", "creality k2 combo",
    "creality k2 pro", "qidi q2 combo", "anycubic kobra x", "anycubic kobra s1 combo",
    "elegoo centauri carbon", "elegoo centauri carbon 2 combo",
]

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def main():
    out = []
    for q in QUERIES:
        rec = {"query": q}
        try:
            h = fetch("https://www.morele.net/wyszukiwarka/?q=" + q.replace(" ", "%20"))
        except Exception as e:
            rec["error"] = str(e)[:80]; out.append(rec); continue
        soup = BeautifulSoup(h, "lxml")
        links = []
        for a in soup.select('a[href*="morele.net/"]'):
            href = a.get("href")
            name = a.get_text(" ", strip=True)
            if href and name and "/drukarka" in href and href not in [l[0] for l in links]:
                links.append((href, name))
        qn = norm(q)
        best = None
        for href, name in links[:10]:
            nn = norm(name)
            score = len(set(qn.split()) & set(nn.split())) - abs(len(qn.split()) - len(nn.split())) * 0.3
            if best is None or score > best[0]:
                best = (score, href, name)
        if not best:
            rec["error"] = "no link"; out.append(rec); continue
        rec["title"] = best[2]; rec["url"] = best[1]
        try:
            ph = fetch(best[1])
        except Exception as e:
            rec["error"] = str(e)[:80]; out.append(rec); continue
        psoup = BeautifulSoup(ph, "lxml")
        for tag in psoup.find_all("script", type="application/ld+json"):
            try:
                d = json.loads(tag.string or "")
            except Exception:
                continue
            if isinstance(d, dict) and d.get("@type") == "Product":
                off = d.get("offers") or {}
                rec["price"] = off.get("price") or off.get("lowPrice")
                rec["availability"] = off.get("availability")
                rt = d.get("aggregateRating") or {}
                rec["rating"] = rt.get("ratingValue"); rec["reviews"] = rt.get("reviewCount")
                rec["name"] = d.get("name")
                break
        out.append(rec)
        time.sleep(0.6)
        print(f"{str(rec.get('price')):>8} | {str(rec.get('availability'))[-12:]:>12} | {rec.get('title','')[:60]}")

    json.dump(out, open(os.path.join(ROOT, "data", "morele_scan.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("saved", len(out))

if __name__ == "__main__":
    main()
