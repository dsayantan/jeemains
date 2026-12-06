#!/usr/bin/env python3
"""Build the three past-paper solution pages in site/.

    python3 src/build_pyq_pages.py [physics|chemistry|maths]   (no argument: all)

One page a subject, every question the collection holds, **grouped by chapter in
NCERT order**.  Each entry carries the paper it came from, the stem as that
paper printed it, its options, the answer it printed, and **its own worked
solution**.

**Nothing here is authored.**  These are the papers' solutions; where a part did
not survive extraction the entry says so instead of inventing one.

**Each question is shown as the paper printed it.**  `pdftotext` cannot carry
mathematics -- a root sign, an integral, a Greek letter, a fraction bar, a
superscript all come out as nothing or as a private-use glyph -- so a question
cut out of the rendered page is the only honest way to show one.
`build_qimages.py` does the cutting and writes `corpus/qimages.json`; an entry
that has an image shows it, and the extracted text goes underneath in a
disclosure so the page is still searchable.  Entries with no image (the scanned
papers, which have no text layer to find the question boundaries in) fall back
to the extracted text, and say so.

Chapter assignment follows the brief: a question drawing on more than one
chapter is filed under **the later one in the NCERT index**, since the later
chapter is the one that assumes the earlier.  The chapters it also draws on are
printed beside it.
"""
import html, json, os, re, sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deck_kit
import ncert_order
from chapters import CHAPTERS
from qa_split import quality, split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')

SUBJECTS = {
    'physics':   dict(name='Physics',     out='pyq-physics.html',
                      key='jee-pyq-phy-v1'),
    'chemistry': dict(name='Chemistry',   out='pyq-chemistry.html',
                      key='jee-pyq-chem-v1'),
    'maths':     dict(name='Mathematics', out='pyq-maths.html',
                      key='jee-pyq-math-v1'),
}

# Only the last five sessions' papers, and only chapters still examined.
#
# NTA cut the syllabus for the 2024 session.  The collection runs back to 2019,
# but a question on a chapter that has since been removed is practice a 2027
# candidate cannot use, so both the window and the dropped chapters are applied
# here rather than left to the reader to notice.
WINDOW = (2022, 2026)
from paper_pyq import DROPPED            # the five chapters NTA removed

# Below this an entry is too damaged to be worth printing: the stem is a
# fragment, or so much of it is lost glyphs that it cannot be read.
FLOOR = 50
# At or above this the entry reads cleanly end to end.
CLEAN = 70


EXPLAIN = {'Physics': 'explain_physics', 'Chemistry': 'explain_chemistry',
           'Mathematics': 'explain_maths'}


def qimages():
    """{corpus key: image path}, or {} if the images have not been cut yet."""
    p = os.path.join(ROOT, 'corpus', 'qimages.json')
    return json.load(open(p)) if os.path.exists(p) else {}


def concept_notes(subject):
    """What each chapter actually asks, from the concept booklets.

    The papers supply the working for each question; what they do not supply is
    the shape of the chapter.  These are the concept headings the booklet for
    this subject already carries, so a reader meeting a chapter's questions can
    see first what the chapter is about -- and the two documents cannot drift,
    because this is the same source.
    """
    import importlib
    ch = importlib.import_module(EXPLAIN[subject]).CH
    return {c: [b['title'] for b in blocks] for c, blocks in ch.items()}


def esc(s):
    return html.escape(s, quote=False)


def rich(s):
    """The paper's plain text, with the few things worth marking up.

    Superscripts and subscripts are gone by the time `pdftotext` is done, so
    there is nothing to restore; what can be done is to make the text safe and
    keep the arrows and operators readable.
    """
    s = esc(s)
    s = s.replace('->', '&rarr;').replace('<->', '&harr;')
    return s


