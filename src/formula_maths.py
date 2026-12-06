# -*- coding: utf-8 -*-
"""Mathematics formula cards.  One formula, explained, with a figure and an example."""
from card_lib import F

CH = {}

CH['Vector Algebra'] = [
 F("Magnitude and unit vector",
   "|a| = &radic;(a&#8321;&sup2; + a&#8322;&sup2; + a&#8323;&sup2;);  &acirc; = a/|a|",
   "The unit vector strips out the length and keeps only the direction, which is "
   "what most of the later formulae actually need.",
   ex=("Find the unit vector along 3&icirc; + 4&#309;.",
       "|a| = 5.",
       "(3&icirc; + 4&#309;)/5.")),
 F("Dot product",
   "a&middot;b = |a||b|cos&theta; = a&#8321;b&#8321; + a&#8322;b&#8322; + a&#8323;b&#8323;",
   "A scalar measuring how much two vectors point the same way. It is zero exactly "
   "when they are perpendicular, which is the fastest perpendicularity test there "
   "is.",
   ex=("Find the angle between &icirc; + &#309; and &#309; + k&#770;.",
       "a&middot;b = 1, |a| = |b| = &radic;2, so cos&theta; = &frac12;.",
       "60&deg;.")),
 F("Projection", "projection of a on b = a&middot;b/|b|",
   "A signed length &mdash; negative if a leans away from b. Multiply by the unit "
   "vector along b for the vector projection. Projecting a on b and b on a give "
   "different answers.",
   ex=("Find the projection of 2&icirc; + 3&#309; on &icirc;.",
       "a&middot;b/|b| = 2/1.",
       "2.")),
 F("Cross product",
   "|a &times; b| = |a||b|sin&theta;;  a &times; b = &minus;b &times; a",
   "A vector perpendicular to both, whose length is the area of the parallelogram "
   "they span. It is zero exactly when they are parallel.",
   ex=("Find &icirc; &times; &#309;.",
       "The right-handed cyclic order.",
       "k&#770;.")),
 F("Areas from vectors",
   "triangle &frac12;|a &times; b|;  parallelogram |a &times; b|;  "
   "with diagonals &frac12;|d&#8321; &times; d&#8322;|",
   "Turns most plane-geometry questions into a single determinant, and works "
   "equally in three dimensions where coordinate methods get awkward.",
   ex=("Find the area of the triangle on &icirc; and 2&#309; from the origin.",
       "&frac12;|&icirc; &times; 2&#309;| = &frac12;(2).",
       "1.")),
 F("Scalar triple product", "[a b c] = a&middot;(b &times; c) = the 3&times;3 determinant",
   "The volume of the parallelepiped the three span, with a sign for orientation. "
   "It is unchanged by a cyclic shift, changes sign under a swap, and any repeated "
   "vector kills it.",
   fig='triple_product',
   ex=("Are &icirc;+&#309;, &#309;+k&#770; and &icirc;+k&#770; coplanar?",
       "The determinant |1 1 0; 0 1 1; 1 0 1| = 2.",
       "No &mdash; the volume is 2.")),
 F("Coplanarity and volume",
   "coplanar &hArr; [a b c] = 0;  tetrahedron volume = &#8539;|[a b c]|",
   "The cleanest test for three vectors lying in a plane, and the reason the "
   "triple product turns up in so many 3-D geometry questions.",
   ex=("Find the volume of the tetrahedron on three mutually perpendicular unit "
       "vectors.",
       "&#8539;|[a b c]| = &#8539;(1).",
       "1/6.")),
 F("Vector triple product", "a &times; (b &times; c) = (a&middot;c)b &minus; (a&middot;b)c",
   "The BAC&minus;CAB expansion. It is <b>not</b> associative &mdash; "
   "a &times; (b &times; c) differs from (a &times; b) &times; c, and the bracket "
   "position matters.",
   ex=("Simplify &icirc; &times; (&icirc; &times; &#309;).",
       "(&icirc;&middot;&#309;)&icirc; &minus; (&icirc;&middot;&icirc;)&#309; = 0 &minus; &#309;.",
       "&minus;&#309;.")),
 F("The cancellation traps",
   "a&middot;b = a&middot;c does not give b = c",
   "It gives a&middot;(b &minus; c) = 0, so a is perpendicular to b &minus; c. The "
   "same caution applies to the cross product, where it gives parallelism instead.",
   ex=("If a &times; b = a &times; c with a &ne; 0, what follows?",
       "a &times; (b &minus; c) = 0.",
       "b = c + &lambda;a for some scalar &lambda;.")),
 F("Section formula", "r = (m b + n a)/(m + n) internally",
   "The position vector of a point dividing a segment in a given ratio. It is what "
   "turns 'the point of trisection' into one line of algebra.",
   ex=("Find the midpoint of the segment joining a and b.",
       "m = n = 1.",
       "(a + b)/2.")),
]

CH['Matrices and Determinants'] = [
 F("Matrix multiplication", "(AB)&#8341;&#11388; = &Sigma;&#8342; A&#8341;&#8342;B&#8342;&#11388;",
   "Associative and distributive but <b>not</b> commutative, and AB = 0 does not "
   "force A or B to be zero. Order matters everywhere in this chapter.",
   ex=("Can AB = 0 with neither A nor B zero?",
       "Take A = [[1,0],[0,0]] and B = [[0,0],[0,1]].",
       "Yes.")),
 F("Transpose and inverse of a product",
   "(AB)&#7488; = B&#7488;A&#7488;;  (AB)&#8315;&sup1; = B&#8315;&sup1;A&#8315;&sup1;",
   "The order reverses in both, because the last operation applied is the first to "
   "be undone. This is the single most common algebraic slip in the chapter, and "
   "it matters precisely because matrix multiplication does not commute.",
   ex=("Simplify (A&#7488;)&#7488;.",
       "Transposing twice returns the original.",
       "A.")),
 F("Determinant properties",
   "two equal rows &rarr; 0;  row swap &rarr; sign change;  common factor from one row only",
   "Most determinant questions are solved by row operations, not by expansion. A "
   "triangular determinant is just the product of the diagonal.",
   ex=("Evaluate |1 1 1; a b c; a&sup2; b&sup2; c&sup2;|.",
       "The Vandermonde determinant.",
       "(a&minus;b)(b&minus;c)(c&minus;a).")),
 F("Determinant of a scaled matrix",
   "|kA| = k&#8319;|A| for an n&times;n matrix",
   "The factor comes out of <i>every one</i> of the n rows, not just once. This "
   "accounts for a large share of the errors in the chapter.",
   ex=("For a 3&times;3 matrix with |A| = 2, find |2A|.",
       "2&sup3;|A|.",
       "16.")),
 F("Adjoint and inverse",
   "A&#8315;&sup1; = adj A/|A|;  A(adj A) = |A|I;  |adj A| = |A|&#8319;&#8315;&sup1;",
   "The adjoint exists for every square matrix; the inverse only when |A| &ne; 0. "
   "adj(adj A) = |A|&#8319;&#8315;&sup2;A.",
   ex=("For a 3&times;3 matrix with |A| = 2, find |adj A|.",
       "|A|&sup2;.",
       "4.")),
 F("Symmetric and skew-symmetric",
   "A&#7488; = A symmetric;  A&#7488; = &minus;A skew;  "
   "A = &frac12;(A + A&#7488;) + &frac12;(A &minus; A&#7488;)",
   "A skew matrix has zeros on the diagonal, and if its order is odd its "
   "determinant is zero &mdash; so it can never be inverted.",
   ex=("Why is the determinant of a 3&times;3 skew matrix always zero?",
       "|A| = |A&#7488;| = |&minus;A| = (&minus;1)&sup3;|A|.",
       "|A| = &minus;|A| forces |A| = 0.")),
 F("Solving a linear system",
   "|A| &ne; 0 unique;  |A| = 0 with (adj A)B = 0 infinite, else none",
   "Cramer's rule gives x = &Delta;&#8321;/&Delta; and so on when &Delta; &ne; 0. A "
   "homogeneous system always has the trivial solution, so the only question is "
   "whether |A| = 0 admits others.",
   ex=("For what k does kx + y = 0, x + ky = 0 have a non-trivial solution?",
       "|A| = k&sup2; &minus; 1 = 0.",
       "k = &plusmn;1.")),
 F("Orthogonal, idempotent, nilpotent",
   "AA&#7488; = I &rarr; |A| = &plusmn;1;  A&sup2; = A idempotent;  A&#8319; = 0 nilpotent",
   "Each definition is a one-line test, and each pins down |A|: an idempotent "
   "matrix has determinant 0 or 1, a nilpotent one always 0.",
   ex=("If A&sup2; = A and A is invertible, what is A?",
       "Multiply both sides by A&#8315;&sup1;.",
       "A = I.")),
]

