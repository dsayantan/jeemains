# -*- coding: utf-8 -*-
"""Mathematics explanations for the revision booklet.  See explain_physics for the shape."""


def C(title, text, fig=None, ex=None):
    return dict(title=title, text=text, fig=fig, ex=ex)


CH = {}

CH['Vector Algebra'] = [
 C("Two products, two different jobs",
   "The dot product returns a number and measures how much two vectors point the "
   "same way; it is zero exactly when they are perpendicular. The cross product "
   "returns a vector perpendicular to both, whose length is the area of the "
   "parallelogram they span; it is zero exactly when they are parallel. Almost "
   "every question is asking for one of those two facts.",
   ex=("Find the angle between a = î + ĵ and b = ĵ + k̂.",
       "a·b = 1, |a| = |b| = √2, so cosθ = 1/2.",
       "60°.")),
 C("Projection",
   "The projection of a on b is a·b/|b| — a signed length, negative if a leans "
   "away from b. Multiply by the unit vector along b to get the vector "
   "projection. Note that projecting a on b and b on a give different answers.",
   ex=("Find the projection of a = 2î + 3ĵ on b = î.",
       "a·b/|b| = 2/1.",
       "2.")),
 C("The scalar triple product is a volume",
   "[a b c] is the volume of the parallelepiped the three vectors span, with a "
   "sign for orientation. So [a b c] = 0 says the box has collapsed flat — the "
   "three vectors are coplanar. It is unchanged by a cyclic shift and changes "
   "sign under a swap, and any repeated vector kills it.",
   fig='triple_product',
   ex=("Are î + ĵ, ĵ + k̂ and î + k̂ coplanar?",
       "The determinant of their components is |1 1 0; 0 1 1; 1 0 1| = 2.",
       "No — the volume is 2, so they are not coplanar.")),
 C("The cancellation traps",
   "a·b = a·c does not give b = c; it gives a·(b − c) = 0, so a is perpendicular "
   "to b − c. The same caution applies to the cross product. And the vector "
   "triple product is not associative — a × (b × c) is generally not (a × b) × c.",
   ex=("If a × b = a × c and a ≠ 0, what can you conclude?",
       "a × (b − c) = 0, so b − c is parallel to a.",
       "b = c + λa for some scalar λ, not b = c.")),
 C("Area and volume in one line",
   "The area of a triangle on a and b is ½|a × b|; with the diagonals of a "
   "parallelogram it is ½|d₁ × d₂|. The volume of a tetrahedron on three edges is "
   "⅙|[a b c]|. These convert most geometry questions into one determinant.",
   ex=("Find the area of the triangle with vertices at the origin, (1,0,0) and "
       "(0,2,0).",
       "½|a × b| = ½|î × 2ĵ| = ½(2).",
       "1 square unit.")),
]

CH['Matrices and Determinants'] = [
 C("Matrix multiplication does not commute",
   "AB and BA are usually different, and may not both exist. Nor does AB = 0 mean "
   "that A or B is zero. Transposes and inverses reverse the order: (AB)ᵀ = BᵀAᵀ "
   "and (AB)⁻¹ = B⁻¹A⁻¹.",
   ex=("If A and B are 2×2 with AB = 0, must A or B be the zero matrix?",
       "Take A = [[1,0],[0,0]] and B = [[0,0],[0,1]].",
       "No — their product is zero while neither is.")),
 C("Determinant properties do the work",
   "Two equal rows make it zero; swapping two rows flips the sign; a common "
   "factor comes out of one row or column only. A triangular determinant is just "
   "the product of the diagonal. Most determinant questions are solved by row "
   "operations, not by expansion.",
   ex=("Evaluate |1 1 1; a b c; a² b² c²|.",
       "It is the Vandermonde determinant.",
       "(a − b)(b − c)(c − a).")),
 C("The size rule everyone forgets",
   "|kA| = kⁿ|A| for an n×n matrix, not k|A| — the factor comes out of every one "
   "of the n rows. In the same family, |adj A| = |A|ⁿ⁻¹ and |A⁻¹| = 1/|A|.",
   ex=("For a 3×3 matrix with |A| = 2, find |2A| and |adj A|.",
       "|2A| = 2³|A| = 16; |adj A| = |A|² = 4.",
       "16 and 4.")),
 C("Solving systems",
   "If |A| ≠ 0 there is exactly one solution, found by Cramer's rule or A⁻¹B. If "
   "|A| = 0 the system is either inconsistent or has infinitely many solutions, "
   "and (adj A)B decides which. A homogeneous system always has the trivial "
   "solution, so the only question is whether |A| = 0 admits others.",
   ex=("For what k does kx + y = 0, x + ky = 0 have a non-trivial solution?",
       "Need |A| = k² − 1 = 0.",
       "k = ±1.")),
 C("Symmetric and skew-symmetric",
   "Aᵀ = A is symmetric, Aᵀ = −A skew. A skew matrix has zeros down the diagonal, "
   "and if its order is odd its determinant is zero — so it can never be "
   "inverted. Any square matrix splits uniquely into a symmetric and a skew part, "
   "½(A + Aᵀ) + ½(A − Aᵀ).",
   ex=("Why is the determinant of a 3×3 skew-symmetric matrix always zero?",
       "|A| = |Aᵀ| = |−A| = (−1)³|A| = −|A|.",
       "Because |A| = −|A| forces |A| = 0.")),
]