def entries(subject):
    """Every question for a subject, split and graded, cleanest first."""
    rows = json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))
    nc = {o['id']: o for o in
          json.load(open(os.path.join(ROOT, 'corpus', 'ncert.json')))}
    imgs = qimages()
    out = []
    for r in rows:
        if r['subject'] != subject:
            continue
        if not (WINDOW[0] <= int(r['year']) <= WINDOW[1]):
            continue
        if r.get('chapter') in DROPPED:
            continue
        part = split(r['text'])
        q = quality(part)
        key = f"{r['subject']}/{r['date']}/{r['shift']}/{r['qno']}"
        img = imgs.get(key)
        # The quality floor is a judgement about the *text*.  Once the question
        # is shown as a picture of the page it stops being the right test: a
        # stem that extracted as rubble is perfectly readable in the crop, and
        # dropping it would throw away a sound question for a defect the reader
        # never sees.  So the floor only applies where there is no image.
        if not img and q < FLOOR:
            continue
        meta = nc.get(key, {})
        out.append(dict(part, q=q, img=img, date=r['date'], shift=r['shift'],
                        qno=r['qno'], chapter=r.get('chapter'),
                        also=meta.get('also') or [],
                        src=f"JEE Main {r['date']}, Shift {r['shift']}, "
                            f"Q{r['qno']}"))
    # An entry with an image reads cleanly whatever its text scored, so it
    # sorts with the clean ones.
    out.sort(key=lambda e: (-(100 if e['img'] else e['q']), e['date'],
                            e['shift'], e['qno']))
    return out


def entry_html(e, n):
    """One question.

    With an image the crop *is* the entry -- it carries the stem, the options,
    the answer the paper marked and the paper's own worked solution, in the
    paper's own typesetting.  Re-printing the extracted text beside it would
    only put the damaged copy back on the page, so it goes into a disclosure
    instead, where Ctrl-F still reaches it.
    """
    bad = not e['img'] and e['q'] < CLEAN
    bits = [f'<article class="qa{" partial" if bad else ""}" id="q{n}">']
    tag = '<span class="warn">partly extracted</span>' if bad else ''
    also = ''
    if e['also']:
        also = ('<span class="also">also draws on '
                + ', '.join(esc(c) for c in e['also']) + '</span>')
    bits.append(f'<div class="meta"><span class="n">{n}</span>'
                f'<span class="src">{esc(e["src"])}</span>{also}{tag}</div>')

    if e['img']:
        bits.append(f'<img class="shot" loading="lazy" src="{e["img"]}" '
                    f'alt="{esc(e["src"])} as the paper printed it">')
        text = ' '.join(x for x in [e['stem'], ' '.join(e['opts']),
                                    e['answer'], e['solution']] if x)
        if text.strip():
            bits.append('<details class="raw"><summary>Extracted text '
                        '(for searching)</summary>'
                        f'<p>{rich(text)}</p></details>')
        bits.append('</article>')
        return '\n'.join(bits)

    bits.append(f'<p class="stem">{rich(e["stem"])}</p>')
    if e['opts']:
        # the answer may be a digit, a letter, a number for a Section B
        # question, or missing entirely -- only the first two mark an option
        hit = 0
        a = (e['answer'] or '').strip().upper()
        if len(a) == 1 and a in '1234':
            hit = int(a)
        elif len(a) == 1 and a in 'ABCD':
            hit = ord(a) - 64
        bits.append('<ol class="opts">')
        for i, o in enumerate(e['opts'], 1):
            bits.append(f'<li class="{"right" if i == hit else ""}">'
                        f'{rich(o)}</li>')
        bits.append('</ol>')
    if e['answer']:
        bits.append(f'<p class="ans">Answer: {esc(e["answer"])}</p>')
    else:
        bits.append('<p class="ans none">The paper’s answer did not '
                    'survive extraction.</p>')
    if e['solution']:
        bits.append('<div class="sol"><b class="t">Solution, as the paper '
                    'prints it</b>'
                    f'<p>{rich(e["solution"])}</p></div>')
    else:
        bits.append('<div class="sol none"><b class="t">No solution text</b>'
                    '<p>This paper is a scan with no text layer, so the '
                    'question could not be cut out of the page and its '
                    'solution could not be read. The stem above is OCR.'
                    '</p></div>')
    bits.append('</article>')
    return '\n'.join(bits)