CH['Conic Sections'] = [
 F("Parabola y&sup2; = 4ax",
   "focus (a, 0), directrix x = &minus;a, latus rectum 4a, parametric (at&sup2;, 2at)",
   "Every point is equidistant from the focus and the directrix, so e = 1. The "
   "focal distance of a point is simply x + a.",
   fig='conics',
   ex=("Find the focus and latus rectum of y&sup2; = 12x.",
       "4a = 12, so a = 3.",
       "Focus (3, 0), latus rectum 12.")),
 F("Ellipse x&sup2;/a&sup2; + y&sup2;/b&sup2; = 1",
   "e&sup2; = 1 &minus; b&sup2;/a&sup2;, foci (&plusmn;ae, 0), LR = 2b&sup2;/a",
   "The formula assumes a &gt; b, with the major axis along x. If b &gt; a the foci "
   "lie on the y-axis and the roles swap &mdash; check which denominator is larger "
   "before writing anything.",
   ex=("Find the foci of x&sup2;/9 + y&sup2;/25 = 1.",
       "25 &gt; 9, so the major axis is vertical: e&sup2; = 1 &minus; 9/25.",
       "(0, &plusmn;4).")),
 F("Hyperbola x&sup2;/a&sup2; &minus; y&sup2;/b&sup2; = 1",
   "e&sup2; = 1 + b&sup2;/a&sup2;, asymptotes y = &plusmn;(b/a)x, LR = 2b&sup2;/a",
   "Note the plus sign, which is the only difference from the ellipse and forces "
   "e &gt; 1. For the conjugate hyperbola 1/e&sup2; + 1/e&prime;&sup2; = 1.",
   ex=("Find the eccentricity of x&sup2;/16 &minus; y&sup2;/9 = 1.",
       "e&sup2; = 1 + 9/16.",
       "e = 5/4.")),
 F("Focal distance properties",
   "ellipse SP + S&prime;P = 2a;  hyperbola |SP &minus; S&prime;P| = 2a",
   "These turn most 'find the locus' questions into one line. The parabola's "
   "version is that the distance to the focus equals the distance to the directrix.",
   ex=("A point moves so its distances from (&plusmn;3, 0) add to 10. Find its path.",
       "2a = 10, ae = 3, so b&sup2; = 25 &minus; 9.",
       "x&sup2;/25 + y&sup2;/16 = 1.")),
 F("Tangent at a point &mdash; the T = 0 rule",
   "x&sup2; &rarr; xx&#8321;, y&sup2; &rarr; yy&#8321;, 2x &rarr; x + x&#8321;",
   "Split the equation and you have the tangent. The same T = 0 gives the chord of "
   "contact from an external point, in every conic.",
   ex=("Find the tangent to y&sup2; = 4ax at (at&sup2;, 2at).",
       "yy&#8321; = 2a(x + x&#8321;).",
       "ty = x + at&sup2;.")),
 F("Tangency condition in slope form",
   "parabola c = a/m;  ellipse c&sup2; = a&sup2;m&sup2; + b&sup2;;  "
   "hyperbola c&sup2; = a&sup2;m&sup2; &minus; b&sup2;",
   "The sign follows the conic's own sign. Substituting y = mx + c and setting the "
   "discriminant to zero derives all three, but they are worth knowing outright.",
   ex=("For what c does y = 2x + c touch x&sup2;/9 + y&sup2;/4 = 1?",
       "c&sup2; = 9(4) + 4.",
       "c = &plusmn;&radic;40.")),
 F("Focal chord of a parabola", "t&#8321;t&#8322; = &minus;1",
   "The semi-latus rectum is the harmonic mean of the two segments of any focal "
   "chord, which is a quick way through several otherwise messy questions.",
   ex=("One end of a focal chord of y&sup2; = 4ax has parameter 2. Find the other.",
       "t&#8321;t&#8322; = &minus;1.",
       "&minus;&frac12;.")),
]

CH['Complex Numbers and Quadratic Equations'] = [
 F("Modulus, argument and the polar form",
   "z = r(cos&theta; + i sin&theta;) = re&#8305;&#7528;;  |z|&sup2; = z z&#772;",
   "Multiplication becomes geometric: moduli multiply and arguments add. "
   "Multiplying by i is a quarter turn anticlockwise about the origin.",
   ex=("What does multiplying z by i do?",
       "|i| = 1 and arg i = &pi;/2.",
       "Rotates z by 90&deg; anticlockwise.")),
 F("De Moivre's theorem",
   "(cos&theta; + i sin&theta;)&#8319; = cos n&theta; + i sin n&theta;",
   "Turns powers and roots of complex numbers into multiples of an angle, and is "
   "how the n-th roots of unity are found.",
   ex=("Find (1 + i)&#8312;.",
       "&radic;2 e&#8305;&#7528;&#8260;&#8308;, so the eighth power is 16e&sup2;&#8305;&#7528;.",
       "16.")),
 F("Cube roots of unity", "&omega;&sup3; = 1;  1 + &omega; + &omega;&sup2; = 0",
   "The second identity collapses almost any symmetric expression in a line, and "
   "powers of &omega; reduce modulo 3.",
   ex=("Find (1 + &omega; &minus; &omega;&sup2;)&sup3;.",
       "1 + &omega; = &minus;&omega;&sup2;, so the bracket is &minus;2&omega;&sup2;.",
       "&minus;8.")),
 F("Loci in the complex plane",
   "|z &minus; z&#8321;| = r circle;  |z&minus;z&#8321;| = |z&minus;z&#8322;| perpendicular bisector;  "
   "sum = k ellipse",
   "Recognising the form beats expanding into x and y every time. The modulus is a "
   "distance, so each condition is a familiar piece of geometry.",
   ex=("What does |z &minus; 1| = |z + 1| describe?",
       "Equidistant from 1 and &minus;1.",
       "The imaginary axis.")),
 F("Roots of a quadratic",
   "&alpha; + &beta; = &minus;b/a;  &alpha;&beta; = c/a;  D = b&sup2; &minus; 4ac",
   "D &gt; 0 real distinct, = 0 equal, &lt; 0 conjugate complex. For roots of "
   "opposite sign you need only c/a &lt; 0.",
   pyq=['2025-01-29/1/8'],
   ex=("For what k does x&sup2; &minus; kx + 4 = 0 have equal roots?",
       "D = k&sup2; &minus; 16 = 0.",
       "k = &plusmn;4.")),
 F("Common roots",
   "one common: (c&#8321;a&#8322;&minus;c&#8322;a&#8321;)&sup2; = "
   "(a&#8321;b&#8322;&minus;a&#8322;b&#8321;)(b&#8321;c&#8322;&minus;b&#8322;c&#8321;);  "
   "both common: coefficients proportional",
   "The one-common-root condition is the resultant of the two quadratics; the "
   "both-common case simply says the equations are multiples of each other.",
   ex=("When do ax&sup2;+bx+c = 0 and px&sup2;+qx+r = 0 have both roots common?",
       "The equations must be proportional.",
       "a/p = b/q = c/r.")),
 F("Sign of a quadratic", "same sign as a for all x when D &lt; 0",
   "With no real roots the parabola never crosses the axis, so it keeps one sign "
   "throughout. That settles most 'for all real x' inequality questions.",
   ex=("For what k is x&sup2; + kx + 4 positive for all x?",
       "Need D &lt; 0: k&sup2; &lt; 16.",
       "&minus;4 &lt; k &lt; 4.")),
 F("The square-root trap",
   "&radic;(&minus;a)&middot;&radic;(&minus;b) = &minus;&radic;(ab), not +&radic;(ab)",
   "The rule &radic;x&radic;y = &radic;(xy) fails when both are negative. Ignoring "
   "this is the standard fake proof that 1 = &minus;1, and it is set deliberately.",
   ex=("Evaluate &radic;(&minus;4)&middot;&radic;(&minus;9).",
       "(2i)(3i) = 6i&sup2;.",
       "&minus;6.")),
]