CH['Conic Sections'] = [
 C("One definition, three curves",
   "Every conic is the set of points whose distance from a fixed focus is e times "
   "the distance from a fixed directrix. e = 1 gives a parabola, e < 1 an "
   "ellipse, e > 1 a hyperbola. Everything else — foci, latus rectum, asymptotes "
   "— follows from that one statement.",
   fig='conics',
   ex=("An ellipse has a = 5 and b = 3. Find its eccentricity and foci.",
       "e² = 1 − b²/a² = 1 − 9/25, so e = 4/5; ae = 4.",
       "e = 0.8, foci at (±4, 0).")),
 C("The focal distance properties",
   "For an ellipse the sum of the distances to the two foci is constant at 2a; "
   "for a hyperbola the difference is constant at 2a. These turn many 'find the "
   "locus' questions into a single line of algebra.",
   ex=("A point moves so that its distances from (3,0) and (−3,0) add to 10. "
       "What is its path?",
       "Sum constant: an ellipse with 2a = 10, ae = 3, so b² = 25 − 9.",
       "x²/25 + y²/16 = 1.")),
 C("Tangents",
   "At a point on the curve the tangent is got by 'splitting' the equation: "
   "x² → xx₁, y² → yy₁, and so on — the rule written as T = 0. In slope form the "
   "condition for y = mx + c to touch is c² = a²m² + b² for the ellipse and "
   "c² = a²m² − b² for the hyperbola; the sign follows the conic's own.",
   ex=("For what c does y = 2x + c touch x²/9 + y²/4 = 1?",
       "c² = a²m² + b² = 9(4) + 4.",
       "c = ±√40.")),
 C("Watch which axis is major",
   "The formula e² = 1 − b²/a² assumes a > b, with the major axis along x. If "
   "b > a the foci lie on the y-axis and the roles swap. Checking which "
   "denominator is larger before writing anything down prevents a whole class of "
   "wrong answers.",
   ex=("Find the foci of x²/9 + y²/25 = 1.",
       "Here 25 > 9, so the major axis is vertical: a² = 25, b² = 9, "
       "e² = 1 − 9/25.",
       "(0, ±4).")),
]

CH['Complex Numbers and Quadratic Equations'] = [
 C("A complex number is a point, and multiplying is rotating",
   "Writing z = re^(iθ) makes multiplication geometric: moduli multiply and "
   "arguments add. Multiplying by i is a quarter turn anticlockwise about the "
   "origin. Once that is seen, most 'find the locus' and 'rotate the vertex' "
   "questions become short.",
   ex=("What does multiplying z by i do geometrically?",
       "|i| = 1 and arg i = π/2, so the modulus is unchanged and the argument "
       "rises by π/2.",
       "Rotates z by 90° anticlockwise about the origin.")),
 C("Loci in the complex plane",
   "|z − z₁| = r is a circle; |z − z₁| = |z − z₂| is the perpendicular bisector "
   "of the segment joining them; |z − z₁| + |z − z₂| = k is an ellipse with those "
   "two as foci. Recognising the form beats expanding into x and y.",
   ex=("What does |z − 1| = |z + 1| describe?",
       "Equidistant from 1 and −1.",
       "The imaginary axis, x = 0.")),
 C("Cube roots of unity",
   "1, ω and ω² satisfy ω³ = 1 and 1 + ω + ω² = 0. That second identity collapses "
   "almost any symmetric expression in them in a line, and powers of ω reduce "
   "modulo 3.",
   ex=("Find (1 + ω − ω²)³.",
       "1 + ω = −ω², so the bracket is −2ω², and (−2ω²)³ = −8ω⁶ = −8.",
       "−8.")),
 C("What the roots of a quadratic tell you",
   "Sum −b/a, product c/a, and the discriminant decides the nature. For both "
   "roots positive you need the sum and product both positive with D ≥ 0; for "
   "opposite signs you only need c/a < 0. If the coefficients are real, complex "
   "and surd roots come in conjugate pairs — but only if they are <i>rational</i> for "
   "the surd case.",
   ex=("For what k does x² − kx + 4 = 0 have equal roots?",
       "D = k² − 16 = 0.",
       "k = ±4.")),
 C("The square-root trap",
   "√(−a)·√(−b) is not √(ab) when both are negative; it is −√(ab). Ignoring this "
   "is the standard fake proof that 1 = −1, and it is set deliberately.",
   ex=("Evaluate √(−4)·√(−9).",
       "= (2i)(3i) = 6i² .",
       "−6, not +6.")),
]

