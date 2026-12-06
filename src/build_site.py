#!/usr/bin/env python3
"""Build the revision website in site/.

    python3 src/build_site.py [physics|chemistry|maths|index]   (no argument: all)

Three slide decks and a landing page.  Everything is generated from the same
sources the PDFs use -- explain_*.py for the concepts, figs_*.py for the
diagrams, content_*.py for the formulae, corpus/weightage.json for the order --
so the site and the books cannot disagree.

No CDN, no maths library, no external font: every page is a single self-contained
file that works offline.
"""
import html, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_lib                                   # registers the reportlab fonts
import deck_kit
from svg_figs import to_svg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')

SUBJECTS = {
 'physics':   dict(name='Physics',     explain='explain_physics',
                   figs='figs_physics', formulae='content_physics',
                   cards='formula_physics',
                   out='physics.html',  key='jee-rev-phy-v2',
                   pyq='pyq_physics'),
 'chemistry': dict(name='Chemistry',   explain='explain_chemistry',
                   figs='figs_chemistry', formulae='content_chemistry',
                   cards='formula_chemistry',
                   out='chemistry.html', key='jee-rev-chem-v2',
                   pyq='pyq_chemistry'),
 'maths':     dict(name='Mathematics', explain='explain_maths',
                   figs='figs_maths',  formulae='content_maths',
                   cards='formula_maths',
                   out='maths.html',   key='jee-rev-math-v2',
                   pyq='pyq_maths'),
}

STOP = set('the a an of and or in on to for with by is are be from that this it '
           'its as at into than then when where which what how why not no'.split())


def esc(s):
    return html.escape(s, quote=False)


def pyq_stats():
    """How many questions each PYQ page carries, read off the built pages.

    Counted from the file rather than recomputed, so the index cannot claim a
    number the page does not show."""
    import build_pyq_pages
    out = {}
    for k, cfg in build_pyq_pages.SUBJECTS.items():
        p = os.path.join(SITE, cfg['out'])
        if not os.path.exists(p):
            continue
        page = open(p, encoding='utf-8').read()
        yrs = sorted(set(re.findall(r'JEE Main (\d{4})-', page)))
        out[k] = dict(shown=page.count('<article class="qa'),
                      shots=page.count('<img class="shot"'),
                      chapters=page.count('<section class="ch"'),
                      years=f"{yrs[0]}&ndash;{yrs[-1]}" if yrs else '')
    return out


def keywords(s):
    return {w for w in re.findall(r"[a-z]+", s.lower()) if len(w) > 3 and w not in STOP}


def formula_rows(formulae, concept_title, concept_text=''):
    """The chapter's formulae, with the ones this concept is about marked.

    Matching on the title alone misses too much -- "Optical instruments" shares
    no word with "Compound microscope" -- so the explanation counts too.
    """
    kw = keywords(concept_title) | keywords(concept_text)
    out = []
    for label, f in formulae:
        hit = bool(kw & keywords(label))
        out.append(f'<tr class="{"hit" if hit else ""}">'
                   f'<td class="n">{label}</td><td class="v">{f}</td></tr>')
    return '\n'.join(out)


def right_option(off, n):
    """Which option the paper marked correct, as a 1-based index, or 0.

    The banks record the official answer as the paper prints it -- "(3)",
    "(C) ...", "3" -- so a single leading letter or digit settles it.  Anything
    else (a numerical-value answer such as "121") marks nothing.
    """
    m = re.match(r"^\(?([1-4A-Da-d])\)?(?:\s|$)", (off or '').strip())
    if not m:
        return 0
    c = m.group(1)
    i = int(c) if c.isdigit() else ord(c.upper()) - 64
    return i if 1 <= i <= n else 0


def example_box(kind, label, q, work, ans, src=None, why=None, opts=(), off=None):
    """One question, shown in full.  Nothing here is hidden behind a control:
    the stem, every option, the answer and the reasoning are all on the slide."""
    cls = 'pyq' if kind == 'pyq' else 'ex'
    bits = [f'<div class="box {cls}">', f'<p class="lbl">{esc(label)}</p>',
            f'<p class="q">{q}</p>']
    if src:
        bits.append(f'<p class="src">{esc(src)}</p>')
    if opts:
        hit = right_option(off, len(opts))
        bits.append('<ol class="opts">')
        for i, o in enumerate(opts, 1):
            bits.append(f'<li class="{"right" if i == hit else ""}">{o}</li>')
        bits.append('</ol>')
    if ans:
        bits.append(f'<p class="ans">Answer: {ans}</p>')
    if work:
        bits.append(f'<p class="work">{work}</p>')
    if why:
        bits.append(f'<p class="why">{why}</p>')
    bits.append('</div>')
    return '\n'.join(bits)


