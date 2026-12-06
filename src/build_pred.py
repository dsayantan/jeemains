#!/usr/bin/env python3
"""The JEE Main 2027 prediction sets: 150 questions a subject, in two PDFs each.

    python3 src/build_pred.py [phy|chem|math ...]     (no argument: all three)
    python3 src/build_pred.py --check [subject]       (checks only, no PDF)

Writes  site/predict/JEE-Main-2027-Prediction-<Subject>-Questions.pdf
        site/predict/JEE-Main-2027-Prediction-<Subject>-Answers.pdf

Banks: src/pred_{phy,chem,math}.py, each an ITEMS list of paper_lib.Q / N
(optionally wrapped in `lead(item, "NCERT Ex 4.5")` to record the NCERT /
Exemplar / competency-paper lead that suggested it).  Write each chapter's
questions together, most-recurrent type first: the k-th question of a chapter
takes tier  pred_quota.json[chapter].tiers[k].

check() refuses a bank that has the wrong count, a chapter over or under its
quota, a numerical answer that its own `chk` does not reproduce, or too few
questions with a `chk` at all.
"""
import html, importlib, json, os, re, sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, NextPageTemplate, PageBreak,
                                Paragraph, Spacer, Table, TableStyle)
from booklet_lib import COLW, Doc, EX_BG, EX_RULE, S
from rev_lib import INK, MUTED, RULE, st
import trace_sources

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'site', 'predict')
SUBJ = {'phy': ('Physics', 'pred_phy'), 'chem': ('Chemistry', 'pred_chem'),
        'math': ('Mathematics', 'pred_math')}
QUOTA = json.load(open(os.path.join(HERE, 'pred_quota.json')))
BT = json.load(open(os.path.join(HERE, 'pred_backtest.json')))
MIN_CHK_MCQ = 0.70
OK = colors.HexColor("#17633C")
TIERCOL = {'A': colors.HexColor("#B3261E"), 'B': colors.HexColor("#B26A00"),
           'C': colors.HexColor("#4A5A6A")}


def lead(item, text):
    item['lead'] = text
    return item


def load(sub):
    """Bank items in exam order (tier, then quota order), with tiers attached."""
    name, mod = SUBJ[sub]
    items = list(importlib.import_module(mod).ITEMS)
    q = QUOTA[name]
    order = {c: i for i, c in enumerate(q)}
    seen = Counter()
    for it in items:
        c = it['ch']
        it['tier'] = q[c]['tiers'][min(seen[c], q[c]['total'] - 1)] if c in q else '?'
        seen[c] += 1
    items.sort(key=lambda it: ('ABC'.index(it['tier']), order.get(it['ch'], 99)))
    return name, items