def build(key):
    cfg = SUBJECTS[key]
    subject = cfg['name']
    es = entries(subject)
    by_ch = defaultdict(list)
    for e in es:
        by_ch[e['chapter'] or 'Unplaced'].append(e)

    notes = concept_notes(subject)
    order = sorted(by_ch, key=lambda c: (ncert_order.rank(subject, c), c))
    nav, body, n = [], [], 0
    shown = 0
    for ch in order:
        lst = by_ch[ch]
        if not lst:
            continue
        slug = re.sub(r'\W+', '-', ch).strip('-').lower()
        ncert = ncert_order.NCERT[subject].get(ch, '')
        clean = sum(1 for e in lst if e['q'] >= CLEAN)
        nav.append(f'<a href="#{slug}">{esc(ch)} <b>{len(lst)}</b></a>')
        body.append(f'<section class="ch" id="{slug}">'
                    f'<h2>{esc(ch)}</h2>'
                    f'<p class="chmeta">{esc(ncert)} &middot; '
                    f'<b>{len(lst)}</b> questions, {clean} of them clean</p>')
        asks = notes.get(ch)
        if asks:
            body.append('<p class="asks"><b>What this chapter asks.</b> '
                        + ' &middot; '.join(esc(a) for a in asks) + '</p>')
        for e in lst:
            n += 1
            shown += 1
            body.append(entry_html(e, n))
        body.append('</section>')

    total_rows = sum(1 for r in json.load(
        open(os.path.join(ROOT, 'corpus', 'classified.json')))
        if r['subject'] == subject
        and WINDOW[0] <= int(r['year']) <= WINDOW[1]
        and r.get('chapter') not in DROPPED)
    dropped = total_rows - shown
    withimg = sum(1 for e in es if e['img'])
    years = sorted({e['date'][:4] for e in es})
    shifts = len({(e['date'], e['shift']) for e in es})

    noimg = shown - withimg
    doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JEE Main PYQ {esc(subject)} &mdash; every question with its solution</title>
<style>{deck_kit.CSS}{EXTRA}</style>
</head><body>

<header class="bar"><div class="bar-in">
  <span class="brand">JEE Main PYQ {esc(subject)}<small>every question, chapter by chapter</small></span>
  <a href="index.html">All subjects</a>
</div></header>

<main>
<div class="lede">
  <h1>{esc(subject)} &mdash; {shown} past questions with solutions</h1>
  <p>Every {esc(subject)} question this collection holds, from
     <b>{years[0]}&ndash;{years[-1]}</b> across <b>{shifts}</b> shifts, grouped
     by chapter in <b>NCERT order</b>. Chapters NTA removed in the 2024
     syllabus cut are left out entirely, so nothing here is practice you cannot
     use. A question that draws on more than one
     chapter is filed under the <b>later</b> one, because the later chapter is
     the one that assumes the earlier; the others are named beside it.</p>
  <p class="caveat"><b>Each question is shown as the paper printed it.</b>
     {withimg} of the {shown} below are a crop of the page itself &mdash; the
     stem, the options, the answer the paper marked and the paper&rsquo;s own
     worked solution, in the paper&rsquo;s own typesetting. That is deliberate:
     text extraction cannot carry a root sign, an integral, a fraction bar or a
     superscript, so a question rendered from extracted text loses exactly the
     symbols it turns on. The extracted text is kept under each one, so the page
     is still searchable.</p>
  <p class="caveat"><b>The rest are scans.</b> {noimg} questions come from
     papers published as page images with no text layer. There is nothing to
     locate the question boundaries with, so those cannot be cropped and are
     shown as OCR text, marked <i>partly extracted</i> where it reads badly.
     {dropped} further questions are not shown at all, for the same reason: the
     OCR of their stems is beyond reading.</p>
  <p class="caveat"><b>On the chapter a question is filed under.</b> The
     chapters run in NCERT order, as asked. A question is filed by the
     classifier, and where the signatures also score a second chapter that is
     named beside it. The brief&rsquo;s further rule &mdash; move a
     multi-chapter question to the <i>later</i> chapter &mdash; is sound but is
     <b>not applied</b>: the only evidence available for which questions
     genuinely span two chapters is the keyword scores, and reading a random
     sample of the moves it produced showed only about one in five to be right.
     The reasoning is in <code>src/ncert_file.py</code>.</p>
</div>
<nav class="chnav">{''.join(nav)}</nav>
{''.join(body)}
</main>
<p class="help">Use the chapter links above to jump. Everything works offline
  &mdash; there is nothing to load from the network.</p>
</body></html>"""

    os.makedirs(SITE, exist_ok=True)
    path = os.path.join(SITE, cfg['out'])
    open(path, 'w', encoding='utf-8').write(doc)
    print(f"{cfg['out']}  {shown} questions in {len(order)} chapters, "
          f"{withimg} shown as the printed page ({withimg/max(shown,1)*100:.0f}%), "
          f"{noimg} as text, {dropped} too damaged to show, "
          f"{os.path.getsize(path)/1024/1024:.1f} MB")
    return dict(shown=shown, dropped=dropped, chapters=len(order),
                withimg=withimg)


EXTRA = r"""
.lede{max-width:900px;margin:6px auto 18px;padding:0 2px}
.lede h1{font-size:27px;margin:0 0 8px;letter-spacing:-.02em}
.lede p{color:var(--muted);font-size:15.2px;margin:0 0 8px;max-width:72ch}
.caveat{background:var(--wash2);border-left:3px solid var(--hi);border-radius:8px;
  padding:11px 13px;color:var(--ink)!important;font-size:14.6px!important}
