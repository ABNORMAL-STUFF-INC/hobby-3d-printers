#!/usr/bin/env python3
"""Build the PDF report from data/printers.json + charts/ + data/narrative.json."""
import json, os, textwrap
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether, NextPageTemplate,
                                PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                HRFlowable, CondPageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
FONTS = os.path.expanduser("~/.fonts")
if not os.path.exists(os.path.join(FONTS, "dejavu")):
    FONTS = os.path.join(ROOT, "fonts")

def register_fonts():
    home = os.path.expanduser("~/.fonts")
    carlito = ["Carlito-Regular.ttf", "Carlito-Bold.ttf", "Carlito-Italic.ttf", "Carlito-BoldItalic.ttf"]
    if all(os.path.exists(os.path.join(home, f)) for f in carlito):
        b = home; names = carlito
    else:
        base = None
        for c in ["~/.fonts/dejavu/DejaVuSans.ttf", "~/.fonts/DejaVuSans.ttf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
            p = os.path.expanduser(c)
            if os.path.exists(p):
                base = os.path.dirname(p); break
        if not base:
            raise SystemExit("fonts not found")
        b = base; names = ["DejaVuSans.ttf"] * 4
    pdfmetrics.registerFont(TTFont("Body", os.path.join(b, names[0])))
    pdfmetrics.registerFont(TTFont("Body-Bold", os.path.join(b, names[1])))
    pdfmetrics.registerFont(TTFont("Body-Italic", os.path.join(b, names[2])))
    pdfmetrics.registerFont(TTFont("Body-BoldItalic", os.path.join(b, names[3])))
    pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold", italic="Body-Italic",
                                  boldItalic="Body-BoldItalic")

ACCENT = colors.HexColor("#0F766E")
ACCENT_LIGHT = colors.HexColor("#E6F4F1")
DARK = colors.HexColor("#111827")
MUTED = colors.HexColor("#6B7280")
ROW_ALT = colors.HexColor("#F7FAF9")
LINE = colors.HexColor("#D1D5DB")

BRAND_HEX = {"Bambu": "#00A86B", "Creality": "#2563EB", "Anycubic": "#7C3AED", "Elegoo": "#EA580C",
             "QIDI": "#DC2626", "Qidi": "#DC2626", "Prusa": "#92400E", "Snapmaker": "#0891B2"}

def brand_color(b):
    return colors.HexColor(BRAND_HEX.get((b or "").split()[0], "#6B7280"))

def styles():
    ss = getSampleStyleSheet()
    S = {}
    S["h1"] = ParagraphStyle("h1", fontName="Body-Bold", fontSize=19, leading=23, textColor=DARK,
                             spaceBefore=4, spaceAfter=8)
    S["h2"] = ParagraphStyle("h2", fontName="Body-Bold", fontSize=12.5, leading=15.5, textColor=ACCENT,
                             spaceBefore=10, spaceAfter=4)
    S["h3"] = ParagraphStyle("h3", fontName="Body-Bold", fontSize=10.5, leading=13.5, textColor=DARK,
                             spaceBefore=8, spaceAfter=2)
    S["body"] = ParagraphStyle("body", fontName="Body", fontSize=9.4, leading=13.6, textColor=DARK,
                               alignment=TA_JUSTIFY, spaceAfter=5)
    S["small"] = ParagraphStyle("small", fontName="Body", fontSize=8.0, leading=11.0, textColor=MUTED)
    S["caption"] = ParagraphStyle("caption", fontName="Body-Italic", fontSize=7.8, leading=10.4,
                                  textColor=MUTED, spaceBefore=2, spaceAfter=8)
    S["cell"] = ParagraphStyle("cell", fontName="Body", fontSize=7.6, leading=9.8, textColor=DARK)
    S["cellb"] = ParagraphStyle("cellb", fontName="Body-Bold", fontSize=7.6, leading=9.8, textColor=DARK)
    S["cellc"] = ParagraphStyle("cellc", fontName="Body", fontSize=7.6, leading=9.8, textColor=DARK,
                                alignment=TA_CENTER)
    S["th"] = ParagraphStyle("th", fontName="Body-Bold", fontSize=7.6, leading=9.6,
                             textColor=colors.white)
    S["thc"] = ParagraphStyle("thc", fontName="Body-Bold", fontSize=7.6, leading=9.6,
                              textColor=colors.white, alignment=TA_CENTER)
    S["kv"] = ParagraphStyle("kv", fontName="Body", fontSize=7.9, leading=10.6, textColor=DARK,
                             spaceAfter=1.2)
    S["bullet"] = ParagraphStyle("bullet", parent=S["body"], leftIndent=10, bulletIndent=0,
                                 spaceAfter=3)
    S["cover_title"] = ParagraphStyle("ct", fontName="Body-Bold", fontSize=30, leading=34,
                                      textColor=DARK, spaceAfter=8)
    S["cover_sub"] = ParagraphStyle("cs", fontName="Body", fontSize=13, leading=18, textColor=ACCENT,
                                    spaceAfter=4)
    S["cover_meta"] = ParagraphStyle("cm", fontName="Body", fontSize=9.5, leading=14, textColor=MUTED)
    return S

def money(v):
    return f"{v:,.0f}".replace(",", " ") if isinstance(v, (int, float)) else "-"

def pct(v):
    return f"{v:.0f}%" if isinstance(v, (int, float)) else "-"