CH['Limits, Continuity and Differentiability'] = [
 C("A limit needs both sides to agree",
   "The limit exists only if the left-hand and right-hand limits exist and are "
   "equal. Questions involving |x|, [x] or {x} are almost always decided at this "
   "step, so evaluate the two sides separately rather than substituting.",
   ex=("Does lim(x→0) |x|/x exist?",
       "From the right it is +1, from the left −1.",
       "No — the two sides disagree.")),
 C("Continuity and differentiability are not the same",
   "Differentiable implies continuous, never the other way round. y = |x| is "
   "continuous everywhere but has no derivative at 0, because the slope jumps "
   "from −1 to +1. A vertical tangent, as in x^(1/3) at 0, also breaks "
   "differentiability while continuity survives.",
   fig='corner_point',
   ex=("Is f(x) = |x − 2| differentiable at x = 2?",
       "Left derivative −1, right derivative +1.",
       "No, though it is continuous there.")),
 C("The standard limits, and 1^∞",
   "Learn sin x/x → 1, (eˣ − 1)/x → 1, ln(1+x)/x → 1 and (1 + x)^(1/x) → e. For a "
   "1^∞ form the answer is e^(lim f(g − 1)); for 0⁰ and ∞⁰ take logarithms. "
   "L'Hôpital applies only to 0/0 and ∞/∞, and the form must be rechecked after "
   "each differentiation.",
   ex=("Evaluate lim(x→0) (1 + 2x)^(1/x).",
       "1^∞ form: e^(lim (1/x)(2x)) = e².",
       "e².")),
 C("Rolle and the mean value theorem",
   "Rolle needs continuity on the closed interval, differentiability on the open "
   "one, and equal end values; then f′ vanishes somewhere inside. The mean value "
   "theorem drops the last condition and says the slope equals the average slope "
   "somewhere. Questions usually test whether the hypotheses actually hold.",
   ex=("Does Rolle's theorem apply to f(x) = |x| on [−1, 1]?",
       "f(−1) = f(1) and f is continuous, but f is not differentiable at 0.",
       "No — differentiability fails inside the interval.")),
]

CH['Trigonometry and Inverse Trigonometry'] = [
 C("Principal ranges are the whole game",
   "sin⁻¹ returns values in [−π/2, π/2], cos⁻¹ in [0, π], tan⁻¹ in (−π/2, π/2). "
   "So sin⁻¹(sin x) equals x only when x is already in that range; otherwise you "
   "must first reduce the angle. More marks are lost here than on any identity.",
   fig='unit_circle',
   ex=("Find sin⁻¹(sin 3π/4).",
       "3π/4 is outside [−π/2, π/2]; sin(3π/4) = sin(π/4).",
       "π/4, not 3π/4.")),
 C("The sum formula and its correction terms",
   "tan⁻¹x + tan⁻¹y = tan⁻¹((x+y)/(1−xy)) only when xy < 1. If x, y > 0 and "
   "xy > 1 you must add π; if both are negative with xy > 1, subtract π. The "
   "correction is exactly what the examiner is checking.",
   ex=("Evaluate tan⁻¹2 + tan⁻¹3.",
       "xy = 6 > 1 with both positive, so add π: tan⁻¹(5/−5) + π = −π/4 + π.",
       "3π/4.")),
 C("General solutions",
   "sinθ = sinα gives θ = nπ + (−1)ⁿα; cosθ = cosα gives θ = 2nπ ± α; "
   "tanθ = tanα gives θ = nπ + α. Squaring an equation on the way introduces "
   "extra roots, so every answer must be tested in the original.",
   ex=("Solve sin 2x = cos x.",
       "2 sin x cos x = cos x → cos x(2 sin x − 1) = 0.",
       "x = (2n+1)π/2 or x = nπ + (−1)ⁿπ/6.")),
 C("Maximum and minimum of a cos θ + b sin θ",
   "It ranges between ±√(a² + b²), and both are attained. That one fact answers a "
   "surprising number of range and maximum questions without any calculus.",
   ex=("Find the maximum of 3 sin x + 4 cos x.",
       "√(3² + 4²).",
       "5.")),
]

