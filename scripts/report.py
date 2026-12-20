#!/usr/bin/env python3
"""Build the final PDF report."""
import json, os, sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, CondPageBreak, HRFlowable)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from report_base import (Doc, styles, cover, at_a_glance, section_title, kv_block, money, pct,
                         brand_color, ACCENT, ACCENT_LIGHT, DARK, MUTED, ROW_ALT, LINE)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUTPDF = os.path.join(ROOT, "out", "3d-printers-under-5000-pln-2026-12.pdf")

def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

def cut(s, n):
    s = str(s or "")
    if len(s) <= n:
        return s
    return s[:n].rsplit(" ", 1)[0].rstrip(",;:.") + "…"

def P(text, style):
    return Paragraph(text, style)

def load(name):
    return json.load(open(os.path.join(ROOT, "data", name), encoding="utf-8"))

def img(path, width_mm=165):
    from PIL import Image as PILImage
    p = os.path.join(ROOT, "charts", path)
    iw, ih = PILImage.open(p).size
    w = width_mm * mm
    h = w * ih / iw
    return Image(p, width=w, height=h)

def fig_block(path, caption, S, width_mm=165):
    return KeepTogether([img(path, width_mm), P(caption, S["caption"])])

def header_row(S, labels, widths, centered_from=1):
    cells = []
    for i, l in enumerate(labels):
        cells.append(P(l, S["thc"] if i >= centered_from else S["th"]))
    return cells

def grid_style(n_rows, header_bg=DARK):
    st = [("BACKGROUND", (0, 0), (-1, 0), header_bg),
          ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
          ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LINEBELOW", (0, 0), (-1, 0), 0.6, header_bg),
          ("LINEBELOW", (0, 1), (-1, -1), 0.3, LINE),
          ("TOPPADDING", (0, 0), (-1, -1), 3.2),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
          ("LEFTPADDING", (0, 0), (-1, -1), 4),
          ("RIGHTPADDING", (0, 0), (-1, -1), 4)]
    for r in range(1, n_rows):
        if r % 2 == 0:
            st.append(("BACKGROUND", (0, r), (-1, r), ROW_ALT))
    return TableStyle(st)

def bullets(items, S):
    return [P(f"• {t}", S["bullet"]) for t in items]

