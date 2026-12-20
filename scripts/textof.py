import hashlib, os, re, sys
from bs4 import BeautifulSoup

RAW = "/home/hermes/projects/3d-printer-report/data/raw"

def load(url):
    key = hashlib.sha1(url.encode()).hexdigest()[:16] + ".html"
    return open(os.path.join(RAW, key), encoding="utf-8", errors="replace").read()

url = sys.argv[1]
h = load(url)
soup = BeautifulSoup(h, "lxml")
for t in soup(["script", "style", "noscript"]):
    t.decompose()
text = soup.get_text("\n")
lines = [l.strip() for l in text.split("\n") if l.strip()]
print("\n".join(lines[: int(sys.argv[2]) if len(sys.argv) > 2 else 80]))
