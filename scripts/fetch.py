#!/usr/bin/env python3
"""Buyer-side fetch with caching. Usage: python fetch.py URL [URL...] [--show]"""
import hashlib, os, sys, time
import requests

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "raw")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0 Safari/537.36")

def fetch(url, refresh=False, timeout=25):
    os.makedirs(RAW, exist_ok=True)
    key = hashlib.sha1(url.encode()).hexdigest()[:16] + ".html"
    path = os.path.join(RAW, key)
    if os.path.exists(path) and not refresh:
        return open(path, encoding="utf-8", errors="replace").read()
    r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": "pl-PL,pl;q=0.9,en;q=0.8"},
                     timeout=timeout)
    r.raise_for_status()
    open(path, "w", encoding="utf-8").write(r.text)
    time.sleep(0.8)
    return r.text

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for u in args:
        try:
            h = fetch(u, refresh="--refresh" in sys.argv)
            print(f"{len(h):>8} chars  {u}")
        except Exception as e:
            print(f"   FAIL  {u}: {type(e).__name__}: {e}")
