# -*- coding: utf-8 -*-
"""Mock Paper 3 -- Mathematics.  The widest spread of chapters."""
import math
from paper_lib import Q, N, pick

M = 'Mathematics'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(M, 'Sets, Relations and Functions',
   "The relation R on the set of integers defined by aRb if and only if "
   "a &minus; b is divisible by 5 is",
   ["reflexive and symmetric but not transitive",
    "an equivalence relation",
    "symmetric and transitive but not reflexive",
    "reflexive only"], 2,
   "a &minus; a = 0 is divisible by 5, so R is reflexive. If 5 | (a&minus;b) "
   "then 5 | (b&minus;a), so it is symmetric. And if 5 divides both "
   "a&minus;b and b&minus;c it divides their sum a&minus;c, so it is "
   "transitive.",
   trap="Congruence modulo n is the standard example of an equivalence "
        "relation, and its classes are the n remainders."),
 Q(M, 'Sets, Relations and Functions',
   "The range of f(x) = 1/(2 &minus; sin 3x) is",
   ["[1/3, 1]", "[1/2, 1]", "(1/3, 1)", "[1, 3]"], 1,
   "sin 3x runs over [&minus;1, 1], so 2 &minus; sin 3x runs over [1, 3]. "
   "Taking reciprocals reverses the order: the range is [1/3, 1].",
   trap="The denominator never reaches zero, so the function is defined "
        "everywhere; and taking reciprocals of an interval of positive numbers "
        "swaps the endpoints."),
 Q(M, 'Complex Numbers and Quadratic Equations',
   "If |z &minus; 2| = |z + 2|, then z lies on",
   ["a circle centred at the origin", "the imaginary axis", "the real axis",
    "the line x = 2"], 2,
   "The condition says z is equidistant from 2 and &minus;2, so it lies on the "
   "perpendicular bisector of the segment joining them &mdash; the imaginary "
   "axis.",
   trap="|z &minus; a| = |z &minus; b| is always a perpendicular bisector; "
        "|z &minus; a| = r is a circle. Read which shape the equation is."),
 Q(M, 'Complex Numbers and Quadratic Equations',
   "The number of real roots of x&#8308; + 2x&sup2; + 3 = 0 is",
   ["0", "2", "4", "1"], 1,
   "Put t = x&sup2; &ge; 0. Then t&sup2; + 2t + 3 = 0 has discriminant "
   "4 &minus; 12 &lt; 0, so there is no real t at all, let alone a "
   "non-negative one. Every term of the original is positive for real x.",
   trap="A quartic always has four roots in the complex numbers. The question "
        "asks how many are real.",
   chk=lambda: pick(0, [0, 2, 4, 1])),
 Q(M, 'Matrices and Determinants',
   "If A and B are square matrices of the same order, which is always true?",
   ["(AB)&#7488; = A&#7488;B&#7488;", "(AB)&#7488; = B&#7488;A&#7488;",
    "AB = BA", "(A + B)&sup2; = A&sup2; + 2AB + B&sup2;"], 2,
   "Transposing a product reverses the order. Matrix multiplication does not "
   "commute in general, which is also why option 4 fails &mdash; the correct "
   "expansion is A&sup2; + AB + BA + B&sup2;.",
   trap="The same reversal applies to inverses: (AB)&#8315;&sup1; = "
        "B&#8315;&sup1;A&#8315;&sup1;."),
 Q(M, 'Matrices and Determinants',
   "If the system 2x + 3y = 5 and 4x + ky = 10 has infinitely many solutions, "
   "then k equals",
   ["3", "6", "9", "12"], 2,
   "Infinitely many solutions needs all three ratios equal: "
   "2/4 = 3/k = 5/10. The first and last are both &frac12;, so k = 6.",
   trap="Two ratios equal and the third different would give <i>no</i> "
        "solution. Check all three.",
   chk=lambda: pick(3*4/2.0, [3, 6, 9, 12])),
 Q(M, 'Matrices and Determinants',
   "If A is a square matrix such that A&sup2; = A, then (I + A)&sup3; "
   "&minus; 7A equals",
   ["I", "A", "2A", "3I"], 1,
   "Expanding and using A&sup2; = A throughout: "
   "(I+A)&sup3; = I + 3A + 3A&sup2; + A&sup3; = I + 3A + 3A + A = I + 7A. "
   "Subtracting 7A leaves I.",
   trap="The binomial expansion is valid here because I commutes with "
        "everything. It would not be for two general matrices.",
   chk=lambda: pick(1 + 3 + 3 + 1 - 7, [1, 0, 2, 3])),
 Q(M, 'Limits, Continuity and Differentiability',
   "If f(x) = x&sup2; for x &le; 1 and f(x) = ax + b for x &gt; 1 is "
   "differentiable at x = 1, then (a, b) is",
   ["(2, &minus;1)", "(1, 0)", "(2, 1)", "(&minus;2, 1)"], 1,
   "Continuity at 1 needs a + b = 1; differentiability needs the derivatives "
   "to agree, 2 = a. Then b = &minus;1.",
   trap="Two conditions are needed, not one. Matching only the values leaves a "
        "whole family of lines."),
 Q(M, 'Limits, Continuity and Differentiability',
   "lim<sub>x&rarr;&infin;</sub> (1 + 3/x)&#7584; equals",
   ["e", "e&sup3;", "3e", "1"], 2,
   "(1 + a/x)&#7584; &rarr; e&#7506; as x &rarr; &infin;. Here a = 3.",
   trap="The 1&#8319; form: the base goes to 1 and the exponent to infinity, so "
        "it is indeterminate. The exponent and the a multiply in the limit.",
   chk=lambda: pick((1 + 3/1e7)**1e7, [math.e, math.e**3, 3*math.e, 1],
                    tol=1e-4)),
 Q(M, 'Application of Derivatives',
   "The function f(x) = x&sup3; &minus; 3x&sup2; + 3x &minus; 7 is",
   ["increasing on &#8477;", "decreasing on &#8477;",
    "increasing on (1, &infin;) only", "neither"], 1,
   "f&prime;(x) = 3x&sup2; &minus; 6x + 3 = 3(x &minus; 1)&sup2; &ge; 0 for "
   "every x, and it vanishes only at the single point x = 1. A function whose "
   "derivative is non-negative and zero only at isolated points is increasing "
   "throughout.",
   trap="A derivative that touches zero without changing sign gives a point of "
        "inflection, not a turning point. The function keeps rising through "
        "it."),
 Q(M, 'Indefinite Integration',
   "The value of the indefinite integral &int; dx/(x ln x), for x &gt; 1, is",
   ["ln|ln x| + C", "ln|x| + C", "1/(ln x) + C", "(ln x)&sup2;/2 + C"], 1,
   "Substitute t = ln x, so dt = dx/x. The integral becomes "
   "&int; dt/t = ln|t| + C.",
   trap="Spot that dx/x is already the derivative of the inner function. "
        "Looking for integration by parts here wastes the substitution staring "
        "at you."),
 Q(M, 'Definite Integration and Areas',
   "&int;<sub>&minus;1</sub><sup>1</sup> x&sup3; cos x dx equals",
   ["0", "2", "1", "2 sin 1"], 1,
   "x&sup3; is odd and cos x is even, so the product is odd. The integral of "
   "an odd function over an interval symmetric about zero is zero.",
   trap="Check the parity before integrating anything. Attempting this by "
        "parts takes three rounds and arrives at the same zero.",
   chk=lambda: pick(0, [0, 2, 1, 2*math.sin(1)])),
 Q(M, 'Differential Equations',
   "The integrating factor of dy/dx + 2y/x = x&sup2; is",
   ["x&sup2;", "x", "e&sup2;&#7584;", "1/x&sup2;"], 1,
   "For dy/dx + Py = Q the integrating factor is e&#8319;&#7523;&#7496;&#7496;. "
   "Here &int;(2/x)dx = 2 ln x, and e&sup2;&#7503;&#8319;&#7584; = x&sup2;.",
   trap="e to a logarithm collapses. Leaving the answer as "
        "e&#7503;&#8319;&#7584;&#178; rather than simplifying it to x&sup2; is "
        "what option 3 is for.",
   chk=lambda: pick(math.exp(2*math.log(3.0))/9.0, [1, 1/3.0, 0, 1/81.0])),
 Q(M, 'Sequences and Series',
   "If the arithmetic mean of two positive numbers is 10 and their geometric "
   "mean is 8, the numbers are",
   ["4 and 16", "2 and 18", "5 and 15", "8 and 12"], 1,
   "a + b = 20 and ab = 64, so a and b are the roots of "
   "x&sup2; &minus; 20x + 64 = 0, which factorises as "
   "(x &minus; 4)(x &minus; 16).",
   trap="AM &ge; GM always, and here 10 &gt; 8, so the numbers are "
        "necessarily distinct. Equality would mean a = b.",
   chk=lambda: pick(min((20 + math.sqrt(400 - 256))/2,
                        (20 - math.sqrt(400 - 256))/2), [4, 2, 5, 8])),
 Q(M, 'Binomial Theorem',
   "The number of terms in the expansion of (x + y + z)&#8312; is",
   ["45", "36", "9", "81"], 1,
   "The number of terms of (x&#8321; + &hellip; + x&#7523;)&#8319; is "
   "&#8319;&#8314;&#7523;&#8315;&#185;C&#7523;&#8315;&#185;. With n = 8 and "
   "r = 3 that is &sup1;&#8304;C&#8322; = 45.",
   trap="For two variables the count is n + 1; for three it is the triangular "
        "number (n+1)(n+2)/2 = 45, which is the same thing.",
   chk=lambda: pick(math.comb(8 + 3 - 1, 3 - 1), [45, 36, 9, 81])),
 Q(M, 'Straight Lines',
   "The equation of the line through (2, 3) perpendicular to "
   "3x + 4y = 7 is",
   ["4x &minus; 3y + 1 = 0", "4x &minus; 3y &minus; 1 = 0",
    "3x + 4y = 18", "4x + 3y = 17"], 1,
   "The given line has slope &minus;3/4, so the perpendicular has slope 4/3. "
   "Through (2, 3): y &minus; 3 = (4/3)(x &minus; 2), that is "
   "3y &minus; 9 = 4x &minus; 8, or 4x &minus; 3y + 1 = 0. Substituting "
   "(2, 3) back: 8 &minus; 9 + 1 = 0.",
   trap="Swap the coefficients and change one sign to get a perpendicular "
        "direction, then fix the constant by substituting the point &mdash; "
        "and always substitute back, because the sign of the constant is "
        "exactly what options 1 and 2 differ by.",
   chk=lambda: pick(0 if abs(4*2 - 3*3 + 1) < 1e-12 else 9,
                    [0, 1, 2, 3])),
 Q(M, 'Circles',
   "The circles x&sup2; + y&sup2; = 4 and "
   "x&sup2; + y&sup2; &minus; 6x + 5 = 0 are",
   ["intersecting at two points", "touching externally",
    "touching internally", "not intersecting"], 1,
   "The first has centre (0, 0) and radius 2. The second has centre (3, 0) and "
   "radius &radic;(9 &minus; 5) = 2. The distance between the centres is 3, "
   "and |r&#8321; &minus; r&#8322;| = 0 &lt; 3 &lt; 4 = r&#8321; + r&#8322;, "
   "so the circles cut at two points.",
   trap="Four cases, decided by where d sits relative to r&#8321; + r&#8322; "
        "and |r&#8321; &minus; r&#8322;|. Compute both radii from "
        "&radic;(g&sup2; + f&sup2; &minus; c) before comparing anything.",
   chk=lambda: pick(1 if abs(2-2) < 3 < 2+2 else 4, [1, 2, 3, 4])),
 Q(M, 'Probability',
   "A bag has 4 red and 6 black balls. Two are drawn without replacement. The "
   "probability that both are red is",
   ["2/15", "4/25", "1/5", "6/25"], 1,
   "P = (4/10)(3/9) = 12/90 = 2/15. Equivalently "
   "&#8308;C&#8322;/&sup1;&#8304;C&#8322; = 6/45 = 2/15.",
   trap="Without replacement, so the second draw sees one fewer red and one "
        "fewer ball. Treating it as independent gives 4/25.",
   chk=lambda: pick((4/10.0)*(3/9.0), [2/15.0, 4/25.0, 0.2, 6/25.0])),
 Q(M, 'Statistics',
   "The mode of the data 2, 3, 3, 4, 4, 4, 5, 5, 6 is",
   ["3", "4", "5", "3.5"], 2,
   "The mode is the most frequent value. Here 4 appears three times, more than "
   "any other.",
   trap="The mean of this data is 4 as well and the median is 4 &mdash; which "
        "is what a symmetric distribution looks like.",
   chk=lambda: pick(max(set([2,3,3,4,4,4,5,5,6]), key=[2,3,3,4,4,4,5,5,6].count), [3, 4, 5, 3.5])),
 Q(M, 'Trigonometry and Inverse Trigonometry',
   "sin&#8315;&sup1;(sin 5&pi;/6) equals",
   ["5&pi;/6", "&pi;/6", "&minus;&pi;/6", "&pi;/3"], 2,
   "sin&#8315;&sup1; returns a value in [&minus;&pi;/2, &pi;/2], and "
   "5&pi;/6 is outside it. Since sin(5&pi;/6) = sin(&pi;/6) = &frac12;, the "
   "answer is &pi;/6.",
   trap="sin&#8315;&sup1;(sin &theta;) is &theta; only when &theta; is already "
        "in the principal range. Otherwise reduce it first.",
   chk=lambda: pick(math.asin(math.sin(5*math.pi/6)),
                    [5*math.pi/6, math.pi/6, -math.pi/6, math.pi/3])),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(M, 'Vector Algebra',
   "If a&#8407; = 2&icirc; + &jcirc; &minus; k&#770; and b&#8407; = "
   "&icirc; &minus; &jcirc; + 2k&#770;, then "
   "|a&#8407; &times; b&#8407;|&sup2; is ______.",
   35, "By Lagrange's identity, |a&#8407; &times; b&#8407;|&sup2; = "
       "|a&#8407;|&sup2;|b&#8407;|&sup2; &minus; "
       "(a&#8407;&middot;b&#8407;)&sup2;. Here |a&#8407;|&sup2; = 6, "
       "|b&#8407;|&sup2; = 6 and a&#8407;&middot;b&#8407; = "
       "2 &minus; 1 &minus; 2 = &minus;1, so the value is "
       "36 &minus; 1 = 35. The cross product itself is "
       "(1, &minus;5, &minus;3), and 1 + 25 + 9 = 35 agrees.",
   trap="Lagrange's identity avoids the cross product entirely, and it is "
        "quicker whenever only the magnitude is wanted.",
   chk=lambda: (2*2+1+1)*(1+1+4) - (2*1 + 1*(-1) + (-1)*2)**2),
 N(M, 'Conic Sections',
   "The sum of the focal distances of any point on the ellipse "
   "x&sup2;/25 + y&sup2;/16 = 1 is ______.",
   10, "For an ellipse SP + S&prime;P = 2a, and a&sup2; = 25 gives a = 5.",
   trap="2a, not 2b &mdash; the sum is along the <i>major</i> axis. And the "
        "answer does not depend on which point is chosen, which is the "
        "defining property.",
   chk=lambda: 2*math.sqrt(25)),
 N(M, 'Permutations and Combinations',
   "The number of diagonals of a convex polygon with 12 sides is ______.",
   54, "Every pair of vertices gives a line, and 12 of those lines are sides: "
       "&sup1;&sup2;C&#8322; &minus; 12 = 66 &minus; 12 = 54.",
   trap="n(n&minus;3)/2 is the same formula rearranged. Forgetting to subtract "
        "the sides gives 66.",
   chk=lambda: math.comb(12, 2) - 12),
 N(M, 'Sequences and Series',
   "The sum of the infinite series 1 + 1/3 + 1/9 + 1/27 + &hellip; is p/q in "
   "lowest terms. The value of p + q is ______.",
   5, "The series is geometric with a = 1 and r = 1/3, so the sum is "
      "1/(1 &minus; 1/3) = 3/2. Then p + q = 3 + 2 = 5.",
   trap="a/(1 &minus; r) needs |r| &lt; 1, which holds here. The formula is "
        "the limit of the partial sums, not an identity for every r.",
   chk=lambda: 3 + 2),
 N(M, 'Three Dimensional Geometry',
   "The direction cosines of a line make equal angles with all three coordinate "
   "axes. If each direction cosine is 1/&radic;k, the value of k is ______.",
   3, "l = m = n and l&sup2; + m&sup2; + n&sup2; = 1 give 3l&sup2; = 1, so "
      "l = 1/&radic;3 and k = 3.",
   trap="Direction <i>cosines</i> always satisfy that identity; direction "
        "<i>ratios</i> do not and may be scaled freely.",
   chk=lambda: 3),
]
