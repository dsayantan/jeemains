#!/usr/bin/env python3
"""Papers 4, 5 and 6: assembled from real past-paper questions only.

    python3 src/paper_pyq.py        # what the deal looks like

Unlike papers 1-3, which are written to the measured blueprint, **every
question here was actually set in a JEE Main paper** and is reproduced as that
paper set it -- the stem, its four options (or the blank, for a numerical-value
question) and the answer the paper printed.  Each therefore carries an exact
citation, which is what the solution PDFs print.

Where the questions come from:

* `pyq_{physics,chemistry,maths}.py` -- the bank the revision decks quote, 194
  questions, every one checked against `corpus/classified.json`;
* `pyq_extra_{physics,maths}.py` -- 41 more mined for these papers, to the same
  discipline, in the two subjects the decks had the fewest of.

**The deal is deterministic and leaves no repeats.**  Within each subject the
questions are ordered by their chapter's measured 2025-26 share, heaviest
first, and then dealt round-robin into the three papers.  Ordering by weightage
before dealing is what spreads the heavy chapters evenly: deal an unsorted bank
and one paper ends up with four Ray Optics questions and another with none.

The constraint that shapes everything is **Mathematics**, where bank and extras
together come to exactly 60 multiple-choice and 15 numerical questions -- which
is exactly three papers' worth, with nothing to spare.  That is the whole
quotable yield of 1,926 classified Mathematics questions, and it is why there
are three of these papers and not four.
"""
import importlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paper_lib import PER_SUBJECT_A, PER_SUBJECT_B, SUBJECTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N_PAPERS = 3                       # papers 4, 5 and 6
FIRST = 4

# Chapters NTA dropped in the 2024 reduction, measured as the cliff between the
# 2023 and 2024 papers in this corpus and confirmed by their total absence from
# 2025 and 2026.  The bank holds a few questions from them because it was built
# from 2022-2026; a paper for 2027 must not.
DROPPED = {
    'Communication Systems',                            # Physics
    'Solid State and Surface Chemistry',                # Chemistry
    'Isolation of Metals and Environmental Chemistry',   # Chemistry
    'Mathematical Reasoning',                            # Mathematics
}

BANKS = {
    'Physics':     ('pyq_physics', 'pyq_extra_physics'),
    'Chemistry':   ('pyq_chemistry',),
    'Mathematics': ('pyq_maths', 'pyq_extra_maths'),
}

# No chapter may take more than this many questions in one paper.  Without it
# the papers inherit the bank's own bias rather than the examination's: the
# extraction yields counting questions far more readily than anything else, so
# Mathematics would run six Permutations and Combinations questions in a paper
# against a measured weightage of 1.85%.
CAP = 3


def _weight():
    w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))
    return {(s, r['chapter']): r['pct']
            for s in SUBJECTS for r in w[s]['chapters']}


def bank(sub):
    """Every quotable question for a subject, in one shape.

    The deck banks and the extra banks differ slightly -- a deck entry carries
    an `after` index and spells its answer only in `ans`/`off`, while an extra
    entry carries the option number directly -- so they are normalised here
    rather than at either source.
    """
    import re
    out, seen = [], set()
    for mod in BANKS[sub]:
        m = importlib.import_module(mod)
        for e in m.ALL:
            if e['ch'] in DROPPED:
                continue
            key = (e['date'], e['shift'], str(e['qno']))
            if key in seen:            # the same question in both banks
                continue
            seen.add(key)
            if 'sub' in e:                       # an extra-bank entry already
                out.append(dict(e))
                continue
            # a deck-bank entry: derive the option number from the printed answer
            ans = None
            if e['opts']:
                mm = re.match(r"^\(?([1-4A-Da-d])\)?", (e['off'] or '').strip())
                if not mm:
                    continue                     # cannot be marked: leave it out
                c = mm.group(1)
                ans = int(c) if c.isdigit() else ord(c.upper()) - 64
                if not 1 <= ans <= 4:
                    continue
            else:
                try:
                    ans = float(str(e['ans']).replace(',', '').strip())
                except ValueError:
                    continue
                ans = int(ans) if ans == int(ans) else ans
            out.append(dict(sub=sub, ch=e['ch'], date=e['date'], shift=e['shift'],
                            qno=e['qno'], kind='mcq' if e['opts'] else 'num',
                            q=e['q'], opts=list(e['opts']), ans=ans,
                            off=e['off'], work=e['work'], why=e.get('why'),
                            cite=e['cite'], tol=0, id=e['id'],
                            src=f"JEE Main {e['date']}, Shift {e['shift']}, "
                                f"Q{e['qno']}"))
    return out


