# -*- coding: utf-8 -*-
"""Mock Paper 1 -- Mathematics.  20 Section A + 5 Section B."""
import math
from paper_lib import Q, N, pick

M = 'Mathematics'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(M, 'Vector Algebra',
   "If a&#8407; = &icirc; + 2&jcirc; &minus; k&#770; and b&#8407; = "
   "2&icirc; &minus; &jcirc; + 3k&#770;, then the projection of a&#8407; on "
   "b&#8407; is",
   ["&minus;3/&radic;14", "3/&radic;14", "&minus;3/&radic;6",
    "3/&radic;6"], 1,
   "a&#8407;&middot;b&#8407; = 2 &minus; 2 &minus; 3 = &minus;3 and "
   "|b&#8407;| = &radic;(4 + 1 + 9) = &radic;14. The projection of a&#8407; on "
   "b&#8407; is (a&#8407;&middot;b&#8407;)/|b&#8407;| = &minus;3/&radic;14.",
   trap="Divide by the magnitude of the vector you are projecting <i>onto</i>. "
        "Using |a&#8407;| = &radic;6 gives option 3.",
   chk=lambda: pick(-3/14**0.5, [-3/14**0.5, 3/14**0.5, -3/6**0.5, 3/6**0.5])),
 Q(M, 'Vector Algebra',
   "The vectors a&#8407; = &icirc; + &jcirc; + k&#770;, b&#8407; = "
   "2&icirc; + &lambda;&jcirc; + 3k&#770; and c&#8407; = "
   "3&icirc; + 2&jcirc; + 4k&#770; are coplanar when &lambda; equals",
   ["1", "2", "3", "4"], 1,
   "Coplanar means the scalar triple product vanishes. Expanding the "
   "determinant with rows (1, 1, 1), (2, &lambda;, 3), (3, 2, 4): "
   "1(4&lambda; &minus; 6) &minus; 1(8 &minus; 9) + 1(4 &minus; 3&lambda;) "
   "= 4&lambda; &minus; 6 + 1 + 4 &minus; 3&lambda; = &lambda; &minus; 1. "
   "Setting that to zero gives &lambda; = 1.",
   trap="The scalar triple product is a volume: zero volume means the three "
        "vectors lie in one plane. That is why the condition is a determinant "
        "and not a dot product.",
   chk=lambda: [L for L in (1,2,3,4)
                if abs(1*(4*L-6) - 1*(8-9) + 1*(4-3*L)) < 1e-12][0]),
 Q(M, 'Three Dimensional Geometry',
   "The distance of the point (1, 2, 3) from the plane "
   "2x &minus; y + 2z = 9 is",
   ["1", "2", "3", "0"], 1,
   "|2(1) &minus; 2 + 2(3) &minus; 9|/&radic;(4 + 1 + 4) = "
   "|2 &minus; 2 + 6 &minus; 9|/3 = 3/3 = 1.",
   trap="Put the plane in the form ax + by + cz &minus; d = 0 before "
        "substituting. Leaving the 9 on the right-hand side loses the sign.",
   chk=lambda: pick(abs(2*1-2+2*3-9)/(4+1+4)**0.5, [1, 2, 3, 0])),
 Q(M, 'Conic Sections',
   "The eccentricity of the ellipse 9x&sup2; + 16y&sup2; = 144 is",
   ["&radic;7/4", "&radic;7/3", "3/4", "4/5"], 1,
   "Divide through by 144: x&sup2;/16 + y&sup2;/9 = 1, so a&sup2; = 16 and "
   "b&sup2; = 9. Then e = &radic;(1 &minus; b&sup2;/a&sup2;) = "
   "&radic;(1 &minus; 9/16) = &radic;7/4.",
   trap="a&sup2; is the <i>larger</i> denominator. Getting a and b the wrong "
        "way round makes 1 &minus; b&sup2;/a&sup2; negative.",
   chk=lambda: pick((1-9/16.0)**0.5, [7**0.5/4, 7**0.5/3, 0.75, 0.8])),
 Q(M, 'Conic Sections',
   "The length of the latus rectum of the hyperbola "
   "x&sup2;/9 &minus; y&sup2;/16 = 1 is",
   ["32/3", "16/3", "8/3", "9/2"], 1,
   "The latus rectum of a hyperbola is 2b&sup2;/a with a = 3 and b&sup2; = 16: "
   "2(16)/3 = 32/3.",
   trap="Same formula as for the ellipse, 2b&sup2;/a &mdash; but here b&sup2; "
        "is the number under the term that is being subtracted, and a is still "
        "under the positive one.",
   chk=lambda: pick(2*16/3.0, [32/3.0, 16/3.0, 8/3.0, 4.5])),
 Q(M, 'Conic Sections',
   "The line y = mx + 1 is a tangent to the parabola y&sup2; = 4x when m equals",
   ["1", "2", "1/2", "&minus;1"], 1,
   "The condition for y = mx + c to touch y&sup2; = 4ax is c = a/m. Here a = 1 "
   "and c = 1, so m = 1.",
   trap="Substituting and setting the discriminant to zero gets the same "
        "answer, but c = a/m is one line. It is worth memorising for each "
        "conic.",
   chk=lambda: pick(1.0/1, [1, 2, 0.5, -1])),
 Q(M, 'Matrices and Determinants',
   "If A is a 3 &times; 3 matrix with |A| = 4, then |2A| is",
   ["8", "12", "32", "64"], 3,
   "|kA| = k&#8319;|A| for an n &times; n matrix. Here "
   "2&sup3; &times; 4 = 32.",
   trap="The scalar multiplies <i>every</i> row, so it comes out n times, not "
        "once. 2 &times; 4 = 8 is option 1 for exactly that reason.",
   chk=lambda: pick(2**3*4, [8, 12, 32, 64])),
 Q(M, 'Matrices and Determinants',
   "If A is a non-singular 3 &times; 3 matrix with |A| = 5, then |adj A| is",
   ["5", "25", "125", "1/5"], 2,
   "|adj A| = |A|&#8319;&#8315;&sup1;. With n = 3 that is |A|&sup2; = 25.",
   trap="The exponent is n &minus; 1, not n. For a 3 &times; 3 it is 2, and "
        "that single number answers most adjugate questions.",
   chk=lambda: pick(5.0**2, [5, 25, 125, 0.2])),
 Q(M, 'Matrices and Determinants',
   "The system x + y + z = 6, x + 2y + 3z = 10, x + 2y + &lambda;z = 12 has no "
   "solution when &lambda; equals",
   ["1", "2", "3", "4"], 3,
   "Subtracting the second equation from the third gives "
   "(&lambda; &minus; 3)z = 2. If &lambda; = 3 the left side is zero and the "
   "right is not, so the system is inconsistent.",
   trap="&lambda; = 3 gives <i>no</i> solution here; it would give infinitely "
        "many only if the right-hand sides matched too. Check the constants, "
        "not just the determinant.",
   chk=lambda: pick(3.0, [1, 2, 3, 4])),
 Q(M, 'Limits, Continuity and Differentiability',
   "lim<sub>x&rarr;0</sub> (sin 3x)/(tan 5x) equals",
   ["3/5", "5/3", "1", "15"], 1,
   "Divide numerator and denominator by x: (sin 3x)/x &rarr; 3 and "
   "(tan 5x)/x &rarr; 5, so the limit is 3/5.",
   trap="sin 3x &rarr; 3x and tan 5x &rarr; 5x only for <i>small</i> x. Both "
        "standard limits are about the argument going to zero, not about the "
        "coefficient.",
   chk=lambda: pick(3/5.0, [0.6, 5/3.0, 1, 15])),
 Q(M, 'Limits, Continuity and Differentiability',
   "The function f(x) = |x &minus; 2| is",
   ["continuous and differentiable at x = 2",
    "continuous at x = 2 but not differentiable there",
    "differentiable at x = 2 but not continuous there",
    "neither continuous nor differentiable at x = 2"], 2,
   "The two one-sided limits both give 0 at x = 2, so f is continuous. But the "
   "left derivative is &minus;1 and the right derivative is +1, so there is a "
   "corner and no derivative.",
   trap="Differentiability implies continuity, never the other way round, which "
        "is why option 3 is impossible for any function."),
 Q(M, 'Complex Numbers and Quadratic Equations',
   "If &omega; is a non-real cube root of unity, then "
   "(1 + &omega; &minus; &omega;&sup2;)&#8311; equals",
   ["128&omega;", "&minus;128&omega;", "128&omega;&sup2;",
    "&minus;128&omega;&sup2;"], 4,
   "1 + &omega; + &omega;&sup2; = 0 gives 1 + &omega; = &minus;&omega;&sup2;, "
   "so 1 + &omega; &minus; &omega;&sup2; = &minus;&omega;&sup2; &minus; "
   "&omega;&sup2; = &minus;2&omega;&sup2;. Raising to the seventh power: "
   "(&minus;2)&#8311;(&omega;&sup2;)&#8311; = "
   "&minus;128&omega;&sup1;&#8308;. Since &omega;&sup3; = 1 and 14 leaves "
   "remainder 2 on division by 3, &omega;&sup1;&#8308; = &omega;&sup2;. The "
   "value is &minus;128&omega;&sup2;.",
   trap="Two sign slips are on offer: 1 + &omega; is &minus;&omega;&sup2;, not "
        "+&omega;&sup2;, and (&minus;2)&#8311; is negative. Reduce the "
        "exponent of &omega; modulo 3 only at the end.",
   chk=lambda: (lambda w: [k for k, v in enumerate(
                   [128*w, -128*w, 128*w**2, -128*w**2], 1)
                   if abs((1 + w - w**2)**7 - v) < 1e-6][0])(
                   complex(-0.5, 3**0.5/2))),
 Q(M, 'Complex Numbers and Quadratic Equations',
   "If the roots of x&sup2; &minus; px + q = 0 differ by 1, then",
   ["p&sup2; = 4q + 1", "p&sup2; = 4q &minus; 1", "p&sup2; = q + 1",
    "p&sup2; = 2q + 1"], 1,
   "(&alpha; &minus; &beta;)&sup2; = (&alpha; + &beta;)&sup2; &minus; "
   "4&alpha;&beta; = p&sup2; &minus; 4q. The difference is 1, so "
   "p&sup2; &minus; 4q = 1.",
   trap="Never solve for the roots. The identity turns sum and product straight "
        "into the difference.",
   chk=lambda: pick(1.0, [1, -1, 0, 0.5]) ),
 Q(M, 'Sets, Relations and Functions',
   "The number of one-one functions from a set with 3 elements to a set with 5 "
   "elements is",
   ["60", "125", "243", "10"], 1,
   "Each of the three elements must go to a different image: "
   "5 &times; 4 &times; 3 = 60.",
   trap="5&sup3; = 125 counts <i>all</i> functions, injective or not. "
        "One-one removes the repeats.",
   chk=lambda: pick(5*4*3, [60, 125, 243, 10])),
 Q(M, 'Sets, Relations and Functions',
   "The domain of f(x) = &radic;(4 &minus; x&sup2;) + 1/(x &minus; 1) is",
   ["[&minus;2, 2]", "[&minus;2, 2] &minus; {1}", "(&minus;2, 2)",
    "(&minus;&infin;, 2]"], 2,
   "The square root needs 4 &minus; x&sup2; &ge; 0, so "
   "&minus;2 &le; x &le; 2; the fraction needs x &ne; 1. The domain is the "
   "intersection.",
   trap="Two conditions, and the answer is where <i>both</i> hold. Forgetting "
        "the excluded point is what option 1 is for."),
 Q(M, 'Sequences and Series',
   "The sum of the first 20 terms of an AP whose 4th term is 11 and 9th term is "
   "26 is",
   ["610", "620", "630", "640"], 1,
   "a + 3d = 11 and a + 8d = 26 give 5d = 15, so d = 3 and a = 2. Then "
   "S&#8322;&#8320; = 10(2(2) + 19(3)) = 10(61) = 610.",
   trap="S&#8345; = (n/2)[2a + (n&minus;1)d]. Writing (n&minus;1)d as nd is the "
        "usual slip and gives 640.",
   chk=lambda: pick(10*(2*2 + 19*3), [610, 620, 630, 640])),
 Q(M, 'Definite Integration and Areas',
   "&int;<sub>0</sub><sup>&pi;/2</sup> sin&sup2;x dx equals",
   ["&pi;/2", "&pi;/4", "1", "&pi;"], 2,
   "Over 0 to &pi;/2 the integrals of sin&sup2;x and cos&sup2;x are equal by "
   "the reflection property, and together they give "
   "&int;1 dx = &pi;/2. So each is &pi;/4.",
   trap="The reflection property &int;&#8320;&#7491; f(x) dx = "
        "&int;&#8320;&#7491; f(a&minus;x) dx is worth reaching for before any "
        "half-angle substitution."),
 Q(M, 'Trigonometry and Inverse Trigonometry',
   "The value of tan&#8315;&sup1;(1) + tan&#8315;&sup1;(2) + "
   "tan&#8315;&sup1;(3) is",
   ["&pi;/2", "&pi;", "3&pi;/4", "2&pi;/3"], 2,
   "tan&#8315;&sup1;2 + tan&#8315;&sup1;3 = &pi; + tan&#8315;&sup1;((2+3)/"
   "(1&minus;6)) = &pi; &minus; &pi;/4, because the product 2 &times; 3 "
   "exceeds 1. Adding tan&#8315;&sup1;1 = &pi;/4 gives &pi;.",
   trap="The addition formula needs the &pi; correction when xy &gt; 1. "
        "Omitting it gives 0 instead of &pi;.",
   chk=lambda: pick(math.atan(1)+math.atan(2)+math.atan(3), [math.pi/2, math.pi, 3*math.pi/4, 2*math.pi/3])),
 Q(M, 'Probability',
   "A fair die is rolled twice. The probability that the sum is 8, given that "
   "the first roll shows 3, is",
   ["1/6", "5/36", "1/9", "1/4"], 1,
   "Given the first is 3, only the second roll matters, and it must be 5. The "
   "probability is 1/6.",
   trap="Conditioning has already fixed the first roll, so the sample space is "
        "six outcomes, not thirty-six. 5/36 is the unconditional answer.",
   chk=lambda: pick(1/6.0, [1/6.0, 5/36.0, 1/9.0, 0.25])),
 Q(M, 'Straight Lines',
   "The lines 2x + 3y = 5 and 4x + 6y = 11 are",
   ["perpendicular", "parallel and distinct", "coincident",
    "intersecting at exactly one point"], 2,
   "The second equation is twice the first on the left but not on the right "
   "(10 &ne; 11), so the slopes match and the lines never meet.",
   trap="Coincident needs <i>all three</i> ratios equal: 2/4 = 3/6 = 5/11 "
        "fails on the last."),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(M, 'Binomial Theorem',
   "The coefficient of x&#8309; in the expansion of (1 + x)&sup1;&#8304; is "
   "______.",
   252, "The general term is &sup1;&#8304;C<sub>r</sub>x&#7504;, so the "
        "coefficient of x&#8309; is &sup1;&#8304;C&#8325; = 252.",
   trap="&sup1;&#8304;C&#8325; is the middle and therefore the greatest "
        "coefficient in this expansion &mdash; a useful check that you have "
        "not slipped a term.",
   chk=lambda: math.comb(10, 5)),
 N(M, 'Circles',
   "The radius of the circle x&sup2; + y&sup2; &minus; 4x + 6y &minus; 12 = 0 "
   "is ______.",
   5, "Centre (&minus;g, &minus;f) = (2, &minus;3) and radius "
      "&radic;(g&sup2; + f&sup2; &minus; c) = "
      "&radic;(4 + 9 + 12) = &radic;25 = 5.",
   trap="c carries its own sign. Here c = &minus;12, so &minus;c adds 12; "
       "subtracting it instead gives &radic;1 = 1.",
   chk=lambda: math.sqrt((-2)**2 + 3**2 - (-12))),
 N(M, 'Statistics',
   "The variance of the first 10 natural numbers is ______ (to two decimal "
   "places).",
   8.25, "For 1 to n the variance is (n&sup2; &minus; 1)/12 = "
         "(100 &minus; 1)/12 = 8.25.",
   tol=0.01,
   trap="That closed form is for the first n natural numbers only. Applying it "
        "to an arbitrary AP needs the extra factor d&sup2;.",
   chk=lambda: (10**2 - 1)/12.0),
 N(M, 'Application of Derivatives',
   "The maximum value of f(x) = x&sup3; &minus; 3x on the interval "
   "[&minus;2, 2] is ______.",
   2, "f&prime;(x) = 3x&sup2; &minus; 3 = 0 at x = &plusmn;1. Evaluating: "
      "f(&minus;2) = &minus;2, f(&minus;1) = 2, f(1) = &minus;2, f(2) = 2. The "
      "largest is 2.",
   trap="On a closed interval the maximum can sit at an <b>endpoint</b>. Here "
        "it is attained twice, at x = &minus;1 and at x = 2.",
   chk=lambda: max(x**3 - 3*x for x in (-2, -1, 1, 2))),
 N(M, 'Permutations and Combinations',
   "The number of ways in which the letters of the word BANANA can be arranged "
   "is ______.",
   60, "Six letters with three A's and two N's: "
       "6!/(3! &times; 2!) = 720/12 = 60.",
   trap="Divide by the factorial of each repeat count separately, then "
        "multiply those factorials together. Dividing by 5! because there are "
        "five repeated letters in total gives 6.",
   chk=lambda: math.factorial(6)//(math.factorial(3)*math.factorial(2))),
]
