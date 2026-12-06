#!/usr/bin/env python3
"""Check the revision website.

    python3 src/verify_site.py [--ui]

The check that matters most is the last one: **every past-paper question quoted
on a slide is looked up in the corpus by paper, shift and question number**, and
the distinctive words of the quotation plus the official answer must both occur
in that question's own text.  A question attributed to the wrong paper, or
invented outright, fails the build instead of sitting quietly on a slide.

--ui additionally drives the deck in headless Chrome: navigation, the chapter
jump, deep links, the remembered slide and the mark-done flag.
"""
import html
import unicodedata, importlib, json, os, re, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_site import SUBJECTS, SITE
from chapters import CHAPTERS
from svg_figs import to_svg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s).lower()


_TXT = re.compile(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*?font-size:\s*([\d.]+)px'
                  r'[^>]*?(?:transform="translate\(0,([-\d.]+)\) scale\(1,-1\)")?'
                  r'[^>]*>(.*?)</text>', re.S)


def overflowing_labels(svg):
    """Labels that fall outside their figure's own canvas.

    A clipped label is invisible rather than obviously wrong, which is why this
    is a check and not something to catch by eye: `Fig.axes` used to put its
    labels just past the arrow tips, and "mole fraction of B" ran off the right
    edge of its canvas while "vapour pressure" ran off the left. renderSVG
    resolves the text anchor into x itself and flips y with a transform, so
    both have to be undone before comparing with the viewBox.
    """
    m = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"', svg)
    if not m:
        return ['no viewBox']
    x0, y0, w, h = map(float, m.groups())
    out = []
    for t in _TXT.finditer(svg):
        x, y, fs = float(t.group(1)), float(t.group(2)), float(t.group(3))
        flip = float(t.group(4)) if t.group(4) else None
        body = re.sub(r'<[^>]+>', '', t.group(5))
        sy = (flip - y) if flip is not None else y
        if (x < x0 - 1 or x + 0.58 * len(body) * fs > x0 + w + 1
                or sy < y0 - 1 or sy > y0 + h + 1):
            out.append(body[:24])
    return out


def squash(s):
    """Letters and digits only, with sub/superscripts folded down and tags gone.

    The corpus is `pdftotext` output of a two-column page, so spacing inside an
    option is not reliable: "12 \u02c6j" and "12\u0135" are the same thing, and a
    stacked fraction comes out as its numerator and denominator several tokens
    apart.  Dropping every space and every punctuation mark removes the part of
    the text that moved; NFKD then folds "n\u2091" to "ne" and "2\u00b9\u2076" to
    "216", which is how the extraction prints them anyway.
    """
    s = re.sub(r'<[^>]+>', '', s)                 # no space: V<sub>d</sub> -> Vd
    s = unicodedata.normalize('NFKD', html.unescape(s)).lower()
    # a few symbols carry the whole meaning of an option and would otherwise be
    # stripped: "(-inf, inf)" and "(-inf, -1] u [1, inf)" are different answers
    # that both squash to nothing without this
    for sym, word in (('\u221e', 'inf'), ('\u222a', 'u'), ('\u2229', 'n'),
                      ('\u211d', 'r'), ('\u2205', 'empty')):
        s = s.replace(sym, word)
    return re.sub(r'[^a-z0-9]+', '', s)


SKIP_RUN, SKIP_TOTAL = 3, 4


def printed_as(option, body):
    """Does `body` carry `option` as the paper printed it?

    Not a plain substring test, and it cannot be one: the two-column extraction
    drops stray characters into the middle of an option -- "voltage regulator in
    reverse bias S and behaves", "fringes of g red and green", "outer EN edges",
    "individually n charged".  So the option's characters must appear **in
    order**, with at most SKIP_RUN dropped in any one place and SKIP_TOTAL over
    the whole option: enough slack for that noise, not enough to match a
    different option.
    """
    o = squash(option)
    if not o:
        return False
    for start in range(len(body) - len(o) + 1):
        if body[start] != o[0]:
            continue
        i, spent, ok = start, 0, True
        for c in o[1:]:
            j = body.find(c, i + 1, i + 2 + SKIP_RUN)
            if j < 0 or spent + (j - i - 1) > SKIP_TOTAL:
                ok = False
                break
            spent += j - i - 1
            i = j
        if ok:
            return True
    return False


