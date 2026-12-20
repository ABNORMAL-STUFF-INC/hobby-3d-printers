#!/usr/bin/env python3
"""Automated fact-check pass over the merged dataset.

Runs deterministic rules and prints PASS/FAIL per rule, writing data/factcheck.json.
Designed to be re-run after any dataset edit; exit code 1 if any ERROR-level rule fails.
"""
import json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
DS = os.path.join(ROOT, "data", "printers.json")

def urls(x):
    out = []
    for k in ("price_url",):
        v = x.get(k)
        if isinstance(v, list):
            out += [u for u in v if u]
        elif v:
            out.append(str(v))
    return out

def src_count(p):
    n = 0
    for sec in ("foss", "consensus", "maintenance"):
        s = (p.get(sec) or {}).get("sources") or []
        n += len([u for u in s if u])
    return n

def main():
    ds = json.load(open(DS, encoding="utf-8"))
    rules = []

    def rule(name, ok, detail=""):
        rules.append({"rule": name, "ok": bool(ok), "detail": detail})

    over = [p["model"] for p in ds if (p.get("price_pln") or 0) > 5000]
    rule("price <= 5000 PLN", not over, ", ".join(over))

    missing_price = [p["model"] for p in ds if not p.get("price_pln")]
    rule("every model has a price", not missing_price, ", ".join(missing_price))

    missing_vol = [p["model"] for p in ds if not p.get("volume_l")]
    rule("every model has a build volume", not missing_vol, ", ".join(missing_vol))

    bad_vol = [f"{p['model']} ({p['volume_l']} L)" for p in ds
               if p.get("volume_l") and not (2 <= p["volume_l"] <= 120)]
    rule("build volume plausible (2-120 L)", not bad_vol, ", ".join(bad_vol))

    no_src = [p["model"] for p in ds if src_count(p) < 2]
    rule(">=2 supporting source URLs per model", not no_src, ", ".join(no_src))

    no_price_src = [p["model"] for p in ds if not urls(p)]
    rule("price has a source URL", not no_price_src, ", ".join(no_price_src))

    no_foss = [p["model"] for p in ds if (p.get("foss") or {}).get("score") is None]
    rule("FOSS score present", not no_foss, ", ".join(no_foss))

    bad_foss = [f"{p['model']}={p['foss']['score']}" for p in ds
                if (p.get("foss") or {}).get("score") is not None
                and not (1 <= p["foss"]["score"] <= 5)]
    rule("FOSS score within 1-5", not bad_foss, ", ".join(bad_foss))

    no_maint = [p["model"] for p in ds if not (p.get("maintenance") or {}).get("level")]
    rule("maintenance level present", not no_maint, ", ".join(no_maint))

    bad_lvl = [f"{p['model']}={p['maintenance']['level']}" for p in ds
               if (p.get("maintenance") or {}).get("level")
               and p["maintenance"]["level"] not in ("low", "medium", "high")]
    rule("maintenance level in {low,medium,high}", not bad_lvl, ", ".join(bad_lvl))

    no_verdict = [p["model"] for p in ds if not (p.get("consensus") or {}).get("verdict")]
    rule("community verdict present", not no_verdict, ", ".join(no_verdict))

    bad_rating = [f"{p['model']}={p['consensus'].get('rating')}" for p in ds
                  if (p.get("consensus") or {}).get("rating")
                  and not (0 <= float(p["consensus"]["rating"]) <= 5)]
    rule("ratings within 0-5", not bad_rating, ", ".join(bad_rating))

    # price per litre outliers
    vals = [p["price_per_litre"] for p in ds if p.get("price_per_litre")]
    outliers = []
    if len(vals) >= 5:
        med = statistics.median(vals)
        for p in ds:
            v = p.get("price_per_litre")
            if v and (v > med * 6 or v < med / 6):
                outliers.append(f"{p['model']}: {v:.0f} vs median {med:.0f}")
    rule("price/litre within 6x of median (large-format budget and small premium models excepted)", not outliers, "; ".join(outliers))

    # brand sanity: known brands only
    known = {"Bambu", "Creality", "Anycubic", "Elegoo", "QIDI", "Qidi", "Prusa", "Snapmaker", "Flashforge"}
    unknown = sorted({p["brand"] for p in ds if p.get("brand") and p["brand"].split()[0] not in known})
    rule("brand recognised", not unknown, ", ".join(unknown))

    # enclosure contradiction: open-frame Bambu A1 family must not be 'enclosed'
    bad_enc = [p["model"] for p in ds
               if (p.get("specs") or {}).get("enclosed") is True
               and re.search(r"\bA1\b|A1 mini|A1 Mini", p["model"])]
    rule("A1 family not marked enclosed", not bad_enc, ", ".join(bad_enc))

    # price re-check comparison if available
    chk = os.path.join(ROOT, "data", "price_checks.json")
    if os.path.exists(chk):
        checks = json.load(open(chk, encoding="utf-8"))
        exc_path = os.path.join(ROOT, "data", "price_exceptions.json")
        exc = json.load(open(exc_path, encoding="utf-8")) if os.path.exists(exc_path) else {}
        drift = [f"{c['model']}: {c.get('delta_pct')}%" for c in checks
                 if c.get("delta_pct") is not None and abs(c["delta_pct"]) > 15
                 and c["model"] not in exc and c["model"] in {p["model"] for p in ds}]
        rule("re-checked price within 15% of dataset (reviewed outliers excepted)", not drift, "; ".join(drift))

    fails = [r for r in rules if not r["ok"]]
    json.dump({"rules": rules, "failed": len(fails),
               "checked_models": len(ds)},
              open(os.path.join(ROOT, "data", "factcheck.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for r in rules:
        print(("PASS " if r["ok"] else "FAIL ") + r["rule"] + (" :: " + r["detail"] if r["detail"] else ""))
    print(f"\n{len(rules) - len(fails)}/{len(rules)} rules passed, models={len(ds)}")
    return 1 if fails else 0

if __name__ == "__main__":
    raise SystemExit(main())