def card_slide(sid, subject, ci, n_ch, row, card, figs, bank, kind="FORMULA"):
    """One formula: what it says, a figure if it needs one, then an example."""
    parts = [
      f'<section class="slide card" id="{sid}" data-ch="{esc(row["chapter"])}">',
      '<div class="crumb">'
      f'<span class="band {row["band"]}">{row["band"]}</span>'
      f'<span>Chapter {ci} &middot; {esc(row["chapter"])}</span>'
      f'<span>{row["pct"]}% of the paper</span></div>',
      f'<h1 class="ch">{kind}</h1>',
      f'<h2 class="title">{card["name"]}</h2>',
      f'<div class="fx">{card["formula"]}</div>',
      f'<div class="body">{card["explain"]}</div>',
    ]
    if card.get('fig'):
        fig = figs[card['fig']]()
        parts.append('<figure>' + to_svg(fig) +
                     (f'<figcaption>{fig.caption}</figcaption>' if fig.caption else '')
                     + '</figure>')
    parts.append('<div class="sec"><h3>Using it</h3>')
    quoted = [bank[i] for i in card.get('pyq', []) if i in bank]
    if card.get('ex') and not quoted:
        q, work, ans = card['ex']
        parts.append(example_box('ex', 'Worked example', q, work, ans))
    for p in quoted:
        parts.append(example_box('pyq', 'From the papers',
                                 p['q'], p.get('work'), p.get('ans'),
                                 src=p.get('src'), why=p.get('why'),
                                 opts=p.get('opts') or (), off=p.get('off')))
    parts.append('</div>')
    parts.append('<div class="tags">'
                 f'<span class="tag">Chapter {ci} of {n_ch}</span>'
                 f'<span class="tag">about {row["per_paper"]} questions of 25</span>'
                 '</div></section>')
    return '\n'.join(parts)