CH['Limits, Continuity and Differentiability'] = [
 F("Standard limits",
   "sin x/x &rarr; 1;  (e&#7511; &minus; 1)/x &rarr; 1;  ln(1+x)/x &rarr; 1;  "
   "(1+x)&#8305;&#8260;&#7511; &rarr; e",
   "All as x &rarr; 0, and all in <b>radians</b> for the trigonometric one &mdash; "
   "in degrees sin x/x tends to &pi;/180.",
   ex=("Evaluate lim(x&rarr;0) sin3x/x.",
       "= 3 &times; sin3x/3x.",
       "3.")),
 F("Indeterminate forms",
   "L'H&ocirc;pital for 0/0 and &infin;/&infin; only;  1&#8319; form gives e&#7573;&#8305;&#7504;&#7584;&#7580;&#8317;&#7501;&#8315;&sup1;&#8318;",
   "Take logarithms for 1&#8319;, 0&#8304; and &infin;&#8304;. Recheck the form "
   "after each differentiation &mdash; applying the rule to a form that is no "
   "longer indeterminate gives a wrong answer.",
   ex=("Evaluate lim(x&rarr;0) (1 + 2x)&#8305;&#8260;&#7511;.",
       "1&#8319; form: e&#7573;&#8305;&#7504;&#8317;&#8321;&#8260;&#7511;&#8318;&#8317;&sup2;&#7511;&#8318;.",
       "e&sup2;.")),
 F("Continuity and differentiability",
   "continuous: LHL = RHL = f(a);  differentiable: LHD = RHD, both finite",
   "Differentiable implies continuous, never the reverse. |x| at 0 is continuous "
   "with a corner; x&#8305;&#8260;&sup3; at 0 has a vertical tangent.",
   fig='corner_point',
   ex=("Is f(x) = |x &minus; 2| differentiable at x = 2?",
       "Left derivative &minus;1, right +1.",
       "No, though it is continuous.")),
 F("Rules of differentiation",
   "(uv)&prime; = u&prime;v + uv&prime;;  (u/v)&prime; = (u&prime;v &minus; uv&prime;)/v&sup2;;  "
   "chain dy/dx = (dy/du)(du/dx)",
   "The quotient rule's numerator order matters. For a parametric curve "
   "dy/dx = (dy/dt)/(dx/dt).",
   ex=("Differentiate x&sup2; sin x.",
       "Product rule.",
       "2x sin x + x&sup2; cos x.")),
 F("Logarithmic differentiation", "for y = f(x)&#7501;&#8317;&#7511;&#8318;, take ln first",
   "A variable base with a variable exponent yields to nothing else. Taking "
   "logarithms turns the power into a product, which the product rule then handles.",
   ex=("Differentiate y = x&#7511;.",
       "ln y = x ln x, so y&prime;/y = ln x + 1.",
       "x&#7511;(ln x + 1).")),
 F("Rolle and the mean value theorem",
   "Rolle: f(a) = f(b) &rArr; f&prime;(c) = 0;  MVT: f&prime;(c) = (f(b)&minus;f(a))/(b&minus;a)",
   "Both need continuity on the closed interval and differentiability on the open "
   "one. Questions usually test whether the hypotheses actually hold, not the "
   "conclusion.",
   ex=("Does Rolle's theorem apply to |x| on [&minus;1, 1]?",
       "f(&minus;1) = f(1) and f is continuous, but not differentiable at 0.",
       "No.")),
]

CH['Trigonometry and Inverse Trigonometry'] = [
 F("Compound and multiple angles",
   "sin(A&plusmn;B) = sinA cosB &plusmn; cosA sinB;  cos2A = 2cos&sup2;A &minus; 1 = 1 &minus; 2sin&sup2;A",
   "The double-angle forms of cos are the most useful, because each converts a "
   "squared trigonometric term into a linear one &mdash; which is what makes many "
   "integrals doable.",
   ex=("Express sin&sup2;x in terms of cos2x.",
       "cos2x = 1 &minus; 2sin&sup2;x.",
       "sin&sup2;x = (1 &minus; cos2x)/2.")),
 F("Maximum of a cos&theta; + b sin&theta;",
   "range &minus;&radic;(a&sup2;+b&sup2;) to +&radic;(a&sup2;+b&sup2;)",
   "Both bounds are attained. This one fact answers a surprising number of range "
   "and maximum questions without any calculus at all.",
   ex=("Find the maximum of 3 sin x + 4 cos x.",
       "&radic;(9 + 16).",
       "5.")),
 F("General solutions",
   "sin&theta; = sin&alpha; &rarr; n&pi; + (&minus;1)&#8319;&alpha;;  "
   "cos&theta; = cos&alpha; &rarr; 2n&pi; &plusmn; &alpha;;  "
   "tan&theta; = tan&alpha; &rarr; n&pi; + &alpha;",
   "Squaring an equation on the way introduces extraneous roots, so every answer "
   "must be checked in the original.",
   ex=("Solve sin2x = cos x.",
       "cos x(2 sin x &minus; 1) = 0.",
       "x = (2n+1)&pi;/2 or n&pi; + (&minus;1)&#8319;&pi;/6.")),
 F("Principal ranges of the inverse functions",
   "sin&#8315;&sup1; [&minus;&pi;/2, &pi;/2];  cos&#8315;&sup1; [0, &pi;];  "
   "tan&#8315;&sup1; (&minus;&pi;/2, &pi;/2)",
   "sin&#8315;&sup1;(sin x) equals x only inside the principal range; outside it "
   "the angle must be reduced first. More marks are lost here than on any identity.",
   fig='unit_circle',
   ex=("Find sin&#8315;&sup1;(sin 3&pi;/4).",
       "3&pi;/4 is outside the range; sin(3&pi;/4) = sin(&pi;/4).",
       "&pi;/4.")),
 F("Complementary and sum identities",
   "sin&#8315;&sup1;x + cos&#8315;&sup1;x = &pi;/2;  "
   "tan&#8315;&sup1;x + tan&#8315;&sup1;y = tan&#8315;&sup1;((x+y)/(1&minus;xy)), xy &lt; 1",
   "The sum formula needs +&pi; when x, y &gt; 0 with xy &gt; 1, and &minus;&pi; "
   "when both are negative with xy &gt; 1. That correction is what is being tested.",
   ex=("Evaluate tan&#8315;&sup1;2 + tan&#8315;&sup1;3.",
       "xy = 6 &gt; 1 with both positive, so add &pi;.",
       "3&pi;/4.")),
 F("Solution of triangles",
   "a/sinA = 2R;  cosA = (b&sup2;+c&sup2;&minus;a&sup2;)/2bc;  "
   "area = &frac12;ab sinC = abc/4R = rs",
   "The sine rule for two angles and a side, the cosine rule for three sides or "
   "two sides and the included angle. In any triangle A + B + C = &pi;, so "
   "sin(A+B) = sinC.",
   ex=("A triangle has sides 3, 4, 5. Find its area.",
       "s = 6, so &radic;(6&times;3&times;2&times;1).",
       "6.")),
]

