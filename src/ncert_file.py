#!/usr/bin/env python3
"""Which chapters a question draws on, and where it is therefore filed.

    python3 src/ncert_file.py        # writes corpus/ncert.json

The brief asked for two things. One is delivered in full and one could not be,
and the reason is worth recording.

**Delivered: chapters run in NCERT order.**  `ncert_order.py` places all 74
chapters at the position of the last NCERT chapter they cover, and the pages are
built in that order.

**Not applied: re-filing a multi-chapter question under the later chapter.**
The rule itself is sound -- the later chapter is the one that assumes the
earlier, so a question needing both belongs to it.  What fails is identifying
*which* questions genuinely need two chapters.  The signature scores are the
only evidence available for that, and they are not good enough:

- ties happen at a top score of 2 or 3 out of a possible 11, which is one or two
  keyword hits, not a second chapter's worth of content;
- across the whole corpus only **two** ties in three thousand questions occur at
  a top score of 6 or more, so there is no high-confidence subset to apply the
  rule to;
- applying it anyway moves 614 questions, and reading a **random sample of 14 of
  those moves showed only 2 or 3 to be right** -- a stoichiometry question moved
  to Hydrocarbons because it mentions C15H30, a zero-order kinetics question
  moved to Biomolecules because the reactant is testosterone, a combinations
  question moved to Matrices.  That is about 20% against the classifier's
  measured 87%.

So the filing stays with the classifier and the rule is applied as an
**annotation**: where a second chapter scores at the top alongside the first,
the page names it as one the question also draws on.  Shipping 600 questions
under the wrong heading to honour a rule would be worse than saying plainly that
the rule cannot be honoured here.

What would make it work is a classifier that reports *content* rather than
keyword hits -- that is a different and much larger piece of work than this.
"""
import json, os, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ncert_order
from signatures import FLOOR, SIG

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def chapters_used(subject, text):
    """Chapters tied at the top of the signature scores, best first."""
    scored = sorted(((sum(w for w, r in pats if r.search(text)), ch)
                     for ch, pats in SIG[subject].items()), reverse=True)
    top = scored[0][0]
    if top < FLOOR:
        return []
    return [ch for sc, ch in scored if sc == top]


def main():
    rows = json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))
    out, multi = [], 0
    for r in rows:
        ch = r.get('chapter')
        used = chapters_used(r['subject'], r['text'])
        also = sorted((c for c in used if c != ch),
                      key=lambda c: ncert_order.rank(r['subject'], c))
        if ch and also:
            multi += 1
        out.append(dict(id=f"{r['subject']}/{r['date']}/{r['shift']}/{r['qno']}",
                        chapter=ch, also=also,
                        later=ncert_order.later(r['subject'], [ch] + also)
                        if ch else None))
    json.dump(out, open(os.path.join(ROOT, 'corpus', 'ncert.json'), 'w'))
    placed = sum(1 for o in out if o['chapter'])
    would_move = sum(1 for o in out if o['chapter'] and o['later'] != o['chapter'])
    print(f"{len(rows)} questions: {placed} filed by the classifier, "
          f"{multi} also score for another chapter")
    print(f"   the NCERT later-chapter rule would move {would_move} of them; "
          f"it is recorded but not applied -- see the module docstring")
    c = Counter(len(o['also']) for o in out if o['chapter'])
    for k in sorted(c):
        print(f"   {c[k]:5d} with {k} further chapter(s) noted")


if __name__ == '__main__':
    main()