CH['Sequences and Series'] = [
 C("AP and GP, and the symmetric trick",
   "For three terms in AP take a − d, a, a + d; for three in GP take a/r, a, ar. "
   "The middle term then cancels from the sum or the product and one unknown "
   "disappears immediately.",
   ex=("Three numbers in AP have sum 15 and product 80. Find them.",
       "Sum 3a = 15 → a = 5; then (5−d)(5)(5+d) = 80 gives 25 − d² = 16.",
       "2, 5, 8 (or 8, 5, 2).")),
 C("The means, and the inequality between them",
   "AM ≥ GM ≥ HM for positive numbers, with equality only when they are all "
   "equal, and G² = AH. That inequality settles most maximum and minimum "
   "questions in this chapter in a line.",
   ex=("Find the least value of x + 1/x for x > 0.",
       "AM ≥ GM: (x + 1/x)/2 ≥ √(x·1/x) = 1.",
       "2, at x = 1.")),
 C("Standard sums and telescoping",
   "Σn, Σn² and Σn³ are worth knowing cold. Where a term splits as a difference — "
   "1/(n(n+1)) = 1/n − 1/(n+1) — the series collapses and only the ends survive.",
   ex=("Find Σ from 1 to n of 1/(k(k+1)).",
       "Each term is 1/k − 1/(k+1); everything cancels but the first and last.",
       "1 − 1/(n+1) = n/(n+1).")),
 C("Infinite geometric series",
   "The sum a/(1 − r) exists only for |r| < 1. For an arithmetico-geometric "
   "series the trick is to write S, multiply by r, and subtract — what is left is "
   "an ordinary GP.",
   ex=("Find 1 + 1/2 + 1/4 + 1/8 + …",
       "a = 1, r = 1/2, |r| &lt; 1 so S = a/(1 − r).",
       "2.")),
]

CH['Sets, Relations and Functions'] = [
 C("Checking the three properties",
   "Reflexive needs (a, a) for every a; symmetric needs (b, a) whenever (a, b); "
   "transitive needs (a, c) whenever (a, b) and (b, c). A relation can be "
   "symmetric and transitive without being reflexive — the empty relation on a "
   "non-empty set — so all three must be checked separately.",
   ex=("Is 'is a sibling of' an equivalence relation on a set of people?",
       "Symmetric and transitive among siblings, but nobody is their own sibling.",
       "No — reflexivity fails.")),
 C("One-one and onto",
   "Prove one-one by showing f(x₁) = f(x₂) forces x₁ = x₂, or that f is strictly "
   "monotonic. Prove onto by solving y = f(x) for x and checking the result lies "
   "in the domain for every y in the codomain. Invertible means both.",
   ex=("Is f: R → R, f(x) = x³ + 1 invertible?",
       "It is strictly increasing, so one-one; and x = (y − 1)^(1/3) exists for "
       "every real y.",
       "Yes, with f⁻¹(y) = (y − 1)^(1/3).")),
 C("Counting functions",
   "From a set of m to a set of n there are nᵐ functions in all, n!/(n − m)! that "
   "are one-one (needing m ≤ n), and a harder inclusion–exclusion count for the "
   "onto ones. These are among the most frequently asked one-mark questions in "
   "the chapter.",
   ex=("How many one-one functions are there from a 3-element set to a "
       "5-element set?",
       "5 × 4 × 3.",
       "60.")),
 C("Domains",
   "Finding a domain is a matter of collecting conditions: no negative under an "
   "even root, no zero denominator, a positive argument for a logarithm, and "
   "[−1, 1] for sin⁻¹ and cos⁻¹. The answer is the intersection of all of them.",
   ex=("Find the domain of f(x) = √(x − 1) + log(3 − x).",
       "Need x &ge; 1 and x &lt; 3.",
       "[1, 3).")),
]

