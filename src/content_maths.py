# -*- coding: utf-8 -*-
"""Mathematics content for the JEE Main PYQ revision document.

One entry per chapter in chapters.MATHS, same shape as content_physics.
"""

CH = {}

CH['Vector Algebra'] = dict(formulae=[
 ("Magnitude and unit vector", "|a| = √(a&#8321;² + a&#8322;² + a&#8323;²);  â = a/|a|"),
 ("Dot product", "a·b = |a||b|cosθ = a&#8321;b&#8321; + a&#8322;b&#8322; + a&#8323;b&#8323;"),
 ("Angle", "cosθ = a·b/(|a||b|);  a ⊥ b ⟺ a·b = 0"),
 ("Projection", "of a on b = a·b/|b|;  vector projection = (a·b/|b|²)b"),
 ("Cross product", "|a × b| = |a||b|sinθ;  a ∥ b ⟺ a × b = 0"),
 ("Area", "triangle ½|a × b|;  parallelogram |a × b|;  with diagonals ½|d&#8321; × d&#8322;|"),
 ("Scalar triple product", "[a b c] = a·(b × c) = determinant of the components"),
 ("Volume", "parallelepiped |[a b c]|;  tetrahedron (1/6)|[a b c]|"),
 ("Coplanarity", "[a b c] = 0"),
 ("Vector triple product", "a × (b × c) = (a·c)b − (a·b)c"),
 ("Section formula", "r = (m b + n a)/(m + n) internally"),
 ("Lagrange", "|a × b|² = |a|²|b|² − (a·b)²"),
], must=[
 "The dot product is a scalar and commutative; the cross product is a vector and "
 "anticommutative: a × b = −b × a.",
 "[a b c] is unchanged by a cyclic shift and changes sign under a swap. Any repeated "
 "vector makes it zero.",
 "Three vectors are coplanar exactly when their scalar triple product vanishes &#8212; "
 "the fastest test in the chapter.",
 "î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ; reversing any of these flips the sign.",
 "a × b is perpendicular to both a and b, so (a × b)·a = 0 is a free simplification.",
], traps=[
 "a·b = a·c does <b>not</b> give b = c &#8212; it gives a·(b − c) = 0, so a is "
 "perpendicular to b − c. The same caution applies to the cross product.",
 "The vector triple product is not associative: a × (b × c) ≠ (a × b) × c. The BAC−CAB "
 "expansion is for the bracketing shown.",
 "Projection of a on b and of b on a are different numbers; read which way round.",
])

CH['Matrices and Determinants'] = dict(formulae=[
 ("Determinant of order 2", "|A| = ad − bc"),
 ("Adjoint and inverse", "A⁻¹ = adj A/|A|,  |A| ≠ 0;  A(adj A) = |A| I"),
 ("Determinant identities", "|AB| = |A||B|;  |kA| = k&#8319;|A|;  |Aᵀ| = |A|;  "
  "|A⁻¹| = 1/|A|"),
 ("Adjoint", "|adj A| = |A|^(n−1);  adj(adj A) = |A|^(n−2)A"),
 ("Symmetric / skew", "Aᵀ = A  /  Aᵀ = −A, diagonal zero, |A| = 0 for odd order"),
 ("Any square matrix", "A = ½(A + Aᵀ) + ½(A − Aᵀ)"),
 ("Orthogonal", "AAᵀ = I, so |A| = ±1"),
 ("System AX = B", "unique if |A| ≠ 0;  |A| = 0 and (adj A)B = 0 → infinite; "
  "(adj A)B ≠ 0 → none"),
 ("Cramer", "x = Δ&#8321;/Δ, y = Δ&#8322;/Δ, z = Δ&#8323;/Δ"),
 ("Homogeneous system", "non-trivial solution ⟺ |A| = 0"),
], must=[
 "Matrix multiplication is associative and distributive but <b>not</b> commutative, "
 "and AB = 0 does not force A = 0 or B = 0.",
 "(AB)ᵀ = BᵀAᵀ and (AB)⁻¹ = B⁻¹A⁻¹ &#8212; the order reverses.",
 "A determinant with two equal rows or columns is zero; interchanging two rows changes "
 "its sign; a common factor may be taken out of one row or column only.",
 "The determinant of a triangular matrix is the product of the diagonal entries.",
 "For a 3×3 skew-symmetric matrix the determinant is always zero, so it can never be "
 "invertible.",
], traps=[
 "|kA| = k&#8319;|A| with n the <b>order</b>, not k|A|. This single fact accounts for a "
 "large share of the errors in this chapter.",
 "adj A exists for every square matrix; A⁻¹ only when |A| ≠ 0.",
 "A homogeneous system always has the trivial solution, so 'no solution' is never an "
 "option for one &#8212; the question is whether there are others.",
])

