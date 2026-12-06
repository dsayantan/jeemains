# -*- coding: utf-8 -*-
"""The shape of an extra past-paper question, for the PYQ mock papers.

Same discipline as the deck banks in `pyq_*.py` -- the stem verbatim, the
paper's own options, the answer it printed, and `cite` phrases that must occur
in that question's own text in `corpus/classified.json`.  These live apart from
the deck banks because `verify_site.py` reads only those, so adding to the paper
bank cannot disturb the revision decks.

    E(sub, ch, date, shift, qno, q, opts, work, ans, off, cite, why=None, tol=0)

`opts` is the paper's four options, or `[]` for a numerical-value question whose
answer is a blank to fill.  `ans` is the option number for the first kind and a
number for the second; `off` is the answer exactly as the paper printed it, and
is what the verifier looks for in the corpus.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CHAPTERS


def E(sub, ch, date, shift, qno, q, opts, work, ans, off, cite, why=None, tol=0):
    assert ch in CHAPTERS[sub], f"{sub}: unknown chapter {ch!r}"
    assert (len(opts) == 4) or (opts == []), f"{ch}: four options or none"
    return dict(sub=sub, ch=ch, date=date, shift=shift, qno=qno,
                kind='mcq' if opts else 'num',
                q=q, opts=list(opts), work=work, ans=ans, off=off,
                cite=list(cite), why=why, tol=tol,
                id=f"{date}/{shift}/{qno}",
                src=f"JEE Main {date}, Shift {shift}, Q{qno}")