CH['Definite Integration and Areas'] = [
 C("The reflection property",
   "∫₀ᵃ f(x)dx = ∫₀ᵃ f(a − x)dx, because the variable of integration is a dummy. "
   "Adding the two forms often gives 2I = something elementary, which is the "
   "standard way through integrals that look impossible.",
   ex=("Evaluate ∫₀^(π/2) sinx/(sinx + cosx) dx.",
       "Call it I; replacing x by π/2 − x gives the cosine version J. "
       "I + J = π/2 and I = J.",
       "π/4.")),
 C("Even, odd and periodic",
   "Over a symmetric interval an odd function integrates to zero and an even one "
   "to twice the half-integral. Over n periods, a periodic function gives n times "
   "the integral over one. These three observations save a great deal of work.",
   ex=("Evaluate ∫ from −1 to 1 of x³cos x dx.",
       "x³cos x is odd, and the interval is symmetric.",
       "0.")),
 C("Area is not the integral",
   "∫y dx can be negative; an area cannot. Where the curve crosses the axis "
   "inside the interval you must split at the crossing and take the modulus of "
   "each piece, or the parts will cancel.",
   fig='area_under_curve',
   ex=("Find the area between y = sin x and the x-axis from 0 to 2π.",
       "The second arch is below the axis, so take |−2| for it: 2 + 2.",
       "4, not 0.")),
 C("Leibnitz's rule",
   "To differentiate an integral whose limits depend on x, use "
   "d/dx ∫_{g(x)}^{h(x)} f(t)dt = f(h)h′ − f(g)g′. It turns a whole class of "
   "apparently hard questions into a substitution.",
   ex=("Differentiate ∫ from 0 to x² of sin t dt.",
       "f(h)h′ = sin(x²) × 2x.",
       "2x sin(x²).")),
]

CH['Circles'] = [
 C("Reading the general equation",
   "x² + y² + 2gx + 2fy + c = 0 has centre (−g, −f) and radius √(g² + f² − c). "
   "It is a genuine circle only when that is positive; zero gives a point circle "
   "and negative an imaginary one. Check also that the x² and y² coefficients are "
   "equal and there is no xy term.",
   ex=("Find the centre and radius of x² + y² − 4x + 6y − 12 = 0.",
       "Centre (2, −3); r = √(4 + 9 + 12).",
       "Centre (2, −3), radius 5.")),
 C("Tangents from an outside point",
   "The length of either tangent from (x₁, y₁) is √S₁, and the line joining the "
   "two points of contact is the chord of contact, T = 0. A tangent is always "
   "perpendicular to the radius at its point of contact.",
   fig='circle_tangent',
   ex=("Find the length of the tangent from (5, 1) to x² + y² = 9.",
       "√S₁ = √(25 + 1 − 9).",
       "√17.")),
 C("Two circles",
   "Compare the distance between centres with the radii: d = r₁ + r₂ touch "
   "externally, d = |r₁ − r₂| touch internally, in between they cut at two "
   "points. The radical axis S₁ − S₂ = 0 is their common chord when they "
   "intersect, and is always perpendicular to the line of centres.",
   ex=("Do the circles centred at (0,0) and (5,0) with radii 2 and 3 intersect?",
       "d = 5 and r₁ + r₂ = 5.",
       "They touch externally at one point.")),
]