def build_deck(key):
    cfg = SUBJECTS[key]
    subject = cfg['name']
    w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))[subject]
    explain = importlib.import_module(cfg['explain']).CH
    figs = importlib.import_module(cfg['figs']).FIGS
    formulae = importlib.import_module(cfg['formulae']).CH
    pyq_mod = importlib.import_module(cfg['pyq'])
    pyq = pyq_mod.PYQ
    from card_lib import index as pyq_index
    bank = pyq_index(pyq_mod)
    try:
        cards = importlib.import_module(cfg['cards']).CH
    except ModuleNotFoundError:
        cards = {}

    slides, options, idx = [], [], 0
    n_pyq = n_cards = n_con = 0
    no_cards = []
    for ci, row in enumerate(w['chapters'], 1):
        ch = row['chapter']
        blocks = explain.get(ch, [])
        if not blocks:
            continue
        # the jump menu carries each chapter's share of the paper, so the
        # heaviest chapters are pickable without leaving the slide you are on
        options.append(f'<option value="{esc(ch)}">{ci}. {esc(ch)} '
                       f'({row["pct"]}%, {row["band"]})</option>')
        fl = formulae.get(ch, {}).get('formulae', [])
        for bi, b in enumerate(blocks):
            idx += 1
            n_con += 1
            sid = f'p{idx}'
            parts = [
              f'<section class="slide" id="{sid}" data-ch="{esc(ch)}">',
              '<div class="crumb">'
              f'<span class="band {row["band"]}">{row["band"]}</span>'
              f'<span>Chapter {ci} &middot; {esc(ch)}</span>'
              f'<span>{row["pct"]}% of the paper</span></div>',
              f'<h1 class="ch">{esc(subject)}</h1>',
              f'<h2 class="title">{b["title"]}</h2>',
              f'<div class="body">{b["text"]}</div>',
            ]
            if b.get('fig'):
                fig = figs[b['fig']]()
                parts.append('<figure>' + to_svg(fig) +
                             (f'<figcaption>{fig.caption}</figcaption>' if fig.caption else '') +
                             '</figure>')
            parts.append('<div class="sec"><h3>Worked through</h3>')
            if b.get('ex'):
                q, work, ans = b['ex']
                parts.append(example_box('ex', 'Example', q, work, ans))
            for p in pyq.get(ch, []):
                if p.get('after') != bi:
                    continue
                n_pyq += 1
                parts.append(example_box(
                    'pyq', 'From the papers',
                    p['q'], p.get('work'), p.get('ans'), src=p.get('src'),
                    why=p.get('why'), opts=p.get('opts') or (),
                    off=p.get('off')))
            parts.append('</div>')
            parts.append('<div class="tags">'
                         f'<span class="tag">Chapter {ci} of {len(w["chapters"])}</span>'
                         f'<span class="tag">about {row["per_paper"]} questions of 25</span>'
                         '</div>')
            parts.append('</section>')
            slides.append('\n'.join(parts))
        # then the chapter's formulae, one to a card
        cl = cards.get(ch)
        if cl:
            for card in cl:
                idx += 1
                n_cards += 1
                n_pyq += sum(1 for pid in card.get('pyq', []) if pid in bank)
                slides.append(card_slide(f'p{idx}', subject, ci,
                                         len(w['chapters']), row, card, figs,
                                         bank))
        elif fl:
            # not yet written up card by card: keep the chapter's formulae
            # reachable rather than dropping them
            no_cards.append(ch)
            idx += 1
            slides.append(
              f'<section class="slide" id="p{idx}" data-ch="{esc(ch)}">'
              '<div class="crumb">'
              f'<span class="band {row["band"]}">{row["band"]}</span>'
              f'<span>Chapter {ci} &middot; {esc(ch)}</span></div>'
              f'<h1 class="ch">{esc(subject)}</h1>'
              f'<h2 class="title">Formulae &mdash; {esc(ch)}</h2>'
              '<div class="tw"><table class="f">'
              + formula_rows(fl, '', '') + '</table></div>'
              '</section>')

    doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JEE Main {esc(subject)} &mdash; Revision</title>
<style>{deck_kit.CSS}</style>
</head><body>
<header class="bar"><div class="bar-in">
  <span class="brand">JEE Main {esc(subject)}<small>revision deck</small></span>
  <select id="jump" aria-label="Jump to chapter">{''.join(options)}</select>
  <button data-prev>&larr; Prev</button>
  <button data-next>Next &rarr;</button>
  <button id="donebtn">Mark done</button>
  <span class="count" id="count"></span>
</div><div class="prog"><i></i></div></header>
<main>
{''.join(slides)}
</main>
<div class="nav">
  <button data-prev>&larr; Prev</button>
  <button data-next>Next &rarr;</button>
  <span class="sp"></span><a href="index.html">All subjects</a>
</div>
<p class="help"><kbd>&larr;</kbd> <kbd>&rarr;</kbd> move &middot;
  <kbd>space</kbd> next &middot; <kbd>S</kbd> skip to the question &middot;
  <kbd>D</kbd> mark done &middot; <kbd>Home</kbd> <kbd>End</kbd> jump.
  Your place and your ticks are remembered in this browser.</p>