CH['Sequences and Series'] = [
 F("Arithmetic progression",
   "T&#8345; = a + (n&minus;1)d;  S&#8345; = (n/2)(2a + (n&minus;1)d) = (n/2)(a + l)",
   "Any term is the mean of its neighbours, and terms equidistant from the ends "
   "sum to the same value. For three terms in AP take a&minus;d, a, a+d.",
   pyq=['2024-01-27/1/1'],
   ex=("Three numbers in AP sum to 15 and multiply to 80. Find them.",
       "3a = 15 so a = 5; then 25 &minus; d&sup2; = 16.",
       "2, 5, 8.")),
 F("Geometric progression",
   "T&#8345; = ar&#8319;&#8315;&sup1;;  S&#8345; = a(r&#8319;&minus;1)/(r&minus;1);  "
   "S&#8734; = a/(1&minus;r) for |r| &lt; 1",
   "The infinite sum exists only for |r| &lt; 1. For three terms in GP take a/r, a, "
   "ar, which removes one unknown at once.",
   ex=("Find 1 + &frac12; + &frac14; + &hellip;",
       "a = 1, r = &frac12;.",
       "2.")),
 F("The three means",
   "AM = (a+b)/2;  GM = &radic;(ab);  HM = 2ab/(a+b);  G&sup2; = AH;  AM &ge; GM &ge; HM",
   "Equality only when the numbers are equal, which is what makes the inequality "
   "settle most maximum and minimum questions in the chapter in one line.",
   ex=("Find the least value of x + 1/x for x &gt; 0.",
       "AM &ge; GM gives (x + 1/x)/2 &ge; 1.",
       "2, at x = 1.")),
 F("Standard sums",
   "&Sigma;n = n(n+1)/2;  &Sigma;n&sup2; = n(n+1)(2n+1)/6;  &Sigma;n&sup3; = [n(n+1)/2]&sup2;",
   "Worth knowing cold. Note the last is the square of the first, which is a useful "
   "check and occasionally a shortcut.",
   ex=("Find &Sigma;n&sup2; for n = 1 to 10.",
       "10(11)(21)/6.",
       "385.")),
 F("Telescoping series", "1/(n(n+1)) = 1/n &minus; 1/(n+1)",
   "Where a term splits as a difference the series collapses and only the ends "
   "survive. Spotting the split is the whole skill.",
   ex=("Find &Sigma; from 1 to n of 1/(k(k+1)).",
       "Everything cancels but the first and last.",
       "n/(n+1).")),
 F("Arithmetico-geometric progression",
   "S&#8734; = a/(1&minus;r) + dr/(1&minus;r)&sup2;",
   "For a finite AGP the method is to write S, multiply by r, and subtract &mdash; "
   "what is left is an ordinary GP.",
   ex=("Find 1 + 2x + 3x&sup2; + &hellip; for |x| &lt; 1.",
       "AGP with a = 1, d = 1, r = x.",
       "1/(1&minus;x)&sup2;.")),
]

CH['Sets, Relations and Functions'] = [
 F("Counting with sets",
   "n(A&cup;B) = n(A) + n(B) &minus; n(A&cap;B);  "
   "three sets: &Sigma;n(A) &minus; &Sigma;n(A&cap;B) + n(A&cap;B&cap;C)",
   "Inclusion and exclusion: each overlap is counted once too often by the "
   "individual totals and must be taken back out. With three sets the triple "
   "overlap is removed three times and so has to be added back, which is where the "
   "alternating signs come from.",
   ex=("n(A) = 20, n(B) = 15, n(A&cap;B) = 5. Find n(A&cup;B).",
       "20 + 15 &minus; 5.",
       "30.")),
 F("Subsets, relations and functions",
   "2&#8319; subsets;  2&#7504;&#8319; relations from A to B;  n&#7504; functions",
   "A relation is any subset of the Cartesian product; a function is a relation "
   "that assigns exactly one image to each element.",
   ex=("How many relations are there from a 3-set to a 2-set?",
       "2&#8310;.",
       "64.")),
 F("Equivalence relations", "reflexive, symmetric and transitive",
   "An equivalence relation is the same thing as a partition of the set. A relation "
   "can be symmetric and transitive without being reflexive &mdash; the empty "
   "relation &mdash; so all three must be checked.",
   pyq=['2025-01-22/1/3', '2025-01-23/1/5'],
   ex=("How many equivalence relations are there on {1, 2, 3}?",
       "Count the partitions: all separate, three pairings, all together.",
       "5.")),
 F("One-one and onto",
   "one-one: f(x&#8321;) = f(x&#8322;) &rArr; x&#8321; = x&#8322;;  "
   "onto: solve y = f(x) for x in the domain",
   "Invertible means both. A one-one function on a finite set of the same size is "
   "automatically onto, but that fails for infinite sets.",
   ex=("Is f: R &rarr; R, f(x) = x&sup3; + 1 invertible?",
       "Strictly increasing, and x = (y&minus;1)&#8305;&#8260;&sup3; exists for "
       "every real y.",
       "Yes.")),
 F("Counting one-one and onto functions",
   "one-one n!/(n&minus;m)!;  onto &Sigma;(&minus;1)&#7523; &#8319;C&#7523; (n&minus;r)&#7504;",
   "The onto count is inclusion and exclusion over the images that get missed. "
   "These are among the most frequently asked one-mark questions in the chapter.",
   ex=("How many one-one functions from a 3-set to a 5-set?",
       "5 &times; 4 &times; 3.",
       "60.")),
 F("Composition and inverse",
   "(f o g)(x) = f(g(x));  (f o g)&#8315;&sup1; = g&#8315;&sup1; o f&#8315;&sup1;",
   "The order reverses on inversion, exactly as with matrices. Composition is "
   "associative but not commutative.",
   ex=("If f(x) = 2x and g(x) = x + 1, find (f o g)(3).",
       "g(3) = 4, then f(4).",
       "8.")),
 F("Finding a domain",
   "no negative under an even root &middot; no zero denominator &middot; "
   "positive log argument &middot; [&minus;1, 1] for sin&#8315;&sup1;",
   "Collect every condition the expression imposes and intersect them: the answer "
   "is where <i>all</i> of them hold at once, not where any one does. Sketching "
   "the intervals on a line makes the intersection obvious and stops the common "
   "error of taking a union instead.",
   ex=("Find the domain of &radic;(x&minus;1) + log(3&minus;x).",
       "x &ge; 1 and x &lt; 3.",
       "[1, 3).")),
]

