#!/usr/bin/env python3
"""Page furniture for the three JEE Main revision documents.

Follows the house style of ../../Maths/src/paper_lib.py -- A4, DejaVu, the same
ink/muted/rule palette -- and adds what a formula reference needs: a banded
chapter header carrying the measured weightage, a two-column formula table, and
the "must know" / "traps" lists.

Everything is Unicode text rather than drawn maths: DejaVu carries √ ∫ ∑ π θ ω
Δ μ ε ħ ° ± × ÷ ≈ ≠ ≤ ≥ → ⇌ ∞ ∝ ⊥ ∥ and the super/subscript digits, which covers
every formula in these documents and keeps them searchable.
"""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, KeepTogether, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

FS = "/usr/share/fonts/dejavu-sans-fonts"
FR = "/usr/share/fonts/dejavu-serif-fonts"
FM = "/usr/share/fonts/dejavu-sans-mono-fonts"
for n, p in [("DJS", "DejaVuSans.ttf"), ("DJS-B", "DejaVuSans-Bold.ttf"),
             ("DJS-I", "DejaVuSans-Oblique.ttf")]:
    try:
        pdfmetrics.registerFont(TTFont(n, os.path.join(FS, p)))
    except Exception:
        pass
for n, p in [("DJR", "DejaVuSerif.ttf"), ("DJR-B", "DejaVuSerif-Bold.ttf")]:
    try:
        pdfmetrics.registerFont(TTFont(n, os.path.join(FR, p)))
    except Exception:
        pass
for n, p in [("DJM", "DejaVuSansMono.ttf"), ("DJM-B", "DejaVuSansMono-Bold.ttf"),
             ("DJM-I", "DejaVuSansMono-Oblique.ttf")]:
    try:
        pdfmetrics.registerFont(TTFont(n, os.path.join(FM, p)))
    except Exception:
        pass
# Every font used inside a <b>/<i> capable Paragraph needs a registered family,
# or reportlab raises "Can't map determine family/bold/italic".
pdfmetrics.registerFontFamily("DJS", normal="DJS", bold="DJS-B", italic="DJS-I",
                              boldItalic="DJS-B")
pdfmetrics.registerFontFamily("DJM", normal="DJM", bold="DJM-B", italic="DJM-I",
                              boldItalic="DJM-B")
pdfmetrics.registerFontFamily("DJR", normal="DJR", bold="DJR-B", italic="DJR-B",
                              boldItalic="DJR-B")

INK   = colors.HexColor("#111418")
MUTED = colors.HexColor("#565E6B")
RULE  = colors.HexColor("#B9C0CB")
LIGHT = colors.HexColor("#F1F4F8")
BAND  = {"HIGH":   colors.HexColor("#8C2F16"),
         "MEDIUM": colors.HexColor("#8A6A12"),
         "LOW":    colors.HexColor("#4A5563")}
BANDBG = {"HIGH":   colors.HexColor("#FBEAE3"),
          "MEDIUM": colors.HexColor("#FAF3DC"),
          "LOW":    colors.HexColor("#EEF1F5")}


