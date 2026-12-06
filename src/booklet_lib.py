#!/usr/bin/env python3
"""Page furniture for the three revision booklets.

Same palette and fonts as rev_lib (the formula references), but a different
shape: these are explanations, so the unit is a concept block -- a heading, a
few sentences, an optional figure and one worked example -- rather than a table.
"""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, KeepTogether, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

from rev_lib import (BAND, BANDBG, INK, LIGHT, MUTED, RULE, st)   # fonts registered there

PW, PH = A4
MARGIN = 16 * mm
COLW = PW - 2 * MARGIN

EX_BG = colors.HexColor("#F4F7FA")
EX_RULE = colors.HexColor("#93A2B5")

S = {
 "cover":    st("cover", fontName="DJR-B", fontSize=23, leading=27, alignment=TA_CENTER),
 "coversub": st("coversub", fontSize=11.5, leading=16, alignment=TA_CENTER, textColor=MUTED),
 "h1":       st("h1", fontName="DJR-B", fontSize=14, leading=18, spaceAfter=6),
 "chnum":    st("chnum", fontName="DJS-B", fontSize=8.2, leading=10.5, textColor=MUTED),
 "chname":   st("chname", fontName="DJR-B", fontSize=13.4, leading=16.6),
 "chmeta":   st("chmeta", fontSize=8.4, leading=11.2, textColor=MUTED),
 "ctitle":   st("ctitle", fontName="DJS-B", fontSize=9.8, leading=13,
                spaceBefore=6, spaceAfter=2.6),
 "body":     st("body", fontSize=9.1, leading=13.2, alignment=TA_JUSTIFY,
                spaceAfter=3),
 "caption":  st("caption", fontSize=7.6, leading=10.4, textColor=MUTED,
                alignment=TA_CENTER, spaceBefore=1.5, spaceAfter=2),
 "exlabel":  st("exlabel", fontName="DJS-B", fontSize=7.8, leading=10.4,
                textColor=EX_RULE),
 "ex":       st("ex", fontSize=8.7, leading=12.2, alignment=TA_JUSTIFY),
 "exans":    st("exans", fontName="DJS-B", fontSize=8.7, leading=12.2),
 "tblh":     st("tblh", fontName="DJS-B", fontSize=8.3, leading=11, textColor=colors.white),
 "tbl":      st("tbl", fontSize=8.4, leading=11.2),
 "label":    st("label", fontSize=8.9, leading=12.2),
 "tblb":     st("tblb", fontName="DJS-B", fontSize=8.5, leading=11.4),
}


def chapter_header(idx, name, band, pct, per_paper):
    chip = Table([[Paragraph(f'<font color="{BAND[band].hexval()}"><b>{band}</b></font>',
                             S["chmeta"])]],
                 colWidths=[23 * mm], rowHeights=[6.4 * mm])
    chip.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BANDBG[band]),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 0.4, BAND[band]),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    left = [Paragraph(f"CHAPTER {idx}", S["chnum"]),
            Paragraph(name, S["chname"]),
            Paragraph(f"{pct}% of the paper &#183; about {per_paper} questions of 25",
                      S["chmeta"])]
    t = Table([[left, chip]], colWidths=[COLW - 25*mm, 25*mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -1), 1.1, BAND[band])]))
    return t


def figure(fig, caption=None):
    """A Fig centred on the page, with its caption under it."""
    d = fig.drawing()
    t = Table([[d]], colWidths=[COLW])
    t.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    out = [t]
    if caption or fig.caption:
        out.append(Paragraph(caption or fig.caption, S["caption"]))
    return out


def example(q, work=None, ans=None):
    """The worked example box that closes a concept."""
    inner = [Paragraph("EXAMPLE", S["exlabel"]), Paragraph(q, S["ex"])]
    if work:
        inner.append(Paragraph(work, S["ex"]))
    if ans:
        inner.append(Paragraph(f"Answer: {ans}", S["exans"]))
    t = Table([[inner]], colWidths=[COLW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), EX_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 1.6, EX_RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


class Doc(BaseDocTemplate):
    def __init__(self, path, title):
        super().__init__(path, pagesize=A4, title=title, author="",
                         leftMargin=MARGIN, rightMargin=MARGIN,
                         topMargin=14*mm, bottomMargin=14*mm)
        frame = Frame(MARGIN, 14*mm, COLW, PH - 28*mm, id="f")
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
