#!/usr/bin/env python3
"""Build the three JEE Main PYQ revision documents.

    python3 src/build_revision.py [physics|chemistry|maths]     (no argument: all)

Chapters are printed in descending order of measured weightage, so the first
pages are the ones that earn the most marks.  The weightage itself comes from
corpus/weightage.json, which src/weightage.py measures from the 2022-2026
papers -- it is never typed in here, so the documents cannot drift from the
measurement.
"""
import importlib, json, os, sys
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, NextPageTemplate, PageBreak,
                                Paragraph, Spacer, Table, TableStyle)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rev_lib import (BAND, BANDBG, Doc, INK, LIGHT, MARGIN, MUTED, PW, RULE, S,
                     bullets, chapter_header, formula_table, section)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SUBJECTS = {
 'physics':   ('Physics',     'content_physics',   'JEE-Main-Physics-PYQ-Revision.pdf'),
 'chemistry': ('Chemistry',   'content_chemistry', 'JEE-Main-Chemistry-PYQ-Revision.pdf'),
 'maths':     ('Mathematics', 'content_maths',     'JEE-Main-Mathematics-PYQ-Revision.pdf'),
}


def cover(subject, w, story):
    story += [Spacer(1, 46 * mm),
              Paragraph(f"JEE Main &#183; {subject}", S["cover"]),
              Spacer(1, 3 * mm),
              Paragraph("Concepts and formulae to master,<br/>"
                        "chapter by chapter, ranked by what the papers actually ask",
                        S["coversub"]),
              Spacer(1, 14 * mm)]
    d = w[subject]
    facts = [
      ("Built from", "every JEE Main Paper-1 shift of 2022-2026"),
      ("Papers read", f"{d['papers']} {subject} papers"),
      ("Questions read", f"{d['total']:,}"),
      ("Questions placed in a chapter", f"{d['classified']:,}  ({d['coverage']}%)"),
      ("Chapters", f"{len(d['chapters'])}"),
    ]
    t = Table([[Paragraph(a, S["label"]), Paragraph(b, S["tblb"])] for a, b in facts],
              colWidths=[(PW - 2*MARGIN) * 0.42, (PW - 2*MARGIN) * 0.4])
    t.setStyle(TableStyle([
        ("ALIGN", (0, 0), (0, -1), "RIGHT"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEAFTER", (0, 0), (0, -1), 0.6, RULE),
        ("RIGHTPADDING", (0, 0), (0, -1), 7), ("LEFTPADDING", (1, 0), (1, -1), 7),
    ]))
    story += [t, PageBreak()]


METHOD = """
<b>How the weightage was measured.</b> Every question in every Paper-1 shift from
2022 to 2026 was extracted from the PDFs in this collection &#8212; {total:,} of them
for {subject} across {papers} papers &#8212; and placed in a chapter by a set of
keyword signatures, with a learned tie-break where two chapters scored equally.
{classified:,} questions ({coverage}%) could be placed. The percentage against each
chapter is its share <i>of those</i>, and the &#8220;per paper&#8221; figure scales that
share back onto the 25 questions a paper now carries.

<b>What the numbers are worth.</b> On a hand audit of sixty labelled questions the
signatures were right about 87% of the time, so treat a figure as good to a
percentage point or two, and the <i>band</i> as the reliable part. The 20&#8211;27% that
could not be placed are not spread evenly: a question whose stem is a diagram or is
almost all symbols carries few words to match on, so chapters made of such questions
are undercounted. Where two chapters shade into one another the split between them is
the least reliable number here.

<b>Bands.</b> HIGH is 6% or more of the paper, MEDIUM 3&#8211;6%, LOW under 3%.
Chapters are printed in that order, so the front of the book is where the marks are.

<b>How to use it.</b> The formulae are the things to have by heart &#8212; cover the
right-hand column and recite. <i>Must know</i> is the conceptual half that the
one-mark questions turn on. <i>Traps</i> are the specific errors these papers keep
setting, drawn from what the questions actually test rather than from a general list
of mistakes.
"""


def weightage_map(subject, d, story):
    story.append(Paragraph(f"{subject}: the map", S["h1"]))
    story.append(Paragraph(METHOD.format(subject=subject.lower(), **d), S["body"]))
    story.append(Spacer(1, 4 * mm))
    head = ["#", "Chapter", "Band", "Share", "Per paper", "Seen"]
    data = [[Paragraph(h, S["tblh"]) for h in head]]
    for i, r in enumerate(d['chapters'], 1):
        data.append([Paragraph(str(i), S["tbl"]),
                     Paragraph(r['chapter'], S["tbl"]),
                     Paragraph(f'<font color="{BAND[r["band"]].hexval()}"><b>'
                               f'{r["band"]}</b></font>', S["tbl"]),
                     Paragraph(f"{r['pct']}%", S["tbl"]),
                     Paragraph(f"{r['per_paper']}", S["tbl"]),
                     Paragraph(str(r['count']), S["tbl"])])
    width = PW - 2 * MARGIN
    t = Table(data, colWidths=[width*0.05, width*0.47, width*0.13, width*0.11,
                               width*0.13, width*0.11], repeatRows=1)
    style = [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#3A4657")),
             ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
             ("ALIGN", (2, 0), (-1, -1), "CENTER"),
             ("TOPPADDING", (0, 0), (-1, -1), 2.6),
             ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
             ("LINEBELOW", (0, 0), (-1, -2), 0.25, RULE),
             ("BOX", (0, 0), (-1, -1), 0.5, RULE)]
    for i, r in enumerate(d['chapters'], 1):
        if r['band'] != 'LOW':
            style.append(("BACKGROUND", (0, i), (-1, i), BANDBG[r['band']]))
    t.setStyle(TableStyle(style))
    story += [t, PageBreak()]


def chapters(subject, d, content, story):
    for i, r in enumerate(d['chapters'], 1):
        c = content.get(r['chapter'])
        block = [chapter_header(i, r['chapter'], r['band'], r['pct'],
                                r['per_paper'], r['count'])]
        if not c:
            story += block + [Spacer(1, 3 * mm)]
            continue
        block.append(Spacer(1, 1.5 * mm))
        story.append(KeepTogether(block))
        if c.get('formulae'):
            story.append(section("Formulae to have by heart"))
            story.append(formula_table(c['formulae']))
        if c.get('must'):
            story.append(section("Must know"))
            story += bullets(c['must'])
        if c.get('traps'):
            story.append(section("Traps these papers set"))
            story += bullets(c['traps'], bullet="▸")
        story.append(Spacer(1, 6 * mm))


def build(key):
    subject, module, out = SUBJECTS[key]
    w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))
    content = importlib.import_module(module).CH
    path = os.path.join(ROOT, out)
    doc = Doc(path, f"JEE Main {subject} — PYQ Revision")
    story = []
    cover(subject, w, story)
    story.append(NextPageTemplate('body'))
    weightage_map(subject, w[subject], story)
    chapters(subject, w[subject], content, story)
    doc.build(story)
    print(f"{out}  ({os.path.getsize(path)/1024:.0f} KB)")
    return path


if __name__ == '__main__':
    keys = sys.argv[1:] or list(SUBJECTS)
    for k in keys:
        build(k)
