# -*- coding: utf-8 -*-
"""NCERT Exemplar questions, used **only where the past papers cannot fill a
slot**.

The PYQ papers draw from `pyq_*.py` and `pyq_extra_*.py` first.  Mathematics
runs out before three full papers are filled -- the whole quotable yield of
1,926 classified Mathematics questions is 59 multiple-choice and 15 numerical,
one short of the 60 needed -- and its chapter mix is badly skewed, with sixteen
Permutations and Combinations questions against a measured weightage of 1.85%,
because counting questions are the ones that survive text extraction best.

These fill those gaps.  They are taken from `../Exlemper/`, the NCERT Exemplar
for Class 12, whose multiple-choice questions carry their answers in the book
and extract cleanly.  **They are not JEE Main questions and are never labelled
as such**: each carries its own citation, naming the book, the chapter and the
example or question number, and the solution PDFs print that instead of a paper
and shift.

The Exemplar is the right fallback rather than an invented question: it is the
source NTA itself draws on, it is at the same standard, and every answer is the
book's own rather than mine.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CHAPTERS

BOOK = {'Mathematics': 'Mathematics', 'Chemistry': 'Chemistry',
        'Physics': 'Physics'}


def X(sub, ch, chap_no, chap_name, ref, q, opts, ans, work, why=None):
    assert ch in CHAPTERS[sub], f"{sub}: unknown chapter {ch!r}"
    assert len(opts) == 4 and 1 <= ans <= 4
    return dict(sub=sub, ch=ch, kind='mcq', q=q, opts=list(opts), ans=ans,
                work=work, why=why, tol=0, off='', cite=[],
                date=None, shift=None, qno=ref,
                id=f"EX/{sub[:4]}/{chap_no}/{ref}",
                src=f"NCERT Exemplar, Class 12 {BOOK[sub]}, "
                    f"Chapter {chap_no} ({chap_name}), {ref}")


M, C = 'Mathematics', 'Chemistry'
VA = (10, 'Vector Algebra')
DT = (4, 'Determinants')
CD = (5, 'Continuity and Differentiability')
PR = (13, 'Probability')

_ALL = [
 # ---- Vector Algebra: 11.8% of the Mathematics paper and the chapter the
 # ---- past-paper extraction supplies worst --------------------------------
 X(M, 'Vector Algebra', *VA, 'Example 10',
   "The magnitude of the vector 6&icirc; + 2&jcirc; + 3k&#770; is",
   ["5", "7", "12", "1"], 2,
   "|v&#8407;| = &radic;(6&sup2; + 2&sup2; + 3&sup2;) = &radic;49 = 7.",
   why="6, 2, 3 is a Pythagorean quadruple with 7, which is why the paper "
       "chose those components."),
 X(M, 'Vector Algebra', *VA, 'Example 12',
   "The vector with initial point P(2, &minus;3, 5) and terminal point "
   "Q(3, &minus;4, 7) is",
   ["&icirc; &minus; &jcirc; + 2k&#770;",
    "5&icirc; &minus; 7&jcirc; + 12k&#770;",
    "&minus;&icirc; + &jcirc; &minus; 2k&#770;", "None of these"], 1,
   "PQ&#8407; = position of Q &minus; position of P = "
   "(3 &minus; 2, &minus;4 + 3, 7 &minus; 5) = "
   "&icirc; &minus; &jcirc; + 2k&#770;.",
   why="Terminal minus initial, in that order. Reversing it gives option 3, "
       "which is why both are offered."),
 X(M, 'Vector Algebra', *VA, 'Example 13',
   "The angle between the vectors &icirc; &minus; &jcirc; and "
   "&jcirc; &minus; k&#770; is",
   ["&pi;/3", "2&pi;/3", "&minus;&pi;/3", "5&pi;/6"], 2,
   "cos&theta; = (a&#8407;&middot;b&#8407;)/(|a&#8407;||b&#8407;|) = "
   "(0 &minus; 1 &minus; 0)/(&radic;2 &middot; &radic;2) = &minus;&frac12;, so "
   "&theta; = 2&pi;/3.",
   why="The dot product is negative, so the angle is obtuse &mdash; which "
       "rules out &pi;/3 before any arithmetic. An angle between vectors is "
       "never negative, so option 3 is impossible."),
 X(M, 'Vector Algebra', *VA, 'Example 14',
   "The value of &lambda; for which the two vectors "
   "2&icirc; &minus; &jcirc; + 2k&#770; and "
   "3&icirc; + &lambda;&jcirc; + k&#770; are perpendicular is",
   ["2", "4", "6", "8"], 4,
   "Perpendicular means the dot product vanishes: "
   "6 &minus; &lambda; + 2 = 0, so &lambda; = 8.",
   why="Perpendicular is the dot product, parallel is the cross product. "
       "Reaching for the wrong one is the commonest error in this chapter."),
 X(M, 'Vector Algebra', *VA, 'Example 16',
   "If |a&#8407;| = 8, |b&#8407;| = 3 and "
   "|a&#8407; &times; b&#8407;| = 12, then the value of "
   "a&#8407;&middot;b&#8407; is",
   ["6&radic;3", "8&radic;3", "12&radic;3", "None of these"], 3,
   "|a&#8407; &times; b&#8407;| = |a&#8407;||b&#8407;| sin&theta; gives "
   "24 sin&theta; = 12, so sin&theta; = &frac12; and cos&theta; = "
   "&radic;3/2. Then a&#8407;&middot;b&#8407; = 24 &times; &radic;3/2 = "
   "12&radic;3.",
   why="The sign of the dot product is not fixed &mdash; &theta; could be "
       "150&deg; &mdash; which is why &lsquo;None of these&rsquo; is on the "
       "list. The book takes the acute solution."),
 X(M, 'Vector Algebra', *VA, 'Example 18',
   "The projection of the vector a&#8407; = "
   "2&icirc; &minus; &jcirc; + k&#770; along "
   "b&#8407; = &icirc; + 2&jcirc; + 2k&#770; is",
   ["2/3", "1/3", "2", "6"], 1,
   "(a&#8407;&middot;b&#8407;)/|b&#8407;| = "
   "(2 &minus; 2 + 2)/&radic;(1 + 4 + 4) = 2/3.",
   why="Divide by the magnitude of the vector projected <b>onto</b>. Using "
       "|a&#8407;| = &radic;6 gives a different and wrong number."),
 X(M, 'Vector Algebra', *VA, 'Example 19',
   "If a&#8407; and b&#8407; are unit vectors, then what is the angle between "
   "a&#8407; and b&#8407; for &radic;3 a&#8407; &minus; b&#8407; to be a unit "
   "vector?",
   ["30&deg;", "45&deg;", "60&deg;", "90&deg;"], 1,
   "|&radic;3a&#8407; &minus; b&#8407;|&sup2; = 3 + 1 &minus; "
   "2&radic;3(a&#8407;&middot;b&#8407;) = 1 gives "
   "a&#8407;&middot;b&#8407; = &radic;3/2, so cos&theta; = &radic;3/2 and "
   "&theta; = 30&deg;.",
   why="Square the condition before anything else &mdash; a magnitude "
       "equation becomes linear in the dot product the moment you do."),
 X(M, 'Vector Algebra', *VA, 'Example 17',
   "The two vectors &jcirc; + k&#770; and "
   "3&icirc; &minus; &jcirc; + 4k&#770; represent the two sides AB and AC "
   "respectively of a &#916;ABC. The length of the median through A is",
   ["&radic;34/2", "&radic;48/2", "&radic;18", "None of these"], 1,
   "The median to BC is AD&#8407; = (AB&#8407; + AC&#8407;)/2 = "
   "(3&icirc; + 0&jcirc; + 5k&#770;)/2, whose length is "
   "&radic;(9 + 0 + 25)/2 = &radic;34/2.",
   why="The median vector is the <i>average</i> of the two side vectors, "
       "because D is the midpoint of BC. Adding without halving gives "
       "&radic;34."),

 # ---- Determinants, Continuity and Probability: the other three Mathematics
 # ---- chapters the past-paper extraction leaves thin ----------------------
 X(M, 'Limits, Continuity and Differentiability', *CD, 'Example 25',
   "The function f(x) = [x], where [x] denotes the greatest integer function, "
   "is continuous at",
   ["4", "&minus;2", "1", "1.5"], 4,
   "The greatest integer function jumps at every integer, so it is "
   "discontinuous at 4, &minus;2 and 1 and continuous everywhere else &mdash; "
   "including at 1.5.",
   why="The question asks where it <i>is</i> continuous, and three of the four "
       "options are integers. Read which way round it is asked."),
 X(M, 'Limits, Continuity and Differentiability', *CD, 'Example 28',
   "Let f(x) = |cos x|. Then",
   ["f is everywhere differentiable",
    "f is everywhere continuous but not differentiable at x = n&pi;, "
    "n &isin; Z",
    "f is everywhere continuous but not differentiable at "
    "x = (2n + 1)&pi;/2, n &isin; Z",
    "none of these"], 3,
   "|cos x| has a corner wherever cos x crosses zero and the modulus folds it "
   "back up &mdash; that is at the odd multiples of &pi;/2. At x = n&pi; the "
   "cosine is at &plusmn;1 and the graph is smooth.",
   why="A modulus creates a corner only where the inside function <i>changes "
       "sign</i>, not where it is largest."),
 X(M, 'Limits, Continuity and Differentiability', *CD, 'Example 24',
   "The function f(x) = (sin x)/x + cos x for x &ne; 0, and f(x) = k for "
   "x = 0, is continuous at x = 0. Then the value of k is",
   ["3", "2", "1", "1.5"], 2,
   "Continuity at 0 needs k to equal the limit: "
   "(sin x)/x &rarr; 1 and cos x &rarr; 1, so k = 2.",
   why="Both terms contribute. Taking only the standard limit (sin x)/x gives "
       "1, which is option 3."),
 X(M, 'Probability', *PR, 'Example 13',
   "Let A and B be two events. If P(A) = 0.2, P(B) = 0.4 and "
   "P(A &cup; B) = 0.6, then P(A | B) is equal to",
   ["0.8", "0.5", "0.3", "0"], 4,
   "P(A &cup; B) = P(A) + P(B) &minus; P(A &cap; B) gives "
   "0.6 = 0.6 &minus; P(A &cap; B), so P(A &cap; B) = 0 and "
   "P(A | B) = 0/0.4 = 0.",
   why="The numbers are chosen so the two events are mutually exclusive. "
       "Spotting that P(A) + P(B) already equals P(A &cup; B) ends the "
       "question."),
 X(M, 'Probability', *PR, 'Example 14',
   "Let A and B be two events such that P(A) = 0.6, P(B) = 0.2 and "
   "P(A | B) = 0.5. Then P(A&prime; | B&prime;) equals",
   ["1/10", "3/10", "3/8", "6/7"], 3,
   "P(A &cap; B) = 0.5 &times; 0.2 = 0.1, so "
   "P(A &cup; B) = 0.6 + 0.2 &minus; 0.1 = 0.7. Then "
   "P(A&prime; | B&prime;) = P(A&prime; &cap; B&prime;)/P(B&prime;) = "
   "(1 &minus; 0.7)/(1 &minus; 0.2) = 0.3/0.8 = 3/8.",
   why="A&prime; &cap; B&prime; is the complement of A &cup; B, by De "
       "Morgan. That is the step that turns this into arithmetic."),
 X(M, 'Probability', *PR, 'Example 16',
   "Let X be a discrete random variable taking the values 30, 10 and "
   "&minus;10 with probabilities 1/5, 3/10 and 1/2 respectively. Then E(X) is "
   "equal to",
   ["6", "4", "3", "&minus;5"], 2,
   "E(X) = 30(1/5) + 10(3/10) &minus; 10(1/2) = 6 + 3 &minus; 5 = 4.",
   why="Check the probabilities sum to 1 before computing &mdash; "
       "1/5 + 3/10 + 1/2 = 1 here, so nothing is missing."),
 X(M, 'Matrices and Determinants', *DT, 'Example 11',
   "If x, y &isin; R, then the determinant with rows "
   "(cos x, &minus;sin x, 1), (sin x, cos x, 1) and "
   "(cos(x + y), &minus;sin(x + y), 0) lies in the interval",
   ["[&minus;&radic;2, &radic;2]", "[&minus;1, 1]",
    "[&minus;&radic;2, 1]", "[&minus;1, &minus;&radic;2]"], 1,
   "Applying R&#8323; &rarr; R&#8323; &minus; cos y&middot;R&#8321; + "
   "sin y&middot;R&#8322; makes the third row (0, 0, sin y &minus; cos y). "
   "Expanding along it gives &#916; = sin y &minus; cos y = "
   "&radic;2 sin(y &minus; &pi;/4), which runs over "
   "[&minus;&radic;2, &radic;2].",
   why="a sin&theta; + b cos&theta; always has range "
       "[&minus;&radic;(a&sup2;+b&sup2;), &radic;(a&sup2;+b&sup2;)]. Here "
       "that is &radic;2, and option 4 is not even an interval."),
]

ALL = _ALL