def plain(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def check(sub, items):
    name = SUBJ[sub][0]
    q = QUOTA[name]
    bad = []
    n = len(items)
    if n != 150: bad.append(f"{n} questions, want 150")
    nn = sum(1 for i in items if i['kind'] == 'num')
    if nn != 30: bad.append(f"{nn} numerical, want 30")
    got = Counter(i['ch'] for i in items)
    for c, v in q.items():
        if name == 'Mathematics' and c in ('Vector Algebra', 'Three Dimensional Geometry'):
            continue
        if got[c] != v['total']:
            bad.append(f"{c}: {got[c]} questions, quota {v['total']}")
    if name == 'Mathematics':
        pair = got['Vector Algebra'] + got['Three Dimensional Geometry']
        if pair != 21: bad.append(f"Vector Algebra + 3-D Geometry {pair}, want 21")
    for c in got:
        if c not in q: bad.append(f"{c}: not in the quota (dropped or unknown chapter)")
    stems = Counter(plain(i['q'])[:80] for i in items)
    bad += [f"duplicate stem: {s}" for s, k in stems.items() if k > 1]
    withchk = 0
    for k, it in enumerate(items, 1):
        if len(set(plain(o) for o in it['opts'])) != len(it['opts']):
            bad.append(f"{it['ch']}: repeated option in {plain(it['q'])[:40]}")
        if it['chk'] is None:
            if it['kind'] == 'num': bad.append(f"numerical without chk: {plain(it['q'])[:50]}")
            continue
        withchk += 1
        try:
            v = it['chk']()
        except Exception as e:
            bad.append(f"chk raised {e!r}: {plain(it['q'])[:50]}"); continue
        if it['kind'] == 'mcq':
            if v != it['ans']:
                bad.append(f"MCQ key {it['ans']} but chk gives {v}: {plain(it['q'])[:50]}")
        else:
            if abs(v - it['ans']) > max(it['tol'], 1e-9) + 1e-9 * abs(it['ans']):
                bad.append(f"numerical {it['ans']} but chk gives {v}: {plain(it['q'])[:50]}")
        if not it['sol'] or len(plain(it['sol'])) < 40:
            bad.append(f"solution too short: {plain(it['q'])[:50]}")
    mcq = [i for i in items if i['kind'] == 'mcq']
    cm = sum(1 for i in mcq if i['chk'])
    if mcq and cm / len(mcq) < MIN_CHK_MCQ:
        bad.append(f"only {cm}/{len(mcq)} MCQ carry a chk, want {MIN_CHK_MCQ:.0%}")
    t = Counter(i['tier'] for i in items)
    return bad, dict(n=n, num=nn, chk=withchk, tiers=dict(t), chapters=len(got))


# ------------------------------------------------------------------ PDFs ----
P = {
 "qno": st("pqno", fontName="DJS-B", fontSize=9.6, leading=12.6, textColor=INK),
 "meta": st("pmeta", fontSize=7.6, leading=10, textColor=MUTED, spaceAfter=2.5),
 "stem": st("pstem", fontSize=9.4, leading=13.6, alignment=TA_JUSTIFY, spaceAfter=2),
 "opt": st("popt", fontSize=9.1, leading=12.6, leftIndent=9, spaceAfter=0.8),
 "ans": st("pans", fontName="DJS-B", fontSize=9.1, leading=12.4, spaceBefore=2.5, textColor=OK),
 "sol": st("psol", fontSize=8.9, leading=12.6, alignment=TA_JUSTIFY),
 "lab": st("plab", fontName="DJS-B", fontSize=7.5, leading=10, textColor=EX_RULE),
 "trap": st("ptrap", fontSize=8.6, leading=12, alignment=TA_JUSTIFY, textColor=colors.HexColor("#333B46"), spaceBefore=3),
 "src": st("psrc", fontSize=8.2, leading=11.4, textColor=MUTED),
 "tier": st("ptier", fontName="DJS-B", fontSize=10, leading=13, spaceBefore=8, spaceAfter=4),
 "note": st("pnote", fontSize=8.8, leading=12.8, alignment=TA_JUSTIFY, spaceAfter=3),
 "subh": st("psubh", fontName="DJR-B", fontSize=15, leading=19, spaceAfter=3),
}


def rl(s):
    s = s.replace('<sup>', '<super>').replace('</sup>', '</super>')
    return re.sub(r'</?(?:span|div|p)[^>]*>', '', s)


def box(flow, bg=EX_BG, rule=EX_RULE):
    t = Table([[flow]], colWidths=[COLW])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 1.6, rule),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def meta(n, it):
    c = TIERCOL[it['tier']].hexval().replace('0x', '#')
    return Paragraph(f"<font color='{c}'><b>TIER {it['tier']}</b></font> &middot; "
                     f"{html.escape(it['ch'])} &middot; "
                     f"{'Multiple choice' if it['kind']=='mcq' else 'Numerical value'} &middot; +4 / &minus;1",
                     P["meta"])


