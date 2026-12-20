#!/usr/bin/env python3
"""Generate the report charts from data/printers.json into charts/."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "charts")
os.makedirs(OUT, exist_ok=True)

BRAND_COLORS = {
    "Bambu": "#00A86B", "Creality": "#1f77b4", "Anycubic": "#9467bd", "Elegoo": "#ff7f0e",
    "QIDI": "#d62728", "Qidi": "#d62728", "Prusa": "#8c564b", "Snapmaker": "#17becf",
}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 13,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.alpha": 0.25, "grid.linestyle": "--", "figure.facecolor": "white",
})

def load():
    return json.load(open(os.path.join(ROOT, "data", "printers.json"), encoding="utf-8"))

def short(name):
    for pre, rep in [("Drukarka 3D ", ""), ("Bambu Lab ", "Bambu "), ("BambuLab ", "Bambu "),
                     ("ELEGOO ", "Elegoo ")]:
        name = name.replace(pre, rep)
    name = name.replace(" (single)", "").replace(" single", "")
    return name.strip()

def color(brand):
    return BRAND_COLORS.get((brand or "").split()[0], "#777777")

def chart_price_volume(ds):
    from adjustText import adjust_text
    fig, ax = plt.subplots(figsize=(10.2, 6.2))
    texts = []
    for p in ds:
        if not p.get("volume_l") or not p.get("price_pln"):
            continue
        ax.scatter(p["volume_l"], p["price_pln"], s=95, color=color(p["brand"]), alpha=0.85,
                   edgecolor="white", linewidth=0.8, zorder=3)
        texts.append(ax.text(p["volume_l"], p["price_pln"], short(p["model"]), fontsize=7.4))
    adjust_text(texts, ax=ax, expand=(1.15, 1.4), arrowprops=dict(arrowstyle="-", color="#9CA3AF", lw=0.5),
                force_text=(0.6, 0.9), force_points=(0.3, 0.5))
    ax.set_xlabel("Build volume (litres)")
    ax.set_ylabel("Price in Poland (PLN)")
    ax.set_title("Price vs build volume — FDM printers under 5000 PLN")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.axhline(5000, color="#999", lw=0.8, ls=":")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "price_vs_volume.png"), dpi=160)
    plt.close(fig)

def chart_price_per_litre(ds):
    rows = [p for p in ds if p.get("price_per_litre")]
    rows.sort(key=lambda p: p["price_per_litre"])
    fig, ax = plt.subplots(figsize=(9.5, 0.42 * len(rows) + 1.6))
    y = range(len(rows))
    ax.barh(list(y), [p["price_per_litre"] for p in rows],
            color=[color(p["brand"]) for p in rows], alpha=0.9)
    ax.set_yticks(list(y))
    ax.set_yticklabels([short(p["model"])[:42] for p in rows], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("PLN per litre of build volume (lower is better)")
    ax.set_title("Price per litre of build envelope")
    for i, p in enumerate(rows):
        ax.text(p["price_per_litre"] + 8, i, f"{p['price_per_litre']:.0f}", va="center", fontsize=7.5)
    ax.set_xlim(0, max(p["price_per_litre"] for p in rows) * 1.12)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "price_per_litre.png"), dpi=160)
    plt.close(fig)

FEATURES = [
    ("enclosed", "Enclosed", lambda p: bool((p.get("specs") or {}).get("enclosed"))),
    ("multicolor", "Multi-colour (in the box)", lambda p: bool(p.get("multicolor_included"))),
    ("camera", "Camera", lambda p: bool((p.get("specs") or {}).get("camera"))),
    ("auto", "Auto bed levelling", lambda p: bool((p.get("specs") or {}).get("auto_leveling"))),
    ("hitemp", "Bed >= 100 C / nozzle >= 300 C",
     lambda p: ((p.get("specs") or {}).get("bed_temp_c") or 0) >= 100
     or ((p.get("specs") or {}).get("nozzle_temp_c") or 0) >= 300),
    ("corexy", "CoreXY kinematics",
     lambda p: "corexy" in str((p.get("specs") or {}).get("kinematics", "")).lower()),
]

def chart_features(ds, chunk=24):
    rows = sorted([p for p in ds if p.get("price_pln")], key=lambda p: p["price_pln"])
    import numpy as np
    from matplotlib.colors import ListedColormap
    for idx in range(0, len(rows), chunk):
        sub = rows[idx:idx + chunk]
        fig, ax = plt.subplots(figsize=(8.0, 0.36 * len(sub) + 2.0))
        grid = np.array([[1 if fn(p) else 0 for _, _, fn in FEATURES] for p in sub])
        cmap = ListedColormap(["#F1F5F9", "#16A34A"])
        ax.imshow(grid, cmap=cmap, aspect="auto", vmin=0, vmax=1)
        ax.set_xticks(range(len(FEATURES)))
        ax.set_xticklabels([n for _, n, _ in FEATURES], rotation=24, ha="right", fontsize=7.8)
        ax.set_yticks(range(len(sub)))
        ax.set_yticklabels([f"{short(p['model'])[:34]}  ({p['price_pln']:.0f})" for p in sub], fontsize=7.2)
        ax.set_title(f"Feature matrix — models {idx + 1}-{idx + len(sub)} of {len(rows)}, by price")
        ax.grid(False)
        ax.set_xticks(np.arange(-.5, len(FEATURES), 1), minor=True)
        ax.set_yticks(np.arange(-.5, len(sub), 1), minor=True)
        ax.grid(which="minor", color="white", linewidth=2)
        ax.tick_params(which="minor", bottom=False, left=False)
        fig.tight_layout()
        fig.savefig(os.path.join(OUT, f"feature_matrix_{idx // chunk + 1}.png"), dpi=160)
        plt.close(fig)

def chart_foss(ds):
    """Brand baseline (bars) with every model's own score as a dot - readable at any model count."""
    path = os.path.join(ROOT, "data", "research", "foss_maintenance.json")
    baselines = {}
    if os.path.exists(path):
        fm = json.load(open(path, encoding="utf-8"))
        for b, v in (fm.get("brands") or {}).items():
            try:
                baselines[b.split()[0]] = float(v.get("foss_score"))
            except (TypeError, ValueError):
                pass
    brands = {}
    for p in ds:
        b = (p.get("brand") or "").split()[0]
        s = (p.get("foss") or {}).get("score")
        if s is not None:
            brands.setdefault(b, []).append(float(s))
    rows = sorted(brands.items(), key=lambda kv: baselines.get(kv[0], sum(kv[1]) / len(kv[1])))
    fig, ax = plt.subplots(figsize=(8.8, 0.55 * len(rows) + 1.8))
    for i, (b, scores) in enumerate(rows):
        base = baselines.get(b, sum(scores) / len(scores))
        ax.barh(i, base, color=color(b), alpha=0.35, height=0.6, edgecolor=color(b), linewidth=1.2)
        ax.text(base + 0.06, i, f"baseline {base:.0f}/5", va="center", fontsize=8, color="#374151")
        for k, s in enumerate(scores):
            jitter = ((k % 5) - 2) * 0.075
            ax.scatter(s, i + jitter, s=42, color=color(b), edgecolor="white", linewidth=0.6, zorder=3)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([b for b, _ in rows], fontsize=9.5)
    ax.set_xlim(0, 5.8)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xticklabels(["1 closed", "2", "3 mixed", "4", "5 open"])
    ax.set_xlabel("Openness / FOSS score (dots = individual models in this report)")
    ax.set_title("Openness by brand: baseline bar, one dot per model")
    ax.invert_yaxis()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "foss_by_brand.png"), dpi=160)
    plt.close(fig)