def st(name, **kw):
    base = dict(name=name, fontName="DJS", fontSize=9.2, leading=12.6,
                textColor=INK, spaceBefore=0, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(**base)

S = {
 "cover":   st("cover", fontName="DJR-B", fontSize=23, leading=27, alignment=TA_CENTER),
 "coversub": st("coversub", fontSize=11.5, leading=16, alignment=TA_CENTER, textColor=MUTED),
 "h1":      st("h1", fontName="DJR-B", fontSize=14, leading=18, spaceBefore=2, spaceAfter=7),
 "chnum":   st("chnum", fontName="DJS-B", fontSize=8.4, leading=11, textColor=MUTED),
 "chname":  st("chname", fontName="DJR-B", fontSize=13.2, leading=16.5),
 "chmeta":  st("chmeta", fontSize=8.6, leading=11.6, textColor=MUTED),
 "sec":     st("sec", fontName="DJS-B", fontSize=8.8, leading=12, textColor=MUTED,
               spaceBefore=7, spaceAfter=3),
 "label":   st("label", fontSize=8.9, leading=12.2),
 "formula": st("formula", fontName="DJM", fontSize=8.6, leading=12.4),
 "formula_alt": st("formula_alt", fontName="DJS", fontSize=8.9, leading=12.4),
 "item":    st("item", fontSize=9.0, leading=12.6, leftIndent=11, bulletIndent=2,
               spaceAfter=2.2),
 "note":    st("note", fontSize=8.6, leading=11.8, textColor=MUTED, spaceAfter=2),
 "body":    st("body", spaceAfter=4),
 "tbl":     st("tbl", fontSize=8.5, leading=11.4),
 "tblb":    st("tblb", fontName="DJS-B", fontSize=8.5, leading=11.4),
 "tblh":    st("tblh", fontName="DJS-B", fontSize=8.4, leading=11.2,
               textColor=colors.white),
}

PW, PH = A4
MARGIN = 15 * mm


def chapter_header(idx, name, band, pct, per_paper, count):
    """The banded strip that opens every chapter."""
    chip = Table([[Paragraph(f'<font color="{BAND[band].hexval()}"><b>{band}</b></font>',
                             S["chmeta"])]],
                 colWidths=[24 * mm], rowHeights=[6.6 * mm])
    chip.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BANDBG[band]),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 0.4, BAND[band]),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ]))
    left = [Paragraph(f"CHAPTER {idx}", S["chnum"]),
            Paragraph(name, S["chname"]),
            Paragraph(f"{pct}% of the placed questions &#183; about "
                      f"{per_paper} of the 25 in a paper &#183; {count} seen in "
                      f"2022&#8211;2026", S["chmeta"])]
    t = Table([[left, chip]], colWidths=[(PW - 2*MARGIN) - 26*mm, 26*mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (0, 0), "TOP"), ("VALIGN", (1, 0), (1, 0), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), 1.1, BAND[band]),
    ]))
    return t


# DejaVu Sans Mono is missing a handful of the mathematical signs these formulae
# need, and a missing glyph renders as a hollow box with no error anywhere.  The
# proportional face has all of them, so a formula containing one of these is set
# in DejaVu Sans instead of the monospace.  verify_revision.py re-derives this
# set from the font files, so it cannot go stale.
MONO_GAPS = set("\u1d67\u20d7\u2225\u222e\u226a\u226b\u27f9\u27fa")


def formula_table(rows, width=None):
    """name | formula, two columns, ruled faintly."""
    width = width or (PW - 2 * MARGIN)
    data = []
    for a, b in rows:
        style = S["formula_alt"] if MONO_GAPS & set(b) else S["formula"]
        data.append([Paragraph(a, S["label"]), Paragraph(b, style)])
    t = Table(data, colWidths=[width * 0.34, width * 0.66])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
        ("LINEBELOW", (0, 0), (-1, -2), 0.25, RULE),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
    ]))
    return t


def bullets(items, style="item", bullet="•"):
    return [Paragraph(x, S[style], bulletText=bullet) for x in items]


def section(title):
    return Paragraph(title.upper(), S["sec"])


class Doc(BaseDocTemplate):
    def __init__(self, path, title):
        super().__init__(path, pagesize=A4, title=title, author="",
                         leftMargin=MARGIN, rightMargin=MARGIN,
                         topMargin=14*mm, bottomMargin=14*mm)
        frame = Frame(MARGIN, 14*mm, PW - 2*MARGIN, PH - 28*mm, id="f")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame]),
            PageTemplate(id="body", frames=[frame], onPage=self._furniture)])
        self.doc_title = title

    def _furniture(self, canv, doc):
        canv.saveState()
        canv.setFont("DJS", 7.4)
        canv.setFillColor(MUTED)
        canv.drawString(MARGIN, 8.5*mm, self.doc_title)
        canv.drawRightString(PW - MARGIN, 8.5*mm, str(canv.getPageNumber()))
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.3)
        canv.line(MARGIN, 11.5*mm, PW - MARGIN, 11.5*mm)
        canv.restoreState()