def bt_table(name):
    rows = [["Test on 2026, trained on 2022-25", "Top-10 chapters, overlap", "2026 questions in them", "in the top 15", "Close look-alike (>=70%)"]]
    v = BT['2026'][name]
    rows.append([name, f"{v['top10_overlap']} of 10", f"{v['cov10']:.0%}", f"{v['cov15']:.0%}", f"{v['sim70']:.0%}"])
    t = Table(rows, colWidths=[44*mm, 32*mm, 34*mm, 24*mm, 36*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), INK), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "DJS-B"), ("FONTNAME", (0, 1), (-1, -1), "DJS"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.6), ("GRID", (0, 0), (-1, -1), 0.3, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return t


def cover(name, items, answers):
    ts = Counter(i['tier'] for i in items)
    chs = Counter(i['ch'] for i in items)
    rows = [["Chapter", "Qs", "Share of paper"]] + [[c, str(k), f"{QUOTA[name][c]['share']}%"] for c, k in chs.most_common(40)]
    ct = Table(rows, colWidths=[90*mm, 14*mm, 28*mm])
    ct.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), INK), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "DJS-B"), ("FONTNAME", (0, 1), (-1, -1), "DJS"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.4), ("GRID", (0, 0), (-1, -1), 0.25, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 1.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8)]))
    st_ = [Spacer(1, 18*mm),
        Paragraph(f"JEE Main 2027 &mdash; {name}", S["cover"]), Spacer(1, 2*mm),
        Paragraph("Prediction set &mdash; " + ("answers and solutions" if answers else "150 questions"), S["coversub"]),
        Spacer(1, 7*mm),
        Paragraph(f"<b>What this is.</b> {len(items)} JEE-Main-style questions ({sum(1 for i in items if i['kind']=='mcq')} multiple choice, "
                  f"{sum(1 for i in items if i['kind']=='num')} numerical value), chosen as the problem types most likely to be asked again. "
                  f"It is a <b>probability-weighted practice list, not a forecast</b>: NTA publishes nothing in advance and no exact question can be predicted.", P["note"]),
        Paragraph("<b>How they were chosen.</b> The chapter mix is 70% the 2025&ndash;26 share of each chapter and 30% the 2022&ndash;24 share, "
                  "with the four chapters NTA dropped in 2024 removed. Within a chapter, the types that recur across 2022&ndash;2026 come first, "
                  "then leads from the NCERT, the NCERT Exemplar and the ISC and CBSE competency papers. Questions are fresh problems of a recurring type with new data, "
                  "and every answer was recomputed by a route independent of the worked solution.", P["note"]),
        Paragraph("<b>Tiers.</b> " + f"<b>A</b> ({ts['A']} questions): highest-weight chapters and most recurrent types &mdash; do these first. "
                  f"<b>B</b> ({ts['B']}): medium weight. <b>C</b> ({ts['C']}): lower-weight chapters and leads from the books. "
                  "Questions are printed Tier A first.", P["note"]),
        Paragraph("<b>What a back-test says.</b> To see how much of a year can be predicted from earlier ones, the chapter ranking built from 2022&ndash;25 was scored against the real 2026 papers:", P["note"]),
        bt_table(name), Spacer(1, 2*mm),
        Paragraph("A chapter-level ranking captures most of a paper. A near-copy of an earlier question appears in only a few percent of questions, "
                  "so sites that claim question-level accuracy are, in effect, reporting this chapter-level figure. Practise the <i>types</i>.", P["note"]),
        Spacer(1, 3*mm), ct,
        Spacer(1, 3*mm),
        Paragraph("Marking: +4 for a correct answer, &minus;1 for a wrong one; numerical answers are integers or short decimals, to the tolerance stated in the answer sheet. "
                  + ("This is the answer sheet; attempt the question set first." if answers else "Answers and solutions are in the separate answer sheet."), P["note"]),
        NextPageTemplate("body"), PageBreak()]
    return st_


def qblock(n, it):
    out = [Paragraph(f"Q{n}", P["qno"]), meta(n, it), Paragraph(rl(it['q']), P["stem"])]
    if it['kind'] == 'mcq':
        out += [Paragraph(f"({i})&nbsp;&nbsp;{rl(o)}", P["opt"]) for i, o in enumerate(it['opts'], 1)]
    else:
        out.append(Paragraph("<i>Answer: a number (integer or decimal as the question asks).</i>", P["src"]))
    out.append(Spacer(1, 6*mm))
    return out