def chart_maintenance(ds):
    brands = sorted({p["brand"] for p in ds})
    levels = ["low", "medium", "high"]
    fig, ax = plt.subplots(figsize=(8.2, 3.4))
    bottom = [0] * len(brands)
    colors = {"low": "#2ca02c", "medium": "#ffbf00", "high": "#d62728"}
    for lvl in levels:
        counts = [sum(1 for p in ds if p["brand"] == b and (p.get("maintenance") or {}).get("level") == lvl)
                  for b in brands]
        ax.bar(brands, counts, bottom=bottom, label=lvl, color=colors[lvl], alpha=0.9)
        bottom = [a + c for a, c in zip(bottom, counts)]
    ax.set_ylabel("Models")
    ax.set_title("Maintenance burden by brand (researcher assessment)")
    ax.legend(title="level", frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "maintenance_by_brand.png"), dpi=160)
    plt.close(fig)

def chart_market_hist():
    path = os.path.join(ROOT, "data", "market_scan.json")
    if not os.path.exists(path):
        return
    scan = json.load(open(path, encoding="utf-8"))
    prices = []
    for r in scan:
        v = r.get("listed_price") or r.get("price")
        if v and 0 < float(v) <= 5000:
            prices.append(float(v))
    if len(prices) < 5:
        return
    fig, ax = plt.subplots(figsize=(8.4, 3.6))
    ax.hist(prices, bins=12, color="#4C72B0", alpha=0.85, edgecolor="white")
    ax.set_xlabel("Price in Poland (PLN)")
    ax.set_ylabel("Printers (Ceneo top-30 sample)")
    ax.set_title("Where the money goes: price distribution of popular printers")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "market_price_hist.png"), dpi=160)
    plt.close(fig)

def main():
    ds = load()
    chart_price_volume(ds)
    chart_price_per_litre(ds)
    chart_features(ds)
    chart_foss(ds)
    chart_maintenance(ds)
    chart_market_hist()
    print("charts:", sorted(os.listdir(OUT)))

if __name__ == "__main__":
    main()