CH['Conic Sections'] = dict(formulae=[
 ("Parabola y² = 4ax", "focus (a, 0), directrix x = −a, latus rectum 4a, "
  "parametric (at², 2at)"),
 ("Tangent to y² = 4ax", "at (x&#8321;, y&#8321;): yy&#8321; = 2a(x + x&#8321;);  "
  "slope form y = mx + a/m"),
 ("Ellipse x²/a² + y²/b² = 1", "e² = 1 − b²/a², foci (±ae, 0), directrix x = ±a/e, "
  "LR = 2b²/a"),
 ("Ellipse, parametric", "(a cosθ, b sinθ);  tangent xx&#8321;/a² + yy&#8321;/b² = 1"),
 ("Tangent, slope form", "y = mx ± √(a²m² + b²)"),
 ("Hyperbola x²/a² − y²/b² = 1", "e² = 1 + b²/a², asymptotes y = ±(b/a)x, LR = 2b²/a"),
 ("Hyperbola, parametric", "(a secθ, b tanθ);  tangent y = mx ± √(a²m² − b²)"),
 ("Rectangular hyperbola", "xy = c², e = √2, parametric (ct, c/t)"),
 ("Focal distance", "parabola x + a;  ellipse a ± ex;  hyperbola ex ± a"),
 ("Focal chord of a parabola", "t&#8321;t&#8322; = −1;  semi-latus rectum is the "
  "harmonic mean of the two segments"),
 ("Director circle", "ellipse x² + y² = a² + b²;  hyperbola a² − b²"),
], must=[
 "Eccentricity: parabola e = 1, ellipse e &lt; 1, hyperbola e &gt; 1, circle e = 0.",
 "The sum of focal distances is constant (2a) for an ellipse; the difference is "
 "constant (2a) for a hyperbola.",
 "The tangent at any point of a parabola bisects the angle between the focal chord and "
 "the perpendicular to the directrix &#8212; the reflection property.",
 "A conjugate hyperbola swaps the roles of a and b; if e and e′ are the two "
 "eccentricities then 1/e² + 1/e′² = 1.",
 "The chord of contact from an external point (x&#8321;, y&#8321;) is T = 0, in every "
 "conic.",
], traps=[
 "In the ellipse, a &gt; b only when the major axis is along x. If b &gt; a the foci "
 "are on the y-axis and e² = 1 − a²/b².",
 "The condition for a line to touch uses a²m² + b² for the ellipse and a²m² − b² for "
 "the hyperbola &#8212; the sign follows the conic's own sign.",
 "Latus rectum is 2b²/a for both ellipse and hyperbola but 4a for the parabola; the "
 "letters mean different things.",
])

CH['Complex Numbers and Quadratic Equations'] = dict(formulae=[
 ("Modulus and argument", "|z| = √(x² + y²);  z = r(cosθ + i sinθ) = re^(iθ)"),
 ("Conjugate", "z z̄ = |z|²;  |z&#8321;z&#8322;| = |z&#8321;||z&#8322;|;  "
  "arg(z&#8321;z&#8322;) = arg z&#8321; + arg z&#8322;"),
 ("De Moivre", "(cosθ + i sinθ)&#8319; = cos nθ + i sin nθ"),
 ("nth roots of unity", "1, ω, ω², …; sum 0, product (−1)^(n+1)"),
 ("Cube roots", "1 + ω + ω² = 0,  ω³ = 1"),
 ("Triangle inequality", "||z&#8321;| − |z&#8322;|| ≤ |z&#8321; + z&#8322;| ≤ "
  "|z&#8321;| + |z&#8322;|"),
 ("Roots of ax² + bx + c = 0", "α + β = −b/a,  αβ = c/a;  α − β = √D/a"),
 ("Discriminant", "D = b² − 4ac: &gt;0 real distinct, =0 equal, &lt;0 conjugate complex"),
 ("Common root", "(c&#8321;a&#8322; − c&#8322;a&#8321;)² = (a&#8321;b&#8322; − "
  "a&#8322;b&#8321;)(b&#8321;c&#8322; − b&#8322;c&#8321;)"),
 ("Both roots common", "a&#8321;/a&#8322; = b&#8321;/b&#8322; = c&#8321;/c&#8322;"),
 ("Sign of the quadratic", "same sign as a for all x when D &lt; 0"),
], must=[
 "For real coefficients, complex and surd roots occur in conjugate pairs &#8212; which "
 "is why a cubic with real coefficients always has at least one real root.",
 "|z − z&#8321;| = r is a circle; |z − z&#8321;| = |z − z&#8322;| is the perpendicular "
 "bisector; |z − z&#8321;| + |z − z&#8322;| = k is an ellipse.",
 "Multiplying by i rotates a point 90° anticlockwise about the origin; multiplying by "
 "e^(iθ) rotates by θ.",
 "For roots of a quadratic to be of opposite sign, c/a &lt; 0; both positive needs "
 "−b/a &gt; 0 and c/a &gt; 0 with D ≥ 0.",
 "1 + ω + ω² = 0 collapses most cube-root-of-unity expressions in a line.",
], traps=[
 "√(−a)·√(−b) ≠ √(ab) when both are negative &#8212; it is −√(ab). This is the classic "
 "&#8216;proof&#8217; that 1 = −1.",
 "arg(z) is taken in (−π, π]; adding arguments can push you out of the principal range "
 "and a 2π correction is needed.",
 "If one root is 2 + √3 then the other is 2 − √3 <b>only when the coefficients are "
 "rational</b>.",
])

