#!/usr/bin/env python3
"""Find candidate past-paper questions to quote in the decks.

    python3 src/pyq_pick.py Physics ["chapter substring"] [--n 3]

The corpus is noisy: the two-column extraction sometimes bleeds a neighbouring
question into a body, and the chapter labels are about 87% precise.  So this
tool does not *choose* anything -- it ranks candidates so that a human can read
them and reject the bad ones.  Nothing it prints goes into a deck unread.

Ranking prefers a body that reads as prose (few stray single letters, few
private-use glyphs, a decent share of real words), is the right length to quote,
and carries a worked solution.
"""
import json, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOL = re.compile(r'\b(Sol\.|Ans\.|Answer|Official Ans)', re.I)


def cleanliness(t):
    n = len(t)
    if n < 150:
        return -1
    letters = sum(c.isalpha() or c.isspace() for c in t)
    stray = len(re.findall(r'(?<![\w.])[A-Za-z](?![\w.])', t))
    weird = len(re.findall(r'[-�]', t))
    words = [w for w in t.split() if len(w) > 3 and w.isalpha()]
    has_sol = 1 if SOL.search(t) else 0
    return (letters / n) * 100 - stray * 1.8 - weird * 4 + len(words) * 0.45 + has_sol * 6


def load():
    return json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))


def candidates(subject, chapter=None, n=3, rows=None):
    rows = rows or load()
    by = defaultdict(list)
    for r in rows:
        if r['subject'] != subject or not r.get('chapter'):
            continue
        if chapter and chapter.lower() not in r['chapter'].lower():
            continue
        s = cleanliness(r['text'])
        if s > 0:
            by[r['chapter']].append((s, r))
    out = {}
    for ch, lst in by.items():
        lst.sort(key=lambda x: -x[0])
        out[ch] = [r for _, r in lst[:n]]
    return out


def main():
    subject = sys.argv[1]
    chapter = None
    n = 3
    args = sys.argv[2:]
    if args and not args[0].startswith('--'):
        chapter = args.pop(0)
    if '--n' in args:
        n = int(args[args.index('--n') + 1])
    cut = int(os.environ.get('PYQ_CHARS', '360'))
    got = candidates(subject, chapter, n)
    order = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))[subject]
    for row in order['chapters']:
        ch = row['chapter']
        if ch not in got:
            continue
        print(f"\n######## {ch}   [{row['band']} {row['pct']}%]")
        for r in got[ch]:
            print(f"  -- {r['date']} S{r['shift']} Q{r['qno']}")
            print("     " + ' '.join(r['text'].split())[:cut])


if __name__ == '__main__':
    main()