CH['Probability'] = [
 C("Addition and the overlap",
   "P(A ∪ B) = P(A) + P(B) − P(A ∩ B) — the overlap is counted twice by the first "
   "two terms, so it is removed once. For mutually exclusive events the last term "
   "is zero.",
   fig='venn_probability',
   ex=("P(A) = 0.5, P(B) = 0.4 and P(A ∩ B) = 0.2. Find P(A ∪ B).",
       "0.5 + 0.4 − 0.2.",
       "0.7.")),
 C("Independent is not the same as mutually exclusive",
   "Independent means P(A ∩ B) = P(A)P(B); mutually exclusive means the "
   "intersection is empty. Two events with non-zero probabilities cannot be both "
   "— if they cannot happen together, knowing one happened tells you a great deal "
   "about the other.",
   ex=("Can two events with P(A) = 0.3 and P(B) = 0.5 be both independent and "
       "mutually exclusive?",
       "Independence would need P(A∩B) = 0.15; exclusivity needs 0.",
       "No.")),
 C("Bayes reverses the conditioning",
   "You are usually given P(evidence | cause) and asked for P(cause | evidence). "
   "Bayes' theorem makes that swap, weighting by how likely each cause was to "
   "begin with — which is why a rare disease with an accurate test still gives "
   "many false positives.",
   ex=("Two bags: one has 3 red and 2 black, the other 1 red and 4 black. A bag "
       "is chosen at random and a red ball drawn. Which bag was it likelier to "
       "be?",
       "P = (½·3/5)/(½·3/5 + ½·1/5) = 0.3/0.4.",
       "The first, with probability 3/4.")),
 C("Binomial distribution",
   "For n independent trials each with success probability p, "
   "P(X = r) = ⁿC_r p^r q^(n−r), with mean np and variance npq. Since q < 1 the "
   "variance is always less than the mean, which alone rules out some options. It "
   "needs the trials to be independent — so drawing without replacement does not "
   "qualify.",
   ex=("A fair coin is tossed 6 times. Find the probability of exactly 2 heads.",
       "⁶C₂ (1/2)⁶ = 15/64.",
       "15/64.")),
]

CH['Statistics'] = [
 C("What shifting and scaling do",
   "Add a constant to every observation and the mean shifts but the variance does "
   "not. Multiply by k and the mean multiplies by k while the variance multiplies "
   "by k². Many questions are exactly this in disguise.",
   ex=("A data set has mean 10 and variance 4. Each value is doubled and then 3 "
       "is added. Find the new mean and variance.",
       "Mean 2(10) + 3; variance 2²(4).",
       "Mean 23, variance 16.")),
 C("Computing variance without the mean deviations",
   "σ² = Σx²/n − x̄² is almost always faster than Σ(x − x̄)²/n, and it is what you "
   "need when a question changes one observation: keep Σx and Σx², adjust them, "
   "and recompute.",
   ex=("Five observations have Σx = 30 and Σx² = 220. Find the variance.",
       "x̄ = 6; σ² = 220/5 − 36.",
       "8.")),
 C("Mean deviation is least about the median",
   "Not about the mean — this is the one counter-intuitive fact in the chapter "
   "and it gets asked. The coefficient of variation σ/x̄ × 100 compares "
   "consistency between two data sets, and the smaller one is the more "
   "consistent.",
   ex=("Two batsmen average 50, with standard deviations 10 and 5. Who is more "
       "consistent?",
       "CV = 20% and 10%.",
       "The second.")),
]

CH['Three Dimensional Geometry'] = [
 C("Direction cosines and ratios",
   "Direction ratios are any multiple of the direction cosines, which satisfy "
   "l² + m² + n² = 1. Normalising before using that identity is the commonest "
   "omission in the chapter.",
   ex=("Find the direction cosines of the line with direction ratios 1, 2, 2.",
       "Divide by √(1 + 4 + 4) = 3.",
       "1/3, 2/3, 2/3.")),
 C("The angle between a line and a plane uses sine",
   "Because the angle is measured from the plane and the formula compares the "
   "line with the <i>normal</i>, the two are complementary — so sinθ = |b·n|/(|b||n|). "
   "Using cosine here is the standard error.",
   fig='line_plane_3d',
   ex=("Find the angle between the line with direction ratios 1,1,0 and the "
       "plane z = 0.",
       "Normal is 0,0,1; b·n = 0.",
       "0° — the line lies in the plane.")),
 C("Skew lines and the shortest distance",
   "Two lines in space either meet, are parallel, or are skew. The shortest "
   "distance |(a₂ − a₁)·(b₁ × b₂)|/|b₁ × b₂| returns zero exactly when they "
   "intersect, so the same formula also tests coplanarity.",
   ex=("What does it mean if the shortest distance between two lines comes out "
       "as zero?",
       "The numerator is the scalar triple product, which vanishes for coplanar "
       "vectors.",
       "The lines intersect (or are parallel).")),
]

