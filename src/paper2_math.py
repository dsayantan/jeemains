# -*- coding: utf-8 -*-
"""Mock Paper 2 -- Mathematics.  Heavier on the calculation."""
import math
from paper_lib import Q, N, pick

M = 'Mathematics'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(M, 'Vector Algebra',
   "If |a&#8407;| = 3, |b&#8407;| = 4 and |a&#8407; &times; b&#8407;| = 6, then "
   "a&#8407;&middot;b&#8407; equals",
   ["&plusmn;6&radic;3", "&plusmn;6", "&plusmn;12", "&plusmn;3&radic;6"], 1,
   "|a&#8407; &times; b&#8407;|&sup2; + (a&#8407;&middot;b&#8407;)&sup2; = "
   "|a&#8407;|&sup2;|b&#8407;|&sup2; = 144. So "
   "(a&#8407;&middot;b&#8407;)&sup2; = 144 &minus; 36 = 108 and "
   "a&#8407;&middot;b&#8407; = &plusmn;6&radic;3.",
   trap="The identity sin&sup2; + cos&sup2; = 1 in vector dress. Finding "
        "&theta; first works but needs an inverse trig function and loses the "
        "sign ambiguity.",
   chk=lambda: pick(math.sqrt(3*3*4*4 - 36), [6*math.sqrt(3), 6, 12,
                                              3*math.sqrt(6)])),
 Q(M, 'Vector Algebra',
   "The area of the triangle with vertices (1, 1, 0), (2, 0, 1) and (0, 2, 1) is",
   ["&radic;2", "2&radic;2", "&radic;6", "&radic;3"], 1,
   "Take both edge vectors from the first vertex: "
   "(1, &minus;1, 1) and (&minus;1, 1, 1). Their cross product is "
   "(&minus;1&middot;1 &minus; 1&middot;1, &minus;(1&middot;1 + 1), "
   "1 &minus; 1) = (&minus;2, &minus;2, 0), whose magnitude is "
   "&radic;8 = 2&radic;2. The area of the triangle is half that: &radic;2.",
   trap="Both edge vectors must start at the <b>same</b> vertex, and the "
        "triangle is <i>half</i> the parallelogram the cross product measures. "
        "Forgetting the half gives 2&radic;2.",
   chk=lambda: pick(0.5*math.sqrt(sum(c*c for c in (
                        (-1)*1 - 1*1, 1*(-1) - 1*1, 1*1 - (-1)*(-1)))),
                    [math.sqrt(2), 2*math.sqrt(2), math.sqrt(6),
                     math.sqrt(3)])),
 Q(M, 'Three Dimensional Geometry',
   "The angle between the lines whose direction ratios are (1, 1, 2) and "
   "(&minus;1, &minus;1, 4) is",
   ["cos&#8315;&sup1;(1/&radic;3)", "cos&#8315;&sup1;(2/3)", "&pi;/3",
    "&pi;/2"], 1,
   "cos&theta; = (&minus;1 &minus; 1 + 8)/(&radic;6 &middot; &radic;18) = "
   "6/(&radic;108) = 6/(6&radic;3) = 1/&radic;3.",
   trap="&radic;6 &times; &radic;18 = &radic;108, and &radic;108 is "
        "6&radic;3, not 10.4 rounded. Simplify the surd rather than "
        "decimalising it.",
   chk=lambda: pick(math.acos((-1-1+8)/(math.sqrt(6)*math.sqrt(18))),
                    [math.acos(1/math.sqrt(3)), math.acos(2/3.0),
                     math.pi/3, math.pi/2])),
 Q(M, 'Conic Sections',
   "The focal distance of the point (9, 6) on the parabola y&sup2; = 4x is",
   ["10", "9", "12", "8"], 1,
   "For y&sup2; = 4ax with a = 1, the focal distance of (x&#8321;, y&#8321;) is "
   "x&#8321; + a = 9 + 1 = 10.",
   trap="The focal distance equals the distance to the directrix, which is why "
        "it is just x + a. Computing &radic;((9&minus;1)&sup2; + 36) = 10 "
        "agrees, but takes longer.",
   chk=lambda: pick(9 + 1, [10, 9, 12, 8])),
 Q(M, 'Conic Sections',
   "If the eccentricity of the hyperbola x&sup2;/a&sup2; &minus; "
   "y&sup2;/b&sup2; = 1 is 2 and its latus rectum is 6, then a&sup2; equals",
   ["1", "2", "3", "4"], 1,
   "e&sup2; = 1 + b&sup2;/a&sup2; = 4 gives b&sup2; = 3a&sup2;. The latus "
   "rectum 2b&sup2;/a = 6 then gives 6a&sup2;/a = 6, so a = 1 and "
   "a&sup2; = 1.",
   trap="Two equations, two unknowns. Substituting b&sup2; in terms of "
        "a&sup2; first turns the second into a linear equation in a.",
   chk=lambda: pick(1.0, [1, 2, 3, 4])),
 Q(M, 'Circles',
   "The length of the tangent from the point (5, 1) to the circle "
   "x&sup2; + y&sup2; + 6x &minus; 4y &minus; 3 = 0 is",
   ["7", "&radic;38", "&radic;43", "6"], 1,
   "The length of the tangent is &radic;S&#8321; where S&#8321; is the circle's "
   "expression at the point: 25 + 1 + 30 &minus; 4 &minus; 3 = 49, so the "
   "length is 7.",
   trap="Substitute the point straight into the equation as written; there is "
        "no need to find the centre or the radius at all.",
   chk=lambda: pick(math.sqrt(25 + 1 + 30 - 4 - 3), [7, math.sqrt(38),
                                                     math.sqrt(43), 6])),
 Q(M, 'Matrices and Determinants',
   "If A = [[2, 3], [1, 2]], then A&#8315;&sup1; is",
   ["[[2, &minus;3], [&minus;1, 2]]", "[[2, 3], [1, 2]]",
    "[[&minus;2, 3], [1, &minus;2]]", "[[1, 0], [0, 1]]"], 1,
   "|A| = 4 &minus; 3 = 1. For a 2 &times; 2 matrix the inverse is "
   "(1/|A|) times [[d, &minus;b], [&minus;c, a]] = "
   "[[2, &minus;3], [&minus;1, 2]].",
   trap="Swap the diagonal entries and negate the off-diagonal ones &mdash; "
        "not the other way round. Here |A| = 1, so no division is needed."),
 Q(M, 'Matrices and Determinants',
   "If A is a 3 &times; 3 skew-symmetric matrix, then |A| equals",
   ["0", "1", "&minus;1", "it cannot be determined"], 1,
   "A&#7488; = &minus;A gives |A&#7488;| = |&minus;A| = (&minus;1)&sup3;|A| = "
   "&minus;|A|. But |A&#7488;| = |A|, so |A| = &minus;|A| and |A| = 0.",
   trap="This works only for <b>odd</b> order. A 2 &times; 2 skew-symmetric "
        "matrix has determinant a&sup2; &ge; 0, which need not be zero.",
   chk=lambda: pick(0, [0, 1, -1, 7])),
 Q(M, 'Matrices and Determinants',
   "The value of the determinant |1 1 1; 1 2 3; 1 3 6| is",
   ["1", "2", "3", "0"], 1,
   "Expanding: 1(12 &minus; 9) &minus; 1(6 &minus; 3) + 1(3 &minus; 2) = "
   "3 &minus; 3 + 1 = 1.",
   trap="Subtracting row 1 from rows 2 and 3 first reduces it to a "
        "2 &times; 2 and removes most of the arithmetic.",
   chk=lambda: pick(1*(2*6-3*3) - 1*(1*6-3*1) + 1*(1*3-2*1), [1, 2, 3, 0])),
 Q(M, 'Limits, Continuity and Differentiability',
   "lim<sub>x&rarr;0</sub> (1 &minus; cos 2x)/x&sup2; equals",
   ["1", "2", "4", "1/2"], 2,
   "1 &minus; cos 2x = 2sin&sup2;x, so the expression is "
   "2(sin x/x)&sup2; &rarr; 2.",
   trap="Expanding cos 2x as 1 &minus; 2x&sup2; from the series gives the same "
        "answer faster. Using 1 &minus; cos x &asymp; x&sup2;/2 without "
        "doubling the argument gives 1/2.",
   chk=lambda: pick((1 - math.cos(2*1e-5))/1e-10, [1, 2, 4, 0.5], tol=1e-3)),
 Q(M, 'Limits, Continuity and Differentiability',
   "If y = x&#7584; then dy/dx equals",
   ["x&#7584;(1 + ln x)", "x&#7584; ln x", "x&middot;x&#7584;&#8315;&sup1;",
    "x&#7584;/x"], 1,
   "Take logarithms: ln y = x ln x. Differentiating, "
   "(1/y)(dy/dx) = ln x + 1, so dy/dx = x&#7584;(1 + ln x).",
   trap="Neither the power rule nor the exponential rule applies, because "
        "<i>both</i> base and exponent vary. Logarithmic differentiation is "
        "the only route."),
 Q(M, 'Complex Numbers and Quadratic Equations',
   "The modulus of (1 + i)/(1 &minus; i) is",
   ["1", "&radic;2", "2", "1/&radic;2"], 1,
   "|z&#8321;/z&#8322;| = |z&#8321;|/|z&#8322;| = &radic;2/&radic;2 = 1. "
   "(The quotient is in fact i, whose modulus is 1.)",
   trap="Take the moduli separately rather than rationalising. The modulus of "
        "a quotient is the quotient of the moduli.",
   chk=lambda: pick(abs(complex(1,1)/complex(1,-1)),
                    [1, math.sqrt(2), 2, 1/math.sqrt(2)])),
 Q(M, 'Complex Numbers and Quadratic Equations',
   "If one root of x&sup2; + px + 12 = 0 is 4 and the equation "
   "x&sup2; + px + q = 0 has equal roots, then q equals",
   ["49/4", "4", "12", "3"], 1,
   "If 4 is a root of the first, 16 + 4p + 12 = 0 gives p = &minus;7. Equal "
   "roots of the second need p&sup2; = 4q, so q = 49/4.",
   trap="p carries over between the two equations; q does not. Reading the "
        "question as one equation gives q = 12.",
   chk=lambda: pick(((-(16+12)/4.0)**2)/4, [49/4.0, 4, 12, 3])),
 Q(M, 'Sets, Relations and Functions',
   "If f(x) = (x &minus; 1)/(x + 1), then f(f(x)) equals",
   ["&minus;1/x", "x", "1/x", "(x &minus; 1)/(x + 1)"], 1,
   "f(f(x)) = (f(x) &minus; 1)/(f(x) + 1). The numerator is "
   "((x&minus;1) &minus; (x+1))/(x+1) = &minus;2/(x+1); the denominator is "
   "((x&minus;1) + (x+1))/(x+1) = 2x/(x+1). The quotient is &minus;1/x.",
   trap="Keep the common denominator through both steps and it cancels at the "
        "end. Expanding everything first makes four terms where there need be "
        "two.",
   chk=lambda: pick((lambda x: ((x-1)/(x+1) - 1)/((x-1)/(x+1) + 1))(3.0),
                    [-1/3.0, 3.0, 1/3.0, (3.0-1)/(3.0+1)])),
 Q(M, 'Sequences and Series',
   "The sum 1/(1&middot;2) + 1/(2&middot;3) + &hellip; + 1/(n(n+1)) equals",
   ["n/(n+1)", "1/(n+1)", "(n&minus;1)/n", "n/(n&minus;1)"], 1,
   "Each term is 1/r &minus; 1/(r+1), so the sum telescopes to "
   "1 &minus; 1/(n+1) = n/(n+1).",
   trap="Split into partial fractions and almost everything cancels. Looking "
        "for a closed form by pattern-matching misses that.",
   chk=lambda: pick(sum(1.0/(r*(r+1)) for r in range(1, 10)),
                    [9/10.0, 1/10.0, 8/9.0, 9/8.0], tol=1e-9)),
 Q(M, 'Binomial Theorem',
   "The term independent of x in the expansion of "
   "(x &minus; 1/x&sup2;)&#8313; is",
   ["&minus;84", "84", "&minus;36", "36"], 1,
   "The general term is &#8313;C<sub>r</sub>x&#8313;&#8315;&#7504;"
   "(&minus;1/x&sup2;)&#7504;, whose power of x is 9 &minus; 3r. That vanishes "
   "at r = 3, giving &#8313;C&#8323;(&minus;1)&sup3; = &minus;84.",
   trap="Set the exponent to zero, not the term. And the (&minus;1)&#7504; "
        "carries the sign: r = 3 is odd, so the answer is negative.",
   chk=lambda: pick(math.comb(9, 3)*(-1)**3, [-84, 84, -36, 36])),
 Q(M, 'Definite Integration and Areas',
   "The area bounded by y = x&sup2; and y = x is",
   ["1/6", "1/3", "1/2", "2/3"], 1,
   "The curves meet at x = 0 and x = 1, and the line is above the parabola "
   "between them. The area is "
   "&int;&#8320;&sup1;(x &minus; x&sup2;)dx = &frac12; &minus; 1/3 = 1/6.",
   trap="Decide which curve is on top before integrating; integrating the "
        "other way round gives &minus;1/6.",
   chk=lambda: pick(0.5 - 1/3.0, [1/6.0, 1/3.0, 0.5, 2/3.0])),
 Q(M, 'Trigonometry and Inverse Trigonometry',
   "The general solution of 2cos&sup2;&theta; + 3sin&theta; = 0 is",
   ["n&pi; + (&minus;1)&#8319;(&minus;&pi;/6)",
    "2n&pi; &plusmn; &pi;/6", "n&pi; &plusmn; &pi;/3",
    "2n&pi; + &pi;/6"], 1,
   "Write cos&sup2;&theta; = 1 &minus; sin&sup2;&theta;: "
   "2 &minus; 2sin&sup2;&theta; + 3sin&theta; = 0, i.e. "
   "2sin&sup2;&theta; &minus; 3sin&theta; &minus; 2 = 0. Factorising, "
   "(2sin&theta; + 1)(sin&theta; &minus; 2) = 0. Since sin&theta; = 2 is "
   "impossible, sin&theta; = &minus;&frac12;.",
   trap="One of the two roots of the quadratic is outside [&minus;1, 1] and "
        "must be discarded. Keeping it is the usual slip."),
 Q(M, 'Probability',
   "Three fair coins are tossed. Given that at least one head appears, the "
   "probability that all three are heads is",
   ["1/7", "1/8", "1/4", "3/8"], 1,
   "P(all heads) = 1/8 and P(at least one head) = 7/8. The conditional "
   "probability is (1/8)/(7/8) = 1/7.",
   trap="Conditioning shrinks the sample space from 8 outcomes to 7 by removing "
        "TTT. The unconditional answer 1/8 is option 2.",
   chk=lambda: pick((1/8.0)/(7/8.0), [1/7.0, 1/8.0, 0.25, 3/8.0])),
 Q(M, 'Statistics',
   "The mean of 5 observations is 10 and their variance is 4. If each "
   "observation is multiplied by 3, the new variance is",
   ["12", "36", "4", "6"], 2,
   "Variance scales as the square of a multiplier: 4 &times; 3&sup2; = 36. "
   "(Adding a constant would not change it at all.)",
   trap="Multiplying scales the <i>standard deviation</i> by 3 and the "
        "variance by 9. Option 1 is what you get by scaling the variance "
        "linearly.",
   chk=lambda: pick(4*3**2, [12, 36, 4, 6])),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(M, 'Permutations and Combinations',
   "The number of four-digit numbers that can be formed from the digits 1, 2, "
   "3, 4, 5 without repetition and which are divisible by 5 is ______.",
   24, "The last digit must be 5. The remaining three places are filled from "
       "the other four digits: 4 &times; 3 &times; 2 = 24.",
   trap="Fix the restricted place first, then count the rest. Counting all "
        "4-digit arrangements and dividing by 5 gives 24 here by accident, "
        "which is worse than being wrong.",
   chk=lambda: 4*3*2),
 N(M, 'Application of Derivatives',
   "The volume of a cube is increasing at 9 cm&sup3; s&#8315;&sup1;. When the "
   "edge is 3 cm, the rate of increase of the surface area is ______ "
   "cm&sup2; s&#8315;&sup1;.",
   12, "V = a&sup3;, so dV/dt = 3a&sup2;(da/dt) and 9 = 27(da/dt), giving "
       "da/dt = 1/3. S = 6a&sup2;, so dS/dt = 12a(da/dt) = 12(3)(1/3) = 12.",
   trap="Two chain rules with the edge rate shared between them. Trying to "
        "relate S to V directly is possible but messier.",
   chk=lambda: 12*3*(9/(3*3.0**2))),
 N(M, 'Differential Equations',
   "The order and degree of the differential equation "
   "(d&sup2;y/dx&sup2;)&sup3; + (dy/dx)&#8308; + y = 0 are p and q. The value "
   "of p + q is ______.",
   5, "The order is the highest derivative present, which is 2; the degree is "
      "the power of that highest derivative once the equation is a polynomial "
      "in the derivatives, which is 3. So p + q = 5.",
   trap="The degree belongs to the <i>highest</i> derivative, not to the "
        "highest power anywhere. The 4 on dy/dx is a decoy.",
   chk=lambda: 2 + 3),
 N(M, 'Straight Lines',
   "The image of the point (1, 2) in the line x + y = 5 is (a, b). The value of "
   "a + b is ______.",
   7, "Reflecting in x + y = 5: the foot of the perpendicular from (1, 2) is "
      "found by moving along (1, 1)/&radic;2. The image is (3, 4), and "
      "a + b = 7.",
   trap="For a reflection in x + y = c the sum a + b is always 2c &minus; "
        "(x + y) of the original... here 10 &minus; 3 = 7, which checks the "
        "answer in one line.",
   chk=lambda: (2*5 - (1+2))),
 N(M, 'Sequences and Series',
   "If the 3rd and 7th terms of a GP are 12 and 192 respectively, the first "
   "term is ______.",
   3, "ar&sup2; = 12 and ar&#8310; = 192, so r&#8308; = 16 and r = 2 (taking "
      "the positive root). Then a = 12/4 = 3.",
   trap="r&#8308; = 16 also allows r = &minus;2, which gives the same first "
        "term 3 &mdash; so the sign ambiguity does not matter here, but it "
        "would if an odd term were asked for.",
   chk=lambda: 12/((192/12.0)**0.25)**2),
]