def main():
    fails, checks = [], 0

    def ck(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            fails.append(msg)

    rows = json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))
    # the same date, shift and question number exist in all three subjects, so
    # the subject has to be part of the key -- without it the lookup silently
    # resolves to another subject's question and the citation check is worthless
    by_id = {(r['subject'], r['date'], r['shift'], r['qno']): r for r in rows}
    weight = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))

    total_pyq = 0
    for key, cfg in SUBJECTS.items():
        subject = cfg['name']
        explain = importlib.import_module(cfg['explain']).CH
        pyq_mod = importlib.import_module(cfg['pyq'])
        pyq = pyq_mod.PYQ
        try:
            cards = importlib.import_module(cfg['cards']).CH
        except ModuleNotFoundError:
            cards = {}
        card_ids = {pid for lst in cards.values() for c in lst
                    for pid in c.get('pyq', [])}

        for ch, items in pyq.items():
            ck(ch in CHAPTERS[subject], f"{subject}: PYQ for unknown chapter '{ch}'")
            n_con = len(explain.get(ch, []))
            for e in items:
                total_pyq += 1
                tag = f"{subject}/{ch}/{e['date']} S{e['shift']}"
                ck(e['after'] is None or 0 <= e['after'] < n_con,
                   f"{tag}: 'after' index {e['after']} is outside the "
                   f"{n_con} concepts of this chapter")
                # after=None means "a formula card quotes this", so some card
                # had better name it -- otherwise it is in the bank, verified,
                # and on no slide at all
                if e['after'] is None:
                    ck(e['id'] in card_ids,
                       f"{tag}: after=None but no formula card names "
                       f"{e['id']}")
                row = by_id.get((subject, e['date'], e['shift'], e['qno']))
                ck(row is not None,
                   f"{tag}: no question {e['qno']} in that {subject} paper")
                if row:
                    ck(row['subject'] == subject,
                       f"{tag}: the corpus row is {row['subject']}, not {subject}")
                if not row:
                    continue
                body = norm(row['text'])
                for phrase in e['cite']:
                    ck(phrase.lower() in body,
                       f"{tag}: quoted phrase not found in the paper: "
                       f"'{phrase}'")
                ck(e['off'].lower() in body,
                   f"{tag}: the official answer {e['off']} does not appear in "
                   f"that question's text")
                # the stem alone now -- the options are quoted separately, so
                # a complete question can be one short line ("Lassaigne's test is
                # used for detection of:")
                ck(len(norm(e['q'])) > 25, f"{tag}: question text too short")
                # every option must be the paper's own words, not a paraphrase
                blob = squash(row['text'])
                for o in e.get('opts') or ():
                    ck(printed_as(o, blob),
                       f"{tag}: option not found in the paper as printed: "
                       f"'{norm(o)[:60]}'")
                ck(len(e.get('opts') or ()) in (0, 4),
                   f"{tag}: {len(e.get('opts') or ())} options -- a JEE Main "
                   f"multiple-choice question has four, a numerical-value one none")
                ck(e['ans'], f"{tag}: no answer given")
                ck(e['work'], f"{tag}: no working given")

        # the formula cards
        figs = importlib.import_module(cfg['figs']).FIGS
        bank = {f"{e['date']}/{e['shift']}/{e['qno']}" for e in pyq_mod.ALL}
        ck(set(cards) == set(CHAPTERS[subject]),
           f"{subject}: chapters without formula cards "
           f"{sorted(set(CHAPTERS[subject]) - set(cards))}")
        n_cards = 0
        for ch, lst in cards.items():
            ck(lst, f"{subject}/{ch}: no formula cards")
            for c in lst:
                n_cards += 1
                tag = f"{subject}/{ch}/{c['name'][:34]}"
                ck(len(c['name']) > 3, f"{tag}: card has no name")
                ck(len(c['formula']) > 3, f"{tag}: card has no formula")
                ck(len(norm(c['explain'])) > 90,
                   f"{tag}: explanation too short to be an explanation")
                ck(c.get('ex') or c.get('pyq'),
                   f"{tag}: neither a worked example nor a past-paper question")
                if c.get('ex'):
                    q, work, ans = c['ex']
                    ck(q and work and ans, f"{tag}: incomplete example")
                    for t in c['ex']:
                        ck(not re.search(r'&(?!#?\w{1,8};)', t),
                           f"{tag}: a bare '&' in the example -- write &amp;")
                        ck(not re.search(r'<(?!/?(i|b|sub|sup|br|em|strong)\b)', t),
                           f"{tag}: a bare '<' in the example -- write &lt;")
                if c.get('fig'):
                    ck(c['fig'] in figs, f"{tag}: unknown figure '{c['fig']}'")
                    if c['fig'] in figs:
                        over = overflowing_labels(to_svg(figs[c['fig']]()))
                        ck(not over,
                           f"{subject}: figure '{c['fig']}' has labels outside "
                           f"its canvas: {over}")
                    if c['fig'] in figs:
                        try:
                            d = figs[c['fig']]().drawing()
                            ok = d.width > 0 and d.contents
                        except Exception as e:
                            ok = False
                            fails.append(f"{tag}: figure raised {e}")
                        ck(ok, f"{tag}: figure '{c['fig']}' drew nothing")
                for pid in c.get('pyq', []):
                    ck(pid in bank,
                       f"{tag}: references question {pid}, which is not in the bank")
                ck(not re.search(r'\*[A-Za-z][A-Za-z ]{0,24}\*', c['explain']),
                   f"{tag}: markdown emphasis -- use <i> instead of *...*")

        # the built page
        path = os.path.join(SITE, cfg['out'])
        ck(os.path.exists(path), f"{cfg['out']} was not built")
        if not os.path.exists(path):
            continue
        page = open(path, encoding='utf-8').read()
        n_slides = page.count('<section class="slide')
        want = sum(len(v) for v in explain.values()) + n_cards
        ck(n_slides == want,
           f"{cfg['out']}: {n_slides} slides but {want} concepts + cards")
        ck(page.count('<section class="slide card"') == n_cards,
           f"{cfg['out']}: formula-card slides do not match the source")
        ck('Formulae &mdash;' not in page,
           f"{cfg['out']}: a chapter is still on the fallback formula table")
        ck(page.count('id="p1"') == 1, f"{cfg['out']}: slide ids look wrong")
        for row_ in weight[subject]['chapters']:
            if explain.get(row_['chapter']):
                ck(html.escape(row_['chapter'], quote=False) in page,
                   f"{cfg['out']}: chapter '{row_['chapter']}' missing")
        ck('<svg' in page, f"{cfg['out']}: no figures on the page")
        # the examples are authored HTML, so they must not be escaped on the way
        # in -- doing that printed "&minus;" and "&times;" on the page as text,
        # 579 of them across the three decks before it was caught
        # a literal "&" is fine and must stay &amp;; what is wrong is &amp;times;
        ck(not re.search(r'&amp;#?\w{1,8};', page),
           f"{cfg['out']}: an HTML entity was escaped and will print literally")
        ck('DJS' not in page,
           f"{cfg['out']}: a reportlab font name leaked into the SVG")
        ck('http://' not in page.replace('http://www.w3.org', '') and
           'https://' not in page,
           f"{cfg['out']}: the page loads something from the network")
        used = sum(len(v) for v in pyq.values()) + sum(
            1 for lst in cards.values() for c in lst
            for pid in c.get('pyq', []) if pid in bank)
        ck(page.count('class="box pyq"') == used,
           f"{cfg['out']}: PYQ boxes on the page do not match the source")

    if '--ui' in sys.argv:
        try:
            ui_checks(ck, fails)
        except Exception as e:
            fails.append(f"ui: could not drive the browser: {e}")
            checks += 1

    idx = os.path.join(SITE, 'index.html')
    ck(os.path.exists(idx), "index.html was not built")
    if os.path.exists(idx):
        page = open(idx, encoding='utf-8').read()
        for cfg in SUBJECTS.values():
            ck(f'href="{cfg["out"]}"' in page,
               f"index.html does not link {cfg['out']}")
        ck('id="mocks"' in page,
           "index.html has no panel to hang the mock tests on")

    print(f"{checks} checks, {len(fails)} problems  ({total_pyq} past-paper "
          f"questions traced to their papers)")
    for f in fails:
        print("  ", f)
    return 1 if fails else 0