CH['Limits, Continuity and Differentiability'] = dict(formulae=[
 ("Standard limits", "lim(sin x)/x = 1;  lim(tan x)/x = 1;  lim(1 − cos x)/x² = ½"),
 ("Exponential and log", "lim(e&#7511; − 1)/x = 1;  lim(a&#7511; − 1)/x = ln a;  "
  "lim ln(1 + x)/x = 1"),
 ("Power", "lim(x&#8319; − a&#8319;)/(x − a) = n a^(n−1)"),
 ("The e limit", "lim(1 + x)^(1/x) = e;  1^∞ form: e^(lim f(g − 1))"),
 ("L'Hôpital", "0/0 or ∞/∞: differentiate numerator and denominator separately"),
 ("Continuity at a", "LHL = RHL = f(a)"),
 ("Differentiability at a", "LHD = RHD, both finite"),
 ("Product and quotient", "(uv)′ = u′v + uv′;  (u/v)′ = (u′v − uv′)/v²"),
 ("Chain rule", "dy/dx = (dy/du)(du/dx)"),
 ("Parametric", "dy/dx = (dy/dt)/(dx/dt)"),
 ("Logarithmic differentiation", "for y = f(x)^g(x), take ln first"),
 ("Rolle / Lagrange", "f(a) = f(b) ⟹ f′(c) = 0;  f′(c) = (f(b) − f(a))/(b − a)"),
], must=[
 "Differentiable ⟹ continuous, but not the reverse. |x| at 0 is the standard "
 "counterexample; so is x^(1/3) (vertical tangent).",
 "A limit exists only if both one-sided limits exist and agree, and this is where "
 "[x], {x} and |x| questions are decided.",
 "Rolle's theorem needs continuity on [a, b], differentiability on (a, b) and "
 "f(a) = f(b). All three hypotheses get tested.",
 "For 1^∞, 0⁰ and ∞⁰ take logarithms first; L'Hôpital applies only to 0/0 and ∞/∞.",
 "If f is continuous on [a, b] it attains its bounds and takes every value between "
 "f(a) and f(b) (intermediate value theorem) &#8212; useful for &#8216;how many "
 "roots&#8217; questions.",
], traps=[
 "lim(sin x)/x = 1 only when x is in <b>radians</b>. In degrees it is π/180.",
 "A function can be continuous everywhere and differentiable nowhere; and a "
 "derivative can exist without being continuous.",
 "Applying L'Hôpital to a form that is not indeterminate gives the wrong answer &#8212; "
 "check the form each time you differentiate again.",
])

CH['Trigonometry and Inverse Trigonometry'] = dict(formulae=[
 ("Compound angles", "sin(A ± B) = sinA cosB ± cosA sinB;  "
  "cos(A ± B) = cosA cosB ∓ sinA sinB"),
 ("Multiple angles", "sin2A = 2sinA cosA;  cos2A = 2cos²A − 1 = 1 − 2sin²A;  "
  "tan2A = 2t/(1 − t²)"),
 ("Triple angle", "sin3A = 3sinA − 4sin³A;  cos3A = 4cos³A − 3cosA"),
 ("Sum to product", "sinC + sinD = 2 sin((C+D)/2) cos((C−D)/2)"),
 ("General solutions", "sinθ = sinα → θ = nπ + (−1)&#8319;α;  cosθ = cosα → "
  "θ = 2nπ ± α;  tanθ = tanα → θ = nπ + α"),
 ("a cosθ + b sinθ", "range −√(a² + b²) to √(a² + b²)"),
 ("Sine and cosine rules", "a/sinA = 2R;  cosA = (b² + c² − a²)/2bc"),
 ("Area of a triangle", "½ab sinC = abc/4R = rs = √(s(s−a)(s−b)(s−c))"),
 ("Principal ranges", "sin⁻¹ [−π/2, π/2];  cos⁻¹ [0, π];  tan⁻¹ (−π/2, π/2)"),
 ("Complementary", "sin⁻¹x + cos⁻¹x = π/2;  tan⁻¹x + cot⁻¹x = π/2"),
 ("Sum of arctangents", "tan⁻¹x + tan⁻¹y = tan⁻¹((x + y)/(1 − xy)), xy &lt; 1"),
 ("Double", "2tan⁻¹x = tan⁻¹(2x/(1 − x²)) = sin⁻¹(2x/(1 + x²)) = cos⁻¹((1−x²)/(1+x²))"),
], must=[
 "Every inverse-trig identity carries a domain restriction, and the papers test the "
 "restriction more often than the identity.",
 "sin⁻¹(sin x) = x only for x in [−π/2, π/2]; outside, reduce the angle into the "
 "principal range first.",
 "tan⁻¹x + tan⁻¹y needs + π if x, y &gt; 0 and xy &gt; 1, and − π if x, y &lt; 0 and "
 "xy &gt; 1.",
 "The maximum of a cosθ + b sinθ is √(a² + b²) and it is attained &#8212; a one-line "
 "answer to many range questions.",
 "In any triangle A + B + C = π, so sin(A + B) = sinC and cos(A + B) = −cosC.",
], traps=[
 "cos⁻¹ is decreasing, so applying it to an inequality reverses the direction.",
 "The general solution of sinθ = 0 is θ = nπ, of cosθ = 0 is θ = (2n + 1)π/2 &#8212; "
 "swapping these is common under time pressure.",
 "Squaring a trigonometric equation introduces extraneous roots; every solution must "
 "be checked in the original.",
])