CH['Definite Integration and Areas'] = [
 F("Fundamental theorem",
   "&int;&#8336;&#7495; f(x)dx = F(b) &minus; F(a)",
   "The variable of integration is a dummy, so it may be renamed freely &mdash; "
   "which is exactly what makes the reflection property work.",
   ex=("Evaluate &int; from 0 to 1 of x&sup2; dx.",
       "[x&sup3;/3] from 0 to 1.",
       "1/3.")),
 F("King's rule",
   "&int;&#8336;&#7495; f(x)dx = &int;&#8336;&#7495; f(a + b &minus; x)dx",
   "Adding the two forms often gives 2I = something elementary. It is the standard "
   "way through integrals that look impossible.",
   ex=("Evaluate &int; from 0 to &pi;/2 of sinx/(sinx + cosx) dx.",
       "Replacing x by &pi;/2 &minus; x gives the cosine version; I + J = &pi;/2 "
       "and I = J.",
       "&pi;/4.")),
 F("Even, odd and periodic",
   "odd over a symmetric interval &rarr; 0;  even &rarr; 2&int;&#8320;&#7491;;  "
   "periodic &int;&#8320;&#8319;&#7488; = n&int;&#8320;&#7488;",
   "Three observations that save a great deal of work. Check the symmetry before "
   "integrating anything.",
   ex=("Evaluate &int; from &minus;1 to 1 of x&sup3;cos x dx.",
       "The integrand is odd and the interval symmetric.",
       "0.")),
 F("Leibnitz rule",
   "d/dx &int;&#8347;&#8317;&#7511;&#8318;&#7716;&#8317;&#7511;&#8318; f(t)dt = f(h)h&prime; &minus; f(g)g&prime;",
   "For differentiating an integral whose limits depend on x. It turns a whole "
   "class of apparently hard questions into a substitution.",
   ex=("Differentiate &int; from 0 to x&sup2; of sin t dt.",
       "f(h)h&prime; = sin(x&sup2;)(2x).",
       "2x sin(x&sup2;).")),
 F("Area under a curve",
   "A = &int;|y| dx;  between curves &int;(y_upper &minus; y_lower)dx",
   "&int;y dx can be negative; an area cannot. Where the curve crosses the axis "
   "inside the interval, split there and take the modulus of each piece.",
   fig='area_under_curve',
   ex=("Find the area between y = sin x and the x-axis from 0 to 2&pi;.",
       "The second arch is below the axis: 2 + |&minus;2|.",
       "4, not 0.")),
 F("Definite integral as a limit of a sum",
   "&int;&#8320;&sup1; f(x)dx = lim (1/n)&Sigma; f(r/n)",
   "Recognising a sum as a Riemann sum converts an intractable limit into an "
   "integral. Divide through by n and look for r/n.",
   ex=("Evaluate lim(n&rarr;&infin;) (1/n)&Sigma; from r=1 to n of 1/(1 + r/n).",
       "This is &int;&#8320;&sup1; dx/(1+x).",
       "ln 2.")),
]

CH['Circles'] = [
 F("General equation of a circle",
   "x&sup2; + y&sup2; + 2gx + 2fy + c = 0;  centre (&minus;g, &minus;f), "
   "r = &radic;(g&sup2; + f&sup2; &minus; c)",
   "It is a genuine circle only when that radical is positive; zero gives a point "
   "circle and negative an imaginary one. Check that x&sup2; and y&sup2; have equal "
   "coefficients and there is no xy term.",
   ex=("Find the centre and radius of x&sup2; + y&sup2; &minus; 4x + 6y &minus; 12 = 0.",
       "Centre (2, &minus;3); r = &radic;(4 + 9 + 12).",
       "Centre (2, &minus;3), radius 5.")),
 F("Position of a point", "S&#8321; &gt; 0 outside, = 0 on, &lt; 0 inside",
   "Substituting the point into the circle's own equation answers the question at "
   "once, and the same S&#8321; is the square of the tangent length.",
   ex=("Where does (5, 1) lie relative to x&sup2; + y&sup2; = 9?",
       "S&#8321; = 25 + 1 &minus; 9 = 17 &gt; 0.",
       "Outside.")),
 F("Tangent and chord of contact",
   "tangent at (x&#8321;,y&#8321;): T = 0;  length of tangent &radic;S&#8321;;  "
   "chord bisected at a point: T = S&#8321;",
   "The tangent is perpendicular to the radius at the point of contact, and the two "
   "tangents from an external point are equal.",
   fig='circle_tangent',
   ex=("Find the length of the tangent from (5, 1) to x&sup2; + y&sup2; = 9.",
       "&radic;S&#8321; = &radic;17.",
       "&radic;17.")),
 F("Two circles",
   "d = r&#8321;+r&#8322; touch externally;  d = |r&#8321;&minus;r&#8322;| internally;  "
   "between, they cut",
   "Compare the distance between centres with the radii. The radical axis "
   "S&#8321; &minus; S&#8322; = 0 is their common chord and is always perpendicular "
   "to the line of centres.",
   ex=("Circles centred at (0,0) and (5,0) with radii 2 and 3. Do they meet?",
       "d = 5 = r&#8321; + r&#8322;.",
       "They touch externally.")),
 F("Family of circles and orthogonality",
   "S + &lambda;L = 0 through a circle and a line;  orthogonal: "
   "2g&#8321;g&#8322; + 2f&#8321;f&#8322; = c&#8321; + c&#8322;",
   "The family form avoids finding the intersection points. Two circles cut "
   "orthogonally when the tangents at a common point are perpendicular.",
   ex=("Write the family of circles through the intersection of S = 0 and the line "
       "L = 0.",
       "Any such circle differs from S by a multiple of L.",
       "S + &lambda;L = 0.")),
]

CH['Probability'] = [
 F("Addition rule", "P(A&cup;B) = P(A) + P(B) &minus; P(A&cap;B)",
   "The overlap is counted twice by the first two terms, so it comes off once. For "
   "mutually exclusive events the last term is zero.",
   fig='venn_probability',
   ex=("P(A) = 0.5, P(B) = 0.4, P(A&cap;B) = 0.2. Find P(A&cup;B).",
       "0.5 + 0.4 &minus; 0.2.",
       "0.7.")),
 F("Conditional probability and independence",
   "P(A|B) = P(A&cap;B)/P(B);  independent &hArr; P(A&cap;B) = P(A)P(B)",
   "Independent is not the same as mutually exclusive &mdash; two events with "
   "non-zero probabilities cannot be both, since exclusivity makes one highly "
   "informative about the other.",
   ex=("Can events with P = 0.3 and 0.5 be both independent and mutually "
       "exclusive?",
       "Independence needs P(A&cap;B) = 0.15; exclusivity needs 0.",
       "No.")),
 F("Total probability and Bayes",
   "P(A) = &Sigma;P(E&#8341;)P(A|E&#8341;);  "
   "P(E&#8341;|A) = P(E&#8341;)P(A|E&#8341;)/&Sigma;P(E&#8342;)P(A|E&#8342;)",
   "Bayes reverses the conditioning &mdash; from P(evidence|cause) to "
   "P(cause|evidence) &mdash; weighting by how likely each cause was to begin with.",
   ex=("Two bags: 3R 2B and 1R 4B. A bag is chosen at random and a red drawn. "
       "Probability it was the first?",
       "(&frac12;&times;3/5)/(&frac12;&times;3/5 + &frac12;&times;1/5).",
       "3/4.")),
 F("Binomial distribution",
   "P(X = r) = &#8319;C&#7523; p&#7523;q&#8319;&#8315;&#7523;;  mean np, variance npq",
   "Needs independent trials with a constant success probability, so drawing "
   "without replacement does not qualify. Since q &lt; 1 the variance is always "
   "less than the mean.",
   ex=("A fair coin is tossed 6 times. Find P(exactly 2 heads).",
       "&#8310;C&#8322;(&frac12;)&#8310;.",
       "15/64.")),
 F("At least one, and symmetry arguments",
   "P(at least one) = 1 &minus; (1&minus;p)&#8319;",
   "Almost always faster as one minus the probability of none. Where a symmetry "
   "exists it can settle the question with no counting at all.",
   pyq=['2025-01-28/2/5', '2025-01-23/2/1'],
   ex=("A die is thrown 3 times. Find P(at least one six).",
       "1 &minus; (5/6)&sup3;.",
       "91/216.")),
]