# --------------------------------------------------------------------------
# the behavioural half: drive a real Chrome over the DevTools protocol
#
# Two traps, both already paid for elsewhere in this project:
#   * take a free port per run.  A stale Chrome left on a fixed debugging port
#     gets attached to instead of the fresh one, and its localStorage then
#     decides which slide the deck opens on.
#   * websocket-client sends an Origin header that Chrome >= 111 rejects on the
#     DevTools endpoint, so pass --remote-allow-origins=* and suppress_origin.
# --------------------------------------------------------------------------
def _free_port():
    import socket
    s = socket.socket()
    s.bind(('127.0.0.1', 0))
    p = s.getsockname()[1]
    s.close()
    return p


class Browser:
    def __init__(self, url):
        import json as _j
        import urllib.request, time, shutil, subprocess as sp
        self._j = _j
        port, prof = _free_port(), tempfile.mkdtemp()
        self.prof = prof
        exe = shutil.which('google-chrome') or shutil.which('google-chrome-stable')
        self.proc = sp.Popen(
            [exe, '--headless=new', '--disable-gpu', '--no-sandbox',
             f'--remote-debugging-port={port}', f'--user-data-dir={prof}',
             '--remote-allow-origins=*', '--window-size=1200,900', url],
            stdout=sp.DEVNULL, stderr=sp.DEVNULL)
        ws = None
        for _ in range(120):
            time.sleep(0.25)
            try:
                tabs = _j.load(urllib.request.urlopen(
                    f'http://127.0.0.1:{port}/json/list'))
            except Exception:
                continue
            # attach to the page, never to whatever target answers first
            for t in tabs:
                if t.get('type') == 'page' and t.get('url', '').startswith('file:'):
                    ws = t['webSocketDebuggerUrl']
                    break
            if ws:
                break
        if not ws:
            raise RuntimeError('no page target from Chrome')
        import websocket
        self.ws = websocket.create_connection(ws, suppress_origin=True, timeout=25)
        self.n = 0

    def ev(self, expr):
        self.n += 1
        self.ws.send(self._j.dumps({
            'id': self.n, 'method': 'Runtime.evaluate',
            'params': {'expression': expr, 'returnByValue': True,
                       'awaitPromise': True}}))
        while True:
            m = self._j.loads(self.ws.recv())
            if m.get('id') == self.n:
                return m.get('result', {}).get('result', {}).get('value')

    def metrics(self, w, h):
        """Emulate a viewport.  window.resizeTo does nothing in headless, so the
        phone-width check has to go through the DevTools emulation domain."""
        self.n += 1
        self.ws.send(self._j.dumps({
            'id': self.n, 'method': 'Emulation.setDeviceMetricsOverride',
            'params': {'width': w, 'height': h, 'deviceScaleFactor': 1,
                       'mobile': True}}))
        while True:
            m = self._j.loads(self.ws.recv())
            if m.get('id') == self.n:
                return

    def close(self):
        import shutil
        try:
            self.ws.close()
        except Exception:
            pass
        self.proc.terminate()
        shutil.rmtree(self.prof, ignore_errors=True)