CH['Application of Derivatives'] = [
 C("Increasing, decreasing and the interval catch",
   "f′ > 0 on an interval means increasing there. The word <i>interval</i> matters: "
   "'increasing on R − {1}' is not the same as increasing on R, because that set "
   "is not an interval — and questions are written to exploit it.",
   ex=("Where is f(x) = x³ − 3x increasing?",
       "f′ = 3x² − 3 > 0 for |x| > 1.",
       "On (−∞, −1) and (1, ∞).")),
 C("Finding maxima and minima",
   "Solve f′ = 0, then use the sign of f″: positive means a minimum, negative a "
   "maximum. If f″ is also zero the test is silent and you must look at how f′ "
   "changes sign. On a closed interval, always compare the endpoint values too.",
   fig='maxima_minima',
   ex=("Find the maximum of f(x) = 2x³ − 9x² + 12x on [0, 3].",
       "f′ = 6(x−1)(x−2) = 0 at 1 and 2; f(0)=0, f(1)=5, f(2)=4, f(3)=9.",
       "9, at the endpoint x = 3.")),
 C("Rates of change",
   "Differentiate the relation with respect to time and substitute. The only real "
   "skill is writing the geometric relation first and differentiating second, "
   "rather than trying to do both at once.",
   ex=("A spherical balloon's radius grows at 2 cm/s. How fast is the volume "
       "growing when r = 5?",
       "dV/dt = 4πr²(dr/dt) = 4π(25)(2).",
       "200π cm³/s.")),
]

CH['Binomial Theorem'] = [
 C("Write the general term first",
   "T_{r+1} = ⁿC_r x^(n−r)a^r. Every question — the middle term, the term "
   "independent of x, the coefficient of a given power — is answered by writing "
   "this down and setting the exponent to what is wanted. Note it is the "
   "(r+1)th term, so 'the 5th term' means r = 4.",
   ex=("Find the term independent of x in (x + 1/x²)⁹.",
       "T_{r+1} has x^(9−r)x^(−2r) = x^(9−3r); set 9 − 3r = 0.",
       "r = 3, giving ⁹C₃ = 84.")),
 C("Middle terms and greatest coefficients",
   "If n is even there is one middle term, the (n/2 + 1)th; if n is odd there are "
   "two. The greatest binomial coefficient sits at the middle in the same way. "
   "Putting x = 1 sums all the coefficients, and the even-indexed and odd-indexed "
   "ones each add to 2^(n−1).",
   ex=("Find the sum of the coefficients in (2x − 3)⁴.",
       "Put x = 1: (2 − 3)⁴.",
       "1.")),
]

CH['Differential Equations'] = [
 C("Recognise the type before anything else",
   "Almost every JEE equation is separable, homogeneous, or linear. Separable "
   "splits into f(y)dy = g(x)dx; homogeneous means dy/dx is a function of y/x and "
   "yields to y = vx; linear means dy/dx + Py = Q and yields to the integrating "
   "factor. Spending ten seconds classifying saves minutes.",
   ex=("Solve dy/dx = y/x.",
       "Separable: dy/y = dx/x, so ln y = ln x + c.",
       "y = kx.")),
 C("The integrating factor",
   "For dy/dx + Py = Q the factor is e^(∫P dx), and then y·IF = ∫Q·IF dx + C. The "
   "equation must first be arranged so that the coefficient of dy/dx is exactly "
   "1 — forgetting to divide through is the standard slip.",
   ex=("Find the integrating factor of x dy/dx + 2y = x².",
       "Divide by x first: dy/dx + (2/x)y = x. Then IF = e^(∫2/x dx) = e^(2 ln x).",
       "x².")),
 C("Order, degree and forming the equation",
   "Order is the highest derivative; degree is its power once radicals and "
   "fractions are cleared, and is undefined if the equation is not polynomial in "
   "the derivatives. To form the equation of a family, differentiate as many "
   "times as there are arbitrary constants and eliminate them.",
   ex=("Find the order and degree of (d²y/dx²)³ + (dy/dx)⁵ = 0.",
       "Highest derivative is the second; its power is 3.",
       "Order 2, degree 3.")),
]

