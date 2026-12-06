# -*- coding: utf-8 -*-
"""The shape of a mock-test question, and the blueprint every paper must meet.

    Q(sub, ch, q, opts, ans, sol, trap=None)          a Section A question
    N(sub, ch, q, ans, sol, trap=None, tol=0, chk=None)   a Section B question

`sub` is 'Physics', 'Chemistry' or 'Mathematics'; `ch` is the chapter, which
must be one of the chapters in `chapters.py` so the blueprint can be checked
against the measured weightage.  `ans` is the option number 1-4 for Section A
and a number for Section B.

**`chk` is the reason the answers can be trusted.**  It is a zero-argument
lambda that recomputes the answer from the question's own data by a route the
prose does not use, and `verify_tests.py` runs every one of them.  The rule that
makes it useful, learned on the Physics papers upstream: **`chk()` returns the
number in the units the answer is printed in.**  An answer given as 1.44 mV has
`chk=lambda: 1.44`, not 1.44e-3.

Section B answers are integers or short decimals, as NTA sets them; `tol` is the
tolerance the marking allows and defaults to 0, which is what NTA uses for an
integer answer.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CHAPTERS

SUBJECTS = ('Physics', 'Chemistry', 'Mathematics')

# JEE Main Paper 1 (B.E./B.Tech), the pattern in force since the 2025 session:
# 25 questions a subject -- 20 multiple choice in Section A and 5 numerical in
# Section B, all compulsory.  +4 for a correct answer and -1 for a wrong one in
# BOTH sections; Section B's optional choice (attempt 5 of 10) is gone.
PER_SUBJECT_A = 20
PER_SUBJECT_B = 5
MARKS_RIGHT, MARKS_WRONG = 4, -1
MINUTES = 180
TOTAL = (PER_SUBJECT_A + PER_SUBJECT_B) * len(SUBJECTS) * MARKS_RIGHT   # 300


def pick(value, option_values, tol=1e-6):
    """Which option carries `value`, as a 1-based index.

    Lets a multiple-choice `chk` be written as "compute the answer, then say
    which option it is" rather than as a bare literal, so the key is derived
    rather than typed.  Raises if no option matches, or if two do -- a paper
    with two identical options is a broken paper.
    """
    hit = [i for i, v in enumerate(option_values, 1)
           if abs(v - value) <= tol * max(1.0, abs(value))]
    assert len(hit) == 1, f"pick: {value} matches {len(hit)} of {option_values}"
    return hit[0]


def _check(sub, ch):
    assert sub in SUBJECTS, f"unknown subject {sub!r}"
    assert ch in CHAPTERS[sub], f"{sub}: unknown chapter {ch!r}"


def Q(sub, ch, q, opts, ans, sol, trap=None, chk=None):
    """A Section A question.  `chk`, where the answer can be computed, returns
    the option NUMBER (1-4) by a route the prose does not use.  Hand-checking
    the first paper found two wrong keys in twenty questions, which is why it
    is here."""
    _check(sub, ch)
    assert len(opts) == 4, f"{ch}: a Section A question has four options"
    assert 1 <= ans <= 4, f"{ch}: answer must be 1-4"
    return dict(sub=sub, ch=ch, kind='mcq', q=q, opts=list(opts), ans=ans,
                sol=sol, trap=trap, tol=0, chk=chk)


def N(sub, ch, q, ans, sol, trap=None, tol=0, chk=None):
    _check(sub, ch)
    return dict(sub=sub, ch=ch, kind='num', q=q, opts=[], ans=ans, sol=sol,
                trap=trap, tol=tol, chk=chk)


def paper(name, blurb, items):
    """Order the questions the way NTA does and check the shape.

    Physics first, then Chemistry, then Mathematics; inside each, Section A
    before Section B.  A paper that does not have 20 and 5 in every subject is
    refused rather than built, because a mock with the wrong shape teaches the
    wrong pacing.
    """
    out = []
    for sub in SUBJECTS:
        a = [x for x in items if x['sub'] == sub and x['kind'] == 'mcq']
        b = [x for x in items if x['sub'] == sub and x['kind'] == 'num']
        assert len(a) == PER_SUBJECT_A, f"{name}/{sub}: {len(a)} Section A, want {PER_SUBJECT_A}"
        assert len(b) == PER_SUBJECT_B, f"{name}/{sub}: {len(b)} Section B, want {PER_SUBJECT_B}"
        out += a + b
    assert len(out) == len(items), f"{name}: {len(items) - len(out)} questions in no section"
    return dict(name=name, blurb=blurb, questions=out)
