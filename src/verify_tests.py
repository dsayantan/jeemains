#!/usr/bin/env python3
"""Check the mock test papers.

    python3 src/verify_tests.py          static checks
    python3 src/verify_tests.py --ui     and drive a real Chrome over CDP

The static half checks the papers; the behavioural half checks that the page
actually implements the exam it describes -- the gate, the clock, an answer
being changeable with nothing marked, the blank-submit warning, and a
full-marks run coming back as 300 with every solution rendered.

**`confirm()` blocks the renderer**, so a plain `Runtime.evaluate` on a click
that raises one never returns.  Every such click here is fired without waiting
for its reply; the dialog is then caught on `Page.javascriptDialogOpening` and
answered with `Page.handleJavaScriptDialog`.  This is the same trap recorded
for the Physics proofs MCQ upstream.
"""
import importlib, json, math, os, re, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_tests import PAPERS, build
from chapters import CHAPTERS
from paper_lib import MINUTES, PER_SUBJECT_A, PER_SUBJECT_B, SUBJECTS, TOTAL, paper
import percentile
from paper_pyq import DROPPED
from verify_site import norm as cnorm, printed_as, squash

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')


def load(cfg):
    from build_tests import questions
    return questions(cfg)


def main():
    fails, checks = [], 0

    def ck(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            fails.append(msg)

    # ---- the percentile curve ------------------------------------------
    last_p, last_m = None, None
    for m, p, r in percentile.TABLE:
        ck(0 <= p <= 100, f"percentile: {p} out of range at {m} marks")
        if last_p is not None:
            ck(p < last_p and m < last_m,
               f"percentile: the table is not strictly decreasing at {m} marks")
        last_p, last_m = p, m
    prev = -1
    for mk in range(0, 301, 5):
        p = percentile.estimate(mk)[0]
        ck(p >= prev, f"percentile: not monotonic in marks at {mk}")
        prev = p
    ck(percentile.estimate(300)[0] == 100.0, "percentile: 300 marks is not 100")
    ck(percentile.estimate(0)[0] == 0.0, "percentile: 0 marks is not 0")

    # the corpus, keyed as the deck verifier keys it -- the same date, shift
    # and question number exist in all three subjects
    _rows = json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))
    CORPUS = {(r['subject'], r['date'], int(r['shift']), str(r['qno'])): r
              for r in _rows}

    all_q = {}
    for key, cfg in sorted(PAPERS.items()):
        try:
            qs = load(cfg)
        except ModuleNotFoundError:
            if '--partial' in sys.argv:
                continue
            raise
        all_q[key] = qs
        tag = cfg['name']

        ck(len(qs) == (PER_SUBJECT_A + PER_SUBJECT_B) * 3,
           f"{tag}: {len(qs)} questions, want 75")

        # the paper must run Physics, Chemistry, Mathematics, Section A then B
        order = [(q['sub'], q['kind']) for q in qs]
        want = [(s, k) for s in SUBJECTS
                for k in ['mcq'] * PER_SUBJECT_A + ['num'] * PER_SUBJECT_B]
        ck(order == want, f"{tag}: the questions are not in exam order")

        seen_q, seen_ch = set(), {}
        nchk = 0
        for i, q in enumerate(qs, 1):
            t = f"{tag}/Q{i}/{q['ch'][:26]}"
            ck(q['ch'] in CHAPTERS[q['sub']], f"{t}: chapter not in the syllabus list")
            # a quoted question is as long as its paper made it: real papers
            # do set stems as short as "Self-inductance depends on:"
            floor = 30 if cfg['kind'] == 'authored' else 20
            ck(len(re.sub(r'<[^>]+>', '', q['q'])) > floor,
               f"{t}: question text too short")
            ck(len(re.sub(r'<[^>]+>', '', q['sol'])) > 60, f"{t}: solution too short")
            # the same question must not appear twice in one paper
            # the WHOLE stem, not its first 90 characters -- every
            # assertion-and-reason question opens with the same sentence and a
            # prefix key marks them all as duplicates of each other
            kq = re.sub(r'\W+', '', re.sub(r'<[^>]+>', '', q['q'])).lower()
            ck(kq not in seen_q, f"{t}: duplicate question")
            seen_q.add(kq)
            seen_ch.setdefault(q['sub'], {})
            seen_ch[q['sub']][q['ch']] = seen_ch[q['sub']].get(q['ch'], 0) + 1

            if q['kind'] == 'mcq':
                ck(len(q['opts']) == 4, f"{t}: not four options")
                # keep the punctuation: "[-2, 2]" and "(-2, 2)" are different
                # intervals and collapse together if only \w is kept
                flat = [re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', o)).lower()
                        for o in q['opts']]
                ck(len(set(flat)) == 4, f"{t}: two options are the same")
                ck(1 <= q['ans'] <= 4, f"{t}: answer out of range")
                # an explanation must never name an option by letter -- nothing
                # here is rotated, but the habit protects a later change
                ck(not re.search(r'\boption\s*\(?[A-D]\)?\b', q['sol']),
                   f"{t}: the solution names an option by letter")
            else:
                ck(q['opts'] == [], f"{t}: a numerical question has options")
                ck(isinstance(q['ans'], (int, float)),
                   f"{t}: numerical answer is not a number")

            if q.get('chk'):
                nchk += 1
                try:
                    got = q['chk']()
                except Exception as e:                       # pragma: no cover
                    fails.append(f"{t}: chk raised {e}")
                    checks += 1
                    continue
                tol = max(q['tol'], 1e-6 * max(1.0, abs(q['ans'])))
                ck(abs(got - q['ans']) <= tol,
                   f"{t}: recomputed {got}, the paper says {q['ans']}")

        if cfg['kind'] == 'authored':
            # at least half of a written paper must be independently
            # recomputed -- hand-checking paper 1 found three wrong keys in 75
            ck(nchk >= len(qs) // 2,
               f"{tag}: only {nchk} of {len(qs)} questions carry a recompute")
        else:
            # a PYQ paper's answers are the papers' own, so there is nothing to
            # recompute; what must hold is that every citation checks out
            for i, q in enumerate(qs, 1):
                t = f"{tag}/Q{i}"
                ck(q.get('src'), f"{t}: a question with no citation")
                if q['date'] is None:
                    # an Exemplar fallback: there is no paper to check it
                    # against, so what must hold is that it says so
                    ck('NCERT Exemplar' in q['src'],
                       f"{t}: no paper date and no Exemplar citation either")
                    continue
                row = CORPUS.get((q['sub'], q['date'], int(q['shift']),
                                  str(q['qno'])))
                ck(row is not None,
                   f"{t}: no question {q['qno']} in that {q['sub']} paper "
                   f"({q['date']} S{q['shift']})")
                if not row:
                    continue
                body = cnorm(row['text'])
                for phrase in q['cite']:
                    ck(phrase.lower() in body,
                       f"{t}: quoted phrase not in the paper: '{phrase}'")
                ck(str(q['off']).lower() in body,
                   f"{t}: the official answer {q['off']} is not in that "
                   f"question's text")
                for o in q['opts']:
                    ck(printed_as(o, squash(row['text'])),
                       f"{t}: option not in the paper as printed: "
                       f"'{cnorm(o)[:52]}'")
            ck(all(q['ch'] not in DROPPED for q in qs),
               f"{tag}: carries a chapter NTA dropped in 2024")
            nex = sum(1 for q in qs if q['date'] is None)
            ck(nex <= len(qs) // 8,
               f"{tag}: {nex} of {len(qs)} questions come from the Exemplar "
               f"rather than a past paper")

        # the blueprint: no chapter may dominate, and the heavy ones must appear
        for sub, chs in seen_ch.items():
            # A written paper is held to three; a PYQ paper is allowed four,
            # because Section B has no slack -- Mathematics has exactly 15
            # quotable numerical questions for its 15 slots, so their chapters
            # are forced whatever the weightage says.
            lim = 3 if cfg['kind'] == 'authored' else 4
            ck(max(chs.values()) <= lim,
               f"{tag}/{sub}: {max(chs, key=chs.get)} has "
               f"{max(chs.values())} questions, more than {lim}")
            ck(len(chs) >= 12,
               f"{tag}/{sub}: only {len(chs)} chapters covered, want 12 or more")

    # no question may be shared between two papers
    for a in sorted(all_q):
        for b in sorted(all_q):
            if a >= b:
                continue
            ka = {re.sub(r'\W+', '', re.sub(r'<[^>]+>', '', q['q'])).lower()
                  for q in all_q[a]}
            kb = {re.sub(r'\W+', '', re.sub(r'<[^>]+>', '', q['q'])).lower()
                  for q in all_q[b]}
            ck(not (ka & kb),
               f"papers {a} and {b} share {len(ka & kb)} question(s)")

    # ---- the built pages ------------------------------------------------
    for key, cfg in sorted(PAPERS.items()):
        if key not in all_q:
            continue
        path = os.path.join(SITE, cfg['out'])
        ck(os.path.exists(path), f"{cfg['out']}: not built")
        if not os.path.exists(path):
            continue
        page = open(path, encoding='utf-8').read()
        ck('http://' not in page.replace('http://www.w3.org', '')
           and 'https://' not in page,
           f"{cfg['out']}: the page loads something from the network")
        ck(not re.search(r'&amp;#?\w{1,8};', page),
           f"{cfg['out']}: an HTML entity was escaped and will print literally")
        ck(f"'{cfg['key']}'" in page, f"{cfg['out']}: wrong localStorage key")
        ck('"chk"' not in page and "'chk'" not in page,
           f"{cfg['out']}: the build-time chk lambdas leaked into the page")
        ck(f'MINUTES = {MINUTES}' in page, f"{cfg['out']}: wrong time allowed")
        # two papers must not share a key, or one attempt overwrites the other
        for o, ocfg in PAPERS.items():
            if o != key:
                ck(f"'{ocfg['key']}'" not in page,
                   f"{cfg['out']}: carries paper {o}'s storage key")

    # ---- the solution PDFs ----------------------------------------------
    import build_test_pdfs
    for key, cfg in sorted(PAPERS.items()):
        if key not in all_q:
            continue
        label = (f"Mock-Test-{cfg['num']}" if cfg['kind'] == 'authored'
                 else f"PYQ-Paper-{cfg['num'] - 3}")
        pdf = os.path.join(build_test_pdfs.OUT,
                           f"JEE-Main-{label}-Questions-and-Solutions.pdf")
        ck(os.path.exists(pdf), f"{label}: the solution PDF is not built")
        if not os.path.exists(pdf):
            continue
        txt = subprocess.run(['pdftotext', '-q', pdf, '-'],
                             stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL).stdout.decode('utf-8', 'replace')
        flat = re.sub(r'\s+', ' ', txt)
        ck('Q75' in flat, f"{label}: the PDF does not reach question 75")
        if cfg['kind'] == 'pyq':
            # every question must carry its exact paper, shift and number
            want = sum(1 for q in all_q[key] if q['date'])
            got = flat.count('JEE Main 20')
            ck(got >= want,
               f"{label}: {got} exact citations in the PDF, want {want}")
            nex = sum(1 for q in all_q[key] if not q['date'])
            ck(flat.count('NCERT Exemplar') >= nex,
               f"{label}: an Exemplar question is not cited as one")
        else:
            ck('WHERE THIS TYPE HAS BEEN ASKED' in flat.upper(),
               f"{label}: the PDF does not say where the type has been asked")
            ck('written for this paper' in flat,
               f"{label}: the PDF does not say the questions are written")

    # the answer keys must NOT be reachable from the landing page
    idx = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    import re as _re
    pdfs = _re.findall(r'href="([^"]+\.pdf)"', idx)
    ck('solutions/' not in idx and all(x.startswith('predict/JEE-Main-2027-Prediction-') for x in pdfs)
       and len(pdfs) == 6,
       "index.html: links a mock-test solution PDF -- those are the answer key and must "
       "not be reachable before the paper is sat (only the six prediction-set PDFs may be linked)")
    for key, cfg in sorted(PAPERS.items()):
        if key in all_q:
            ck(f'href="{cfg["out"]}"' in idx,
               f"index.html: {cfg['name']} is not linked")

    if '--ui' in sys.argv:
        ui_checks(ck, fails)

    print(f"{checks} checks, {len(fails)} problems  "
          f"({sum(len(v) for v in all_q.values())} questions over "
          f"{len(all_q)} papers)")
    for f in fails:
        print('  ', f)
    return 1 if fails else 0