CH['Sequences and Series'] = dict(formulae=[
 ("AP", "T&#8319; = a + (n − 1)d;  S&#8319; = (n/2)(2a + (n − 1)d) = (n/2)(a + l)"),
 ("GP", "T&#8319; = ar^(n−1);  S&#8319; = a(r&#8319; − 1)/(r − 1);  S&#8734; = a/(1 − r), "
  "|r| &lt; 1"),
 ("HP", "reciprocals are in AP;  T&#8319; = 1/(a + (n − 1)d)"),
 ("Means", "AM = (a + b)/2, GM = √(ab), HM = 2ab/(a + b);  G² = AH;  AM ≥ GM ≥ HM"),
 ("Standard sums", "Σn = n(n+1)/2;  Σn² = n(n+1)(2n+1)/6;  Σn³ = [n(n+1)/2]²"),
 ("AGP", "S&#8734; = a/(1 − r) + dr/(1 − r)²"),
 ("Telescoping", "1/(n(n+1)) = 1/n − 1/(n+1)"),
 ("Insert n means (AP)", "d = (b − a)/(n + 1)"),
 ("Insert n means (GP)", "r = (b/a)^(1/(n+1))"),
], must=[
 "In an AP, any term is the arithmetic mean of its neighbours; the sum of terms "
 "equidistant from the ends is constant.",
 "AM ≥ GM ≥ HM for positive numbers, with equality only when all the numbers are "
 "equal &#8212; this settles most maximum/minimum questions in the chapter.",
 "An infinite GP converges only for |r| &lt; 1.",
 "For three terms in AP take a − d, a, a + d; in GP take a/r, a, ar. It removes one "
 "unknown immediately.",
], traps=[
 "S&#8319; = (n/2)(a + l) needs l to be the <b>nth</b> term, not just any last term "
 "mentioned.",
 "A sequence can be in AP and GP at once only if it is constant.",
 "If a sum runs from n = 0 rather than n = 1, the count of terms changes by one; this "
 "is the most frequent arithmetic slip here.",
])

CH['Sets, Relations and Functions'] = dict(formulae=[
 ("Counting", "n(A ∪ B) = n(A) + n(B) − n(A ∩ B)"),
 ("Three sets", "n(A∪B∪C) = Σn(A) − Σn(A∩B) + n(A∩B∩C)"),
 ("Subsets", "a set with n elements has 2&#8319; subsets, 2&#8319; − 1 proper"),
 ("Number of relations", "from A to B: 2^(mn)"),
 ("Number of functions", "n&#7504; from a set of m to a set of n"),
 ("One-one functions", "n!/(n − m)! for m ≤ n"),
 ("Onto functions", "Σ(−1)&#7523; ⁿC&#7523; (n − r)&#7504;"),
 ("Equivalence relation", "reflexive, symmetric and transitive"),
 ("Inverse of a composite", "(f o g)⁻¹ = g⁻¹ o f⁻¹"),
 ("Periods", "sin, cos 2π;  tan, cot π;  {x} 1;  |sin x| π"),
], must=[
 "A function is invertible exactly when it is a bijection &#8212; one-one and onto.",
 "A one-one function on a finite set of the same size is automatically onto, but this "
 "fails for infinite sets (n → n + 1 on ℕ).",
 "Check one-one by f(x&#8321;) = f(x&#8322;) ⟹ x&#8321; = x&#8322;, or by showing f is "
 "strictly monotonic. Check onto by solving y = f(x) for x and comparing with the "
 "codomain.",
 "An equivalence relation partitions the set into disjoint equivalence classes.",
 "An even function is symmetric about the y-axis, an odd one about the origin; every "
 "function splits into an even and an odd part.",
], traps=[
 "A relation can be symmetric and transitive without being reflexive &#8212; the empty "
 "relation on a non-empty set is the standard example, so the three conditions must "
 "each be checked.",
 "'Into' is the negation of onto, not a separate category from one-one.",
 "The period of sin(kx) is 2π/|k|; forgetting the modulus gives a negative period.",
])

CH['Definite Integration and Areas'] = dict(formulae=[
 ("Fundamental theorem", "∫&#8336;&#7495; f(x)dx = F(b) − F(a)"),
 ("Reversal and splitting", "∫&#8336;&#7495; = −∫&#7495;&#8336;;  ∫&#8336;&#7495; = "
  "∫&#8336;&#7580; + ∫&#7580;&#7495;"),
 ("King's rule", "∫&#8336;&#7495; f(x)dx = ∫&#8336;&#7495; f(a + b − x)dx"),
 ("Zero to a", "∫&#8320;&#7491; f(x)dx = ∫&#8320;&#7491; f(a − x)dx"),
 ("Even and odd", "∫&#8331;&#8336;&#7491; f = 2∫&#8320;&#7491; f if even, 0 if odd"),
 ("Periodic", "∫&#8320;^(nT) f = n∫&#8320;^T f"),
 ("Property with 2a", "∫&#8320;^(2a) f = 2∫&#8320;&#7491; f if f(2a − x) = f(x), "
  "0 if f(2a − x) = −f(x)"),
 ("Leibnitz rule", "d/dx ∫_(g(x))^(h(x)) f(t)dt = f(h)h′ − f(g)g′"),
 ("Area under a curve", "A = ∫&#8336;&#7495; y dx, taking |y| where it dips below"),
 ("Between two curves", "A = ∫ (y_upper − y_lower) dx"),
 ("Walli's formula", "∫&#8320;^(π/2) sin&#8319;x dx = ∫&#8320;^(π/2) cos&#8319;x dx, "
  "the standard product form"),
], must=[
 "A definite integral is a number, so the variable of integration is a dummy &#8212; "
 "you may rename it freely, which is what makes King's rule work.",
 "The reflection property ∫&#8320;&#7491; f(x)dx = ∫&#8320;&#7491; f(a − x)dx turns "
 "most &#8216;impossible&#8217; definite integrals into 2I = something elementary.",
 "For area, sketch first. Where the curve crosses the axis inside the interval you "
 "must split the integral or the positive and negative parts cancel.",
 "∫&#8320;&#7491; [x]dx and integrals of {x} are handled by splitting at every integer.",
], traps=[
 "Area is never negative. ∫ y dx can be, and reporting it as an area is the standard "
 "lost mark.",
 "When substituting, change the limits too &#8212; or convert back before applying "
 "them, but not both.",
 "∫&#8331;&#8321;¹ dx/x² is <b>not</b> zero by the odd-function rule; the integrand is "
 "even and the integral diverges at 0.",
])

