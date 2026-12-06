# -*- coding: utf-8 -*-
"""Past-paper questions quoted on the Mathematics deck.  See pyq_physics for the shape.

Fewer entries than the other two subjects, and that is deliberate.  A maths
question is mostly symbols, and symbols are what the extraction handles worst:
a parabola question was dropped here because the printed answer could not be
reconciled with the geometry, which is exactly the check that stops a garbled
extraction reaching a slide.

Where the paper's own Greek letters did not survive extraction the stem is
reconstructed from the printed solution and the note says so; the options are
always the paper's own.
"""

from pyq_physics import Q

_ALL = [
 Q('Sets, Relations and Functions', 0, '2025-01-22', 1, 3,
   "Let A = {1, 2, 3}, number of non-empty equivalence relations from A to A are",
   ["4", "5", "6", "8"],
   "An equivalence relation on a set is the same thing as a partition of it. The "
   "partitions of a three-element set are: all three separate; each of the three "
   "ways of pairing two and leaving one; and all three together.",
   "(2) 5", "(2)",
   ["equivalence relations", "1, 2, 3"],
   why="Counting partitions rather than ordered pairs is the trick &mdash; the "
       "number of partitions of an n-set is the Bell number, 1, 2, 5, 15, 52."),
 Q('Sets, Relations and Functions', 0, '2025-01-23', 1, 5,
   "A relation defined on set A = {1, 2, 3, 4}, then how many ordered pairs are "
   "added to R = {(1, 2), (2, 3), (3, 3)} so that it becomes equivalence relation?",
   ["10", "9", "7", "8"],
   "Reflexivity needs (1,1), (2,2) and (4,4) &mdash; (3,3) is already there. "
   "Symmetry of (1,2) and (2,3) needs (2,1) and (3,2). Transitivity then forces "
   "(1,3), and symmetry of that forces (3,1).",
   "(3) 7", "(3)",
   ["ordered pairs are added", "equivalence relation"],
   why="Work the three properties in order and re-check after each: closing one "
       "of them often creates work for the next."),

 Q('Permutations and Combinations', 0, '2023-01-24', 1, 66,
   "The number of integers, greater than 7000 that can be formed, using the digits "
   "3, 5, 6, 7, 8 without repetition, is",
   ["120", "168", "220", "48"],
   "Four-digit numbers above 7000 must start with 7 or 8: 2 &times; 4 &times; 3 "
   "&times; 2 = 48. Every five-digit number formed from these digits already "
   "exceeds 7000, and there are 5! = 120 of them.",
   "(2) 168", "(2)",
   ["greater than 7000", "without repetition"],
   why="The trap is stopping at 48. 'Integers', not 'four-digit integers'."),
 Q('Permutations and Combinations', 1, '2025-01-23', 1, 2,
   "How many words can be formed from the word &ldquo;DAUGHTER&rdquo; such that "
   "any vowels are not together",
   ["34000", "35000", "36000", "37000"],
   "Total arrangements 8! = 40320. Treat the three vowels A, U, E as one block to "
   "count the arrangements with them together: 6! &times; 3! = 4320. Subtract.",
   "(3) 36000", "(3)",
   ["DAUGHTER", "vowels are not together"],
   why="'Never together' is nearly always total minus 'always together' &mdash; "
       "counting the good cases directly is far more work."),
 Q('Permutations and Combinations', 0, '2026-04-08', 2, 9,
   "A person has three different bags and four different books. The number of ways, "
   "in which he can put these books in the bags so that no bag is empty, is",
   ["18", "36", "39", "72"],
   "The distribution must be 2&ndash;1&ndash;1. Choose the pair that share a bag "
   "in &#8308;C&#8322; = 6 ways, then assign the three groups to the three "
   "distinct bags in 3! = 6 ways.",
   "(2) 36", "(2)",
   ["three different bags", "no bag is empty"],
   why="Both the books and the bags are distinct, so neither the choice nor the "
       "assignment may be divided out."),
 Q('Permutations and Combinations', 2, '2023-01-25', 1, 81,
   "Let S = {1, 2, 3, 5, 7, 10, 11}. The number of nonempty subsets of S that have "
   "the sum of all elements a multiple of 3, is ____ .",
   [],
   "Sort by remainder mod 3: {3} leaves 0; {1, 7, 10} leave 1; {2, 5, 11} leave 2. "
   "A subset is divisible by 3 when the count taken from the 'leaves 1' group and "
   "from the 'leaves 2' group differ by a multiple of 3. Counting those "
   "combinations and doubling for the free choice of 3 gives 44 subsets, one of "
   "which is empty.",
   "43", "(43)",
   ["nonempty subsets", "multiple of 3"],
   why="Residues mod 3 turn a search over 128 subsets into a small count."),

 Q('Permutations and Combinations', 0, '2025-01-29', 1, 9,
   "How many 6 letter words can be formed using the word MATHS such that any letter "
   "can be used maximum two times.",
   ["6400", "8100", "10000", "9824"],
   "MATHS has only five letters, so in a six-letter word at least one must repeat. "
   "Count by cases: exactly one letter doubled, exactly two doubled, exactly three "
   "doubled &mdash; choosing which letters repeat and then arranging with the "
   "repeats divided out.",
   "(2) 8100", "(2)",
   ["6 letter words", "MATHS", "maximum two times"],
   why="Case analysis on how many letters repeat is the standard route whenever a "
       "word is shorter than the number of available letters allows."),
 Q('Permutations and Combinations', 1, '2025-04-02', 1, 3,
   "The number of sequences of ten terms, whose terms are either 0 or 1 or 2, that "
   "contain exactly five 1s and exactly three 2s, is equal to",
   ["360", "45", "2520", "1820"],
   "Five 1s and three 2s account for eight places, so the remaining two must both "
   "be 0. The count is the arrangements of ten objects with repeats: "
   "10!/(5!&middot;3!&middot;2!).",
   "(3) 2520", "(3)",
   ["sequences of ten terms", "exactly five"],
   why="Spotting that the two remaining terms are forced turns an apparently "
       "three-way choice into a single multinomial coefficient."),
 Q('Probability', 0, '2025-01-28', 2, 5,
   "If S is a set of words formed by all the letters of word &ldquo;GARDEN&rdquo;, "
   "then find the probability that vowels are not in alphabetical order.",
   ["1/2", "1/3", "1/4", "1/5"],
   "There are only two vowels, A and E. In any arrangement either A comes before E "
   "or it does not, and by symmetry the two cases are equally likely.",
   "(1) 1/2", "(1)",
   ["GARDEN", "vowels are not in alphabetical order"],
   why="No counting is needed at all &mdash; a symmetry argument settles it, and "
       "that is what the question is testing."),
 Q('Probability', 0, '2025-01-23', 2, 1,
   "If a square is divided in 4 &times; 4 squares. If two squares are chosen "
   "randomly then the probability that the squares doesn't share common side is",
   ["3/5", "4/5", "3/20", "7/10"],
   "Total choices &#185;&#8310;C&#8322; = 120. Pairs sharing a side: 3 horizontal "
   "neighbours in each of 4 rows, and 3 vertical in each of 4 columns, so 24. "
   "That leaves 96.",
   "(2) 4/5", "(2)",
   ["4 × 4 squares", "common side"],
   why="Count the adjacencies along rows and columns separately; trying to count "
       "the non-adjacent pairs directly is far harder."),

 Q('Complex Numbers and Quadratic Equations', 3, '2025-01-29', 1, 8,
   "If &alpha;, &beta; are real numbers such that "
   "sec&sup2;(tan&#8315;&sup1;&alpha;) + cosec&sup2;(cot&#8315;&sup1;&beta;) = 36 "
   "and &alpha; + &beta; = 8, where &alpha; &gt; &beta;, then "
   "(&alpha;&sup3; + &beta;&sup3;) is equal to",
   ["146", "152", "148", "150"],
   "sec&sup2;(tan&#8315;&sup1;&alpha;) = 1 + &alpha;&sup2; and "
   "cosec&sup2;(cot&#8315;&sup1;&beta;) = 1 + &beta;&sup2;, so "
   "&alpha;&sup2; + &beta;&sup2; = 34. With &alpha; + &beta; = 8 that gives "
   "2&alpha;&beta; = 64 &minus; 34 = 30, so &alpha;&beta; = 15 and the two are the "
   "roots of x&sup2; &minus; 8x + 15 &mdash; namely 5 and 3.",
   "(2) 152", "(2)",
   ["are real numbers such that sec", "36"],
   why="The identities collapse the trigonometry immediately; after that it is "
       "just sum and product of roots."),

 Q('Statistics', 1, '2025-01-23', 2, 3,
   "Consider the terms 8, 21, 34, 47, &hellip;, 320. The variance of the given data "
   "set is",
   ["8788", "8614", "720", "9402"],
   "These are in arithmetic progression with a = 8 and d = 13. From "
   "8 + (n&minus;1)13 = 320, n = 25. For an AP the variance is "
   "d&sup2;(n&sup2;&minus;1)/12 = 169 &times; 624/12 = 169 &times; 52.",
   "(1) 8788", "(1)",
   ["8, 21, 34, 47", "variance"],
   why="Recognising the AP saves computing 25 squared deviations &mdash; the "
       "closed form d&sup2;(n&sup2;&minus;1)/12 is worth knowing."),

 Q('Sequences and Series', 0, '2024-01-27', 1, 1,
   "Find number of common terms in the two given series 4, 9, 14, 19&hellip;. up to "
   "25 terms and 3, 9, 15, 21&hellip;.. up to 37 terms",
   ["4", "7", "5", "3"],
   "The first series ends at 4 + 24(5) = 124, the second at 3 + 36(6) = 219. The "
   "first common term is 9, and the common terms themselves form an AP with "
   "difference lcm(5, 6) = 30: 9, 39, 69, 99 &mdash; the next, 129, is past the "
   "end of the shorter series.",
   "(1) 4", "(1)",
   ["common terms in the two given series"],
   why="Common terms of two APs form a third AP whose difference is the lcm. "
       "Finding the first one and the bound is then the whole job."),

 Q('Differential Equations', 1, '2024-01-27', 1, 15,
   "If &alpha;x + &beta;y + 9&thinsp;ln|2x + 3y &minus; &gamma;| = x + C is the "
   "solution of (2x + 3y &minus; 2)dx + (4x + 6y &minus; 7)dy = 0, then "
   "&alpha; + &beta; + &gamma; =",
   ["18", "19", "20", "21"],
   "Both brackets are functions of 2x + 3y, so substitute t = 2x + 3y. Then "
   "3&thinsp;dy = dt &minus; 2&thinsp;dx, and the equation separates in t and x. "
   "Integrating gives 2(2x + 3y) + 9&thinsp;ln|2x + 3y &minus; 8| = x + C, so "
   "&alpha; = 4, &beta; = 6 and &gamma; = 8.",
   "(1) 18", "(1)",
   ["2x + 3y", "solution of"],
   why="The paper's Greek letters did not survive text extraction, so the stem "
       "above is reconstructed from the printed solution; the options are the "
       "paper's. When both coefficients are functions of the same linear "
       "combination, substituting that combination is always the move."),

 Q('Straight Lines', 0, '2024-01-27', 1, 13,
   "Consider the line L : 4x + 5y = 20. Let two other lines are L&#8321; and "
   "L&#8322; which trisect the line L and pass through origin, then tangent of "
   "angle between lines L&#8321; and L&#8322; is",
   ["20/41", "30/41", "40/41", "10/41"],
   "L meets the axes at (5, 0) and (0, 4). The points of trisection are "
   "(10/3, 4/3) and (5/3, 8/3), so the slopes through the origin are 2/5 and 8/5. "
   "Then tan&theta; = |(m&#8321;&minus;m&#8322;)/(1+m&#8321;m&#8322;)| = "
   "(6/5)/(41/25).",
   "(2) 30/41", "(2)",
   ["trisect the line", "tangent of angle"],
   why="Use the section formula on the intercepts &mdash; there is no need to "
       "find the equations of L&#8321; and L&#8322; at all."),
 # ---- the four heaviest Mathematics chapters ---------------------------------

 Q('Vector Algebra', 0, '2023-01-30', 2, 73,
   "Let a&#8407; and b&#8407; be two vectors. Let |a&#8407;| = 1, |b&#8407;| = 4 "
   "and a&#8407;&middot;b&#8407; = 2. If c&#8407; = 2(a&#8407; &times; b&#8407;) "
   "&minus; 3b&#8407;, then the value of b&#8407;&middot;c&#8407; is",
   ["&ndash;24", "&ndash;48", "&ndash;84", "&ndash;60"],
   "Dot b&#8407; through: b&#8407;&middot;c&#8407; = "
   "2 b&#8407;&middot;(a&#8407; &times; b&#8407;) &minus; 3|b&#8407;|&sup2;. The "
   "first term is zero because a&#8407; &times; b&#8407; is perpendicular to "
   "b&#8407;, so what is left is &minus;3(16).",
   "(2) &ndash;48", "(2)",
   ["two vectors", "3b"],
   why="Neither |a&#8407;| nor a&#8407;&middot;b&#8407; is used. They are there to "
       "make you compute the cross product, which the dot with b&#8407; kills."),
 Q('Vector Algebra', 0, '2026-01-28', 1, 19,
   "For three unit vectors a&#8407;, b&#8407;, c&#8407; satisfying "
   "|a&#8407; &minus; b&#8407;|&sup2; + |b&#8407; &minus; c&#8407;|&sup2; + "
   "|c&#8407; &minus; a&#8407;|&sup2; = 9 and "
   "|2a&#8407; + k b&#8407; + k c&#8407;| = 3, the positive value of k is:",
   ["3", "6", "4", "5"],
   "Expanding the first condition gives 6 &minus; 2&sum;a&#8407;&middot;b&#8407; = "
   "9, so &sum;a&#8407;&middot;b&#8407; = &minus;3/2 and therefore "
   "|a&#8407; + b&#8407; + c&#8407;|&sup2; = 3 + 2(&minus;3/2) = 0. That forces "
   "b&#8407; + c&#8407; = &minus;a&#8407;, so the second vector is "
   "(2 &minus; k)a&#8407; and |2 &minus; k| = 3.",
   "(4) 5", "(4)",
   ["three", "unit vectors", "positive value of k"],
   why="The sum of the three squared differences equalling 9 is the disguised way "
       "of saying the three unit vectors add to zero &mdash; that is, they point "
       "at 120&deg; to one another."),

 Q('Matrices and Determinants', 1, '2025-01-24', 1, 2,
   "If A is 3 &times; 3 matrix such that det(A) = 2. Then "
   "det(adj(adj(adj(adjA)))) is",
   ["2&sup3;&sup2;", "2&sup1;&#8310;", "2&#8312;", "2&sup1;&sup2;"],
   "For an n &times; n matrix |adj A| = |A|&#8319;&#8315;&sup1;, which is "
   "|A|&sup2; here. Applying adj four times squares the exponent four times: "
   "|A|&sup2;&#8319;&#8323; = |A|&sup1;&#8310; = 2&sup1;&#8310;.",
   "(2) 2&sup1;&#8310;", "(2)",
   ["det(a) = 2", "adj"],
   why="The rule is |adj A| = |A|&#8319;&#8315;&sup1;, not |A|&#8319;. For a "
       "3 &times; 3 the exponent is 2, and that is the only number you need."),
 Q('Matrices and Determinants', 1, '2025-04-03', 1, 1,
   "Let A be a matrix of order 3 &times; 3 and |A| = 5. If "
   "|2 adj(3A adj(2A))| = 2&#7491;&middot;3&#7463;&middot;5&#7580;, "
   "&alpha;, &beta;, &gamma; &isin; &#8469;, then "
   "&alpha; + &beta; + &gamma; is equal to",
   ["25", "26", "27", "28"],
   "Work outwards with |kM| = k&sup3;|M| and |adj M| = |M|&sup2;. "
   "|adj(2A)| = |2A|&sup2; = (8&middot;5)&sup2;; then "
   "|3A adj(2A)| = 3&sup3;|A|&middot;|adj 2A|; then the outer adj squares it and "
   "the outer 2 contributes 2&sup3;. Collecting: "
   "2&sup1;&#8309;&middot;3&#8310;&middot;5&#8310;.",
   "(3) 27", "(3)",
   ["matrix of order 3", "adj"],
   why="Take the factors out one layer at a time and never expand anything. The "
       "exponents of 2, 3 and 5 are tracked separately, which is why the answer "
       "is asked for as a sum."),

 Q('Conic Sections', 0, '2025-01-22', 1, 17,
   "If the circle (x &minus; 2&radic;3)&sup2; + y&sup2; = 12 and parabola "
   "y&sup2; = 2&radic;3 x intersects at P, Q and R. Then the area of triangle PQR "
   "is",
   ["10 sq. units", "12 sq. units", "14 sq. units", "16 sq. units"],
   "Substituting y&sup2; = 2&radic;3x into the circle gives "
   "x&sup2; &minus; 2&radic;3x = 0, so x = 0 or x = 2&radic;3. The three points "
   "are (0, 0) and (2&radic;3, &plusmn;2&radic;3), so the base is 4&radic;3 and "
   "the height 2&radic;3: area = &frac12;(4&radic;3)(2&radic;3).",
   "(2) 12 sq. units", "(2)",
   ["intersects at p, q and r", "area of triangle pqr"],
   why="Eliminate the squared variable, not the linear one &mdash; substituting "
       "y&sup2; turns the pair into a quadratic in x that factorises at sight."),
 Q('Conic Sections', 2, '2025-01-24', 2, 3,
   "The equation of chord of the ellipse x&sup2;/25 + y&sup2;/16 = 1 with (3, 1) "
   "as mid-point is",
   ["48x + 25y &ndash; 169 = 0", "25x + 5y &ndash; 125 = 0",
    "65x + 2y &ndash; 12 = 0", "45x + 4y &ndash; 135 = 0"],
   "The chord with a given midpoint (h, k) is T = S&#8321;: "
   "hx/25 + ky/16 = h&sup2;/25 + k&sup2;/16. With (3, 1) that is "
   "3x/25 + y/16 = 9/25 + 1/16; multiplying by 400 gives 48x + 25y = 169.",
   "(1) 48x + 25y &ndash; 169 = 0", "(1)",
   ["chord of the ellipse", "as mid-point"],
   why="T = S&#8321; is the one identity that covers chord-of-contact, chord with "
       "a given midpoint and the pair of tangents. Learn it once for all three "
       "conics."),

 Q('Limits, Continuity and Differentiability', 1, '2024-02-01', 2, 1,
   "Let f(x) = |2x&sup2; + 5|x| &minus; 3|, x &isin; R. If m and n denote the "
   "number of points where f is not continuous and not differentiable "
   "respectively, then m + n is equal to:",
   ["5", "2", "0", "3"],
   "An absolute value never breaks continuity, so m = 0. Inside, "
   "g(x) = 2x&sup2; + 5|x| &minus; 3 vanishes at x = &plusmn;&frac12; and changes "
   "sign there, giving two corners; the |x| itself gives a third at x = 0, where "
   "g is negative so f = &minus;g and the one-sided slopes are &plusmn;5. So "
   "n = 3.",
   "(4) 3", "(4)",
   ["not continuous and not differentiable"],
   why="Count the corners from two separate causes &mdash; the sign changes of "
       "the inside function, and the kink the inner |x| puts in whether or not "
       "the function is zero there."),
 Q('Limits, Continuity and Differentiability', 2, '2025-04-07', 2, 8,
   "Let f : R &rarr; R be a polynomial function of degree four having extreme "
   "values at x = 4 and x = 5. If lim<sub>x&rarr;0</sub> f(x)/x&sup2; = 5, then "
   "f(2) is equal to:",
   ["12", "10", "8", "14"],
   "The limit being finite and equal to 5 forces the constant and the linear term "
   "to vanish and the x&sup2; coefficient to be 5, so "
   "f(x) = ax&#8308; + bx&sup3; + 5x&sup2;. Then "
   "f&prime;(x) = x(4ax&sup2; + 3bx + 10), whose quadratic must have roots 4 and "
   "5: product 20 = 10/4a gives a = 1/8, sum 9 = &minus;3b/4a gives "
   "b = &minus;3/2. So f(2) = 2 &minus; 12 + 20.",
   "(2) 10", "(2)",
   ["polynomial function of degree four", "extreme values at x = 4"],
   why="A limit of the form f(x)/x&sup2; &rarr; finite is a statement about the "
       "<i>low</i> coefficients; the extreme values are a statement about the "
       "high ones. Use each on the end it constrains."),
 # ---- second harvest -------------------------------------------------------

 Q('Application of Derivatives', 1, '2025-04-02', 1, 9,
   "If the function f(x) = 2x&sup3; &ndash; 9ax&sup2; + 12a&sup2;x + 1, where "
   "a &gt; 0, attains its local maximum and local minimum values at p and q, "
   "respectively, such that p&sup2; = q, then f(3) is equal to:",
   ["55", "10", "23", "37"],
   "f&prime;(x) = 6(x&sup2; &minus; 3ax + 2a&sup2;) = 6(x &minus; a)(x &minus; 2a). "
   "With a &gt; 0 the maximum is at the smaller root, so p = a and q = 2a. Then "
   "p&sup2; = q gives a&sup2; = 2a, a = 2, so "
   "f(x) = 2x&sup3; &minus; 18x&sup2; + 48x + 1 and "
   "f(3) = 54 &minus; 162 + 144 + 1.",
   "(4) 37", "(4)",
   ["local maximum and local minimum", "f(3)"],
   why="For a cubic with positive leading coefficient the maximum always comes "
       "<i>first</i>. Getting p and q the wrong way round gives a = 1/2 and the "
       "wrong f(3)."),

 Q('Binomial Theorem', 1, '2025-01-24', 1, 1,
   "If the 5th, 6th and 7th term of the binomial expansion of "
   "(1 + x&sup2;)<sup>n+4</sup> are in A.P. Then the greatest binomial "
   "coefficient in the expansion of (1 + x&sup2;)<sup>n+4</sup> is",
   ["10", "35", "25", "14"],
   "The coefficients are "
   "<sup>n+4</sup>C&#8324;, <sup>n+4</sup>C&#8325;, <sup>n+4</sup>C&#8326;. "
   "Putting them in AP and solving gives n = 3, so the expansion is "
   "(1 + x&sup2;)&#8311; and its greatest coefficient is "
   "&#8311;C&#8323; = 35.",
   "(2) 35", "(2)",
   ["are in A.P", "greatest binomial coefficient"],
   why="For an odd index the greatest coefficient is the middle pair; for an even "
       "one it is the single middle term. Fixing n is the whole question."),

 Q('Circles', 0, '2024-01-27', 1, 1020,
   "If four points (0, 0), (1, 0), (0, 1), (2k, 3k) are concyclic, then k is",
   ["4/13", "5/13", "7/13", "9/13"],
   "The circle through (0,0), (1,0) and (0,1) is "
   "x&sup2; + y&sup2; &minus; x &minus; y = 0. Substituting (2k, 3k): "
   "13k&sup2; &minus; 5k = 0, so k = 0 or k = 5/13 &mdash; and k = 0 is the "
   "origin, already on the list.",
   "(2) 5/13", "(2)",
   ["concyclic"],
   why="Three points fix the circle, so the fourth gives one equation. Note the "
       "first two points make the constant term and the x, y coefficients fall "
       "out immediately."),

 Q('Conic Sections', 1, '2025-01-22', 1, 18,
   "A hyperbola with foci (1, 14) and (1, &ndash;12) passes through the point "
   "(1, 6). The length of the latus rectum of the hyperbola is",
   ["144/5", "50", "288/5", "100"],
   "|SP &minus; S&prime;P| = 2a gives |8 &minus; 18| = 10, so a = 5; and "
   "SS&prime; = 2ae = 26 gives ae = 13. Then "
   "b&sup2; = a&sup2;(e&sup2; &minus; 1) = 169 &minus; 25 = 144, and the latus "
   "rectum is 2b&sup2;/a = 288/5.",
   "(3) 288/5", "(3)",
   ["hyperbola with foci", "latus rectum"],
   why="All three points share x = 1, so this is a vertical hyperbola and the "
       "distances are plain subtractions &mdash; no distance formula needed."),
 Q('Conic Sections', 2, '2025-01-23', 2, 1011,
   "Let (a, 0) be a point such that its shortest distance from the parabola "
   "y&sup2; = 4x is 4. Then the equation of circle passing through (a, 0) and "
   "focus of the parabola having centre on the axis of parabola is",
   ["x&sup2; + y&sup2; &ndash; 6x + 8 = 0", "x&sup2; + y&sup2; + 6x + 5 = 0",
    "x&sup2; + y&sup2; &ndash; 6x + 5 = 0", "x&sup2; + y&sup2; &ndash; 9x + 5 = 0"],
   "The shortest distance runs along a normal. At (t&sup2;, 2t) the normal "
   "condition gives t&sup2; = a &minus; 2, and the distance squared "
   "(t&sup2; &minus; a)&sup2; + 4t&sup2; = 16 then gives t&sup2; = 3 and a = 5. "
   "The circle through (5, 0) and the focus (1, 0) with its centre on the x-axis "
   "has those two as a diameter: (x &minus; 1)(x &minus; 5) + y&sup2; = 0.",
   "(3)", "(3)",
   ["shortest distance from the parabola", "centre on the axis of parabola"],
   why="Centre on the axis plus two points on the axis means those two points are "
       "the ends of a diameter, so the diametric form finishes it in one line."),
 Q('Conic Sections', 1, '2022-07-27', 2, 13,
   "If the length of the latus rectum of a parabola, whose focus is (a, a) and the "
   "tangent at its vertex is x + y = a, is 16, then |a| is equal to:",
   ["2&radic;2", "2&radic;3", "4&radic;2", "4"],
   "The distance from the focus to the tangent at the vertex is exactly the focal "
   "length: |a + a &minus; a|/&radic;2 = |a|/&radic;2. The latus rectum is four "
   "times that, so 4|a|/&radic;2 = 16 and |a| = 4&radic;2.",
   "(3) 4&radic;2", "(C)",
   ["latus rectum of a", "whose focus is"],
   why="Latus rectum = 4 &times; (focus-to-vertex distance) holds for every "
       "parabola however it is tilted, which is why the axis never has to be "
       "found here."),

 Q('Complex Numbers and Quadratic Equations', 3, '2025-01-24', 1, 7,
   "If &alpha; and &beta; are real numbers such that "
   "sec&sup2;(tan&#8315;&sup1;(&alpha;)) + cosec&sup2;(cot&#8315;&sup1;(&beta;)) "
   "= 36 and &alpha; + &beta; = 8, then (&alpha;&sup2; + &beta;) is "
   "(&alpha; &lt; &beta;)",
   ["23", "14", "24", "27"],
   "The identities give &alpha;&sup2; + &beta;&sup2; = 34, and with "
   "&alpha; + &beta; = 8 that gives &alpha;&beta; = 15. So &alpha; and &beta; are "
   "3 and 5, and since &alpha; &lt; &beta; here, &alpha; = 3: "
   "&alpha;&sup2; + &beta; = 9 + 5.",
   "(2) 14", "(2)",
   ["are real numbers such that sec", "8"],
   why="The same set-up as the 29 January paper's question, with the inequality "
       "reversed and a different combination asked for. Which of the two roots is "
       "&alpha; is the entire difference, and it changes the answer."),

 Q('Permutations and Combinations', 1, '2025-01-28', 2, 12,
   "The number of natural numbers between 212 to 999 such that sum of their digit "
   "is 15 is equal to",
   ["63", "61", "62", "65"],
   "List the digit multisets summing to 15 and count their arrangements, dropping "
   "any number below 212: {7,1,7} and {7,4,4} and {6,3,6} and {9,3,3} give 3 each, "
   "{5,5,5} gives 1, and {7,2,6}, {7,3,5}, {6,4,5}, {9,1,5}, {9,2,4}, {8,1,6}, "
   "{8,2,5}, {8,3,4} give 3! each. That is 61.",
   "(2) 61", "(2)",
   ["sum of their digit is 15"],
   why="Enumerate by multiset, not by number. The lower bound of 212 removes only "
       "a handful, which is why the answer is 61 and not a round 63."),
 Q('Permutations and Combinations', 1, '2023-01-29', 2, 78,
   "The number of 3 digit numbers, that are divisible by either 3 or 4 but not "
   "divisible by 48, is",
   ["472", "432", "507", "400"],
   "Of the 900 three-digit numbers, 300 are divisible by 3 and 225 by 4, with 75 "
   "divisible by both. Inclusion&ndash;exclusion gives "
   "300 + 225 &minus; 75 = 450. There are 18 three-digit multiples of 48, and all "
   "of them are already in that set, so 450 &minus; 18.",
   "(2) 432", "(2)",
   ["divisible by either 3 or 4"],
   why="Inclusion&ndash;exclusion, then a subtraction. Note the second step is "
       "safe only because every multiple of 48 is a multiple of both 3 and 4."),
 Q('Permutations and Combinations', 1, '2026-01-28', 2, 2022,
   "Three persons enter in a lift at the ground floor. The lift will go upto 10th "
   "floor. The number of ways, in which the three persons can exit the lift at "
   "three different floors, if the lift does not stop at first, second and third "
   "floors, is equal to ______.",
   [],
   "Floors 4 to 10 are available, which is 7 of them. Choose three "
   "(&#8311;C&#8323; = 35) and assign the three people to them (3! = 6).",
   "210", "(210)",
   ["Three persons enter in a lift", "three different floors"],
   why="The people are distinguishable, so it is an arrangement, not a selection. "
       "&#8311;C&#8323; alone gives 35, which is the trap."),
 Q('Permutations and Combinations', 1, '2023-01-30', 1, 89,
   "Number of 4&ndash;digit numbers (the repetition of digits is allowed) which "
   "are made using the digits 1, 2, 3 and 5, and are divisible by 15, is equal to "
   "______",
   [],
   "Divisible by 15 means divisible by 5 and by 3. The last digit must therefore "
   "be 5, and the first three must sum with it to a multiple of 3. Counting the "
   "multisets of three digits from {1,2,3,5} whose sum is 1 mod 3 and arranging "
   "each gives 3 + 6 + 3 + 3 + 3 + 3 = 21.",
   "21", "(21)",
   ["repetition of digits is allowed", "divisible by 15"],
   why="Split the divisibility into its coprime factors and apply the easier one "
       "first &mdash; fixing the last digit cuts the search by three-quarters "
       "before any counting starts."),
 Q('Permutations and Combinations', 1, '2022-06-24', 2, 1003,
   "The number of 7-digit numbers which are multiples of 11 and are formed using "
   "all the digits 1, 2, 3, 4, 5, 7 and 9 is _____.",
   [],
   "The digits sum to 31. Divisibility by 11 needs the odd-place sum minus the "
   "even-place sum to be a multiple of 11, and with a total of 31 the only "
   "possible difference is 11 &mdash; so the four odd places hold 21 and the "
   "three even places hold 10. The triples summing to 10 are "
   "{1,4,5}, {1,2,7}, {2,3,5} and {1,3,... } &mdash; four of them &mdash; and each "
   "gives 4! &times; 3! arrangements: 4 &times; 144.",
   "576", "(576)",
   ["multiples of 11", "7-digit numbers"],
   why="The alternating-sum test plus a fixed total pins the two sums exactly. "
       "After that it is a small search, not a large one."),

 Q('Probability', 2, '2026-04-05', 2, 8,
   "The probabilities that players A and B of a team are selected for the "
   "captaincy for a tournament are 0.6 and 0.4, respectively. If A is selected "
   "the captain, the probability that the team wins the tournament is 0.8 and if "
   "B is selected the captain, the probability that the team wins the tournament "
   "is 0.7. Then the probability, that the team wins the tournament, is:",
   ["0.74", "0.76", "0.72", "0.78"],
   "Total probability: P(win) = 0.6(0.8) + 0.4(0.7) = 0.48 + 0.28.",
   "(2) 0.76", "(2)",
   ["selected for the captaincy", "probability, that the team wins"],
   why="This is the forward half of Bayes. The answer must lie between 0.7 and "
       "0.8 and nearer 0.8, which already rules out two options."),
 Q('Probability', 0, '2023-01-24', 2, 66,
   "Let N denote the number that turns up when a fair die is rolled. If the "
   "probability that the system of equations x + y + z = 1, 2x + Ny + 2z = 2, "
   "3x + 3y + Nz = 3 has unique solution is k/6, then the sum of value of k and "
   "all possible values of N is",
   ["18", "19", "20", "21"],
   "The determinant works out to (N &minus; 2)(N &minus; 3), so the solution is "
   "unique except when N is 2 or 3. Four of the six faces qualify, so k = 4, and "
   "the sum is 4 + (1 + 4 + 5 + 6).",
   "(3) 20", "(3)",
   ["fair die is rolled", "has unique solution"],
   why="The question asks for k <i>plus the values of N</i>, not k plus their "
       "count &mdash; a reading trap that turns 4 + 4 into 4 + 16."),

 Q('Statistics', 1, '2025-01-24', 1, 9,
   "For a distribution of 10 observations, &sum;x&#7522; = 55 and "
   "&sum;x&#7522;&sup2; = 328. If the observations 4 and 5 are replaced by 6 and 8 "
   "respectively, then the new variance is",
   ["2.5", "2.7", "3.4", "3.6"],
   "The new sums are &sum;x = 55 &minus; 9 + 14 = 60 and "
   "&sum;x&sup2; = 328 &minus; 41 + 100 = 387. Then the mean is 6 and the "
   "variance is 387/10 &minus; 36 = 2.7.",
   "(2) 2.7", "(2)",
   ["distribution of 10 observations", "new variance"],
   why="Adjust the two sums rather than the data. &sigma;&sup2; = "
       "&sum;x&sup2;/n &minus; &micro;&sup2; needs nothing else."),

 Q('Sequences and Series', 0, '2025-01-22', 1, 22,
   "If a&#8321;, a&#8322;, a&#8323;..., a&#8345; are in geometric progression such "
   "that a&#8321;a&#8325; = 28, a&#8322; + a&#8324; = 29, then the value of "
   "a&#8326; is",
   ["635", "784", "872", "898"],
   "a&#8321;a&#8325; = a&#8323;&sup2; and also equals a&#8322;a&#8324;, so "
   "a&#8322; and a&#8324; are the roots of k&sup2; &minus; 29k + 28 = 0, namely "
   "1 and 28. Then r&sup2; = 28 and "
   "a&#8326; = a&#8324;r&sup2; = 28 &times; 28.",
   "(2) 784", "(2)",
   ["geometric progression", "value of a"],
   why="In a GP the product of terms equidistant from a middle term is constant. "
       "That converts the two conditions into a quadratic in one step."),
 Q('Sequences and Series', 0, '2025-01-29', 1, 2,
   "Sum of first three terms of an AP with integer common difference is 54 and sum "
   "of first twenty terms lies between 1600 to 1800, find a&#8321;&#8321;",
   ["108", "90", "111", "115"],
   "The first three terms sum to 3(a + d) = 54, so a + d = 18. Then "
   "S&#8322;&#8320; = 10(2a + 19d) lies between 1600 and 1800, giving "
   "160 &lt; 36 + 17d &lt; 180 and so d between about 7.3 and 8.5. The only "
   "integer is d = 8, hence a = 10 and "
   "a&#8321;&#8321; = 10 + 80.",
   "(2) 90", "(2)",
   ["integer common difference", "1600"],
   why="'Integer common difference' is not decoration &mdash; the inequality "
       "leaves an interval, and only the integrality picks a single value out of "
       "it."),
 Q('Sequences and Series', 1, '2025-04-07', 1, 13,
   "Let x&#8321;, x&#8322;, x&#8323;, x&#8324; be in a geometric progression. If "
   "2, 7, 9, 5 are subtracted respectively from x&#8321;, x&#8322;, x&#8323;, "
   "x&#8324; then the resulting numbers are in an arithmetic progression. Then the "
   "value of (1/24)(x&#8321;x&#8322;x&#8323;x&#8324;) is:",
   ["72", "18", "36", "216"],
   "Write the GP as a, ar, ar&sup2;, ar&sup3;. The two AP conditions give "
   "r = 2 and a = &minus;3, so the terms are &minus;3, &minus;6, &minus;12, "
   "&minus;24. Their product is 5184, and 5184/24 = 216.",
   "(4) 216", "(4)",
   ["geometric progression", "arithmetic progression"],
   why="Four terms in GP but only two independent AP conditions &mdash; just "
       "enough to fix a and r. Set it up with a and r rather than four unknowns."),
 Q('Sequences and Series', 0, '2022-06-28', 2, 5,
   "If n arithmetic means are inserted between a and 100 such that the ratio of "
   "the first mean to the last mean is 1 : 7 and a + n = 33, then the value of n "
   "is",
   ["21", "22", "23", "24"],
   "With n means the common difference is d = (100 &minus; a)/(n + 1); the first "
   "mean is a + d and the last is 100 &minus; d. Setting 7(a + d) = 100 &minus; d "
   "and using a = 33 &minus; n gives n = 23, and then a = 10, d = 3.75, means "
   "13.75 and 96.25 &mdash; a ratio of exactly 1 : 7.",
   "(3) 23", "(C)",
   ["arithmetic means are inserted", "ratio of the first mean"],
   why="There are n + 1 gaps between a and 100 when n means are inserted, not n. "
       "That off-by-one is what the four close options are testing."),
 Q('Sequences and Series', 2, '2025-01-29', 2, 2023,
   "Let a&#8321;, a&#8322;, &hellip;, a&#8322;&#8320;&#8322;&#8324; be an "
   "Arithmetic Progression such that "
   "a&#8321; + (a&#8325; + a&#8321;&#8320; + a&#8321;&#8325; + &hellip; + "
   "a&#8322;&#8320;&#8322;&#8320;) + a&#8322;&#8320;&#8322;&#8324; = 2233. Then "
   "a&#8321; + a&#8322; + a&#8323; + &hellip; + a&#8322;&#8320;&#8322;&#8324; is "
   "equal to ________.",
   [],
   "In an AP, terms equidistant from the two ends have a constant sum. The listed "
   "terms pair up into 203 such pairs, so "
   "203(a&#8321; + a&#8322;&#8320;&#8322;&#8324;) = 2233 and the pair sum is 11. "
   "The whole sum is then (2024/2) &times; 11.",
   "11132", "(11132)",
   ["Arithmetic Progression such that", "2233"],
   why="Never find a and d here. The pairing identity turns a page of algebra "
       "into two divisions."),
]

ALL = _ALL                      # the flat bank, referenced by formula cards
for _e in ALL:
    _e['id'] = f"{_e['date']}/{_e['shift']}/{_e['qno']}"

PYQ = {}                        # grouped by chapter, for the concept slides
for _e in _ALL:
    PYQ.setdefault(_e['ch'], []).append(_e)