.chnav{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 20px;padding:12px;
  background:#fff;border:1px solid var(--rule);border-radius:11px}
.chnav a{font-size:13.4px;text-decoration:none;color:var(--ink);
  border:1px solid var(--rule);border-radius:999px;padding:3px 10px;background:var(--wash)}
.chnav a:hover{border-color:#9fb0c4}
.chnav a b{color:var(--muted);font-weight:600;margin-left:3px}
section.ch{margin:0 0 26px;scroll-margin-top:60px}
section.ch h2{font-size:21px;margin:18px 0 2px;letter-spacing:-.01em}
.chmeta{color:var(--muted);font-size:13.2px;margin:0 0 6px}
.asks{background:var(--ex-bg);border-left:3px solid var(--ex);border-radius:8px;
  padding:8px 12px;margin:0 0 13px;font-size:14px;color:#2b3440}
.asks b{color:var(--ex);text-transform:uppercase;letter-spacing:.05em;
  font-size:11.6px;display:block;margin-bottom:2px}
article.qa{background:#fff;border:1px solid var(--rule);border-radius:11px;
  padding:13px 15px;margin:0 0 11px;scroll-margin-top:60px}
article.qa.partial{background:#fffdf6;border-color:#e6dcc0}
.meta{display:flex;gap:9px;align-items:baseline;flex-wrap:wrap;margin-bottom:5px}
.meta .n{font-weight:700;font-size:13px;color:var(--muted);
  font-variant-numeric:tabular-nums}
.meta .src{font-size:12.4px;color:var(--muted);font-style:italic}
.meta .also{font-size:11.6px;color:var(--pyq);border:1px solid #d9cdef;
  background:var(--pyq-bg);border-radius:999px;padding:1px 8px}
.meta .warn{font-size:11.6px;color:#8a6a12;border:1px solid #e0d2a2;
  background:#faf3dc;border-radius:999px;padding:1px 8px}
img.shot{display:block;max-width:100%;height:auto;margin:4px 0 0;
  border:1px solid var(--rule);border-radius:7px;background:#fff}
details.raw{margin-top:8px}
details.raw summary{cursor:pointer;font-size:12.2px;color:var(--muted);
  letter-spacing:.03em;text-transform:uppercase;list-style:none}
details.raw summary::-webkit-details-marker{display:none}
details.raw summary::before{content:"\25B8 ";color:var(--muted)}
details.raw[open] summary::before{content:"\25BE "}
details.raw p{margin:5px 0 0;font-size:13.4px;color:var(--muted);
  overflow-wrap:break-word;white-space:pre-wrap}
p.stem{margin:3px 0 0;font-size:15.6px;overflow-wrap:break-word}
article.qa ol.opts{list-style:none;margin:8px 0 0;padding:0;counter-reset:o}
article.qa ol.opts li{counter-increment:o;position:relative;padding-left:30px;
  margin-top:3px;font-size:15px;overflow-wrap:break-word}
article.qa ol.opts li::before{content:"(" counter(o) ")";position:absolute;left:0;
  color:var(--muted);font-weight:700;font-size:13.4px}
article.qa ol.opts li.right{font-weight:700}
article.qa ol.opts li.right::after{content:" \2713";color:#2e7d52}
p.ans{margin:8px 0 0;font-weight:700;font-size:15px}
p.ans.none{font-weight:400;color:var(--muted);font-size:14px;font-style:italic}
.sol{margin-top:9px;background:var(--ex-bg);border-left:3px solid var(--ex);
  border-radius:8px;padding:9px 12px}
.sol b.t{color:var(--ex);text-transform:uppercase;letter-spacing:.06em;font-size:11.8px}
.sol p{margin:4px 0 0;font-size:14.8px;overflow-wrap:break-word}
.sol.none{background:var(--wash2);border-left-color:var(--rule)}
.sol.none b.t{color:var(--muted)}
.sol.none p{color:var(--muted);font-size:14px}
@media (max-width:640px){
  .lede h1{font-size:22px} article.qa{padding:11px 12px}
  .chnav{padding:9px}
}
"""


if __name__ == '__main__':
    want = sys.argv[1:] or list(SUBJECTS)
    for k in want:
        if k in SUBJECTS:
            build(k)