CH['Straight Lines'] = [
 C("Choosing the right form",
   "Two points give the two-point form; a point and a slope the point-slope form; "
   "intercepts the intercept form. A vertical line has no slope at all, so any "
   "formula containing m must be set aside and x = k used instead.",
   ex=("Find the equation of the line through (2, 3) and (4, 7).",
       "m = (7−3)/(4−2) = 2; y − 3 = 2(x − 2).",
       "y = 2x − 1.")),
 C("Distance from a point to a line",
   "|ax₁ + by₁ + c|/√(a² + b²), measured along the perpendicular. The same "
   "expression without the modulus tells you which side of the line the point is "
   "on, which is what linear programming questions need.",
   fig='straight_line_forms',
   ex=("Find the distance from (1, 2) to 3x + 4y − 5 = 0.",
       "|3 + 8 − 5|/√(9 + 16) = 6/5.",
       "1.2.")),
 C("The centres of a triangle",
   "Centroid is the average of the vertices and divides each median 2:1. "
   "Orthocentre, centroid and circumcentre lie on the Euler line with G dividing "
   "HO in 2:1. The incentre is the weighted average with the side lengths as "
   "weights.",
   ex=("Find the centroid of the triangle with vertices (0,0), (3,0) and (0,6).",
       "Average the coordinates.",
       "(1, 2).")),
]

CH['Permutations and Combinations'] = [
 C("Order matters, or it does not",
   "That single question decides between permutation and combination, and it is "
   "worth answering explicitly before writing anything. Arranging people in a row "
   "is a permutation; choosing a committee is a combination.",
   ex=("In how many ways can 3 books be chosen from 8, and in how many arranged "
       "on a shelf?",
       "⁸C₃ = 56 to choose; ⁸P₃ = 336 to arrange.",
       "56 and 336.")),
 C("Restrictions: place them first, or subtract",
   "'Always together' — tie the group into one block, arrange the blocks, then "
   "arrange inside the block. 'Never together' — total minus always together. "
   "Handling the restriction first is almost always shorter than case analysis.",
   ex=("In how many ways can 5 people sit in a row with two particular people "
       "always together?",
       "Treat the pair as one: 4! arrangements × 2! within.",
       "48.")),
 C("Circular arrangements",
   "Fixing one position removes the rotations, leaving (n − 1)!. For a necklace "
   "or garland, where turning it over gives nothing new, halve it again.",
   ex=("In how many ways can 6 beads form a necklace?",
       "(6−1)!/2.",
       "60.")),
]

CH['Indefinite Integration'] = [
 C("Choosing the first function: ILATE",
   "For integration by parts take u in the order Inverse, Logarithmic, Algebraic, "
   "Trigonometric, Exponential. The point is to pick the part that becomes "
   "simpler when differentiated.",
   ex=("Evaluate ∫x eˣ dx.",
       "Algebraic before exponential: u = x, dv = eˣdx.",
       "xeˣ − eˣ + C.")),
 C("Two patterns worth recognising on sight",
   "∫eˣ(f(x) + f′(x))dx = eˣf(x) + C, and ∫(xf′(x) + f(x))dx = xf(x) + C. Each "
   "turns what looks like a long integration by parts into a single line, and "
   "they are set every year.",
   ex=("Evaluate ∫eˣ(sin x + cos x)dx.",
       "f = sin x and f′ = cos x.",
       "eˣ sin x + C.")),
 C("Substitutions that always work",
   "For a rational function of sin and cos, t = tan(x/2). For "
   "√(a² − x²) put x = a sinθ; for √(a² + x²) put x = a tanθ; for √(x² − a²) put "
   "x = a secθ. For ax² + bx + c, complete the square and match a standard form.",
   ex=("Evaluate ∫dx/(x² + 4x + 13).",
       "Complete the square: (x+2)² + 9.",
       "(1/3)tan⁻¹((x+2)/3) + C.")),
]

CH['Mathematical Reasoning'] = [
 C("The four related statements",
   "From p → q come the converse q → p, the inverse ~p → ~q and the "
   "contrapositive ~q → ~p. A statement is equivalent to its contrapositive, and "
   "the converse to the inverse — but never to its own converse. This chapter "
   "left the syllabus after 2023 and appears only because the 2022 and 2023 "
   "papers set it.",
   ex=("Write the contrapositive of 'if it rains, the match is cancelled'.",
       "Negate both and reverse.",
       "If the match is not cancelled, then it did not rain.")),
 C("Negating compound statements",
   "~(p ∧ q) = ~p ∨ ~q and ~(p ∨ q) = ~p ∧ ~q; and ~(p → q) = p ∧ ~q, which "
   "surprises people — the negation of an implication is not another implication. "
   "Quantifiers swap: ~(∀x, P) = ∃x, ~P.",
   ex=("Negate 'all students passed'.",
       "The negation of a universal is an existential.",
       "At least one student did not pass.")),
]
