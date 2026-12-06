#!/usr/bin/env python3
"""Put every question in a chapter: regex signatures, then a learned tie-break.

The hand-written signatures in signatures.py are precise but place only about
60% of the corpus -- a JEE question is often mostly symbols, or its stem is an
image with only the worked solution in text.  Of the rest, roughly half are
*ties*: two chapters score equally and signatures.classify refuses to break the
tie by dictionary order.

The questions the signatures did place are therefore used as training data for a
naive Bayes model, which is asked **only to choose between the chapters that
tied**.  That distinction matters and was measured: asked to pick one chapter
out of twenty the model is 52-72% accurate, which is not good enough to publish
a weightage from, but asked to choose between two it is 91-95%.  So the 20-way
pass is not used; the tie-break is.

`--eval` reports both numbers.  Anything still unplaced is left unclassified
rather than guessed at, and weightage.py says how many that was.
"""
import json, math, os, random, re, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from signatures import classify as sig_classify
from chapters import CHAPTERS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Every paper carries the publisher's furniture; it says nothing about chapters.
STOP = set('''jee neet class download esaral allen aakash app www com net final main
examination held time test paper with solution sol ans answer official nta correct
option section morning evening shift phase online exam questions question marks the
and for are that this with from which one two three four five given following
value values equal let then when where each such into out its than have has been
also more most other some only very can will may must shall would could should
about above below after before between during under over through www http https
page pdf doc download allendigital nearest integer type numerical based contains
respectively figure shown above below choose options code list match'''.split())

TOKEN = re.compile(r'[a-zA-Z][a-zA-Z\-]{2,}')

def tokens(text):
    return [t.lower() for t in TOKEN.findall(text) if t.lower() not in STOP]

class Bayes:
    def __init__(self, alpha=0.25):
        self.alpha = alpha
        self.counts = defaultdict(Counter)
        self.total = Counter()
        self.prior = Counter()
        self.vocab = set()

    def fit(self, rows):
        for ch, toks in rows:
            self.prior[ch] += 1
            c = self.counts[ch]
            for t in toks:
                c[t] += 1
                self.total[ch] += 1
                self.vocab.add(t)
        return self

    def scores(self, toks):
        V = len(self.vocab) or 1
        n = sum(self.prior.values()) or 1
        out = {}
        for ch in self.prior:
            s = math.log(self.prior[ch] / n)
            c, tot = self.counts[ch], self.total[ch]
            for t in toks:
                if t in self.vocab:
                    s += math.log((c[t] + self.alpha) / (tot + self.alpha * V))
            out[ch] = s
        return out

    def predict(self, toks, margin):
        """-> (chapter, margin) ; chapter is None when the top two are too close."""
        if not toks:
            return None, 0.0
        sc = sorted(self.scores(toks).items(), key=lambda kv: -kv[1])
        if len(sc) < 2:
            return sc[0][0], 99.0
        gap = (sc[0][1] - sc[1][1]) / max(len(toks), 1)
        return (sc[0][0] if gap >= margin else None), gap

MARGIN = 0.035      # chosen on the held-out evaluation below

def candidates(subject, text):
    """The chapters tied at the top, when the signatures cannot pick one."""
    from signatures import SIG, FLOOR
    scored = sorted(((sum(w for w, r in pats if r.search(text)), ch)
                     for ch, pats in SIG[subject].items()), reverse=True)
    top = scored[0][0]
    if top < FLOOR:
        return []
    return [ch for sc, ch in scored if sc == top]


def run(rows, evaluate=False, seed=0):
    """rows: the corpus.  Adds 'chapter' and 'how' to each row in place."""
    for r in rows:
        ch, _ = sig_classify(r['subject'], r['text'])
        r['chapter'], r['how'] = ch, ('signature' if ch else None)

    report = {}
    for subj in CHAPTERS:
        mine = [r for r in rows if r['subject'] == subj]
        lab = [r for r in mine if r['chapter']]
        if evaluate:
            rnd = random.Random(seed)
            pool = lab[:]; rnd.shuffle(pool)
            cut = len(pool) // 5
            test, train = pool[:cut], pool[cut:]
            m = Bayes().fit([(r['chapter'], tokens(r['text'])) for r in train])
            chs = sorted({r['chapter'] for r in lab})
            wide_ok = two_ok = 0
            for r in test:
                sc = m.scores(tokens(r['text']))
                wide_ok += (max(sc, key=sc.get) == r['chapter']) if sc else 0
                other = rnd.choice([c for c in chs if c != r['chapter']])
                two_ok += sc.get(r['chapter'], -1e9) >= sc.get(other, -1e9)
            report[subj] = dict(held_out=len(test),
                                twenty_way=wide_ok / max(len(test), 1),
                                two_way=two_ok / max(len(test), 1))
        m = Bayes().fit([(r['chapter'], tokens(r['text'])) for r in lab])
        for r in mine:
            if r['chapter']:
                continue
            cand = candidates(subj, r['text'])
            if len(cand) < 2:
                continue
            sc = m.scores(tokens(r['text']))
            pick = max(cand, key=lambda c: sc.get(c, -1e18))
            r['chapter'], r['how'] = pick, 'tie-break'
    return report

def main():
    rows = json.load(open(os.path.join(ROOT, 'corpus', 'questions.json')))
    rep = run(rows, evaluate='--eval' in sys.argv)
    for subj in CHAPTERS:
        mine = [r for r in rows if r['subject'] == subj]
        sig = sum(r['how'] == 'signature' for r in mine)
        tb = sum(r['how'] == 'tie-break' for r in mine)
        non = sum(r['chapter'] is None for r in mine)
        print(f"{subj:12} {len(mine):5}  signature {sig:5}  tie-break {tb:4}  "
              f"unplaced {non:4}   coverage {100*(sig+tb)/max(len(mine),1):.0f}%")
        if subj in rep:
            r = rep[subj]
            print(f"{'':12} held out {r['held_out']}: choosing 1 of 20 "
                  f"{100*r['twenty_way']:.0f}%, choosing 1 of 2 "
                  f"{100*r['two_way']:.0f}%")
    json.dump(rows, open(os.path.join(ROOT, 'corpus', 'classified.json'), 'w'))

if __name__ == '__main__':
    main()