CH['Statistics'] = [
 F("Mean, median and mode",
   "x&#772; = &Sigma;f&#8341;x&#8341;/&Sigma;f&#8341;;  Mode = 3 Median &minus; 2 Mean",
   "The empirical relation holds for a moderately skewed distribution. The median "
   "is the value that minimises the mean deviation.",
   ex=("A distribution has mean 30 and median 32. Estimate the mode.",
       "3(32) &minus; 2(30).",
       "36.")),
 F("Variance and standard deviation",
   "&sigma;&sup2; = &Sigma;x&sup2;/n &minus; x&#772;&sup2;;  &sigma; = &radic;(variance)",
   "The computational form is almost always faster than summing squared "
   "deviations, and it is what you need when a question changes one observation: "
   "keep &Sigma;x and &Sigma;x&sup2;.",
   ex=("Five observations have &Sigma;x = 30 and &Sigma;x&sup2; = 220. Find the "
       "variance.",
       "220/5 &minus; 36.",
       "8.")),
 F("Effect of shifting and scaling",
   "add c: mean shifts, variance unchanged;  multiply by k: mean &times;k, variance &times;k&sup2;",
   "Many questions are exactly this in disguise. Variance is unaffected by a shift "
   "because it measures spread, not position.",
   ex=("A data set has mean 10 and variance 4. Each value is doubled then 3 added. "
       "Find the new mean and variance.",
       "2(10)+3; 2&sup2;(4).",
       "Mean 23, variance 16.")),
 F("Variance of an arithmetic progression",
   "&sigma;&sup2; = d&sup2;(n&sup2; &minus; 1)/12",
   "Recognising an AP saves computing every squared deviation. The same closed form "
   "gives the variance of the first n natural numbers when d = 1.",
   pyq=['2025-01-23/2/3'],
   ex=("Find the variance of 8, 21, 34, &hellip;, 320.",
       "a = 8, d = 13, n = 25: 169 &times; 624/12.",
       "8788.")),
 F("Combined variance",
   "&sigma;&sup2; = (n&#8321;(&sigma;&#8321;&sup2;+d&#8321;&sup2;) + n&#8322;(&sigma;&#8322;&sup2;+d&#8322;&sup2;))/(n&#8321;+n&#8322;)",
   "d&#8341; is each group's mean minus the combined mean. The extra d&sup2; terms "
   "are the spread <i>between</i> the groups, which a naive average of variances "
   "misses.",
   ex=("Why is the combined variance not just the average of the two variances?",
       "The group means themselves differ.",
       "The between-group spread must be included.")),
 F("Coefficient of variation", "CV = (&sigma;/x&#772;) &times; 100",
   "Compares consistency between data sets with different means or units. The "
   "smaller CV is the more consistent.",
   ex=("Two batsmen average 50 with standard deviations 10 and 5. Who is more "
       "consistent?",
       "CV = 20% and 10%.",
       "The second.")),
]

CH['Three Dimensional Geometry'] = [
 F("Direction cosines and ratios",
   "l&sup2; + m&sup2; + n&sup2; = 1;  l = a/&radic;(a&sup2;+b&sup2;+c&sup2;)",
   "Direction ratios are any multiple of the cosines, so they must be normalised "
   "before the identity is used. That omission is the commonest slip in the "
   "chapter.",
   ex=("Find the direction cosines for ratios 1, 2, 2.",
       "Divide by &radic;9.",
       "1/3, 2/3, 2/3.")),
 F("Equation of a line",
   "(x&minus;x&#8321;)/a = (y&minus;y&#8321;)/b = (z&minus;z&#8321;)/c;  r = a + &lambda;b",
   "A zero denominator in the symmetric form means the line is perpendicular to "
   "that axis, not that the expression is undefined.",
   ex=("Write the line through (1,2,3) with direction ratios 2, &minus;1, 4.",
       "Symmetric form.",
       "(x&minus;1)/2 = (y&minus;2)/(&minus;1) = (z&minus;3)/4.")),
 F("Equation of a plane", "ax + by + cz = d;  r&middot;n&#770; = p",
   "The coefficients are the direction ratios of the normal, which is what makes "
   "most plane questions really questions about the normal.",
   ex=("Find the normal to 2x &minus; 3y + z = 5.",
       "Read off the coefficients.",
       "Direction ratios 2, &minus;3, 1.")),
 F("Angles",
   "two lines cos&theta; = |b&#8321;&middot;b&#8322;|/(|b&#8321;||b&#8322;|);  "
   "line and plane sin&theta; = |b&middot;n|/(|b||n|)",
   "The line&ndash;plane case uses <b>sine</b>, because the angle is measured from "
   "the plane while the formula compares the line with the normal. Using cosine "
   "there is the standard error.",
   fig='line_plane_3d',
   ex=("Find the angle between the line with ratios 1,1,0 and the plane z = 0.",
       "Normal is 0,0,1 and b&middot;n = 0.",
       "0&deg; &mdash; the line lies in the plane.")),
 F("Distance from a point to a plane",
   "|ax&#8321; + by&#8321; + cz&#8321; &minus; d|/&radic;(a&sup2;+b&sup2;+c&sup2;)",
   "The image of a point in a plane is found by stepping twice this distance along "
   "the normal, which is how most reflection questions are done.",
   ex=("Find the distance from (1,1,1) to 2x + y + 2z = 9.",
       "|2+1+2&minus;9|/3.",
       "4/3.")),
 F("Shortest distance between skew lines",
   "|(a&#8322;&minus;a&#8321;)&middot;(b&#8321;&times;b&#8322;)| / |b&#8321;&times;b&#8322;|",
   "The numerator is a scalar triple product, so it vanishes exactly when the lines "
   "are coplanar. The same formula therefore also tests for intersection.",
   ex=("What does a shortest distance of zero mean?",
       "The triple product vanishes.",
       "The lines intersect or are parallel.")),
]

CH['Application of Derivatives'] = [
 F("Tangent and normal",
   "slope of tangent f&prime;(x&#8321;);  normal &minus;1/f&prime;(x&#8321;)",
   "Where the tangent is horizontal the normal is vertical, so f&prime; = 0 must be "
   "treated separately rather than divided by.",
   ex=("Find the tangent to y = x&sup2; at (1, 1).",
       "f&prime; = 2x = 2 there.",
       "y &minus; 1 = 2(x &minus; 1).")),
 F("Increasing and decreasing",
   "f&prime;(x) &gt; 0 increasing;  f&prime;(x) &lt; 0 decreasing",
   "The word <i>interval</i> matters: 'increasing on R &minus; {1}' is not the same "
   "as increasing on R, because that set is not an interval. Questions exploit it.",
   ex=("Where is f(x) = x&sup3; &minus; 3x increasing?",
       "f&prime; = 3(x&sup2;&minus;1) &gt; 0 for |x| &gt; 1.",
       "(&minus;&infin;,&minus;1) and (1,&infin;).")),
 F("Maxima and minima",
   "f&prime; = 0, then f&Prime; &gt; 0 minimum, f&Prime; &lt; 0 maximum",
   "If f&Prime; is zero too the test says nothing and the sign of f&prime; either "
   "side must be checked. On a closed interval always compare the endpoint values.",
   fig='maxima_minima',
   ex=("Find the maximum of 2x&sup3; &minus; 9x&sup2; + 12x on [0, 3].",
       "Critical points 1 and 2; f(0)=0, f(1)=5, f(2)=4, f(3)=9.",
       "9, at the endpoint.")),
 F("Rates of change", "dy/dt = (dy/dx)(dx/dt)",
   "Write the geometric relation first and differentiate second. Trying to do both "
   "at once is where these questions go wrong.",
   ex=("A balloon's radius grows at 2 cm/s. How fast is the volume growing at "
       "r = 5?",
       "dV/dt = 4&pi;r&sup2;(dr/dt) = 4&pi;(25)(2).",
       "200&pi; cm&sup3;/s.")),
 F("Approximation and error",
   "f(x + &Delta;x) &asymp; f(x) + f&prime;(x)&Delta;x;  relative error dy/y",
   "The tangent line is a good local model. It converts a small change in the input "
   "into a small change in the output with one multiplication.",
   ex=("Estimate &radic;25.2.",
       "f = &radic;x, f&prime; = 1/2&radic;x = 0.1 at 25.",
       "5 + 0.1(0.2) = 5.02.")),
]