def exemplar(sub, kind):
    """The fallback, used only for slots the past papers cannot fill."""
    import pyq_exemplar
    return [dict(q) for q in pyq_exemplar.ALL
            if q['sub'] == sub and q['kind'] == kind]


def deal():
    """{paper number: [questions in exam order]} for papers 4, 5 and 6."""
    wt = _weight()
    papers = {FIRST + i: [] for i in range(N_PAPERS)}
    short = []
    for sub in SUBJECTS:
        pool = bank(sub)
        # the cap counts a chapter across BOTH sections of a paper: three
        # Permutations and Combinations in Section A and three more in
        # Section B is still six in one Mathematics paper
        held = {n: {} for n in papers}
        filled = {n: {'mcq': 0, 'num': 0} for n in papers}
        # one allowance per chapter for the whole subject, and Section B is
        # dealt FIRST because it has no slack -- Mathematics has exactly 15
        # quotable numerical questions for 15 slots, so whatever chapters they
        # belong to must be used.  Section A then fills what the cap leaves.
        per_ch = {}
        for kind, want in (('num', PER_SUBJECT_B), ('mcq', PER_SUBJECT_A)):
            got = [q for q in pool if q['kind'] == kind]
            # heaviest chapter first, then by paper and question number so the
            # deal is the same on every run
            got.sort(key=lambda q: (-wt.get((sub, q['ch']), 0), q['ch'],
                                    q['date'] or '', q['shift'] or 0,
                                    str(q['qno'])))
            need = want * N_PAPERS
            # trim each chapter to what the cap allows across the three papers
            taken = []
            for q in got:
                if per_ch.get(q['ch'], 0) >= CAP * N_PAPERS:
                    continue
                per_ch[q['ch']] = per_ch.get(q['ch'], 0) + 1
                taken.append(q)
            # top up from the Exemplar only if the past papers fall short
            if len(taken) < need:
                for q in exemplar(sub, kind):
                    if len(taken) >= need:
                        break
                    if per_ch.get(q['ch'], 0) >= CAP * N_PAPERS:
                        continue
                    per_ch[q['ch']] = per_ch.get(q['ch'], 0) + 1
                    taken.append(q)
            if len(taken) < need:
                short.append(f"{sub}/{kind}: {len(taken)} of {need}")
            taken.sort(key=lambda q: (-wt.get((sub, q['ch']), 0), q['ch'],
                                      q['date'] or '', q['shift'] or 0,
                                      str(q['qno'])))
            # Place each question in the paper that has fewest of its chapter
            # so far, breaking ties by which paper has fewest of this subject
            # and section.  A plain round-robin honours the cap across the
            # three papers put together but not within one, which is where it
            # matters: it left six Permutations and Combinations questions in
            # a single Mathematics paper.
            for q in taken[:need]:
                # only papers that still have room in this section, and among
                # them the one with fewest of this chapter so far
                room = [n for n in papers if filled[n][kind] < want]
                n = min(room, key=lambda n: (held[n].get(q['ch'], 0),
                                             filled[n][kind], n))
                held[n][q['ch']] = held[n].get(q['ch'], 0) + 1
                filled[n][kind] += 1
                papers[n].append(q)
    if short:
        raise AssertionError("not enough quotable questions -- " + "; ".join(short))

    # inside each paper: Physics, Chemistry, Mathematics; Section A then B
    order = {s: i for i, s in enumerate(SUBJECTS)}
    for n in papers:
        papers[n].sort(key=lambda q: (order[q['sub']], 0 if q['kind'] == 'mcq' else 1))
        assert len(papers[n]) == (PER_SUBJECT_A + PER_SUBJECT_B) * len(SUBJECTS)
    return papers


def items_for(num):
    return deal()[num]


if __name__ == '__main__':
    import collections
    ps = deal()
    seen = collections.Counter()
    for n, qs in sorted(ps.items()):
        for q in qs:
            seen[q['id'] + q['sub']] += 1
        chs = collections.Counter((q['sub'], q['ch']) for q in qs)
        dates = [q['date'] for q in qs if q['date']]
        nex = sum(1 for q in qs if not q['date'])
        print(f"Paper {n}: {len(qs)} questions, "
              f"{len({c for _, c in chs})} chapters, "
              f"papers {min(dates)} to {max(dates)}"
              + (f", {nex} from the Exemplar" if nex else ""))
        for s in SUBJECTS:
            top = ', '.join(f"{c}({k})" for (ss, c), k in chs.most_common()
                            if ss == s and k > 1) or 'all chapters once'
            print(f"    {s:12s} {top}")
    dup = [k for k, v in seen.items() if v > 1]
    print(f"\nrepeats across the three papers: {len(dup)}")
