#!/usr/bin/env python3
"""Find where each mock question's *type* has actually been asked.

    python3 src/trace_sources.py [1|2|3] [--all]

**The mock questions are written for these papers, not lifted from any one
paper.**  There is therefore no "this question came from" to print, and
inventing one would be a lie.  What is true and useful is which real JEE Main
papers have asked a question of the same type -- the same chapter, the same
idea, often the same standard set-up with different numbers -- and that is what
this computes, from the 7,347 questions of `corpus/classified.json`.

How a match is made, and why each rule is here:

- **Same subject and same chapter.**  The chapter label is only about 87%
  precise, so this narrows rather than decides.
- **Shared terms, weighted by how rare they are.**  "the" and "value" are in
  every question; "iodoform", "potentiometer" and "eccentricity" are not.  The
  score is the inverse-document-frequency mass the two texts share.
- **At least two distinctive terms, and at least one shared two-word phrase.**
  A single rare word in common is a coincidence; a shared phrase is not.
- **A floor on the score**, because a weak best match is worse than none: the
  document says plainly when nothing was found rather than printing the nearest
  miss.

Nothing here is a claim that a mock question is a copy.  The document labels
these "where this type has been asked", which is what the numbers support.
"""
import html, importlib, json, math, os, re, sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STOP = set("""the a an and or of to in on for with by is are be as at from that this it its
into than then when where which what how why not no if all any each per such same
following given value values equal equals will would can may must there their them
has have had been was were do does done one two three four five both only other
some more most less least using used use than then also between among about above
below after before during while since until unless whether either neither
question questions option options answer answers correct incorrect choose select
figure shown given below respectively nearest integer find calculate determine
jee main exam solution www esaral com neet class download app section
""".split())

TOK = re.compile(r"[a-z][a-z\-']{2,}")


def norm(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s).lower()


def terms(s):
    return [w for w in TOK.findall(norm(s)) if w not in STOP]


def bigrams(ws):
    return {f"{a} {b}" for a, b in zip(ws, ws[1:])}


def load_corpus():
    """Every classified question that reads as prose.

    Roughly a fifth of the corpus is OCR of an image-only scan, and a garbled
    row will still share a few words with anything.  `pyq_harvest.clean()`
    scores how much of a text is prose rather than extraction debris, and a row
    below the floor is dropped -- otherwise a question on one-one functions
    gets "traced" to a scrambled coordinate-geometry page.
    """
    from pyq_harvest import clean
    rows = json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))
    return [r for r in rows
            if r.get('chapter') and len(r['text']) > 120
            and clean(' '.join(r['text'].split())) >= MIN_CLEAN]


def build_idf(rows):
    """Inverse document frequency per subject -- a word that is rare in Physics
    may be ordinary in Chemistry, so the two are counted separately."""
    df, n = defaultdict(Counter), Counter()
    for r in rows:
        n[r['subject']] += 1
        for w in set(terms(r['text'])):
            df[r['subject']][w] += 1
    idf = {}
    for sub, c in df.items():
        idf[sub] = {w: math.log(n[sub] / (1 + k)) for w, k in c.items()}
    return idf


MIN_SCORE = 10.0         # idf mass that must be shared
MIN_TERMS = 3            # distinctive words in common
MIN_BIGRAMS = 2          # shared two-word phrases
MIN_CLEAN = 25.0         # the matched paper's own text must read as prose
MAX_HITS = 3


def trace(items, rows=None, idf=None, min_score=MIN_SCORE):
    rows = rows if rows is not None else load_corpus()
    idf = idf if idf is not None else build_idf(rows)
    by_ch = defaultdict(list)
    for r in rows:
        by_ch[(r['subject'], r['chapter'])].append(r)

    out = []
    for q in items:
        qt = terms(q['q']) * 2 + terms(q['sol'])
        qset, qbig = set(qt), bigrams(terms(q['q']) + terms(q['sol']))
        sub_idf = idf.get(q['sub'], {})
        hits = []
        for r in by_ch.get((q['sub'], q['ch']), ()):
            rt = terms(r['text'])
            shared = qset & set(rt)
            # only words that are genuinely uncommon count towards the score
            rare = [w for w in shared if sub_idf.get(w, 0) > 1.6]
            if len(rare) < MIN_TERMS:
                continue
            # one shared phrase is a coincidence; two is a topic
            if len(qbig & bigrams(rt)) < MIN_BIGRAMS:
                continue
            score = sum(sub_idf.get(w, 0) for w in rare)
            if score < min_score:
                continue
            hits.append((score, sorted(rare, key=lambda w: -sub_idf.get(w, 0))[:4], r))
        hits.sort(key=lambda h: -h[0])
        seen, keep = set(), []
        for score, rare, r in hits:
            key = (r['date'], r['shift'], r['qno'])
            if key in seen:
                continue
            seen.add(key)
            keep.append(dict(date=r['date'], shift=int(r['shift']), qno=r['qno'],
                             score=round(score, 1), terms=rare))
            if len(keep) >= MAX_HITS:
                break
        out.append(keep)
    return out


def items_of(num):
    return [x for s in ('phy', 'chem', 'math')
            for x in importlib.import_module(f'paper{num}_{s}').ITEMS]


def main():
    from paper_lib import paper
    nums = [int(a) for a in sys.argv[1:] if a.isdigit()] or [1, 2, 3]
    rows, = (load_corpus(),)
    idf = build_idf(rows)
    for n in nums:
        qs = paper(f'P{n}', '', items_of(n))['questions']
        tr = trace(qs, rows, idf)
        got = sum(1 for t in tr if t)
        print(f"\n=== Paper {n}: {got} of {len(qs)} questions traced to a real paper")
        if '--all' in sys.argv:
            for i, (q, t) in enumerate(zip(qs, tr), 1):
                where = '; '.join(f"{h['date']} S{h['shift']} Q{h['qno']} "
                                  f"[{h['score']}: {', '.join(h['terms'][:3])}]"
                                  for h in t) or 'no close match'
                print(f"  Q{i:2d} {q['sub'][:4]}/{q['ch'][:26]:26s} {where}")


if __name__ == '__main__':
    main()