CH['Binomial Theorem'] = [
 F("The expansion and the general term",
   "(x + a)&#8319; = &Sigma; &#8319;C&#7523; x&#8319;&#8315;&#7523;a&#7523;;  "
   "T&#7523;&#8330;&#8321; = &#8319;C&#7523; x&#8319;&#8315;&#7523;a&#7523;",
   "Write the general term first, always: every question here is answered by "
   "setting its exponent to what is wanted. Note it is the (r+1)th term, so 'the "
   "5th term' means r = 4.",
   ex=("Find the term independent of x in (x + 1/x&sup2;)&#8313;.",
       "Power of x is 9 &minus; 3r; set it to zero.",
       "r = 3, giving &#8313;C&#8323; = 84.")),
 F("Middle terms and greatest coefficient",
   "n even: one, the (n/2 + 1)th;  n odd: two",
   "The greatest binomial coefficient sits in the middle for the same reason. "
   "Binomial coefficients are symmetric: &#8319;C&#7523; = &#8319;C&#8345;&#8331;&#7523;.",
   ex=("How many middle terms has (1 + x)&#8311;?",
       "n is odd.",
       "Two &mdash; the 4th and 5th.")),
 F("Sums of coefficients",
   "&Sigma;&#8319;C&#7523; = 2&#8319;;  even-indexed = odd-indexed = 2&#8319;&#8315;&sup1;;  "
   "&Sigma;(&#8319;C&#7523;)&sup2; = &sup2;&#8319;C&#8345;",
   "Putting x = 1 sums all the coefficients; x = &minus;1 splits them into the even "
   "and odd halves. Substitution is the standard trick.",
   ex=("Find the sum of the coefficients in (2x &minus; 3)&#8308;.",
       "Put x = 1: (&minus;1)&#8308;.",
       "1.")),
 F("Negative and fractional index",
   "(1 + x)&#8315;&#8319; is an infinite series, valid for |x| &lt; 1",
   "For a positive integer index there are exactly n + 1 terms; otherwise the "
   "series never terminates and converges only inside the unit disc.",
   ex=("Expand (1 &minus; x)&#8315;&sup1; for |x| &lt; 1.",
       "Geometric series.",
       "1 + x + x&sup2; + x&sup3; + &hellip;")),
]

CH['Straight Lines'] = [
 F("Forms of a straight line",
   "y = mx + c;  y &minus; y&#8321; = m(x &minus; x&#8321;);  x/a + y/b = 1;  "
   "x cos&alpha; + y sin&alpha; = p",
   "Choose by what you are given. A vertical line has no slope at all, so any "
   "formula containing m must be set aside and x = k used instead.",
   ex=("Find the line through (2,3) and (4,7).",
       "m = 2, then point-slope.",
       "y = 2x &minus; 1.")),
 F("Angle between two lines",
   "tan&theta; = |(m&#8321;&minus;m&#8322;)/(1 + m&#8321;m&#8322;)|",
   "Parallel when the slopes are equal, perpendicular when their product is "
   "&minus;1 &mdash; though that test breaks down when one line is vertical.",
   pyq=['2024-01-27/1/13'],
   ex=("Find the angle between lines of slopes 2/5 and 8/5.",
       "|(2/5&minus;8/5)/(1+16/25)| = (6/5)(25/41).",
       "tan&theta; = 30/41.")),
 F("Distance from a point to a line",
   "|ax&#8321; + by&#8321; + c|/&radic;(a&sup2;+b&sup2;);  "
   "parallel lines |c&#8321;&minus;c&#8322;|/&radic;(a&sup2;+b&sup2;)",
   "Measured along the perpendicular. The same expression without the modulus tells "
   "you which side of the line the point lies on, which is what linear programming "
   "needs.",
   fig='straight_line_forms',
   ex=("Find the distance from (1, 2) to 3x + 4y &minus; 5 = 0.",
       "|3 + 8 &minus; 5|/5.",
       "1.2.")),
 F("Centres of a triangle",
   "centroid the average of the vertices;  H, G, O collinear with HG : GO = 2 : 1",
   "The centroid divides each median 2 : 1 from the vertex. The incentre is the "
   "weighted average with the side lengths as weights.",
   ex=("Find the centroid of (0,0), (3,0), (0,6).",
       "Average the coordinates.",
       "(1, 2).")),
 F("Family of lines and concurrency",
   "L&#8321; + &lambda;L&#8322; = 0;  concurrent &hArr; the 3&times;3 determinant is zero",
   "The family form passes through the intersection without finding it. Three lines "
   "are concurrent when their coefficient determinant vanishes.",
   ex=("Write the family of lines through the intersection of L&#8321; and L&#8322;.",
       "Any such line is a combination of the two.",
       "L&#8321; + &lambda;L&#8322; = 0.")),
 F("Area of a triangle from coordinates",
   "&frac12;|x&#8321;(y&#8322;&minus;y&#8323;) + x&#8322;(y&#8323;&minus;y&#8321;) + x&#8323;(y&#8321;&minus;y&#8322;)|",
   "Setting it to zero is the collinearity test, which is usually quicker than "
   "comparing slopes.",
   ex=("Are (1,1), (2,3) and (3,5) collinear?",
       "The area expression gives &frac12;|1(3&minus;5)+2(5&minus;1)+3(1&minus;3)| "
       "= &frac12;|&minus;2+8&minus;6|.",
       "Yes &mdash; the area is zero.")),
]

CH['Differential Equations'] = [
 F("Order and degree",
   "order = highest derivative;  degree = its power after clearing radicals",
   "Degree is defined only when the equation is polynomial in the derivatives, so "
   "an equation containing sin(y&prime;) has no degree at all.",
   ex=("Find the order and degree of (y&Prime;)&sup3; + (y&prime;)&#8309; = 0.",
       "Highest derivative second, its power three.",
       "Order 2, degree 3.")),
 F("Variables separable", "f(y)dy = g(x)dx",
   "The simplest case and the one to check for first. If the equation can be "
   "written as a product of a function of x and a function of y, it separates.",
   ex=("Solve dy/dx = y/x.",
       "dy/y = dx/x.",
       "y = kx.")),
 F("Homogeneous equations", "dy/dx = F(y/x);  substitute y = vx",
   "Recognise it by every term having the same total degree. The substitution turns "
   "it into a separable equation in v and x.",
   ex=("What substitution solves dy/dx = (x+y)/x?",
       "The right side is a function of y/x.",
       "y = vx.")),
 F("Linear equations and the integrating factor",
   "dy/dx + Py = Q;  IF = e&#8319;&#7580;&#7515;&#7511;;  y&middot;IF = &int;Q&middot;IF dx + C",
   "The equation must first be arranged so the coefficient of dy/dx is exactly 1. "
   "Forgetting to divide through is the standard slip.",
   pyq=['2024-01-27/1/15'],
   ex=("Find the integrating factor of x dy/dx + 2y = x&sup2;.",
       "Divide by x first: P = 2/x, so IF = e&sup2;&#7580;&#8319;&#7511;.",
       "x&sup2;.")),
 F("Forming a differential equation",
   "differentiate as many times as there are arbitrary constants, then eliminate",
   "The order of the resulting equation equals the number of constants in the "
   "family, which is a useful check on the answer.",
   ex=("What is the order of the differential equation of all circles of radius r "
       "centred anywhere?",
       "Two arbitrary constants, the centre coordinates.",
       "Order 2.")),
]

