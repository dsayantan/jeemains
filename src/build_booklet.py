#!/usr/bin/env python3
"""Build the three chapter-wise revision booklets.

    python3 src/build_booklet.py [physics|chemistry|maths]   (no argument: all)

These explain the concepts; the companion `*-PYQ-Revision.pdf` documents list the
formulae.  Chapters are printed in descending order of measured weightage, read
from corpus/weightage.json, so the front of the book is what the papers ask most.
"""
import importlib, json, os, sys
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, NextPageTemplate, PageBreak,
                                Paragraph, Spacer, Table, TableStyle)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_lib                                    # registers the fonts
from rev_lib import BAND, BANDBG, MUTED, RULE
from booklet_lib import COLW, Doc, S, chapter_header, example, figure

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SUBJECTS = {
 'physics':   ('Physics', 'explain_physics', 'figs_physics',
               'JEE-Main-Physics-Concept-Booklet.pdf'),
 'chemistry': ('Chemistry', 'explain_chemistry', 'figs_chemistry',
               'JEE-Main-Chemistry-Concept-Booklet.pdf'),
 'maths':     ('Mathematics', 'explain_maths', 'figs_maths',
               'JEE-Main-Mathematics-Concept-Booklet.pdf'),
}

INTRO = """
This booklet explains the ideas. Its companion, <i>JEE Main {subject} — PYQ
Revision</i>, lists the formulae; between them they cover what these papers
actually ask for.

<b>What is in it, and what is not.</b> Every chapter here is explained through the
concepts the 2022&#8211;2026 papers keep returning to &#8212; not the whole
syllabus, and not a single derivation. Where a picture carries the idea better
than a sentence there is a diagram, and each concept closes with one short worked
example so you can see the idea used rather than only stated.

<b>Order.</b> Chapters run from the heaviest to the lightest, by share of the
paper measured from all {papers} {subject_lc} papers in this collection. The band
against each chapter &#8212; HIGH, MEDIUM or LOW &#8212; is the reliable part of
that measurement; treat the percentage as good to a point or two. How it was
measured, and its limits, is set out in the companion document.

<b>How to use it.</b> Read the explanation, cover the example and try it, then go
to the formula reference for the same chapter to drill what has to be memorised.
"""


def cover(subject, d, story):
    story += [Spacer(1, 44 * mm),
              Paragraph(f"JEE Main &#183; {subject}", S["cover"]),
              Spacer(1, 3 * mm),
              Paragraph("Concept booklet<br/>"
                        "the ideas behind the questions, chapter by chapter",
                        S["coversub"]),
              Spacer(1, 16 * mm)]
    facts = [("Chapters", str(d['n_ch'])),
             ("Concepts explained", str(d['n_con'])),
             ("Diagrams", str(d['n_fig'])),
             ("Worked examples", str(d['n_ex'])),
             ("Ordered by", f"weightage measured from {d['papers']} papers")]
    t = Table([[Paragraph(a, S["label"]), Paragraph(b, S["tblb"])] for a, b in facts],
              colWidths=[COLW * 0.42, COLW * 0.44])
    t.setStyle(TableStyle([
        ("ALIGN", (0, 0), (0, -1), "RIGHT"), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEAFTER", (0, 0), (0, -1), 0.6, RULE),
        ("RIGHTPADDING", (0, 0), (0, -1), 7), ("LEFTPADDING", (1, 0), (1, -1), 7)]))
    story += [t, PageBreak()]


def contents(subject, rows, content, story):
    story.append(Paragraph(f"{subject}: what is in here", S["h1"]))
    story.append(Paragraph(INTRO.format(subject=subject, subject_lc=subject.lower(),
                                        papers=rows['papers']), S["body"]))
    story.append(Spacer(1, 3 * mm))
    data = [[Paragraph(h, S["tblh"]) for h in
             ("#", "Chapter", "Band", "Share", "Concepts")]]
    for i, r in enumerate(rows['chapters'], 1):
        data.append([Paragraph(str(i), S["tbl"]),
                     Paragraph(r['chapter'], S["tbl"]),
                     Paragraph(f'<font color="{BAND[r["band"]].hexval()}"><b>'
                               f'{r["band"]}</b></font>', S["tbl"]),
                     Paragraph(f"{r['pct']}%", S["tbl"]),
                     Paragraph(str(len(content.get(r['chapter'], []))), S["tbl"])])
    t = Table(data, colWidths=[COLW*0.05, COLW*0.55, COLW*0.14, COLW*0.12, COLW*0.14],
              repeatRows=1)
    style = [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#3A4657")),
             ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
             ("ALIGN", (2, 0), (-1, -1), "CENTER"),
             ("TOPPADDING", (0, 0), (-1, -1), 2.4),
             ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
             ("LINEBELOW", (0, 0), (-1, -2), 0.25, RULE),
             ("BOX", (0, 0), (-1, -1), 0.5, RULE)]
    for i, r in enumerate(rows['chapters'], 1):
        if r['band'] != 'LOW':
            style.append(("BACKGROUND", (0, i), (-1, i), BANDBG[r['band']]))
    t.setStyle(TableStyle(style))
    story += [t, PageBreak()]


def chapters(rows, content, figs, story):
    for i, r in enumerate(rows['chapters'], 1):
        blocks = content.get(r['chapter'], [])
        story.append(KeepTogether([
            chapter_header(i, r['chapter'], r['band'], r['pct'], r['per_paper']),
            Spacer(1, 1.5 * mm)]))
        if not blocks:
            story.append(Spacer(1, 4 * mm))
            continue
        for b in blocks:
            part = [Paragraph(b['title'], S["ctitle"]),
                    Paragraph(b['text'], S["body"])]
            if b.get('fig'):
                part += figure(figs[b['fig']]())
            if b.get('ex'):
                q, work, ans = b['ex']
                part.append(example(q, work, ans))
            # a concept should not be split across a page if it will fit on one
            story.append(KeepTogether(part) if len(part) <= 3 else part[0])
            if len(part) > 3:
                story += part[1:]
            story.append(Spacer(1, 2.5 * mm))
        story.append(Spacer(1, 4 * mm))


def build(key):
    subject, emod, fmod, out = SUBJECTS[key]
    w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))[subject]
    content = importlib.import_module(emod).CH
    figs = importlib.import_module(fmod).FIGS
    w = dict(w)
    w['n_ch'] = len(content)
    w['n_con'] = sum(len(v) for v in content.values())
    w['n_fig'] = sum(1 for v in content.values() for b in v if b.get('fig'))
    w['n_ex'] = sum(1 for v in content.values() for b in v if b.get('ex'))
    path = os.path.join(ROOT, out)
    doc = Doc(path, f"JEE Main {subject} — Concept Booklet")
    story = []
    cover(subject, w, story)
    story.append(NextPageTemplate('body'))
    contents(subject, w, content, story)
    chapters(w, content, figs, story)
    doc.build(story)
    print(f"{out}  ({os.path.getsize(path)/1024:.0f} KB)")
    return path


if __name__ == '__main__':
    for k in (sys.argv[1:] or list(SUBJECTS)):
        build(k)