# ---------------------------------------------------------------- page decor
class Doc(BaseDocTemplate):
    def __init__(self, path, title, **kw):
        super().__init__(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                         topMargin=19 * mm, bottomMargin=17 * mm, title=title,
                         author="Marek (Hermes agent)", subject="3D printers under 5000 PLN, Poland, Dec 2026",
                         **kw)
        self.title = title
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        cover_frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="c")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[cover_frame]),
            PageTemplate(id="main", frames=[frame], onPage=self.decorate),
        ])
        self.started = False

    def decorate(self, canv, doc):
        canv.saveState()
        canv.setFont("Body", 7.4)
        canv.setFillColor(MUTED)
        canv.drawString(18 * mm, A4[1] - 12 * mm, "3D printers under 5000 PLN · Poland · December 2026")
        canv.drawRightString(A4[0] - 18 * mm, A4[1] - 12 * mm, "Marek · independent market report")
        canv.setStrokeColor(LINE); canv.setLineWidth(0.4)
        canv.line(18 * mm, A4[1] - 13.6 * mm, A4[0] - 18 * mm, A4[1] - 13.6 * mm)
        canv.line(18 * mm, 12.5 * mm, A4[0] - 18 * mm, 12.5 * mm)
        canv.drawString(18 * mm, 8.4 * mm, "Prices in PLN, incl. 23% VAT, checked 20 Dec 2026. Specs from manufacturers; "
                                          "not a shopping recommendation alone — read the methodology.")
        canv.drawRightString(A4[0] - 18 * mm, 8.4 * mm, str(page_number(doc)))
        canv.restoreState()

def page_number(doc):
    return doc.page

# ---------------------------------------------------------------- builders
def cover(S, meta):
    story = []
    story.append(Spacer(1, 42 * mm))
    story.append(Paragraph("3D printers<br/>under 5 000 PLN", S["cover_title"]))
    story.append(Spacer(1, 2 * mm))
    story.append(Paragraph("A buyer's field guide for Poland — FDM, from entry-level to enclosed CoreXY,"
                           " December 2026", S["cover_sub"]))
    story.append(Spacer(1, 26 * mm))
    story.append(HRFlowable(width="55%", color=ACCENT, thickness=1.2, hAlign="LEFT"))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(f"{meta.get('count', '')} models · prices checked {meta.get('date', '')} · "
                           "specs, openness, community consensus and maintenance", S["cover_meta"]))
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph("Prepared by Marek · data and fact-check notes inside", S["cover_meta"]))
    story.append(Spacer(1, 30 * mm))
    story.append(Paragraph(
        "How to read this report: every price is the cheapest offer found on the Polish market on the "
        "check date, taken from a page that was actually fetched. Where a Combo bundle includes a "
        "multi-material unit, the bundle is the price shown. \"Openness\" is scored 1–5 (5 = fully open: "
        "open firmware, open slicer, works offline, repairable). \"Maintenance\" is an assessment of "
        "wear parts and failure patterns from reviews and community threads, not a laboratory test.", S["small"]))
    story.append(NextPageTemplate("main"))
    story.append(PageBreak())
    return story

def at_a_glance(S, picks):
    """Three recommendation cards as a single 3-column table."""
    inner_style = ParagraphStyle("pv", fontName="Body", fontSize=8.2, leading=11, textColor=DARK)
    cards = []
    for p in picks:
        chip = Table([[Paragraph(p["budget"].upper(),
                                 ParagraphStyle("t2", fontName="Body-Bold", fontSize=7.0, leading=8.5,
                                                textColor=colors.white))]],
                     colWidths=[(A4[0] - 36 * mm) / 3 - 30],
                     style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), brand_color(p.get("brand", ""))),
                                       ("LEFTPADDING", (0, 0), (-1, -1), 4),
                                       ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                                       ("TOPPADDING", (0, 0), (-1, -1), 2),
                                       ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
        cards.append([chip, Spacer(1, 2 * mm),
                      Paragraph(p["pick"], ParagraphStyle("pb", fontName="Body-Bold", fontSize=10.5,
                                                          leading=13, textColor=DARK)),
                      Paragraph(p["why"], inner_style)])
    w = (A4[0] - 36 * mm) / 3
    tbl = Table([cards], colWidths=[w, w, w],
                style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                  ("BOX", (0, 0), (0, 0), 0.5, LINE), ("BOX", (1, 0), (1, 0), 0.5, LINE),
                                  ("BOX", (2, 0), (2, 0), 0.5, LINE),
                                  ("BACKGROUND", (0, 0), (-1, -1), ROW_ALT),
                                  ("LEFTPADDING", (0, 0), (-1, -1), 6),
                                  ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                                  ("TOPPADDING", (0, 0), (-1, -1), 6),
                                  ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return tbl

def section_title(S, kicker, title):
    return [Paragraph(kicker.upper(), ParagraphStyle("k", fontName="Body-Bold", fontSize=7.2, leading=9,
                                                      textColor=ACCENT, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            HRFlowable(width="100%", color=ACCENT, thickness=0.7, spaceAfter=8)]

def kv_block(S, rows):
    """rows: list of (label, text)."""
    out = []
    for k, v in rows:
        if not v:
            continue
        out.append(Paragraph(f"<b><font color='#0F766E'>{k}:</font></b> {v}", S["kv"]))
    return out
