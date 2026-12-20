#!/usr/bin/env python3
"""Generate the static 'Hobby 3D Printers' site into dist/ from data/printers.json."""
import json, os, shutil, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
DIST = os.path.join(ROOT, "dist")

def esc(s):
    return html.escape(str(s)) if s is not None else ""

def slim(p):
    s = p.get("specs") or {}
    c = p.get("consensus") or {}
    f = p.get("foss") or {}
    m = p.get("maintenance") or {}
    return {
        "model": p.get("model"), "brand": (p.get("brand") or "").split()[0],
        "price": p.get("price_pln"), "volume": p.get("volume_l"),
        "per_l": p.get("price_per_litre"),
        "build": " × ".join(str(int(x)) for x in (s.get("build_mm") or []) if x) or "-",
        "enclosed": bool(s.get("enclosed")), "multi": bool(p.get("multicolor_included")),
        "multi_txt": s.get("multicolor") or "",
        "kinematics": s.get("kinematics") or "",
        "speed": s.get("max_speed_mm_s"), "accel": s.get("max_accel"),
        "bed": s.get("bed_temp_c"), "nozzle": s.get("nozzle_temp_c"),
        "camera": bool(s.get("camera")), "level": bool(s.get("auto_leveling")),
        "noise": s.get("noise_db"), "weight": s.get("weight_kg"), "power": s.get("power_w"),
        "conn": s.get("connectivity") or "", "screen": s.get("screen") or "",
        "chamber": s.get("chamber_heating") or "",
        "foss": f.get("score"), "foss_fw": f.get("klipper_or_firmware") or "",
        "foss_note": f.get("notes") or "",
        "verdict": c.get("verdict") or "",
        "pros": c.get("strengths") or [], "cons": c.get("complaints") or [],
        "rating": c.get("rating"), "rating_n": c.get("rating_count"),
        "maint": m.get("level") or "", "issues": m.get("typical_issues") or [],
        "consumables": m.get("consumables") or [],
        "notes": p.get("notes") or "", "shop": p.get("shop") or "",
        "urls": (p.get("price_url") or [])[:2],
    }

def main():
    ds = json.load(open(os.path.join(ROOT, "data", "printers.json"), encoding="utf-8"))
    data = [slim(p) for p in sorted(ds, key=lambda p: p["price_pln"] or 0)]
    prices = [d["price"] for d in data if d["price"]]
    brands = sorted({d["brand"] for d in data})
    stats = {
        "models": len(data), "brands": len(brands),
        "min": int(min(prices)), "max": int(max(prices)),
        "median": int(sorted(prices)[len(prices) // 2]),
        "multi": sum(1 for d in data if d["multi"]),
        "enclosed": sum(1 for d in data if d["enclosed"]),
        "date": "20 December 2026",
    }
    tpl = open(os.path.join(HERE, "site_template.html"), encoding="utf-8").read()
    out = (tpl.replace("/*__DATA__*/", json.dumps(data, ensure_ascii=False))
              .replace("__STATS_JSON__", json.dumps(stats, ensure_ascii=False))
              .replace("__BRANDS_JSON__", json.dumps(brands, ensure_ascii=False))
              .replace("__DATE__", stats["date"]))
    os.makedirs(DIST, exist_ok=True)
    open(os.path.join(DIST, "index.html"), "w", encoding="utf-8").write(out)
    os.makedirs(os.path.join(DIST, "fonts"), exist_ok=True)
    for fn in ("Carlito-Regular.ttf", "Carlito-Bold.ttf", "Carlito-Italic.ttf", "Carlito-BoldItalic.ttf"):
        src = os.path.expanduser(os.path.join("~/.fonts", fn))
        if os.path.exists(src):
            shutil.copy(src, os.path.join(DIST, "fonts", fn))
    os.makedirs(os.path.join(DIST, "charts"), exist_ok=True)
    for fn in ("price_vs_volume.png", "foss_by_brand.png", "price_per_litre.png", "feature_matrix_1.png"):
        src = os.path.join(ROOT, "charts", fn)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(DIST, "charts", fn))
    pdf = os.path.join(ROOT, "out", "3d-printers-under-5000-pln-2026-12.pdf")
    if os.path.exists(pdf):
        shutil.copy(pdf, os.path.join(DIST, "report.pdf"))
    json.dump(data, open(os.path.join(DIST, "printers.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print("site written:", DIST, "models:", len(data), "html bytes:", len(out))

if __name__ == "__main__":
    main()