CH['Circles'] = dict(formulae=[
 ("General equation", "x² + y² + 2gx + 2fy + c = 0;  centre (−g, −f), r = √(g² + f² − c)"),
 ("Standard", "(x − h)² + (y − k)² = r²"),
 ("Tangent at (x&#8321;, y&#8321;)", "xx&#8321; + yy&#8321; + g(x + x&#8321;) + "
  "f(y + y&#8321;) + c = 0"),
 ("Condition for tangency", "distance from centre = r;  y = mx ± r√(1 + m²)"),
 ("Length of the tangent", "√(S&#8321;) = √(x&#8321;² + y&#8321;² + 2gx&#8321; + "
  "2fy&#8321; + c)"),
 ("Chord of contact", "T = 0"),
 ("Chord bisected at a point", "T = S&#8321;"),
 ("Family through two circles", "S&#8321; + λS&#8322; = 0;  radical axis S&#8321; − "
  "S&#8322; = 0"),
 ("Orthogonal circles", "2g&#8321;g&#8322; + 2f&#8321;f&#8322; = c&#8321; + c&#8322;"),
 ("Director circle", "x² + y² = 2r², locus of ⊥ tangents"),
 ("Angle subtended", "length of chord = 2√(r² − d²), d = distance from the centre"),
], must=[
 "Two circles touch externally when d = r&#8321; + r&#8322; and internally when "
 "d = |r&#8321; − r&#8322;|; they intersect in two points between those.",
 "The radical axis is perpendicular to the line of centres, and for intersecting "
 "circles it is the common chord.",
 "A point lies outside, on, or inside the circle according as S&#8321; is positive, "
 "zero or negative.",
 "Any circle through the intersection of a circle S and a line L is S + λL = 0.",
], traps=[
 "x² + y² + 2gx + 2fy + c = 0 is a circle only if g² + f² − c &gt; 0; it is a point "
 "circle when this is zero and imaginary when negative.",
 "The equation of a circle requires equal coefficients of x² and y² and <b>no</b> xy "
 "term &#8212; check before using the centre formula.",
])

CH['Probability'] = dict(formulae=[
 ("Addition", "P(A ∪ B) = P(A) + P(B) − P(A ∩ B)"),
 ("Conditional", "P(A|B) = P(A ∩ B)/P(B)"),
 ("Multiplication", "P(A ∩ B) = P(A)P(B|A);  independent ⟹ P(A)P(B)"),
 ("Total probability", "P(A) = ΣP(Eᵢ)P(A|Eᵢ)"),
 ("Bayes", "P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ)/ΣP(Eⱼ)P(A|Eⱼ)"),
 ("Binomial", "P(X = r) = ⁿC&#7523; p&#7523; q^(n−r);  mean np, variance npq"),
 ("At least one", "1 − (1 − p)&#8319;"),
 ("Odds", "in favour a : b ⟹ P = a/(a + b)"),
 ("Expectation", "E(X) = Σ xᵢ pᵢ;  Var(X) = E(X²) − [E(X)]²"),
], must=[
 "Mutually exclusive means P(A ∩ B) = 0; independent means P(A ∩ B) = P(A)P(B). Two "
 "events with non-zero probability cannot be both.",
 "For a binomial, variance &lt; mean always, since q &lt; 1. That is often enough to "
 "eliminate options.",
 "Bayes' theorem reverses the conditioning &#8212; it goes from P(evidence|cause) to "
 "P(cause|evidence).",
 "If A and B are independent, so are A′ and B, A and B′, and A′ and B′.",
], traps=[
 "'At least one' is almost always fastest as 1 − P(none).",
 "When cards or balls are drawn <b>without</b> replacement the trials are not "
 "independent and the binomial does not apply.",
 "P(A|B) and P(B|A) are different numbers; the base-rate error is exactly this "
 "confusion, and the papers set it deliberately.",
])