CH['Permutations and Combinations'] = [
 F("Permutations and combinations",
   "&#8319;P&#7523; = n!/(n&minus;r)!;  &#8319;C&#7523; = n!/(r!(n&minus;r)!)",
   "Decide first whether order matters: arranging is a permutation, selecting is a "
   "combination. The two are linked by &#8319;P&#7523; = r! &times; &#8319;C&#7523; "
   "&mdash; choose the objects, then arrange them. The symmetry "
   "&#8319;C&#7523; = &#8319;C&#8345;&#8331;&#7523; is often the faster way to "
   "compute, since choosing what to leave out may be easier.",
   pyq=['2025-01-29/1/9', '2023-01-24/1/66'],
   ex=("In how many ways can 3 books be chosen from 8, and arranged on a shelf?",
       "&#8312;C&#8323; = 56; &#8312;P&#8323; = 336.",
       "56 and 336.")),
 F("Arrangements with repetition and with alike objects",
   "n&#7523; with repetition;  n!/(p!q!r!) with alike objects",
   "Dividing by the factorials of the repeats removes the arrangements that are "
   "indistinguishable. This is the whole of the 'letters of a word' family.",
   pyq=['2025-04-02/1/3'],
   ex=("How many arrangements of the letters of ALLAHABAD?",
       "9 letters with four A's and two L's: 9!/(4!2!).",
       "7560.")),
 F("Restrictions &mdash; together and never together",
   "together: tie into a block;  never together: total &minus; together",
   "Handling the restriction first is almost always shorter than case analysis. "
   "Remember to arrange within the block as well as the blocks themselves.",
   pyq=['2025-01-23/1/2'],
   ex=("How many ways can 5 people sit in a row with two particular people "
       "together?",
       "4! for the blocks &times; 2! within.",
       "48.")),
 F("Circular arrangements", "(n &minus; 1)!;  necklace (n &minus; 1)!/2",
   "Fixing one position removes the rotations. A necklace or garland halves it "
   "again, because turning it over gives nothing new.",
   ex=("In how many ways can 6 beads form a necklace?",
       "(6&minus;1)!/2.",
       "60.")),
 F("Distribution into groups",
   "unequal (m+n)!/(m!n!);  equal 2n into two: (2n)!/(n!n!2!);  "
   "onto distributions by inclusion&ndash;exclusion",
   "Equal groups need the extra division by the number of groups factorial, unless "
   "the groups are labelled. That distinction decides most of these questions.",
   pyq=['2026-04-08/2/9'],
   ex=("In how many ways can 4 distinct books go into 3 distinct bags, none empty?",
       "The split is 2&ndash;1&ndash;1: &#8308;C&#8322; &times; 3!.",
       "36.")),
 F("Divisors and selections",
   "N = p&#7491;q&#7495;r&#7580; has (a+1)(b+1)(c+1) divisors;  "
   "at least one: 2&#8319; &minus; 1 selections",
   "The divisor count comes from choosing each prime's exponent independently. The "
   "same independence argument gives most selection counts.",
   pyq=['2023-01-25/1/81'],
   ex=("How many divisors has 360 = 2&sup3;&middot;3&sup2;&middot;5?",
       "(3+1)(2+1)(1+1).",
       "24.")),
]

CH['Indefinite Integration'] = [
 F("Standard integrals",
   "&int;x&#8319;dx = x&#8319;&#8314;&sup1;/(n+1);  &int;dx/x = ln|x|;  "
   "&int;e&#7511;dx = e&#7511;;  &int;a&#7511;dx = a&#7511;/ln a",
   "The modulus in ln|x| matters &mdash; without it the answer is wrong for "
   "negative x. And the constant of integration is part of the answer.",
   ex=("Evaluate &int;dx/x for x &lt; 0.",
       "The modulus covers both signs.",
       "ln|x| + C.")),
 F("Standard forms with a quadratic",
   "&int;dx/(x&sup2;+a&sup2;) = (1/a)tan&#8315;&sup1;(x/a);  "
   "&int;dx/&radic;(a&sup2;&minus;x&sup2;) = sin&#8315;&sup1;(x/a)",
   "For a general ax&sup2; + bx + c, complete the square first and then match one "
   "of these. The sign inside the radical decides which form applies.",
   ex=("Evaluate &int;dx/(x&sup2; + 4x + 13).",
       "Complete the square: (x+2)&sup2; + 9.",
       "(1/3)tan&#8315;&sup1;((x+2)/3) + C.")),
 F("Integration by parts &mdash; ILATE",
   "&int;uv dx = u&int;v dx &minus; &int;(u&prime;&int;v dx)dx",
   "Choose u by Inverse, Logarithmic, Algebraic, Trigonometric, Exponential &mdash; "
   "the part that becomes simpler when differentiated goes first.",
   ex=("Evaluate &int;x e&#7511; dx.",
       "Algebraic before exponential.",
       "xe&#7511; &minus; e&#7511; + C.")),
 F("Two patterns worth recognising",
   "&int;e&#7511;(f + f&prime;)dx = e&#7511;f;  &int;(xf&prime; + f)dx = xf",
   "Each turns what looks like a long integration by parts into a single line, and "
   "they are set almost every year.",
   ex=("Evaluate &int;e&#7511;(sin x + cos x)dx.",
       "f = sin x and f&prime; = cos x.",
       "e&#7511; sin x + C.")),
 F("Partial fractions and the tan(x/2) substitution",
   "split by linear, repeated and quadratic factors;  "
   "for sin and cos rationally, put t = tan(x/2)",
   "Divide first if the numerator's degree is at least the denominator's. The "
   "half-angle substitution turns any rational function of sin and cos into a "
   "rational function of t.",
   ex=("What substitution handles &int;dx/(3 + 2sin x)?",
       "A rational function of sin x.",
       "t = tan(x/2).")),
]

CH['Mathematical Reasoning'] = [
 F("Implication and its relatives",
   "p &rarr; q &equiv; ~p &or; q;  contrapositive ~q &rarr; ~p;  converse q &rarr; p",
   "A statement is equivalent to its contrapositive, and the converse to the "
   "inverse &mdash; but never to its own converse. This chapter left the syllabus "
   "after 2023 and is here because the 2022 and 2023 papers set it.",
   ex=("Write the contrapositive of 'if it rains, the match is cancelled'.",
       "Negate both and reverse.",
       "If the match is not cancelled, it did not rain.")),
 F("De Morgan's laws and negation",
   "~(p &and; q) = ~p &or; ~q;  ~(p &or; q) = ~p &and; ~q;  ~(p &rarr; q) = p &and; ~q",
   "The negation of an implication is <b>not</b> another implication, which "
   "surprises people. Quantifiers swap: ~(&forall;x, P) = &exist;x, ~P.",
   ex=("Negate 'all students passed'.",
       "The negation of a universal is an existential.",
       "At least one student did not pass.")),
 F("Tautology and contradiction",
   "tautology always true;  contradiction always false",
   "Build the truth table and read the final column. Because the converse and the "
   "inverse are contrapositives of each other, an option list offering both has put "
   "the same answer down twice.",
   ex=("Is p &or; ~p a tautology?",
       "True whatever p is.",
       "Yes.")),
]