def build():
    ds = sorted(load("printers.json"), key=lambda p: p.get("price_pln") or 0)
    nar = load("narrative.json")
    fc = load("factcheck.json")
    bands = load("research/foss_maintenance.json")
    from report_base import register_fonts
    register_fonts()
    S = styles()
    doc = Doc(OUTPDF, "3D printers under 5 000 PLN — Poland, December 2026")
    story = cover(S, {"count": len(ds), "date": nar["date"]})
    W = A4[0] - 36 * mm

    # ------------------------------------------------------------ summary
    story += section_title(S, "Executive summary", "What actually matters in this price range")
    story.append(P(nar["intro"], S["body"]))
    for b in nar["exec_bullets"]:
        story.append(P(f"<b>{esc(b['title'])}.</b> {esc(b['text'])}", S["bullet"]))
    story.append(Spacer(1, 3 * mm))
    story.append(at_a_glance(S, nar["picks"]))
    story.append(Spacer(1, 5 * mm))
    facts = [("Cheapest usable printer", "Creality Ender-3 V3 SE — 645 PLN"),
             ("Cheapest enclosed CoreXY", "Elegoo Centauri Carbon — 969 PLN (promo)"),
             ("Cheapest four-colour setup", "Bambu Lab A1 mini + AMS lite — 1 266 PLN"),
             ("Most volume per złoty", "Elegoo Neptune 4 Max — 84.7 L for 1 699 PLN"),
             ("Most open firmware", "Prusa CORE One+ kit — 4 549 PLN, 5/5"),
             ("Strongest review consensus", "Bambu Lab P2S — 2 037 PLN, 5.0/5")]
    cells = []
    for label, val in facts:
        cells.append([Paragraph(label.upper(), ParagraphStyle("fl", fontName="Body-Bold", fontSize=6.8,
                                                              leading=8.4, textColor=ACCENT)),
                      Paragraph(val, ParagraphStyle("fv", fontName="Body", fontSize=8.4, leading=11,
                                                    textColor=DARK))])
    half = len(facts) // 2
    rows = [[cells[i], cells[i + half]] for i in range(half)]
    tbl = Table(rows, colWidths=[W * .5, W * .5], hAlign="LEFT")
    tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                             ("LINEBELOW", (0, 0), (-1, -1), 0.3, LINE),
                             ("TOPPADDING", (0, 0), (-1, -1), 5),
                             ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("RIGHTPADDING", (0, 0), (-1, -1), 8)]))
    story.append(Paragraph("Quick answers", ParagraphStyle("qa", fontName="Body-Bold", fontSize=9.5,
                                                          leading=12, textColor=DARK, spaceAfter=3)))
    story.append(tbl)
    story.append(Spacer(1, 4 * mm))

    # ------------------------------------------------------------ market
    story.append(PageBreak())
    story += section_title(S, "Market", "The price landscape")
    story.append(P(nar["market_intro"], S["body"]))
    story.append(Spacer(1, 2 * mm))
    story.append(fig_block("market_price_hist.png",
                           "Distribution of the Ceneo top-30 'Drukarki 3D' listing, Dec 2026 (cheapest offer per model, ≤5 000 PLN).",
                           S, 150))
    story.append(Spacer(1, 2 * mm))

    # price bands table
    band_defs = [(0, 1200, "Budget"), (1200, 2200, "Mainstream"), (2200, 3400, "Enthusiast"),
                 (3400, 5001, "Premium")]
    rows = [header_row(S, ["Band (PLN)", "Models", "Cheapest", "Median price", "What it buys"], [26, 14, 26, 26, 0], 1)]
    for lo, hi, name in band_defs:
        sub = [p for p in ds if lo <= (p.get("price_pln") or 0) < hi]
        if not sub:
            continue
        pr = sorted(p["price_pln"] for p in sub)
        med = pr[len(pr) // 2]
        if name == "Budget":
            txt = "open-frame bed-slingers, one enclosed CoreXY (Elegoo CC)"
        elif name == "Mainstream":
            txt = "enclosed CoreXY, four-colour bundles, large-format A2L"
        elif name == "Enthusiast":
            txt = "dual nozzle, high-temp chambers, 4-toolhead changer"
        else:
            txt = "fully open Prusa kit; everything brand-new is here"
        rows.append([P(f"{lo:,} - {hi-1:,}" if hi <= 5000 else f"{lo:,}+".replace(",", " "), S["cell"]),
                     P(str(len(sub)), S["cellc"]), P(money(pr[0]), S["cellc"]),
                     P(money(med), S["cellc"]), P(txt, S["cell"])])
    tbl = Table(rows, colWidths=[26 * mm, 14 * mm, 24 * mm, 26 * mm, W - 90 * mm], hAlign="LEFT")
    tbl.setStyle(grid_style(len(rows)))
    story.append(tbl)
    story.append(Spacer(1, 4 * mm))
    story.append(fig_block("price_vs_volume.png",
                           "Each point is a configuration available in Poland on 20 Dec 2026. The budget ceiling (5 000 PLN) is marked. "
                           "Labels show the model; colour shows the brand.", S, 170))

    # ------------------------------------------------------------ table
    story.append(PageBreak())
    story += section_title(S, "Comparison", f"All {len(ds)} configurations at a glance")
    cols = ["Model", "PLN", "Build (mm)", "Encl.", "Multi-colour", "FOSS", "Maint.", "Rating"]
    rows = [header_row(S, cols, None)]
    for p in ds:
        s = p.get("specs") or {}
        bv = s.get("build_mm") or []
        bvtxt = " × ".join(str(int(x)) for x in bv) if len(bv) == 3 else "-"
        multi = s.get("multicolor")
        multi_txt = "yes*" if p.get("multicolor_included") else "no"
        c = p.get("consensus") or {}
        rt = c.get("rating")
        rows.append([P(esc(p["model"]), S["cellb"]), P(money(p["price_pln"]), S["cellc"]),
                     P(bvtxt, S["cellc"]), P("yes" if s.get("enclosed") else "no", S["cellc"]),
                     P(multi_txt, S["cellc"]),
                     P(str((p.get("foss") or {}).get("score") or "-"), S["cellc"]),
                     P(str((p.get("maintenance") or {}).get("level") or "-"), S["cellc"]),
                     P(f"{rt:.1f}" if isinstance(rt, (int, float)) else "-", S["cellc"])])
    widths = [W * 0.335, W * 0.10, W * 0.155, W * 0.075, W * 0.105, W * 0.075, W * 0.08, W * 0.075]
    tbl = Table(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
    tbl.setStyle(grid_style(len(rows)))
    story.append(tbl)
    story.append(P("* 'Multi-colour: yes' means a four-colour feeder is included in the price shown (Combo bundle); "
                   "where a feeder is optional the model appears as 'no'. FOSS is 1 (locked) to 5 (fully open). "
                   "Rating is the shop/aggregator score, where available — an indicator, not a measurement.", S["caption"]))
    story.append(Spacer(1, 2 * mm))
    for i, fn in enumerate(sorted(f for f in os.listdir(os.path.join(ROOT, "charts"))
                                  if f.startswith("feature_matrix_") and f.endswith(".png"))):
        story.append(fig_block(fn,
                               "Green = feature present; rows ordered by price. Enclosure, heated chamber and "
                               "multi-colour in the box are what separate the price tiers; camera and auto-levelling "
                               "are standard above ~1 000 PLN.", S, 168))

    # ------------------------------------------------------------ profiles
    story.append(PageBreak())
    story += section_title(S, "Profiles", "Model by model")
    for p in ds:
        s = p.get("specs") or {}
        c = p.get("consensus") or {}
        m = p.get("maintenance") or {}
        f = p.get("foss") or {}
        bv = s.get("build_mm") or []
        bv = " × ".join(str(int(x)) for x in bv) if len(bv) == 3 else "-"
        head = Table([[P(esc(p["model"]), S["h2"]),
                       P(f"{money(p['price_pln'])} PLN", ParagraphStyle("pr", fontName="Body-Bold",
                                                                       fontSize=11.5, leading=14,
                                                                       textColor=brand_color(p.get("brand", "")),
                                                                       alignment=2))]],
                     colWidths=[W * 0.72, W * 0.28],
                     style=TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                       ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                                       ("VALIGN", (0, 0), (-1, -1), "BOTTOM")]))
        block = [head, HRFlowable(width="100%", color=LINE, thickness=0.5, spaceBefore=1, spaceAfter=3)]
        kv = []
        kv.append(("Specs", f"{bv} mm ({p.get('volume_l')} L) · {esc(s.get('kinematics') or '-')} · "
                            f"enclosed: {'yes' if s.get('enclosed') else 'no'} · "
                            f"{'multicolour: ' + esc(s.get('multicolor')) if s.get('multicolor') else 'no multicolour'} · "
                            f"bed {s.get('bed_temp_c') or '-'} °C · nozzle {s.get('nozzle_temp_c') or '-'} °C · "
                            f"max speed {s.get('max_speed_mm_s') or '-'} mm/s"))
        kv.append(("Openness", f"{f.get('score')}/5 — {esc(cut(f.get('klipper_or_firmware'), 130))} {esc(cut(f.get('cloud_lockin'), 110))}"))
        kv.append(("Consensus", f"{esc(cut(c.get('verdict'), 200))}"))
        kv.append(("Pluses", " · ".join(esc(cut(x, 95)) for x in (c.get("strengths") or [])[:3])))
        kv.append(("Minuses", " · ".join(esc(cut(x, 95)) for x in (c.get("complaints") or [])[:3])))
        kv.append(("Maintenance", f"{m.get('level') or '-'} — " + "; ".join(esc(cut(x, 80)) for x in (m.get("typical_issues") or [])[:2])))
        if p.get("notes"):
            kv.append(("Note", esc(cut(p["notes"], 190))))
        body = kv_block(S, kv)
        block += body
        block.append(Spacer(1, 3.2 * mm))
        story.append(KeepTogether(block))

    # ------------------------------------------------------------ FOSS
    story.append(PageBreak())
    story += section_title(S, "Openness", "How open is the ecosystem?")
    story.append(P(nar["foss_intro"], S["body"]))
    story.append(P(nar["foss_note"], S["body"]))
    rows = [header_row(S, ["Brand", "Firmware", "Open source", "Offline", "FOSS", "Cloud lock-in"], [0, 0, 0, 0, 0, 0], 9)]
    brand_keys = list((bands.get("brands") or {}).keys())
    for b in brand_keys:
        v = (bands.get("brands") or {})[b]
        rows.append([P(esc(b), S["cellb"]), P(esc(str(v.get("firmware"))[:170]), S["cell"]),
                     P("yes" if v.get("firmware_open") else "no", S["cellc"]),
                     P("yes" if v.get("offline_capable") else "no", S["cellc"]),
                     P(str(v.get("foss_score")), S["cellc"]),
                     P(esc(str(v.get("cloud_lockin"))[:150]), S["cell"])])
    tbl = Table(rows, colWidths=[W * .11, W * .30, W * .08, W * .07, W * .06, W * .38], hAlign="LEFT")
    tbl.setStyle(grid_style(len(rows)))
    story.append(tbl)
    story.append(P("Brand baseline from published firmware repositories and vendor documentation (see Sources). "
                   "Per-model scores in the table differ by ±1 where a specific model exposes SSH or mainline Klipper.", S["caption"]))
    story.append(Spacer(1, 3 * mm))
    story.append(fig_block("foss_by_brand.png",
                           "Brand baseline (bar) with every model scored in this report as a dot. Openness does not "
                           "track price: the cheapest enclosed machine (Elegoo CC) sits at 4/5 while every Bambu stays "
                           "at 2/5, and only the Prusa kit reaches 5/5.", S, 160))

    # ------------------------------------------------------------ maintenance
    story.append(PageBreak())
    story += section_title(S, "Ownership", "Maintenance, wear and running costs")
    story.append(P(nar["maintenance_intro"], S["body"]))
    story += bullets(nar["maintenance_items"], S)
    story.append(Spacer(1, 2 * mm))
    story.append(fig_block("maintenance_by_brand.png",
                           "Researcher assessment by brand, based on long-term reviews and owner threads (2025-2026). "
                           "Brands with a simple filament path skew low; multi-material feeders drive the medium/high ratings.",
                           S, 150))
    story.append(P(nar["energy_note"], S["body"]))
    mrows = [header_row(S, ["Brand", "Wear items", "Known issues 2025-26"], [0, 0, 0], 9)]
    for b, v in (bands.get("maintenance") or {}).items():
        mrows.append([P(esc(b), S["cellb"]),
                      P(esc("; ".join(v.get("wear_items") or [])[:260]), S["cell"]),
                      P(esc("; ".join(v.get("known_issues_2025_2026") or [])[:330]), S["cell"])])
    tbl = Table(mrows, colWidths=[W * .11, W * .36, W * .53], hAlign="LEFT")
    tbl.setStyle(grid_style(len(mrows)))
    story.append(tbl)
    story.append(Spacer(1, 4 * mm))
    story.append(P("Buying in Poland: warranty, returns and service", S["h2"]))
    story += bullets(nar["pl_buying"], S)
    story.append(P(f"<b>Availability:</b> {esc(nar['availability_note'])}", S["body"]))

    # ------------------------------------------------------------ recommendations
    story.append(PageBreak())
    story += section_title(S, "Verdicts", "Which printer for which budget")
    for r in nar["recommendations"]:
        story.append(P(esc(r["band"]), S["h2"]))
        story.append(P(esc(r["body"]), S["body"]))
    story.append(Spacer(1, 3 * mm))
    verdict = Table([[P(esc(nar["verdict"]), ParagraphStyle("v", fontName="Body", fontSize=9.6, leading=14,
                                                             textColor=DARK))]], colWidths=[W],
                    style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACCENT_LIGHT),
                                      ("BOX", (0, 0), (-1, -1), 0.8, ACCENT),
                                      ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                                      ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    story.append(verdict)

    # ------------------------------------------------------------ resin appendix
    try:
        resin = load("research2/bambu_prusa.json").get("resin") or []
    except Exception:
        resin = []
    if resin:
        story.append(PageBreak())
        story += section_title(S, "Appendix", "Resin printers at the same budget")
        story.append(P("Resin (SLA/MSLA) printers are a different tool: finer detail, brittle parts, alcohol washing "
                       "and UV curing as extra steps, and a much smaller build volume. They are excluded from the FDM "
                       "comparison above but listed here so the 5 000 PLN picture is complete.", S["body"]))
        rrows = [header_row(S, ["Model", "Price (PLN)", "Positioning"], [0, 0, 0], 9)]
        for r in resin:
            rrows.append([P(esc(r.get("model") or ""), S["cellb"]), P(money(r.get("price_pln")), S["cellc"]),
                          P(esc(r.get("note") or ""), S["cell"])])
        rtbl = Table(rrows, colWidths=[W * .30, W * .13, W * .57], hAlign="LEFT")
        rtbl.setStyle(grid_style(len(rrows)))
        story.append(rtbl)
        story.append(P("Prices checked 20 Dec 2026 (Botland / Media Expert listings); no openness, consensus or "
                       "maintenance scoring was done for this group.", S["caption"]))

    # ------------------------------------------------------------ fact-check
    story.append(PageBreak())
    story += section_title(S, "Fact-check", "What was verified, and what is weak")
    story.append(P(nar["factcheck_intro"], S["body"]))
    rows = [header_row(S, ["Automatic rule", "Result"], [0, 0], 9)]
    for r in fc.get("rules", []):
        rows.append([P(esc(r["rule"]) + (f" <font color='#6B7280'>— {esc(r['detail'])}</font>" if r.get("detail") else ""), S["cell"]),
                     P("PASS" if r["ok"] else "FAIL", ParagraphStyle("ok", fontName="Body-Bold", fontSize=7.6,
                                                                      leading=9.8,
                                                                      textColor=colors.HexColor("#15803D") if r["ok"] else colors.HexColor("#B91C1C")))])
    tbl = Table(rows, colWidths=[W * .84, W * .16], hAlign="LEFT")
    tbl.setStyle(grid_style(len(rows)))
    story.append(tbl)
    story.append(P(f"{fc.get('checked_models')} models checked; {fc.get('failed', 0)} failed rules.", S["caption"]))
    story.append(Spacer(1, 3 * mm))
    rows = [header_row(S, ["Claim re-checked by hand", "Result", "Evidence"], [0, 0, 0], 9)]
    for c in nar["manual_checks"]:
        rows.append([P(esc(c["claim"]), S["cellb"]), P(esc(c["result"]), S["cell"]), P(esc(c["detail"]), S["cell"])])
    tbl = Table(rows, colWidths=[W * .28, W * .16, W * .56], hAlign="LEFT")
    tbl.setStyle(grid_style(len(rows)))
    story.append(tbl)
    story.append(Spacer(1, 4 * mm))
    story.append(CondPageBreak(45 * mm))
    story.append(P("Limitations", S["h2"]))
    story += bullets(nar["limitations"], S)

    # ------------------------------------------------------------ sources
    story.append(CondPageBreak(40 * mm))
    story.append(P("Sources", S["h2"]))
    seen, src = set(), []
    for p in ds:
        for u in (p.get("price_url") or []):
            if u not in seen:
                seen.add(u); src.append(u)
    for b, v in (bands.get("brands") or {}).items():
        for u in (v.get("foss_sources") or []):
            if u not in seen:
                seen.add(u); src.append(u)
    for b, v in (bands.get("maintenance") or {}).items():
        for u in (v.get("sources") or []):
            if u not in seen:
                seen.add(u); src.append(u)
    for p in ds:
        for sec in ("foss", "consensus", "maintenance"):
            for u in ((p.get(sec) or {}).get("sources") or []):
                if u not in seen:
                    seen.add(u); src.append(u)
    for u in src[:70]:
        story.append(P(f"• <font size=7 color='#374151'>{esc(u)}</font>", ParagraphStyle("src", fontName="Body",
                                                                  fontSize=7.2, leading=9.4, spaceAfter=1.2)))
    story.append(P(f"{len(src)} unique URLs collected; the first 70 are listed. Full dataset, raw HTML cache and "
                   f"verification scripts live in ~/projects/3d-printer-report/.", S["caption"]))

    doc.build(story)
    print("built", OUTPDF)

if __name__ == "__main__":
    build()