CH['Statistics'] = dict(formulae=[
 ("Mean", "x̄ = Σxᵢ/n;  grouped Σfᵢxᵢ/Σfᵢ"),
 ("Median (grouped)", "l + ((N/2 − cf)/f)h"),
 ("Mode (grouped)", "l + ((f&#8321; − f&#8320;)/(2f&#8321; − f&#8320; − f&#8322;))h"),
 ("Empirical relation", "Mode = 3 Median − 2 Mean"),
 ("Variance", "σ² = Σ(xᵢ − x̄)²/n = Σxᵢ²/n − x̄²"),
 ("Grouped variance", "σ² = Σfᵢxᵢ²/N − (Σfᵢxᵢ/N)²"),
 ("Standard deviation", "σ = √(variance)"),
 ("Mean deviation", "about the mean Σ|xᵢ − x̄|/n;  it is least about the median"),
 ("Coefficient of variation", "(σ/x̄) × 100"),
 ("Combined variance", "σ² = (n&#8321;(σ&#8321;² + d&#8321;²) + n&#8322;(σ&#8322;² + "
  "d&#8322;²))/(n&#8321; + n&#8322;),  d = x̄ᵢ − x̄"),
], must=[
 "Adding a constant to every observation shifts the mean but leaves the variance "
 "unchanged; multiplying by k multiplies the mean by k and the variance by k².",
 "Variance is never negative, and is zero only when every observation is equal.",
 "Mean deviation is minimum when taken about the <b>median</b>, not the mean.",
 "The coefficient of variation compares consistency between two data sets; the smaller "
 "CV is the more consistent.",
], traps=[
 "Σxᵢ²/n − x̄² is the variance; Σ(xᵢ − x̄)²/n is the same thing. Using "
 "Σxᵢ²/n − (Σxᵢ)²/n² but forgetting the second square is the standard slip.",
 "A question that changes one observation and asks for the new variance needs the raw "
 "sums Σx and Σx², not the old variance alone.",
])

CH['Three Dimensional Geometry'] = dict(formulae=[
 ("Direction cosines", "l² + m² + n² = 1;  l = a/√(a²+b²+c²) from ratios"),
 ("Line, symmetric form", "(x − x&#8321;)/a = (y − y&#8321;)/b = (z − z&#8321;)/c"),
 ("Line, vector form", "r = a + λb"),
 ("Angle between two lines", "cosθ = |b&#8321;·b&#8322;|/(|b&#8321;||b&#8322;|)"),
 ("Plane", "ax + by + cz = d;  r·n̂ = p;  normal (a, b, c)"),
 ("Plane through three points", "use the determinant form or (r − a)·[(b − a)×(c − a)] = 0"),
 ("Angle between planes", "cosθ = |n&#8321;·n&#8322;|/(|n&#8321;||n&#8322;|)"),
 ("Line and plane", "sinθ = |b·n|/(|b||n|)"),
 ("Distance, point to plane", "|ax&#8321; + by&#8321; + cz&#8321; − d|/√(a² + b² + c²)"),
 ("Shortest distance, skew lines", "|(a&#8322; − a&#8321;)·(b&#8321; × b&#8322;)| / "
  "|b&#8321; × b&#8322;|"),
 ("Coplanar lines", "(a&#8322; − a&#8321;)·(b&#8321; × b&#8322;) = 0"),
 ("Family of planes", "P&#8321; + λP&#8322; = 0"),
], must=[
 "Direction ratios are any multiple of the direction cosines; normalise before using "
 "l² + m² + n² = 1.",
 "A line is parallel to a plane when b·n = 0, and lies in it when additionally a point "
 "of the line satisfies the plane.",
 "The image of a point in a plane is found by stepping twice the foot-of-perpendicular "
 "distance along the normal.",
 "Two lines in space either intersect, are parallel, or are skew; the shortest-distance "
 "formula returns 0 exactly when they intersect.",
], traps=[
 "The angle between a line and a plane uses <b>sine</b>, not cosine &#8212; because it "
 "is measured from the plane, not from the normal.",
 "In the symmetric form the denominators are direction ratios; a zero denominator means "
 "the line is perpendicular to that axis, not that the expression is undefined.",
])

CH['Application of Derivatives'] = dict(formulae=[
 ("Tangent and normal", "slope of tangent = f′(x&#8321;);  normal slope = −1/f′(x&#8321;)"),
 ("Equations", "y − y&#8321; = f′(x&#8321;)(x − x&#8321;)"),
 ("Angle between curves", "tanθ = |(m&#8321; − m&#8322;)/(1 + m&#8321;m&#8322;)|"),
 ("Increasing / decreasing", "f′(x) &gt; 0 increasing, &lt; 0 decreasing on the interval"),
 ("Critical points", "f′(x) = 0 or f′ undefined"),
 ("Second derivative test", "f″ &gt; 0 minimum, f″ &lt; 0 maximum, = 0 inconclusive"),
 ("Rate of change", "dy/dt = (dy/dx)(dx/dt)"),
 ("Approximation", "f(x + Δx) ≈ f(x) + f′(x)Δx"),
 ("Error", "relative error dy/y;  percentage 100 dy/y"),
], must=[
 "The absolute maximum on a closed interval is the largest of the local maxima and the "
 "two endpoint values &#8212; endpoints are never optional.",
 "A function is strictly increasing on an interval when f′ ≥ 0 there and f′ = 0 only at "
 "isolated points.",
 "Two curves are orthogonal when m&#8321;m&#8322; = −1 at every intersection.",
 "For a maximum area or minimum surface problem, write one variable in terms of the "
 "other from the constraint before differentiating.",
], traps=[
 "f′(c) = 0 does not guarantee an extremum; y = x³ at 0 is the counterexample. Check "
 "a sign change of f′.",
 "'Increasing on ℝ − {1}' is not the same as increasing on ℝ, because the set is not "
 "an interval &#8212; a favourite trick.",
 "A normal is vertical where the tangent is horizontal; treat f′ = 0 separately rather "
 "than dividing by it.",
])

