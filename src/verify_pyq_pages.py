#!/usr/bin/env python3
"""Check the three past-paper solution pages.

    python3 src/verify_pyq_pages.py          structure and content
    python3 src/verify_pyq_pages.py --ui     and drive a real Chrome over CDP

What matters on these pages is not that they are large but that **every claim
they make is true**: that each entry is really in the paper it cites, that the
chapters run in NCERT order, that the counts on the page and on the index agree
with what is actually rendered, and that an entry whose solution is missing says
so rather than showing an empty box.

Most entries are now shown as a **crop of the printed page** rather than as
extracted text, which moves where the risk is.  The old risk was a stem that had
lost its symbols; the new one is a crop of the *wrong* question.  So every image
is opened, and a sample is checked against the paper by pulling the words that
fall inside the crop's own rectangle and requiring them to be the words of the
question the entry cites.  That is the check that would catch an off-by-one in
the section numbering, which is the one way the mapping can go wrong.
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ncert_order
from build_pyq_pages import CLEAN, FLOOR, SUBJECTS, entries, qimages
from chapters import CHAPTERS
from qa_split import quality, split, tidy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
SAMPLE = 12             # papers re-cut from scratch to check what the crops hold


def _sq(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def crops_hold_the_right_question(ck, corpus, n=SAMPLE):
    """Re-cut a sample of papers and read the words inside each crop.

    The crop is independently re-derived here rather than read back from
    `corpus/qimages.json`, so a bug in the mapping cannot confirm itself.

    What is compared is the crop's **opening** -- the question number and the
    first words of the stem -- against the whole of the question the entry
    cites.  Not the whole crop: the extracted text of a two-column paper
    regularly has a neighbour's options spliced into the middle of it, which is
    the defect these images exist to route around, and comparing against it in
    full would fail on the corpus's fault rather than the crop's.  The opening
    is the part both get right, and it is also the part that an off-by-one in
    the section numbering would get wrong.
    """
    import random
    from build_qimages import matched
    from extract import _pages

    fl = json.load(open(os.path.join(ROOT, 'corpus', 'filelist.json')))
    pool = [r for r in fl['text'] if 2022 <= int(r.split('/')[0]) <= 2026]
    random.Random(11).shuffle(pool)
    tot = agree = 0
    for rel in pool[:n]:
        year, subject, base = rel.split('/')
        date, shift = base[:10], int(base[17])
        full = os.path.join(ROOT, rel)
        pages = list(_pages(full))
        have = {int(k[3]) for k in corpus
                if k[0] == subject and k[1] == date and k[2] == shift}
        for r, q in matched(full, have):
            row = corpus[(subject, date, shift, str(q))]
            pno, x0, y0, x1, y1, _ = r
            ws = sorted((w for w in pages[pno - 1][1]
                         if x0 <= (w[0] + w[2]) / 2 <= x1
                         and y0 <= (w[1] + w[3]) / 2 <= y1),
                        key=lambda w: (round(w[1] / 4), w[0]))
            head = _sq(' '.join(w[4] for w in ws))[:70]
            body = _sq(row['text'])
            if len(head) < 30 or len(body) < 40:
                continue
            tot += 1
            if any(head[i:i + 12] in body for i in range(len(head) - 12)):
                agree += 1
    # Not 100%: a stem whose first line is a stacked fraction reads out of
    # order here (the numerators sort above the words), and some corpus
    # questions are themselves spliced.  Both make the *check* fail, not the
    # crop -- every one looked at by hand was the right question.  A real
    # mis-mapping would put this far below 90.
    ck(tot > 100, f"crop check: only {tot} crops sampled, too few to mean much")
    ck(agree >= 0.90 * tot,
       f"crop check: only {agree} of {tot} crops open with the words of the "
       f"question they are filed under ({agree/max(tot,1)*100:.1f}%)")
    return tot, agree


def main():
    fails, checks = [], 0

    def ck(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            fails.append(msg)

    corpus = {(r['subject'], r['date'], int(r['shift']), str(r['qno'])): r
              for r in json.load(open(os.path.join(ROOT, 'corpus',
                                                   'classified.json')))}

    sampled = crops_hold_the_right_question(ck, corpus)

    # the NCERT order must cover exactly the chapters the project knows about
    for p in ncert_order.check():
        ck(False, p)
    checks += 1

    total = 0
    for key, cfg in SUBJECTS.items():
        subject, tag = cfg['name'], cfg['out']
        es = entries(subject)
        total += len(es)

        ck(es, f"{tag}: no entries at all")
        shots = [e for e in es if e['img']]
        text_only = [e for e in es if not e['img']]
        for e in es[:400] + es[-200:]:          # a sample at each end
            t = f"{tag}/{e['src']}"
            row = corpus.get((subject, e['date'], int(e['shift']),
                              str(e['qno'])))
            ck(row is not None, f"{t}: cites a question not in the corpus")
            if e['img']:
                # The crop is the entry, so the file has to be there and has to
                # have something in it.  What it *shows* is checked below.
                f = os.path.join(SITE, e['img'])
                ck(os.path.exists(f), f"{t}: image {e['img']} is missing")
                ck(os.path.exists(f) and os.path.getsize(f) > 1500,
                   f"{t}: image {e['img']} is empty or near-empty")
                continue
            if row:
                # The stem must be the paper's own words.  Compare on letters
                # and digits only: the splitter removes the publisher's running
                # headers from the middle of a stem, so the two differ in
                # spacing and punctuation even when every word is the paper's.
                body = re.sub(r'[^a-z0-9]+', '', tidy(row['text']).lower())
                head = re.sub(r'[^a-z0-9]+', '', e['stem'].lower())[:40]
                ck(head and head in body,
                   f"{t}: the stem is not a run of that paper's text")
            ck(e['q'] >= FLOOR, f"{t}: shown despite scoring {e['q']}")
            ck(e['stem'], f"{t}: empty stem")
            ck(not e['opts'] or len(e['opts']) == 4,
               f"{t}: {len(e['opts'])} options, want 4 or none")

        path = os.path.join(SITE, cfg['out'])
        ck(os.path.exists(path), f"{tag}: not built")
        if not os.path.exists(path):
            continue
        page = open(path, encoding='utf-8').read()

        ck(page.count('<article class="qa') == len(es),
           f"{tag}: the page renders a different number of entries than the "
           f"builder produced")
        ck('http://' not in page.replace('http://www.w3.org', '')
           and 'https://' not in page,
           f"{tag}: the page loads something from the network")
        ck(not re.search(r'&amp;#?\w{1,8};', page),
           f"{tag}: an HTML entity was escaped and will print literally")

        # chapters must appear in NCERT order, and only real chapters
        heads = re.findall(r'<section class="ch" id="[^"]*"><h2>(.*?)</h2>', page)
        ck(heads, f"{tag}: no chapter headings")
        ranks = [ncert_order.rank(subject, html.unescape(h)) for h in heads]
        ck(ranks == sorted(ranks),
           f"{tag}: chapters are not in NCERT order")
        for h in heads:
            ck(html.unescape(h) in CHAPTERS[subject]
               or html.unescape(h) == 'Unplaced',
               f"{tag}: unknown chapter heading {h!r}")

        # an entry with no solution must say so, not show an empty box
        ck(page.count('<div class="sol">') + page.count('<div class="sol none">')
           == page.count('<div class="sol'),
           f"{tag}: a solution box is neither filled nor marked empty")
        ck('No solution text' in page or
           all(e['solution'] for e in text_only),
           f"{tag}: entries without a solution are not labelled")

        # every image on the page resolves, and the page shows one per crop
        srcs = re.findall(r'<img class="shot" loading="lazy" src="([^"]+)"', page)
        ck(len(srcs) == len(shots),
           f"{tag}: {len(srcs)} crops rendered, {len(shots)} expected")
        gone = [u for u in srcs if not os.path.exists(os.path.join(SITE, u))]
        ck(not gone, f"{tag}: {len(gone)} crops point at a file that is not "
                     f"there, first {gone[:1]}")
        ck(len(set(srcs)) == len(srcs),
           f"{tag}: the same crop is shown for two different questions")
        # a text-only entry shows the extracted stem; a crop never does, or the
        # damaged copy is back on the page beside the good one
        ck(page.count('<p class="stem">') == len(text_only),
           f"{tag}: {page.count(chr(60) + 'p class=' + chr(34) + 'stem' + chr(34) + chr(62))} "
           f"text stems rendered, {len(text_only)} expected")

        # the page must say plainly that these are the papers' solutions
        ck('as the paper printed it' in page,
           f"{tag}: the page does not say the entries are crops of the paper")
        ck('not applied' in page,
           f"{tag}: the page does not say the later-chapter rule is unapplied")

    # the index must link all three and quote numbers the pages really show
    idx = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    for key, cfg in SUBJECTS.items():
        ck(f'href="{cfg["out"]}"' in idx, f"index.html: {cfg['out']} not linked")
        page = open(os.path.join(SITE, cfg['out']), encoding='utf-8').read()
        n = page.count('<article class="qa')
        ck(f'<b>{n}</b> questions' in idx,
           f"index.html: does not quote {cfg['out']}'s real count of {n}")
        m = page.count('<img class="shot"')
        ck(f'<b>{m}</b> of them shown as the printed page' in idx,
           f"index.html: does not quote {cfg['out']}'s real crop count of {m}")

    if '--ui' in sys.argv:
        from verify_site import Browser
        for key, cfg in SUBJECTS.items():
            b = Browser('file://' + os.path.join(SITE, cfg['out']))
            try:
                b.metrics(1280, 900)
                t = f"ui/{cfg['out']}"
                ck(b.ev("document.querySelectorAll('article.qa').length") > 100,
                   f"{t}: the page rendered almost nothing")
                ck(b.ev("document.querySelectorAll('section.ch').length") > 5,
                   f"{t}: too few chapter sections rendered")
                # the chapter nav must actually reach its sections
                ck(b.ev("""[...document.querySelectorAll('.chnav a')].every(
                     a => document.getElementById(a.hash.slice(1)) !== null)"""),
                   f"{t}: a chapter link points at no section")
                b.metrics(390, 844)
                sw, cw = json.loads(b.ev(
                    "JSON.stringify([document.documentElement.scrollWidth,"
                    " innerWidth])"))
                ck(sw <= cw + 1,
                   f"{t}: scrolls sideways on a phone ({sw}px in {cw}px)")
            finally:
                b.close()

    print(f"{checks} checks, {len(fails)} problems  "
          f"({total} questions over {len(SUBJECTS)} pages; "
          f"{sampled[1]}/{sampled[0]} sampled crops verified against the paper)")
    for f in fails:
        print('  ', f)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
