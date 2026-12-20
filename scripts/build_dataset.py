#!/usr/bin/env python3
"""Merge research JSON files into one validated dataset.

Input : data/research/*.json  (lists of printer dicts, or objects with a 'printers' key)
Output: data/printers.json, data/printers.csv
Derived: volume_l, price_per_litre, feature flags count.
"""
import csv, glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
RES = os.path.join(ROOT, "data", "research")

def load_all():
    rows = []
    files = sorted(glob.glob(os.path.join(RES, "*.json")))
    files += sorted(glob.glob(os.path.join(ROOT, "data", "research2", "*.json")))
    for path in files:
        try:
            data = json.load(open(path, encoding="utf-8"))
        except Exception as e:
            print("skip", path, e); continue
        if isinstance(data, dict):
            data = data.get("printers") or data.get("models") or []
        for p in data if isinstance(data, list) else []:
            if isinstance(p, dict) and p.get("model"):
                p["_src_file"] = os.path.basename(path)
                rows.append(p)
    return rows

def num(v):
    if isinstance(v, (int, float)):
        return v
    if isinstance(v, str):
        m = re.search(r"-?\d+(?:[.,]\d+)?", v.replace(" ", ""))
        if m:
            return float(m.group(0).replace(",", "."))
    return None

def normalise(p):
    s = p.setdefault("specs", {}) or {}
    bv = s.get("build_mm")
    if isinstance(bv, str):
        s["build_mm"] = [num(x) for x in re.findall(r"\d+(?:\.\d+)?", bv)[:3]]
    p["price_pln"] = num(p.get("price_pln"))
    p["brand"] = p.get("brand") or (p["model"].split()[0] if p.get("model") else "?")
    for k in ("max_speed_mm_s", "max_accel", "bed_temp_c", "nozzle_temp_c", "nozzle_mm",
              "noise_db", "weight_kg", "power_w"):
        if k in s:
            s[k] = num(s[k])
    f = p.get("foss") or {}
    if isinstance(f, dict) and f.get("score") is not None:
        f["score"] = num(f["score"])
    p["foss"] = f
    m = p.get("maintenance") or {}
    if isinstance(m, dict):
        m["level"] = (m.get("level") or "").lower() or None
        if m["level"] in ("medium-high", "medium/high", "med-high"):
            m["level"] = "medium"
    p["maintenance"] = m
    p["consensus"] = p.get("consensus") or {}
    bv = s.get("build_mm") or []
    if len(bv) == 3 and all(isinstance(x, (int, float)) for x in bv) and all(bv):
        p["volume_l"] = round(bv[0] * bv[1] * bv[2] / 1e6, 1)
    else:
        p["volume_l"] = None
    p["price_per_litre"] = round(p["price_pln"] / p["volume_l"], 0) if p.get("price_pln") and p.get("volume_l") else None
    # is a multi-colour feeder actually in the box at this price?
    multi_txt = str(s.get("multicolor") or "").lower()
    included = False
    if multi_txt and not re.search(r"(optional|not included|sold separately|none included|^none\b)", multi_txt):
        if re.search(r"(included|bundled|standard|out of the box|natively)", multi_txt) or "combo" in p["model"].lower():
            included = True
    # manual overrides after reading the multicolor strings
    force_exclude = {"Bambu Lab X2D", "QIDI Plus 4", "QIDI Q1 Pro", "Prusa CORE One+ (Gen 2) - assembly kit"}
    if p["model"] in force_exclude:
        included = False
    p["multicolor_included"] = included
    # same-platform consistency for the openness score
    foss_fix = {"Anycubic Kobra X Combo": 2}
    if p["model"] in foss_fix and isinstance(p.get("foss"), dict):
        p["foss"]["score"] = foss_fix[p["model"]]
    return p

def main():
    rows = [normalise(p) for p in load_all()]
    # dedupe by normalised model name, keep the record with more fields
    seen = {}
    for p in rows:
        key = re.sub(r"[^a-z0-9]+", "", p["model"].lower())
        if key in seen:
            if len(json.dumps(p)) > len(json.dumps(seen[key])):
                seen[key] = p
        else:
            seen[key] = p
    rows = list(seen.values())
    # discontinued / not purchasable in Poland: keep out of the comparison
    drop = {"QIDI Q1 Pro"}
    if drop:
        rows = [p for p in rows if p["model"] not in drop]
    # budget cap: the report is about printers that can be bought for <= 5000 PLN
    over = [p["model"] for p in rows if (p.get("price_pln") or 0) > 5000]
    if over:
        print("excluded (over budget):", ", ".join(over))
        json.dump([p for p in rows if p["model"] in over],
                  open(os.path.join(ROOT, "data", "printers_over_budget.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
    rows = [p for p in rows if (p.get("price_pln") or 0) <= 5000]
    rows.sort(key=lambda p: (p.get("price_pln") or 0))
    json.dump(rows, open(os.path.join(ROOT, "data", "printers.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    cols = ["model", "brand", "price_pln", "volume_l", "price_per_litre", "kinematics", "enclosed",
            "multicolor", "foss_score", "maint_level", "rating", "reviews", "shop"]
    with open(os.path.join(ROOT, "data", "printers.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for p in rows:
            s = p.get("specs") or {}
            w.writerow({
                "model": p["model"], "brand": p["brand"], "price_pln": p.get("price_pln"),
                "volume_l": p.get("volume_l"), "price_per_litre": p.get("price_per_litre"),
                "kinematics": s.get("kinematics"), "enclosed": s.get("enclosed"),
                "multicolor": s.get("multicolor"),
                "foss_score": (p.get("foss") or {}).get("score"),
                "maint_level": (p.get("maintenance") or {}).get("level"),
                "rating": (p.get("consensus") or {}).get("rating"),
                "reviews": (p.get("consensus") or {}).get("rating_count"),
                "shop": p.get("shop"),
            })
    print(f"models: {len(rows)}")
    for p in rows:
        print(f"{p.get('price_pln') or 0:>7.0f} | {str(p.get('volume_l')):>5} L | "
              f"foss {(p.get('foss') or {}).get('score')} | maint {(p.get('maintenance') or {}).get('level')} | {p['model'][:52]}")

if __name__ == "__main__":
    main()
