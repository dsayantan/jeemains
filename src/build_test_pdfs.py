#!/usr/bin/env python3
"""Question-and-solution PDFs for the mock papers.

    python3 src/build_test_pdfs.py [1|2|3]      (no argument: all three)

Writes site/solutions/JEE-Main-Mock-Test-<n>-Questions-and-Solutions.pdf.
These are **deliberately not linked from index.html** -- they are the answer
key, and a student who can reach them from the landing page will reach them
during the paper.  Sit the HTML paper first; the PDF is for afterwards, and for
printing.

Each question is printed in full -- stem, options, the answer, the worked
solution and the trap -- followed by **where that type of question has actually
been asked**, traced against the 2022-2026 corpus by `trace_sources.py`.

**On provenance, plainly.** The questions are written for these papers; they are
not copied from any one JEE Main paper, so there is nothing to cite as a source
and the document does not pretend otherwise. What it prints instead is a list of
real papers that have set a question of the same type, with the shared terms
that made the match, and the words "no close match in the papers held here"
where the trace found nothing.  That is a claim the evidence supports.
"""
import html, importlib, json, os, re, sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, NextPageTemplate, PageBreak,
                                Paragraph, Spacer, Table, TableStyle)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trace_sources
from booklet_lib import COLW, Doc, EX_BG, EX_RULE, S
from build_tests import PAPERS
from paper_lib import (MINUTES, PER_SUBJECT_A, PER_SUBJECT_B, SUBJECTS, TOTAL,
                       paper)
from rev_lib import INK, LIGHT, MUTED, RULE, st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'site', 'solutions')

OK = colors.HexColor("#17633C")
SRC_BG = colors.HexColor("#F5F1FB")
SRC_RULE = colors.HexColor("#6B3FA0")

PROVENANCE = {
 'authored':
   "These questions are <b>written for this paper</b>. They are not copied "
   "from any one JEE Main paper, so there is no source paper to cite and this "
   "document does not invent one. What each question carries instead is "
   "<b>where that type has been asked</b> &mdash; real papers from 2022 to "
   "2026 that set a question on the same idea, found by matching rare shared "
   "terms and phrases within the same chapter, with the matching words printed "
   "so the claim can be checked. Where nothing close was found, the question "
   "says so.",
 'pyq':
   "<b>Every question here was actually set.</b> Each is reproduced as its "
   "paper set it &mdash; the stem, its four options or its blank, and the "
   "answer that paper printed &mdash; and carries the exact paper, shift and "
   "question number underneath. Each was checked against the extracted text of "
   "that paper before it was used: the distinctive phrases of the stem, every "
   "option, and the printed answer all have to be found there. A handful of "
   "slots that the past papers could not fill are taken from the <b>NCERT "
   "Exemplar</b> instead, and those say so in place of a paper and shift.",
}

Q = {
 "qno":   st("qno", fontName="DJS-B", fontSize=9.4, leading=12.4, textColor=INK),
 "meta":  st("meta", fontSize=7.6, leading=10, textColor=MUTED, spaceAfter=2.5),
 "stem":  st("stem", fontSize=9.3, leading=13.4, alignment=TA_JUSTIFY, spaceAfter=2),
 "opt":   st("opt", fontSize=9.0, leading=12.4, leftIndent=9, spaceAfter=0.8),
 "optok": st("optok", fontName="DJS-B", fontSize=9.0, leading=12.4, leftIndent=9,
             spaceAfter=0.8, textColor=OK),
 "ans":   st("ans", fontName="DJS-B", fontSize=9.1, leading=12.4, spaceBefore=2.5,
             textColor=OK),
 "sollab": st("sollab", fontName="DJS-B", fontSize=7.5, leading=10, textColor=EX_RULE),
 "sol":   st("sol", fontSize=8.9, leading=12.6, alignment=TA_JUSTIFY),
 "trap":  st("trap", fontSize=8.6, leading=12.0, alignment=TA_JUSTIFY,
             textColor=colors.HexColor("#333B46"), spaceBefore=3),
 "srclab": st("srclab", fontName="DJS-B", fontSize=7.5, leading=10, textColor=SRC_RULE),
 "src":   st("src", fontSize=8.4, leading=11.6),
 "none":  st("none", fontSize=8.4, leading=11.6, textColor=MUTED),
 "subh":  st("subh", fontName="DJR-B", fontSize=15, leading=19, spaceBefore=2,
             spaceAfter=3),
 "sech":  st("sech", fontName="DJS-B", fontSize=9, leading=12, textColor=MUTED,
             spaceBefore=8, spaceAfter=4),
}