CH['Binomial Theorem'] = dict(formulae=[
 ("Expansion", "(x + a)&#8319; = Σ ⁿC&#7523; x^(n−r) a&#7523;"),
 ("General term", "T&#7523;&#8330;&#8321; = ⁿC&#7523; x^(n−r) a&#7523;"),
 ("Middle term", "n even: (n/2 + 1)th;  n odd: two, the (n+1)/2 and (n+3)/2 th"),
 ("Greatest coefficient", "ⁿC_(n/2) for even n;  ⁿC_((n±1)/2) for odd"),
 ("Sum of coefficients", "put x = 1;  of even terms = of odd terms = 2^(n−1)"),
 ("Identities", "ΣⁿC&#7523; = 2&#8319;;  Σr ⁿC&#7523; = n2^(n−1);  Σ(ⁿC&#7523;)² = ²ⁿC&#8345;"),
 ("Pascal", "ⁿC&#7523; + ⁿC&#7523;&#8331;&#8321; = ⁿ⁺¹C&#7523;"),
 ("Negative / fractional index", "(1 + x)^(−n), |x| &lt; 1, infinite series"),
], must=[
 "There are n + 1 terms in the expansion of (x + a)&#8319; for a positive integer n.",
 "The term independent of x is found by setting the total power of x in "
 "T&#7523;&#8330;&#8321; to zero &#8212; write the general term first, always.",
 "Binomial coefficients are symmetric: ⁿC&#7523; = ⁿC_(n−r).",
 "For a negative or fractional index the expansion is infinite and valid only for "
 "|x| &lt; 1.",
], traps=[
 "T&#7523;&#8330;&#8321; is the (r+1)th term, so 'the 5th term' means r = 4. Off-by-one "
 "here is the single most common error in this chapter.",
 "The middle term of an odd-n expansion is two terms, not one.",
])

CH['Differential Equations'] = dict(formulae=[
 ("Order and degree", "order = highest derivative;  degree = its power, after clearing "
  "radicals and fractions"),
 ("Variables separable", "f(y)dy = g(x)dx"),
 ("Homogeneous", "dy/dx = F(y/x);  put y = vx"),
 ("Linear in y", "dy/dx + Py = Q;  IF = e^(∫P dx);  y·IF = ∫Q·IF dx + C"),
 ("Linear in x", "dx/dy + Px = Q, with the roles swapped"),
 ("Reducible to linear (Bernoulli)", "dy/dx + Py = Qy&#8319;;  divide by y&#8319;, "
  "put v = y^(1−n)"),
 ("Exact", "M dx + N dy = 0 with ∂M/∂y = ∂N/∂x"),
], must=[
 "The general solution of an nth-order equation carries n arbitrary constants; a "
 "particular solution fixes them from the given conditions.",
 "Degree is defined only when the equation is a polynomial in the derivatives &#8212; "
 "an equation containing sin(y′) has no degree.",
 "Recognise the form before doing anything: separable, homogeneous, or linear. Nearly "
 "every JEE question is one of the three.",
 "Forming the differential equation of a family means eliminating the arbitrary "
 "constants by differentiating as many times as there are constants.",
], traps=[
 "The integrating factor is e^(∫P dx) with the equation written so the coefficient of "
 "dy/dx is <b>1</b>. Forgetting to divide through first is the standard error.",
 "A homogeneous differential equation is not the same as a homogeneous linear equation; "
 "the word is used for two different things.",
])

CH['Straight Lines'] = dict(formulae=[
 ("Forms", "slope y = mx + c;  point-slope y − y&#8321; = m(x − x&#8321;);  "
  "intercept x/a + y/b = 1;  normal x cosα + y sinα = p"),
 ("Slope", "m = tanθ = (y&#8322; − y&#8321;)/(x&#8322; − x&#8321;)"),
 ("Angle between two lines", "tanθ = |(m&#8321; − m&#8322;)/(1 + m&#8321;m&#8322;)|"),
 ("Parallel / perpendicular", "m&#8321; = m&#8322;  /  m&#8321;m&#8322; = −1"),
 ("Distance, point to line", "|ax&#8321; + by&#8321; + c|/√(a² + b²)"),
 ("Distance between parallels", "|c&#8321; − c&#8322;|/√(a² + b²)"),
 ("Foot of the perpendicular", "(x − x&#8321;)/a = (y − y&#8321;)/b = "
  "−(ax&#8321; + by&#8321; + c)/(a² + b²)"),
 ("Image of a point", "the same with a factor of −2"),
 ("Concurrency", "the 3×3 determinant of coefficients is zero"),
 ("Angle bisectors", "(a&#8321;x + b&#8321;y + c&#8321;)/√(a&#8321;²+b&#8321;²) = "
  "±(a&#8322;x + b&#8322;y + c&#8322;)/√(a&#8322;²+b&#8322;²)"),
 ("Centroid", "((x&#8321;+x&#8322;+x&#8323;)/3, (y&#8321;+y&#8322;+y&#8323;)/3)"),
 ("Area of a triangle", "½|x&#8321;(y&#8322;−y&#8323;) + x&#8322;(y&#8323;−y&#8321;) + "
  "x&#8323;(y&#8321;−y&#8322;)|"),
], must=[
 "Three points are collinear when the area of the triangle they form is zero.",
 "The centroid divides each median 2:1 from the vertex; orthocentre, centroid and "
 "circumcentre are collinear on the Euler line, with G dividing HO in 2:1.",
 "A family of lines through the intersection of L&#8321; and L&#8322; is "
 "L&#8321; + λL&#8322; = 0 &#8212; it avoids finding the point.",
 "To pick the bisector of the angle containing the origin, take the sign that makes "
 "both constant terms positive.",
], traps=[
 "A vertical line has no slope, so any formula with m fails for it; handle x = k "
 "separately.",
 "The perpendicular condition m&#8321;m&#8322; = −1 breaks down when one line is "
 "vertical and the other horizontal.",
])