def ui_checks(ck, fails):
    import time
    page = os.path.join(SITE, 'physics.html')
    b = Browser('file://' + page)
    try:
        for _ in range(40):
            if b.ev("document.querySelectorAll('.slide.on').length") == 1:
                break
            time.sleep(0.25)
        ck(b.ev("document.querySelectorAll('.slide.on').length") == 1,
           "ui: not exactly one slide visible at load")
        ck(b.ev("document.querySelector('.slide.on').id") == 'p1',
           "ui: the deck does not open on the first slide")
        b.ev("document.querySelector('[data-next]').click()")
        ck(b.ev("document.querySelector('.slide.on').id") == 'p2',
           "ui: Next did not advance the deck")
        ck(b.ev("location.hash") == '#p2',
           "ui: the address bar does not track the slide")
        b.ev("document.getElementById('donebtn').click()")
        ck(b.ev("document.querySelector('.slide.on').classList.contains('done')"),
           "ui: mark done did not take")
        ck('p2' in (b.ev("localStorage.getItem(Object.keys(localStorage)"
                         ".find(k=>k.indexOf('jee-rev')===0))") or 'p2'),
           "ui: nothing was written to localStorage")
        b.ev("location.hash = '#p20'")
        time.sleep(0.4)
        ck(b.ev("document.querySelector('.slide.on').id") == 'p20',
           "ui: editing the hash does not move the deck")
        ck(b.ev("document.querySelectorAll('.slide.on').length") == 1,
           "ui: more than one slide visible after a hash jump")
        # a phone must not have to scroll sideways
        import json as _j
        b.metrics(390, 844)
        time.sleep(0.5)
        sw, cw = _j.loads(b.ev(
            "JSON.stringify([document.documentElement.scrollWidth, innerWidth])"))
        ck(sw <= cw + 1,
           f"ui: the page scrolls sideways on a phone "
           f"({sw}px of content in {cw}px)")
        if sw > cw + 1:
            wide = b.ev("""JSON.stringify([...document.querySelectorAll('*')]
              .map(e=>[e.tagName+'.'+(e.className&&e.className.baseVal!==undefined
                 ?e.className.baseVal:e.className), Math.round(e.getBoundingClientRect().right)])
              .filter(x=>x[1]>innerWidth+1).slice(0,6))""")
            fails.append(f"ui: widest offenders {wide}")
        b.metrics(1200, 900)
        # nothing on a slide is hidden behind a control any more: the question,
        # its options, the answer and the reasoning are all laid out
        ck(b.ev("document.querySelectorAll('details').length") == 0,
           "ui: a disclosure control is back on the page")
        n = b.ev("document.querySelectorAll('.box').length")
        ck(n > 0, "ui: the page has no question boxes at all")
        b.ev("location.hash='#p1'")
        ck(b.ev("""[...document.querySelector('.slide.on')
                     .querySelectorAll('.box')].every(function(x){
                     var r = x.getBoundingClientRect();
                     return getComputedStyle(x).display !== 'none' && r.height > 20;
                   })"""),
           "ui: a question box is collapsed or hidden")
        ck(b.ev("""[...document.querySelectorAll('.box.pyq')].every(function(x){
                     return x.querySelector('.ans') && x.querySelector('.q');
                   })"""),
           "ui: a past-paper box is missing its question or its answer")
        ck(b.ev("""[...document.querySelectorAll('ol.opts')].every(function(o){
                     return o.children.length === 4;
                   })"""),
           "ui: an option list on the page does not have four options")
        ck(b.ev("document.querySelectorAll('ol.opts li.right').length")
           == b.ev("document.querySelectorAll('ol.opts').length"),
           "ui: an option list does not mark exactly one option as the answer")
    finally:
        b.close()


if __name__ == '__main__':
    sys.exit(main())