def ablock(n, it, hits):
    out = [Paragraph(f"Q{n}", P["qno"]), meta(n, it), Paragraph(rl(it['q']), P["stem"])]
    if it['kind'] == 'mcq':
        out += [Paragraph(f"({i})&nbsp;&nbsp;{rl(o)}", P["opt"]) for i, o in enumerate(it['opts'], 1)]
        out.append(Paragraph(f"Answer: ({it['ans']})", P["ans"]))
    else:
        out.append(Paragraph(f"Answer: {it['ans']}" + (f" (accept within &plusmn;{it['tol']})" if it['tol'] else ""), P["ans"]))
    inner = [Paragraph("SOLUTION", P["lab"]), Spacer(1, 2), Paragraph(rl(it['sol']), P["sol"])]
    if it.get('trap'): inner.append(Paragraph(f"<b>Trap.</b> {rl(it['trap'])}", P["trap"]))
    ev = []
    if it.get('lead'): ev.append(f"<b>Lead:</b> {html.escape(it['lead'])}")
    if hits:
        ev.append("<b>Type asked in:</b> " + "; ".join(f"JEE Main {h['date']} S{h['shift']} Q{h['qno']}" for h in hits))
    else:
        ev.append("No close match in the 2022&ndash;26 papers held here.")
    out += [Spacer(1, 3), box(inner), Spacer(1, 2), Paragraph(" &middot; ".join(ev), P["src"]), Spacer(1, 6*mm)]
    return out


def key_table(items):
    cells = []
    for n, it in enumerate(items, 1):
        cells.append(f"{n}. ({it['ans']})" if it['kind'] == 'mcq' else f"{n}. {it['ans']}")
    cols = 6
    rows = [cells[i:i + cols] + [''] * (cols - len(cells[i:i + cols])) for i in range(0, len(cells), cols)]
    t = Table(rows, colWidths=[COLW / cols] * cols)
    t.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, -1), "DJS"), ("FONTSIZE", (0, 0), (-1, -1), 8.2),
        ("GRID", (0, 0), (-1, -1), 0.25, RULE), ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6)]))
    return t


def build(sub, rows=None, idf=None):
    name, items = load(sub)
    bad, info = check(sub, items)
    if bad:
        print(f"{name}: {len(bad)} problems"); [print("  -", b) for b in bad[:40]]; sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    base = f"JEE-Main-2027-Prediction-{name}"
    hits = trace_sources.trace(items, rows, idf)
    # questions
    p = os.path.join(OUT, base + "-Questions.pdf")
    doc = Doc(p, f"JEE Main 2027 prediction set — {name} — questions")
    story, tier = cover(name, items, False), None
    for n, it in enumerate(items, 1):
        if it['tier'] != tier:
            tier = it['tier']; story.append(Paragraph(f"TIER {tier}", P["tier"]))
        story.append(KeepTogether(qblock(n, it)))
    doc.build(story)
    # answers
    p2 = os.path.join(OUT, base + "-Answers.pdf")
    doc = Doc(p2, f"JEE Main 2027 prediction set — {name} — answers and solutions")
    story = cover(name, items, True)
    story += [Paragraph("ANSWER KEY", P["tier"]), key_table(items), PageBreak()]
    tier = None
    for n, (it, h) in enumerate(zip(items, hits), 1):
        if it['tier'] != tier:
            tier = it['tier']; story.append(Paragraph(f"TIER {tier}", P["tier"]))
        story.append(KeepTogether(ablock(n, it, h)))
    doc.build(story)
    print(f"{name}: {info}  {os.path.getsize(p)//1024} KB / {os.path.getsize(p2)//1024} KB")


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a in SUBJ] or list(SUBJ)
    if '--check' in sys.argv:
        for s in args:
            name, items = load(s); bad, info = check(s, items)
            print(name, info); [print("  -", b) for b in bad]
    else:
        rows = trace_sources.load_corpus(); idf = trace_sources.build_idf(rows)
        for s in args: build(s, rows, idf)