CH['Permutations and Combinations'] = dict(formulae=[
 ("Permutations", "ⁿP&#7523; = n!/(n − r)!"),
 ("Combinations", "ⁿC&#7523; = n!/(r!(n − r)!);  ⁿC&#7523; = ⁿC_(n−r)"),
 ("With repetition", "n&#7523; arrangements;  ⁿ⁺&#7523;⁻¹C&#7523; selections"),
 ("Alike objects", "n!/(p! q! r!)"),
 ("Circular", "(n − 1)!;  (n − 1)!/2 if clockwise and anticlockwise are the same"),
 ("Divide into groups", "unequal m + n: (m+n)!/(m! n!);  equal 2n: (2n)!/(n! n! 2!)"),
 ("At least one", "2&#8319; − 1 selections from n distinct objects"),
 ("Derangements", "D&#8345; = n!(1 − 1/1! + 1/2! − … + (−1)&#8319;/n!)"),
 ("Number of divisors", "N = p&#7491;q&#7495;r&#7580; ⟹ (a+1)(b+1)(c+1)"),
], must=[
 "Permutation counts arrangements (order matters); combination counts selections (it "
 "does not). Decide which before anything else.",
 "Restrictions are usually easiest handled by placing the restricted objects first, or "
 "by subtracting the unwanted cases from the total.",
 "'Together' problems: tie the group into one block, arrange the blocks, then arrange "
 "within the block.",
 "'Never together' = total − (always together).",
], traps=[
 "In circular arrangements one position is fixed to remove rotations, giving (n − 1)! "
 "&#8212; and necklaces and garlands halve it again for reflection.",
 "Dividing into equal groups needs the extra division by the number of groups "
 "factorial, unless the groups are labelled.",
])

CH['Indefinite Integration'] = dict(formulae=[
 ("Power and log", "∫x&#8319;dx = x^(n+1)/(n+1) + C, n ≠ −1;  ∫dx/x = ln|x| + C"),
 ("Exponential", "∫e&#7511;dx = e&#7511; + C;  ∫a&#7511;dx = a&#7511;/ln a + C"),
 ("Trigonometric", "∫sin = −cos;  ∫sec²= tan;  ∫sec x tan x = sec x;  "
  "∫tan = ln|sec x|"),
 ("Standard forms", "∫dx/(x² + a²) = (1/a)tan⁻¹(x/a);  ∫dx/√(a² − x²) = sin⁻¹(x/a)"),
 ("More", "∫dx/(x² − a²) = (1/2a)ln|(x−a)/(x+a)|;  ∫dx/√(x² ± a²) = ln|x + √(x² ± a²)|"),
 ("By parts", "∫u v dx = u∫v dx − ∫(u′∫v dx)dx;  choose u by ILATE"),
 ("The e&#7511; identity", "∫e&#7511;(f(x) + f′(x))dx = e&#7511;f(x) + C"),
 ("Another", "∫(xf′(x) + f(x))dx = x f(x) + C"),
 ("Partial fractions", "split by linear, repeated and quadratic factors"),
 ("ax² + bx + c", "complete the square, then use a standard form"),
], must=[
 "ILATE orders the choice of the first function for integration by parts: Inverse, "
 "Logarithmic, Algebraic, Trigonometric, Exponential.",
 "∫e&#7511;(f + f′)dx = e&#7511;f is worth recognising on sight &#8212; it turns a "
 "two-page integration by parts into one line.",
 "For ∫dx/(a + b sin x) or with cos x, substitute t = tan(x/2).",
 "For a rational function whose numerator degree is at least the denominator's, divide "
 "first.",
], traps=[
 "The constant of integration is part of the answer; an indefinite integral without "
 "+ C is incomplete.",
 "∫dx/x is ln|x|, with the modulus &#8212; without it the answer is wrong for x &lt; 0.",
 "Two correct antiderivatives can differ by a constant and look completely different; "
 "check by differentiating rather than by matching forms.",
])

CH['Mathematical Reasoning'] = dict(formulae=[
 ("Negation", "~(p ∧ q) = ~p ∨ ~q;  ~(p ∨ q) = ~p ∧ ~q  (De Morgan)"),
 ("Implication", "p → q ≡ ~p ∨ q;  ~(p → q) = p ∧ ~q"),
 ("Converse / inverse / contrapositive", "q → p  /  ~p → ~q  /  ~q → ~p"),
 ("Biconditional", "p ↔ q ≡ (p → q) ∧ (q → p)"),
 ("Tautology / contradiction", "always true / always false"),
], must=[
 "A statement and its contrapositive are logically equivalent; so are the converse and "
 "the inverse. A statement is <b>not</b> equivalent to its converse.",
 "p → q is false only when p is true and q is false.",
 "Negating a quantifier swaps it: ~(∀x, P) = ∃x, ~P.",
], traps=[
 "Because the converse and the inverse are contrapositives of each other, they are "
 "always equivalent &#8212; so an option list offering both as 'the equivalent "
 "statement' has put the same answer down twice.",
 "This chapter was dropped from the JEE Main syllabus after 2023; it is here because "
 "the 2022 and 2023 papers still set it.",
])
