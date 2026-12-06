#!/usr/bin/env python3
"""Find *quotable* past-paper questions, chapter by chapter.

    python3 src/pyq_harvest.py Physics "Ray Optics" [--n 8] [--all]
    python3 src/pyq_harvest.py --counts

`pyq_pick.py` ranks candidates on how clean they read.  This is stricter: it
asks whether a question could be **printed on a slide as the paper set it** --
a stem, four options (or a blank to fill), and the answer the paper gave.  That
is a much smaller set than "reasonably clean", and it is the set worth reading.

What it rejects, and why each rule is here:

- **No option list, or a loose one.**  A gap of more than ~45 characters between
  (1) and (2) means another column has bled into the middle of the options, so
  what looks like option 2 belongs to a different question.
- **No printed answer.**  Without `Ans.` / `Official Ans.` there is nothing to
  check a transcription against.
- **Two question numbers in the body.**  The extraction has merged a neighbour,
  so the stem is not this question's stem.
- **Too much noise.**  Stray single letters and private-use glyphs are what a
  garbled scan looks like.

It still only *ranks*.  Nothing it prints goes onto a slide unread -- the
chapter label is only about 87% precise, and a question it files under
Capacitance may turn out to be about organ pipes.
"""
import json, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OPTS = re.compile(r'\(1\)(.{1,45}?)\(2\)(.{1,45}?)\(3\)(.{1,45}?)\(4\)', re.S)
OPTS_AD = re.compile(r'\(A\)(.{1,45}?)\(B\)(.{1,45}?)\(C\)(.{1,45}?)\(D\)', re.S)
ANS = re.compile(r'\b(?:Official\s+Ans\.\s*by\s*NTA|Ans\.|Answer)\s*\(?([1-4A-D])\)?\b')
NUM = re.compile(r'\b(?:Official\s+Ans\.\s*by\s*NTA|Ans\.|Answer)\s*\(?(\d{1,5})\)?')
BLANK = re.compile(r'_{3,}|\bis\s*_+|\bnearest integer\b', re.I)
QNO = re.compile(r'(?<![\w.])(\d{1,3})\.\s')


def clean(t):
    """0-100.  How much of this reads as prose rather than extraction debris."""
    n = max(len(t), 1)
    stray = len(re.findall(r'(?<![\w.])[A-Za-z](?![\w.])', t))
    weird = len(re.findall(r'[-�]', t))
    words = len([w for w in t.split() if len(w) > 3 and w.isalpha()])
    return max(0.0, 100 - stray * 2.2 - weird * 6 + min(words, 90) * 0.55)


def quotable(text):
    """(kind, answer, score) if this question could be printed, else None.

    kind is 'mcq' when a four-option list survived and 'num' for the
    numerical-value type, whose answer is a blank to fill.
    """
    t = ' '.join(text.split())
    if not (200 < len(t) < 1500):
        return None
    if len(QNO.findall(t[:600])) > 2:          # a neighbour has been merged in
        return None
    sc = clean(t)
    if sc < 55:
        return None
    m = OPTS.search(t) or OPTS_AD.search(t)
    a = ANS.search(t)
    if m and a:
        return ('mcq', a.group(1), sc + 12)
    if not m and BLANK.search(t):
        n = NUM.search(t)
        if n:
            return ('num', n.group(1), sc)
    return None


def load():
    return json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))


def pool(rows=None):
    """Every quotable question, grouped by (subject, chapter), best first."""
    out = defaultdict(list)
    for r in rows or load():
        if not r.get('chapter'):
            continue
        q = quotable(r['text'])
        if q:
            out[(r['subject'], r['chapter'])].append((q[2], q[0], q[1], r))
    for v in out.values():
        v.sort(key=lambda x: -x[0])
    return out


def cited():
    """Ids already quoted somewhere in the decks."""
    sys.path.insert(0, os.path.join(ROOT, 'src'))
    ids = set()
    for m, s in (('pyq_physics', 'Physics'), ('pyq_chemistry', 'Chemistry'),
                 ('pyq_maths', 'Mathematics')):
        for e in __import__(m).ALL:
            ids.add((s, e['date'], e['shift'], e['qno']))
    return ids


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    n = 8
    if '--n' in sys.argv:
        n = int(sys.argv[sys.argv.index('--n') + 1])
    p, done = pool(), cited()
    if '--counts' in sys.argv or not args:
        import importlib
        w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))
        for subj in ('Physics', 'Chemistry', 'Mathematics'):
            print(f"\n=== {subj}")
            for row in w[subj]['chapters']:
                ch = row['chapter']
                lst = p.get((subj, ch), [])
                fresh = [x for x in lst
                         if (subj, x[3]['date'], x[3]['shift'], x[3]['qno']) not in done]
                print(f"  {row['pct']:5.2f}% {row['band']:6s} {ch:46s} "
                      f"{len(lst):4d} quotable, {len(fresh):4d} not yet used")
        return
    subject, chap = args[0], (args[1] if len(args) > 1 else None)
    for (s, ch), lst in sorted(p.items()):
        if s != subject or (chap and chap.lower() not in ch.lower()):
            continue
        shown = 0
        for sc, kind, ans, r in lst:
            key = (s, r['date'], r['shift'], r['qno'])
            if key in done and '--all' not in sys.argv:
                continue
            print(f"\n### {r['date']}/{r['shift']}/{r['qno']}  [{ch}]  "
                  f"{kind} ans={ans} score={sc:.0f}")
            print(' '.join(r['text'].split()))
            shown += 1
            if shown >= n:
                break


if __name__ == '__main__':
    main()