# ---------------------------------------------------------------- browser --
def ui_checks(ck, fails):
    from verify_site import Browser

    class Exam(Browser):
        def enable_dialogs(self):
            self.n += 1
            self.ws.send(self._j.dumps({'id': self.n, 'method': 'Page.enable'}))
            while True:
                m = self._j.loads(self.ws.recv())
                if m.get('id') == self.n:
                    return

        def click_with_dialog(self, expr, accept=True):
            """Click something that raises confirm().  The dialog blocks the
            renderer, so the evaluate reply never arrives until it is answered
            -- read messages until the dialog event and answer that first."""
            self.n += 1
            mine = self.n
            self.ws.send(self._j.dumps({
                'id': mine, 'method': 'Runtime.evaluate',
                'params': {'expression': expr, 'returnByValue': True}}))
            text, done = None, False
            while not done:
                m = self._j.loads(self.ws.recv())
                if m.get('method') == 'Page.javascriptDialogOpening':
                    text = m['params'].get('message', '')
                    self.n += 1
                    self.ws.send(self._j.dumps({
                        'id': self.n, 'method': 'Page.handleJavaScriptDialog',
                        'params': {'accept': accept}}))
                elif m.get('id') == mine:
                    done = True
            return text

    for key, cfg in sorted(PAPERS.items()):
        if not os.path.exists(os.path.join(SITE, cfg['out'])):
            continue
        b = Exam('file://' + os.path.join(SITE, cfg['out']))
        try:
            b.metrics(1280, 1000)
            b.enable_dialogs()
            b.ev("localStorage.clear()")
            b.ev("location.reload()")
            time.sleep(0.7)
            b.enable_dialogs()

            t = f"ui/{cfg['name']}"
            ck(b.ev("!document.getElementById('gate').hidden"),
               f"{t}: the instructions gate is not shown first")
            ck(b.ev("document.getElementById('exam').hidden"),
               f"{t}: the paper is visible before it is started")
            ck(b.ev("document.getElementById('clock').textContent") ==
               f"{MINUTES // 60}:00:00",
               f"{t}: the clock does not open at the full time")
            ck(b.ev("document.getElementById('clock').hidden"),
               f"{t}: the clock is showing before the paper is started")
            ck(b.ev("document.getElementById('submitbtn').hidden"),
               f"{t}: Submit is offered before the paper is started")

            b.ev("document.getElementById('startbtn').click()")
            time.sleep(0.4)
            ck(b.ev("!document.getElementById('exam').hidden"),
               f"{t}: the paper did not open")
            ck(b.ev("document.querySelectorAll('#palette button').length") == 75,
               f"{t}: the palette does not carry 75 questions")

            # the clock actually counts
            first = b.ev("document.getElementById('clock').textContent")
            time.sleep(1.4)
            ck(b.ev("document.getElementById('clock').textContent") != first,
               f"{t}: the clock is not running")

            # an answer can be given and changed, and nothing is marked
            b.ev("document.querySelector('#qans input[value=\"1\"]').click()")
            b.ev("document.querySelector('#qans input[value=\"3\"]').click()")
            ck(b.ev("JSON.parse(localStorage.getItem('%s')).ans[0]" % cfg['key']) == 3,
               f"{t}: the answer did not change")
            ck(b.ev("document.getElementById('result').hidden"),
               f"{t}: something was marked before submission")
            ck(b.ev("document.querySelector('#palette button').dataset.s") == 'ans',
               f"{t}: the palette did not mark the question answered")

            # mark for review moves on and colours the palette
            b.ev("document.getElementById('markbtn').click()")
            ck(b.ev("document.querySelectorAll('#palette button[data-s=\"amk\"]').length") >= 1,
               f"{t}: mark for review did not register")

            # submitting with blanks warns first
            msg = b.click_with_dialog(
                "document.getElementById('submitbtn').click()", accept=False)
            ck(msg and 'unanswered' in msg,
               f"{t}: no warning when submitting with blanks (got {msg!r})")
            ck(b.ev("document.getElementById('result').hidden"),
               f"{t}: declining the warning submitted the paper anyway")

            # now answer everything correctly and submit
            qs = json.loads(b.ev("JSON.stringify(window.PAPER.questions)"))
            full = [q['ans'] if q['kind'] == 'mcq' else str(q['ans']) for q in qs]
            b.ev("(function(){var S=JSON.parse(localStorage.getItem('%s'));"
                 "S.ans=%s;localStorage.setItem('%s',JSON.stringify(S));})()"
                 % (cfg['key'], json.dumps(full), cfg['key']))
            b.click_with_dialog("document.getElementById('submitbtn').click()",
                                accept=True)
            time.sleep(0.3)
            ck(not b.ev("document.getElementById('result').hidden"),
               f"{t}: the marked paper did not appear")
            txt = b.ev("document.getElementById('scorebox').textContent")
            ck('300' in txt, f"{t}: a full-marks run did not score 300 ({txt[:70]})")
            ck('100' in b.ev("document.getElementById('scorebox').textContent"),
               f"{t}: a full-marks run is not at the 100th percentile")
            ck(b.ev("document.querySelectorAll('#review .q').length") == 75,
               f"{t}: the review does not carry all 75 questions")
            ck(b.ev("document.querySelectorAll('#review .q.right').length") == 75,
               f"{t}: not every question is marked right on a full run")
            ck(b.ev("document.querySelectorAll('#review .sol').length") == 75,
               f"{t}: not every question shows a solution")
            ck(b.ev("document.getElementById('clock').hidden"),
               f"{t}: the clock is still running on the marked paper")
            ck(b.ev("document.getElementById('submitbtn').hidden"),
               f"{t}: Submit is still offered on the marked paper")
            # the score panel must sit above the questions
            ck(b.ev("document.getElementById('scorebox').getBoundingClientRect().top"
                    " < document.getElementById('review').getBoundingClientRect().top"),
               f"{t}: the score is below the review")

            # reloading a finished paper shows the marked paper, not the gate
            b.ev("location.reload()")
            time.sleep(0.6)
            ck(not b.ev("document.getElementById('result').hidden"),
               f"{t}: a finished attempt did not reopen on its result")

            # and it does not scroll sideways on a phone
            b.metrics(390, 844)
            time.sleep(0.3)
            sw, cw = json.loads(b.ev(
                "JSON.stringify([document.documentElement.scrollWidth, innerWidth])"))
            ck(sw <= cw + 1,
               f"{t}: the page scrolls sideways on a phone ({sw}px in {cw}px)")
            # and the question must be readable without scrolling past the
            # palette -- 75 buttons above the stem makes the paper unusable
            b.ev("localStorage.clear()")
            b.ev("location.reload()")
            time.sleep(0.6)
            b.ev("document.getElementById('startbtn').click()")
            time.sleep(0.4)
            qtop = b.ev("document.getElementById('qbody')"
                        ".getBoundingClientRect().top")
            ptop = b.ev("document.querySelector('.pal')"
                        ".getBoundingClientRect().top")
            ck(qtop < ptop,
               f"{t}: on a phone the palette sits above the question "
               f"({qtop} vs {ptop})")
        finally:
            b.close()


if __name__ == '__main__':
    sys.exit(main())
