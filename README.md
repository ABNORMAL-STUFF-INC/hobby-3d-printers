# 3D printers under 5 000 PLN — Poland, December 2026

A sourced buyer's guide for FDM printers sold in Poland at or below 5 000 PLN,
built from a reproducible pipeline: data collection → merged dataset → charts →
automated fact-check → PDF.

## What is in the report

- **66 configurations** (24 in the first edition, expanded to 66 after review),
  covering Bambu Lab, Creality, Anycubic, Elegoo, QIDI, Prusa, Snapmaker and Flashforge.
- Comparison table, feature matrices, price/volume/openness charts, per-model
  profiles, openness (FOSS) scoring, maintenance assessment, Polish consumer-law
  notes, and a fact-check section with both automated rules and manual re-checks.

## Rebuild from scratch

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # once
.venv/bin/python scripts/build_dataset.py     # merge data/research*/ -> data/printers.json|csv
.venv/bin/python scripts/charts.py            # charts/*.png
.venv/bin/python scripts/factcheck.py         # data/factcheck.json, 16 rules
.venv/bin/python scripts/report.py            # out/3d-printers-under-5000-pln-2026-12.pdf
```

Optional verification of prices (slow, network):

```bash
.venv/bin/python scripts/verify_prices.py     # re-fetch every price_url, data/price_checks.json
.venv/bin/python scripts/crawl_botland.py     # Botland category scan -> data/botland_scan.json
```

## Data flow

| Path | Contents |
|---|---|
| `data/research/*.json`, `data/research2/*.json` | per-group research (subagent output, sourced) |
| `data/printers.json` / `.csv` | merged, validated dataset used everywhere |
| `data/narrative.json` | prose sections, picks, limitations, manual fact-check notes |
| `data/factcheck.json` | rule results (must be 16/16) |
| `data/price_checks.json`, `data/price_exceptions.json` | independent re-fetch results + reviewed outliers |
| `charts/*.png` | generated figures |
| `out/*.pdf` | final report |
| `scripts/*.py` | fetch, crawlers, merge, charts, factcheck, report |

## Changelog

- **v1 (20 Dec 2026, 17:37)** — first edition: 24 configurations, 27 pages.
- **v1.1** — added "Buying in Poland" (warranty, returns, service, availability),
  measured electricity figures, refined multi-colour-in-the-box logic.
- **v2 (in progress)** — expanded to 66 configurations: all QIDI variants (Q2, Q2C,
  Q2C Combo, Plus 5, Max 4, Q1 Pro), Creality non-Combo and K-series and Ender/SparkX
  lines, Flashforge, Elegoo Neptune/Centauri, Anycubic X Combo/S1 Max, Prusa MK4S,
  Bambu H2S; FOSS chart replaced with a readable brand-baseline + dots design.