# reportlab understands a small subset of HTML; map the rest onto it
_SWAP = [('<sub>', '<sub>'), ('</sub>', '</sub>'), ('<sup>', '<super>'),
         ('</sup>', '</super>')]


def rl(s):
    """The deck's markup, in the tags reportlab actually supports."""
    s = s.replace('<sup>', '<super>').replace('</sup>', '</super>')
    s = re.sub(r'</?(?:span|div|p)[^>]*>', '', s)
    return s


def plain(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def box(flow, bg, rule):
    t = Table([[flow]], colWidths=[COLW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 1.6, rule),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def exact_line(q):
    """The citation for a question that was actually set somewhere."""
    return Paragraph(f"<b>{html.escape(q['src'])}</b>", Q["src"])


def sources_line(hits):
    if not hits:
        return Paragraph(
            "No close match in the 2022&ndash;2026 papers held here. That does "
            "not mean the type is never set &mdash; about a fifth of the "
            "collection is image-only and reads poorly, and the chapter labels "
            "are about 87% precise.", Q["none"])
    bits = []
    for h in hits:
        bits.append(f"<b>JEE Main {h['date']}, Shift {h['shift']}, Q{h['qno']}</b> "
                    f"<font color='{MUTED.hexval()}'>"
                    f"({', '.join(h['terms'][:3])})</font>")
    return Paragraph("; ".join(bits), Q["src"])


def cover(cfg, qs):
    chs = {}
    for q in qs:
        chs.setdefault(q['sub'], {})
        chs[q['sub']][q['ch']] = chs[q['sub']].get(q['ch'], 0) + 1
    rows = [["Subject", "Section A", "Section B", "Marks", "Chapters"]]
    for s in SUBJECTS:
        rows.append([s, str(PER_SUBJECT_A), str(PER_SUBJECT_B), "100",
                     str(len(chs.get(s, {})))])
    t = Table(rows, colWidths=[40*mm, 24*mm, 24*mm, 20*mm, 24*mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "DJS-B"), ("FONTSIZE", (0, 0), (-1, -1), 8.4),
        ("FONTNAME", (0, 1), (-1, -1), "DJS"),
        ("GRID", (0, 0), (-1, -1), 0.3, RULE),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))

    return [
      Spacer(1, 38*mm),
      Paragraph(f"JEE Main &mdash; {cfg['name']}", S["cover"]),
      Spacer(1, 3*mm),
      Paragraph("Questions with full solutions", S["coversub"]),
      Spacer(1, 10*mm),
      Paragraph(cfg['blurb'], S["coversub"]),
      Spacer(1, 10*mm), t, Spacer(1, 9*mm),
      Paragraph(
        f"<b>{len(qs)} questions &middot; {TOTAL} marks &middot; {MINUTES} "
        f"minutes.</b> Twenty multiple-choice questions in Section A and five "
        f"numerical-value questions in Section B for each subject, all "
        f"compulsory, with <b>+4</b> for a correct answer and <b>&minus;1</b> "
        f"for a wrong one in both sections &mdash; the pattern in force since "
        f"the 2025 session.", S["body"]),
      Spacer(1, 4*mm),
      Paragraph(
        "The chapter mix follows the share each chapter took of the <b>2025 and "
        "2026</b> papers, which is the syllabus as NTA has actually examined it "
        "since the 2024 reduction.", S["body"]),
      Spacer(1, 6*mm),
      box([Paragraph("WHERE THE QUESTIONS COME FROM", Q["srclab"]),
           Spacer(1, 2), Paragraph(PROVENANCE[cfg['kind']], Q["sol"])],
          SRC_BG, SRC_RULE),
      NextPageTemplate("body"), PageBreak()]


def question_block(n, q, hits, kind):
    """One question and everything that belongs to it, kept on one page."""
    out = [Paragraph(f"Q{n}", Q["qno"]),
           Paragraph(f"{q['sub']} &middot; {html.escape(q['ch'])} &middot; "
                     f"{'Section A' if q['kind'] == 'mcq' else 'Section B'} "
                     f"&middot; +4 / &minus;1", Q["meta"]),
           Paragraph(rl(q['q']), Q["stem"])]
    if q['kind'] == 'mcq':
        for i, o in enumerate(q['opts'], 1):
            style = Q["optok"] if i == q['ans'] else Q["opt"]
            out.append(Paragraph(f"({i})&nbsp;&nbsp;{rl(o)}", style))
        out.append(Paragraph(f"Answer: ({q['ans']})", Q["ans"]))
    else:
        out.append(Paragraph(
            f"Answer: {q['ans']}"
            + (f" (within &plusmn;{q['tol']})" if q['tol'] else ""), Q["ans"]))
    inner = [Paragraph("SOLUTION", Q["sollab"]), Spacer(1, 2),
             Paragraph(rl(q['sol']), Q["sol"])]
    if q['trap']:
        inner.append(Paragraph(f"<b>Trap.</b> {rl(q['trap'])}", Q["trap"]))
    if kind == 'pyq':
        cite = [Paragraph("SOURCE", Q["srclab"]), Spacer(1, 2), exact_line(q)]
    else:
        cite = [Paragraph("WHERE THIS TYPE HAS BEEN ASKED", Q["srclab"]),
                Spacer(1, 2), sources_line(hits)]
    out += [Spacer(1, 3), box(inner, EX_BG, EX_RULE), Spacer(1, 3),
            box(cite, SRC_BG, SRC_RULE), Spacer(1, 7*mm)]
    return out


def build(key, rows=None, idf=None):
    from build_tests import questions
    cfg = PAPERS[key]
    qs = questions(cfg)
    # a PYQ paper already knows where every question came from; only a written
    # paper needs the type trace
    hits = ([[] for _ in qs] if cfg['kind'] == 'pyq'
            else trace_sources.trace(qs, rows, idf))

    os.makedirs(OUT, exist_ok=True)
    label = (f"Mock-Test-{cfg['num']}" if cfg['kind'] == 'authored'
             else f"PYQ-Paper-{cfg['num'] - 3}")
    name = f"JEE-Main-{label}-Questions-and-Solutions.pdf"
    path = os.path.join(OUT, name)
    doc = Doc(path, f"JEE Main {cfg['name']} — questions and solutions")

    story = cover(cfg, qs)
    seen_sub, seen_kind = None, None
    for n, (q, h) in enumerate(zip(qs, hits), 1):
        if q['sub'] != seen_sub:
            if seen_sub is not None:
                story.append(PageBreak())
            story.append(Paragraph(q['sub'], Q["subh"]))
            seen_sub, seen_kind = q['sub'], None
        if q['kind'] != seen_kind:
            story.append(Paragraph(
                "SECTION A &mdash; MULTIPLE CHOICE, ONE CORRECT OPTION"
                if q['kind'] == 'mcq' else
                "SECTION B &mdash; NUMERICAL VALUE", Q["sech"]))
            seen_kind = q['kind']
        story.append(KeepTogether(question_block(n, q, h, cfg['kind'])))

    doc.build(story)
    if cfg['kind'] == 'pyq':
        nex = sum(1 for q in qs if q.get('date') is None)
        note = (f"{len(qs) - nex} cited to a JEE Main paper"
                + (f", {nex} to the NCERT Exemplar" if nex else ""))
    else:
        note = f"{sum(1 for h in hits if h)} traced to a paper of the same type"
    print(f"solutions/{name}  {len(qs)} questions, {note}, "
          f"{os.path.getsize(path)/1024:.0f} KB")
    return path


if __name__ == '__main__':
    want = [a for a in sys.argv[1:] if a in PAPERS] or sorted(PAPERS)
    rows = trace_sources.load_corpus()
    idf = trace_sources.build_idf(rows)
    for k in want:
        build(k, rows, idf)