<script>{deck_kit.js(cfg['key'])}</script>
</body></html>"""
    os.makedirs(SITE, exist_ok=True)
    path = os.path.join(SITE, cfg['out'])
    open(path, 'w', encoding='utf-8').write(doc)
    print(f"{cfg['out']}  {idx} slides ({n_cards} formula cards), "
          f"{n_pyq} PYQ uses, {os.path.getsize(path)/1024:.0f} KB"
          + (f"  [{len(no_cards)} chapters still on the fallback table]"
             if no_cards else ""))
    return dict(slides=idx, cards=n_cards, concepts=n_con, pyq=n_pyq)


def build_index(stats, pyq_stats=None):
    pyq_stats = pyq_stats or {}
    w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))
    import build_pyq_pages
    pyqpages = []
    for _k, _c in build_pyq_pages.SUBJECTS.items():
        _st = pyq_stats.get(_k, {})
        pyqpages.append(f'''
    <a class="card" href="{_c['out']}">
      <h3>PYQ {esc(_c['name'])}</h3>
      <p class="lede">every question, chapter by chapter</p>
      <ul class="facts">
        <li><b>{_st.get('shown', 0)}</b> questions with the paper's own solution</li>
        <li><b>{_st.get('shots', 0)}</b> of them shown as the printed page, symbols intact</li>
        <li>across <b>{_st.get('chapters', 0)}</b> chapters, in NCERT order</li>
        <li>{_st.get('years', '')}, cited paper by paper</li>
      </ul>
      <span class="go">Open &rarr;</span>
    </a>''')

    import build_tests
    mocks = ''.join(f'''
    <a class="card" href="{esc(c['out'])}">
      <h3>{esc(c['name'])}</h3>
      <p class="lede">75 questions &middot; 300 marks &middot; 3 hours</p>
      <ul class="facts">
        <li>{c['blurb']}</li>
      </ul>
      <span class="go">Sit the paper &rarr;</span>
    </a>''' for _, c in sorted(build_tests.PAPERS.items()))
    cards = []
    for key, cfg in SUBJECTS.items():
        s = w[cfg['name']]
        st = stats.get(key) or dict(slides=0, cards=0, concepts=0, pyq=0)
        cards.append(f"""
    <a class="card" href="{cfg['out']}">
      <h3>{esc(cfg['name'])}</h3>
      <p class="lede">{len(s['chapters'])} chapters, heaviest first</p>
      <ul class="facts">
        <li><b>{st['concepts']}</b> concept slides</li>
        <li><b>{st['cards']}</b> formulae, each explained on its own slide</li>
        <li><b>{st['pyq']}</b> worked questions from the papers</li>
      </ul>
      <span class="go">Open the deck &rarr;</span>
    </a>""")
    doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JEE Main &mdash; Revision</title>
<style>{deck_kit.CSS}
.hero{{max-width:960px;margin:0 auto;padding:40px 16px 8px}}
.hero h1{{font-size:34px;margin:0 0 6px;letter-spacing:-.02em}}
.hero p{{color:var(--muted);margin:0;font-size:17px;max-width:60ch}}
.grid{{max-width:960px;margin:22px auto 0;padding:0 16px;display:grid;gap:14px;
  grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}}
.card{{display:block;background:#fff;border:1px solid var(--rule);border-radius:12px;
  padding:18px 18px 16px;text-decoration:none;color:inherit;
  box-shadow:0 1px 2px rgba(16,24,40,.05)}}
.card:hover{{border-color:#9fb0c4;box-shadow:0 3px 10px rgba(16,24,40,.08)}}
.card h3{{margin:0 0 3px;font-size:21px}}
.lede{{color:var(--muted);font-size:14px;margin:0 0 10px}}
.facts{{margin:0 0 12px;padding-left:18px;font-size:14.5px;line-height:1.7}}
.go{{color:var(--hi);font-weight:700;font-size:14.5px}}
.sect{{max-width:960px;margin:30px auto 0;padding:0 16px}}
.sect h2{{font-size:18px;margin:0 0 8px}}
.soon{{background:#fff;border:1px dashed var(--rule);border-radius:12px;padding:18px;
  color:var(--muted);font-size:15px}}
.note{{max-width:960px;margin:26px auto 60px;padding:0 16px;color:var(--muted);font-size:13.5px}}
.mocknote{{color:var(--muted);font-size:14.5px;margin:0 0 4px;max-width:70ch}}
</style></head><body>
<div class="hero">
  <h1>JEE Main revision</h1>
  <p>Concepts, formulae and worked questions for Physics, Chemistry and
     Mathematics &mdash; ordered by what the 2022&ndash;2026 papers actually ask.</p>
</div>
<div class="grid">{''.join(cards)}</div>
<div class="sect" id="pyq">
  <h2>Every past question, with its solution</h2>
  <p class="mocknote">The whole collection, question by question, grouped by
    chapter in NCERT order: each one as its paper printed it, with the paper,
    shift and question number against it and <b>that paper&rsquo;s own worked
    solution</b>. Nothing here is written &mdash; it is the papers&rsquo;
    solutions, extracted.</p>
</div>
<div class="grid">{''.join(pyqpages)}</div>
<div class="sect" id="mocks">
  <h2>Mock tests</h2>
  <p class="mocknote">Full-length papers on the JEE Main pattern in force since
    the 2025 session: 75 questions in three hours for 300 marks, 20 multiple
    choice and 5 numerical in each subject, <b>+4</b> and <b>&minus;1</b>
    throughout. Each one is timed, locks once started, marks itself, estimates
    a percentile from the published 2025 tables, and then works every question
    through.</p>
  <p class="mocknote">The first three are <b>written</b> to the measured
    chapter weightage. The three <b>PYQ papers</b> are assembled from questions
    that were actually set between 2022 and 2026, reproduced as their papers set
    them, each carrying the exact paper, shift and question number. Sit a
    written paper first and a PYQ paper when you want the real standard.</p>
</div>
<div class="grid">{''.join(mocks)}</div>
<div class="sect" id="predict">
  <h2>Prediction sets for 2027</h2>
  <p class="mocknote">150 JEE-Main-style questions for each subject, 120 multiple
    choice and 30 numerical, chosen as the problem types most likely to be asked
    again. The chapter mix is 70% the 2025&ndash;26 share and 30% the 2022&ndash;24
    share. Each question is marked <b>Tier A</b> (do first), <b>B</b> or <b>C</b>.
    <b>This is a probability-weighted practice list, not a forecast</b>: a
    back-test (train on 2022&ndash;25, test on 2026) shows chapter-level ranking
    holds up, while exact question repeats are rare. The answer sheets are
    separate &mdash; attempt the questions first.</p>
</div>
<div class="grid">
    <div class="card">
      <h3>Physics</h3>
      <p class="lede">150 questions &middot; Tiers A, B, C</p>
      <ul class="facts">
        <li>Ray optics, capacitance and rotational motion carry the most; every chapter in proportion to its recent share.</li>
      </ul>
      <a class="go" href="predict/JEE-Main-2027-Prediction-Physics-Questions.pdf">Questions (PDF) &rarr;</a><br>
      <a class="go" href="predict/JEE-Main-2027-Prediction-Physics-Answers.pdf">Answers and solutions (PDF) &rarr;</a>
    </div>
    <div class="card">
      <h3>Chemistry</h3>
      <p class="lede">150 questions &middot; Tiers A, B, C</p>
      <ul class="facts">
        <li>Equilibrium, coordination compounds, carbonyls and bonding carry the most; many &lsquo;how many of the following&rsquo; questions.</li>
      </ul>
      <a class="go" href="predict/JEE-Main-2027-Prediction-Chemistry-Questions.pdf">Questions (PDF) &rarr;</a><br>
      <a class="go" href="predict/JEE-Main-2027-Prediction-Chemistry-Answers.pdf">Answers and solutions (PDF) &rarr;</a>
    </div>
    <div class="card">
      <h3>Mathematics</h3>
      <p class="lede">150 questions &middot; Tiers A, B, C</p>
      <ul class="facts">
        <li>Vector algebra with 3-D geometry, matrices and determinants, and conics carry the most.</li>
      </ul>
      <a class="go" href="predict/JEE-Main-2027-Prediction-Mathematics-Questions.pdf">Questions (PDF) &rarr;</a><br>
      <a class="go" href="predict/JEE-Main-2027-Prediction-Mathematics-Answers.pdf">Answers and solutions (PDF) &rarr;</a>
    </div></div>
<p class="note">Chapters run heaviest first. The share against each chapter is
  measured from every Paper&nbsp;1 shift of 2022&ndash;2026 held in this
  collection; the band (HIGH, MEDIUM, LOW) is the reliable part of that
  measurement, and the percentage is good to a point or two. Everything works
  offline &mdash; there is nothing to load from the network.</p>
</body></html>"""
    os.makedirs(SITE, exist_ok=True)
    path = os.path.join(SITE, 'index.html')
    open(path, 'w', encoding='utf-8').write(doc)
    print(f"index.html  ({os.path.getsize(path)/1024:.0f} KB)")


if __name__ == '__main__':
    want = sys.argv[1:] or list(SUBJECTS) + ['index']
    stats = {}
    for k in want:
        if k in SUBJECTS:
            stats[k] = build_deck(k)
    if 'index' in want or not sys.argv[1:]:
        for k in SUBJECTS:
            if k not in stats:
                stats[k] = build_deck(k)
        build_index(stats, pyq_stats())
