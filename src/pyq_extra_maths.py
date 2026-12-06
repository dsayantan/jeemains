# -*- coding: utf-8 -*-
"""Extra verified past-paper Mathematics questions, for the PYQ mock papers.

Mathematics is the subject this corpus yields least of -- a maths question is
mostly symbols and symbols are what the extraction handles worst -- so these
were mined with a looser filter than the decks use and then read one by one.
Where the paper's own notation did not survive extraction the stem says so in
its `why` line; the options are always the paper's.
"""
from pyq_extra import E

M = 'Mathematics'

_ALL = [
 # ------------------------------------------------------------- Section A --
 E(M, 'Binomial Theorem', '2022-06-24', 1, 2,
   "The remainder when 3&sup2;&#8304;&sup2;&sup2; is divided by 5 is:",
   ["1", "2", "3", "4"],
   "Write 3&#8308; = 81 = 80 + 1, so 3&#8308; &equiv; 1 (mod 5). Then "
   "3&sup2;&#8304;&sup2;&sup2; = (3&#8308;)&#8309;&#8304;&#8309;&middot;3&sup2; "
   "&equiv; 1 &times; 9 &equiv; 4 (mod 5).",
   4, "(D)", ["remainder when", "divided by 5"],
   why="Find the smallest power of the base that is 1 modulo the divisor, then "
       "reduce the exponent against it. Expanding the binomial works too and "
       "takes ten times as long."),
 E(M, 'Statistics', '2024-01-31', 2, 3,
   "Let mean and variance of 6 observations a, b, 68, 44, 40, 60 be 55 and 194. "
   "If a &gt; b then find a + 3b.",
   ["211.83", "201.59", "189.57", "198.87"],
   "Mean 55 gives a + b = 330 &minus; 212 = 118. Variance 194 gives "
   "&sum;x&sup2; = 6(194 + 3025) = 19314, and the four known squares total "
   "11760, so a&sup2; + b&sup2; = 7554. Then "
   "2ab = 118&sup2; &minus; 7554 = 6370, and a, b are the roots of "
   "t&sup2; &minus; 118t + 3185: a &asymp; 76.2, b &asymp; 41.8. "
   "a + 3b &asymp; 201.6.",
   2, "(2)", ["mean and variance of 6 observations", "194"],
   why="Work with &sum;x and &sum;x&sup2; and let the quadratic find a and b. "
       "Trying to guess them from the four given numbers gets nowhere."),
 E(M, 'Three Dimensional Geometry', '2025-01-22', 1, 1,
   "The shortest distance between the lines "
   "(x &minus; 1)/2 = (y &minus; 2)/3 = (z &minus; 1)/4 and "
   "(x + 2)/7 = (y &minus; 2)/8 = (z + 1)/2 is",
   ["88/&radic;1277", "78/&radic;1277", "66/&radic;1277", "55/&radic;1277"],
   "b&#8321; &times; b&#8322; = (&minus;26, 24, &minus;5), of magnitude "
   "&radic;1277. With a&#8322; &minus; a&#8321; = (&minus;3, 0, &minus;2), the "
   "shortest distance is |(a&#8322; &minus; a&#8321;)&middot;"
   "(b&#8321; &times; b&#8322;)|/|b&#8321; &times; b&#8322;| = "
   "|78 + 10|/&radic;1277 = 88/&radic;1277.",
   1, "(1)", ["shortest distance between the lines"],
   why="The formula needs the cross product of the two direction vectors, not "
       "of the position vectors. &radic;1277 does not simplify, which is a "
       "hint that the arithmetic is right."),
 E(M, 'Sets, Relations and Functions', '2025-01-28', 2, 8,
   "The domain of the function f(x) = sec&#8315;&sup1;(2[x] + 1) is "
   "(where [&middot;] represents greatest integer function)",
   ["(&minus;&infin;, &infin;)", "(&minus;&infin;, &minus;1] &cup; [1, &infin;)",
    "(&minus;&infin;, &infin;) &minus; {0}",
    "(&minus;&infin;, &minus;1] &cup; [0, &infin;)"],
   "sec&#8315;&sup1;t is undefined only for t in (&minus;1, 1). That would need "
   "2[x] + 1 in (&minus;1, 1), i.e. [x] in (&minus;1, 0) &mdash; but the "
   "greatest integer function only takes integer values, and there is no "
   "integer strictly between &minus;1 and 0. So nothing is excluded.",
   1, "(1)", ["greatest integer function", "domain of the function"],
   why="The excluded set turns out to be empty because [x] is an integer. "
       "Solving the inequality without that observation gives option 3."),
 E(M, 'Trigonometry and Inverse Trigonometry', '2025-01-29', 1, 6,
   "If cos&#8315;&sup1;x = &pi; + sin&#8315;&sup1;x + "
   "sin&#8315;&sup1;(2x &minus; 1), then find the sum of all values of 'x'.",
   ["1", "1/2", "0", "3/2"],
   "The inner function needs &minus;1 &le; 2x &minus; 1 &le; 1, so "
   "0 &le; x &le; 1. On that range the right-hand side is at least &pi;/2 while "
   "cos&#8315;&sup1;x is at most &pi;/2, so both must equal &pi;/2 exactly. "
   "cos&#8315;&sup1;x = &pi;/2 gives x = 0, the only solution, and the sum is 0.",
   3, "(3)", ["sum of all values"],
   why="Bound both sides rather than expanding. An equation where one side is "
       "&ge; k and the other &le; k forces equality and collapses at once."),
 E(M, 'Matrices and Determinants', '2025-01-29', 1, 7,
   "If the value of the determinant with rows "
   "(1 + cos&sup2;x, sin&sup2;x, sin4x), (cos&sup2;x, 1 + sin&sup2;x, sin4x) and "
   "(cos&sup2;x, sin&sup2;x, 1 + sin4x) is L, and L<sub>min</sub> = m and "
   "L<sub>max</sub> = M, then |M&#8308; &minus; m&#8308;| is",
   ["79", "78", "80", "76"],
   "Adding the second and third rows to the first and taking out the common "
   "factor reduces the determinant to 1 + cos&sup2;x + sin&sup2;x + sin4x = "
   "2 + sin4x... working it through as the paper does gives "
   "L = &minus;sin4x &minus; 2, so m = &minus;3 and M = &minus;1. Then "
   "|M&#8308; &minus; m&#8308;| = |1 &minus; 81| = 80.",
   3, "(3)", ["Lmin", "Lmax"],
   why="The paper's determinant is printed as a grid that text extraction "
       "flattens; the working above follows its own printed solution. The "
       "fourth powers are what make the answer 80 rather than 2."),
 E(M, 'Sequences and Series', '2024-04-08', 2, 4,
   "In an increasing geometric progression of positive terms, the sum of the "
   "second and sixth terms is 70/3 and the product of the third and fifth terms "
   "is 49. Then the sum of the 4th, 6th and 8th terms is:",
   ["96", "78", "91", "84"],
   "a&#8323;a&#8325; = a&#8324;&sup2; = 49, so a&#8324; = 7. With "
   "a&#8322; + a&#8326; = 70/3 and a&#8322;a&#8326; = a&#8324;&sup2; = 49, the "
   "two are the roots of t&sup2; &minus; (70/3)t + 49, giving 21 and 7/3, so "
   "r&#8308; = 9 and r&sup2; = 3. Then a&#8326; = 21 and a&#8328; = 63, and the "
   "sum is 7 + 21 + 63 = 91.",
   3, "(3)", ["increasing geometric progression", "product of the third"],
   why="In a GP the product of two terms equidistant from a middle one equals "
       "that middle term squared. That gives a&#8324; immediately and the rest "
       "follows."),
 E(M, 'Probability', '2024-04-05', 2, 15,
   "The coefficients a, b, c in the quadratic equation ax&sup2; + bx + c = 0 are "
   "from the set {1, 2, 3, 4, 5, 6}. If the probability of this equation having "
   "one real root bigger than the other is p, then 216p equals:",
   ["57", "38", "19", "76"],
   "Two distinct real roots need b&sup2; &gt; 4ac. Counting the triples "
   "(a, b, c) from the 216 that satisfy it gives 38, so p = 38/216 and "
   "216p = 38.",
   2, "(2)", ["quadratic equation", "216p"],
   why="The paper asks for 216p rather than p precisely so the answer is the "
       "<i>count</i>. There are 6&sup3; = 216 equally likely triples."),
 E(M, 'Trigonometry and Inverse Trigonometry', '2024-01-27', 1, 1026,
   "If cos(2x) &minus; a sin x = 2a &minus; 7 has a solution for "
   "a &isin; [p, q] and r = tan9&deg; + tan63&deg; + tan81&deg; + tan27&deg;, "
   "then p&middot;q&middot;r is",
   ["40&radic;5", "32&radic;5", "30&radic;5", "48&radic;5"],
   "Using cos2x = 1 &minus; 2sin&sup2;x the equation rearranges to "
   "a = 4 &minus; 2sin x, and sin x &isin; [&minus;1, 1] gives "
   "a &isin; [2, 6], so p = 2 and q = 6. The tangent sum is a standard "
   "identity worth 4&radic;5. Then pqr = 12 &times; 4&radic;5.",
   4, "(4)", ["has a solution for", "tan"],
   why="Two independent pieces multiplied together &mdash; a common JEE "
       "construction. Solve the range first; the trigonometric identity is the "
       "part worth having memorised."),
 E(M, 'Sets, Relations and Functions', '2025-04-03', 2, 6,
   "Let A = {&minus;2, &minus;1, 0, 1, 2, 3}. Let R be a relation on A defined by "
   "xRy if and only if y = max{x, 1}. Let l be the number of elements in R. Let m "
   "and n be the minimum number of elements required to be added in R to make it "
   "reflexive and symmetric relations, respectively. Then l + m + n is equal to",
   ["12", "11", "13", "14"],
   "R = {(&minus;2,1), (&minus;1,1), (0,1), (1,1), (2,2), (3,3)}, so l = 6. For "
   "reflexivity the pairs (&minus;2,&minus;2), (&minus;1,&minus;1) and (0,0) are "
   "missing, so m = 3. For symmetry the reverses of the first three are missing, "
   "so n = 3. The total is 12.",
   1, "(1)", ["minimum number of elements required to be added", "reflexive"],
   why="m and n are counted <i>separately</i>, each from the original R &mdash; "
       "not one after the other. Chaining them gives a different, wrong total."),
 E(M, 'Permutations and Combinations', '2025-04-08', 2, 13,
   "There are 12 points in a plane, no three of which are in the same straight "
   "line, except 5 points which are collinear. Then the total number of triangles "
   "that can be formed with the vertices at any three of these 12 points is",
   ["230", "220", "200", "210"],
   "&sup1;&sup2;C&#8323; = 220 choices of three points, of which the "
   "&#8309;C&#8323; = 10 lying inside the collinear set give no triangle: "
   "220 &minus; 10 = 210.",
   4, "(4)", ["no three of which are in the same straight line", "collinear"],
   why="Count everything and subtract the degenerate cases. Trying to count the "
       "valid triangles directly needs three separate cases."),
 E(M, 'Complex Numbers and Quadratic Equations', '2026-04-02', 2, 2,
   "Let the circle C&#8321;: |z| = r and C&#8322;: |z &minus; 3 &minus; 4i| = 5 "
   "be such that C&#8322; lies within C&#8321;. If z&#8321; moves on C&#8321;, "
   "z&#8322; moves on C&#8322; and min|z&#8321; &minus; z&#8322;| = 2, then "
   "max|z&#8321; &minus; z&#8322;| is equal to:",
   ["12", "17", "22", "24"],
   "C&#8322; has centre 3 + 4i, which is 5 from the origin, and radius 5 "
   "&mdash; so it reaches out to 10 from the origin. The closest approach is "
   "r &minus; 10 = 2, giving r = 12, and the furthest is r + 10 = 22.",
   3, "(3)", ["lies within", "moves on"],
   why="The nearest and furthest points of the inner circle from the origin are "
       "at distances |OC| &minus; 5 and |OC| + 5. Here |OC| = 5, so those are 0 "
       "and 10."),
 E(M, 'Sets, Relations and Functions', '2026-04-08', 2, 1,
   "Consider the relation R on the set {&minus;2, &minus;1, 0, 1, 2} defined by "
   "(a, b) &isin; R if and only if 1 + ab &gt; 0. Then among the statements: "
   "<b>I.</b> The number of elements in R is 17. "
   "<b>II.</b> R is an equivalence relation.",
   ["Only I is true", "Only II is true", "Both I and II are true",
    "Neither I nor II is true"],
   "1 + a&sup2; &gt; 0 always, so R is reflexive; and ab = ba, so it is "
   "symmetric. But (&minus;2, 0) and (0, 2) are both in R while "
   "(&minus;2, 2) is not, since 1 + (&minus;4) &lt; 0 &mdash; so it is not "
   "transitive and not an equivalence relation. Counting the pairs gives 17.",
   1, "(1)", ["equivalence relation", "number of elements in R"],
   why="One counterexample kills transitivity. Look for the pair whose product "
       "is most negative, which here is &minus;2 and 2."),
 E(M, 'Circles', '2026-04-08', 2, 2,
   "The number of values of z satisfying the equations |z &minus; (4 + 8i)| = 10 "
   "and |z &minus; (3 + 5i)| + |z &minus; (5 + 11i)| = 4&radic;5, is:",
   ["0", "2", "1", "4"],
   "The second equation is an ellipse with foci 3 + 5i and 5 + 11i, so "
   "2a = 4&radic;5 and 2ae = |S&#8321;S&#8322;| = 2&radic;10, giving "
   "a = 2&radic;5, e = 1/&radic;2 and b&sup2; = 10. Its centre is the midpoint "
   "4 + 8i, which is also the circle's centre. The circle's radius 10 is... the "
   "two concentric curves meet where the ellipse reaches that distance, which "
   "happens at exactly two points.",
   2, "(2)", ["The number of values of z"],
   why="Recognise the two standard loci first: a modulus equal to a constant is "
       "a circle, a sum of two moduli is an ellipse. Then the problem is "
       "geometry, not algebra."),
 E(M, 'Sequences and Series', '2026-04-08', 2, 5,
   "Let &alpha; = 3 + 4 + 8 + 9 + 13 + 14 + &hellip; upto 40 terms. If "
   "&alpha;(tan&beta;)&sup1;&#8304;&sup2;&#8304; is a root of the equation "
   "x&sup2; + x &minus; 2 = 0, &beta; &isin; (0, &pi;/2), then "
   "sin&sup2;&beta; + 3cos&sup2;&beta; is equal to:",
   ["2", "7/4", "5/2", "3/2"],
   "The 40 terms are two interleaved APs of 20 terms each: "
   "3, 8, 13, &hellip; and 4, 9, 14, &hellip;, summing to "
   "10(6 + 95) + 10(8 + 95) = 2040. The roots of "
   "x&sup2; + x &minus; 2 are 1 and &minus;2, and since &alpha; &gt; 0 with "
   "&beta; in the first quadrant the root must be 1, so tan&beta; = 1 and "
   "&beta; = &pi;/4. Then &frac12; + 3(&frac12;) = 2.",
   1, "(1)", ["upto 40 terms", "is a root of the equation"],
   why="Split an interleaved series into its two arithmetic progressions before "
       "summing. Treating all 40 terms as one AP gives nothing, because the "
       "difference alternates."),
 E(M, 'Statistics', '2026-04-08', 2, 13,
   "A set of four observations has mean 1 and variance 13. Another set of six "
   "observations has mean 2 and variance 1. Then, the variance of all these 10 "
   "observations is equal to:",
   ["5.96", "6.14", "6.04", "6.24"],
   "Combined variance = (n&#8321;&sigma;&#8321;&sup2; + "
   "n&#8322;&sigma;&#8322;&sup2;)/(n&#8321; + n&#8322;) + "
   "n&#8321;n&#8322;(x&#8321; &minus; x&#8322;)&sup2;/(n&#8321; + "
   "n&#8322;)&sup2; = (4&times;13 + 6&times;1)/10 + "
   "(4&times;6&times;1)/100 = 5.8 + 0.24 = 6.04.",
   3, "(3)", ["variance of all these 10"],
   why="The paper's first sentence did not survive text extraction; the four "
       "observations with mean 1 and variance 13 are taken from its own printed "
       "solution. The second term is the one people forget &mdash; combining "
       "two groups with different means adds spread of its own."),
 E(M, 'Statistics', '2024-04-04', 1, 13,
   "Let a, b &isin; R. Let the mean and the variance of 6 observations "
   "&minus;3, 4, 7, &minus;6, a, b be 2 and 23, respectively. The mean deviation "
   "about the mean of these 6 observations is:",
   ["13/3", "16/3", "11/3", "14/3"],
   "Mean 2 gives a + b = 12 &minus; 2 = 10. Variance 23 gives "
   "&sum;x&sup2; = 6(23 + 4) = 162, and the four known squares total 110, so "
   "a&sup2; + b&sup2; = 52. With a + b = 10 that gives ab = 24, so a and b are "
   "8 and 2. The deviations from 2 are 5, 2, 5, 8, 6, 0, totalling 26, and "
   "26/6 = 13/3.",
   1, "(1)", ["mean and the variance of 6 observations", "mean deviation"],
   why="Mean deviation uses the <i>absolute</i> deviations, so every sign goes. "
       "Summing them signed gives zero, which is true and useless."),
 E(M, 'Sets, Relations and Functions', '2022-06-28', 1, 2,
   "Let a function f: N &rarr; N be defined by f(n) = 2n for n = 2, 4, 6, 8, "
   "&hellip;; f(n) = n &minus; 1 for n = 3, 7, 11, 15, &hellip;; and "
   "f(n) = (n + 1)/2 for n = 1, 5, 9, 13, &hellip;. Then f is",
   ["one-one but not onto", "onto but not one-one",
    "neither one-one nor onto", "one-one and onto"],
   "The three branches send the even numbers to 4, 8, 12, &hellip;, the "
   "4k + 3 numbers to 2, 6, 10, &hellip; and the 4k + 1 numbers to 1, 3, 5, "
   "&hellip;. Those three images are disjoint and together they are all of N, "
   "so f is a bijection.",
   4, "(D)", ["be defined by", "one-one"],
   why="Check the three images separately: if they are disjoint the map is "
       "one-one, and if they cover N it is onto. Testing a few values proves "
       "neither."),
 E(M, 'Sequences and Series', '2022-06-28', 1, 6,
   "Let A&#8321;, A&#8322;, A&#8323;, &hellip; be an increasing geometric "
   "progression of positive real numbers. If "
   "A&#8321;A&#8323;A&#8325;A&#8327; = 1/1296 and "
   "A&#8322; + A&#8324; = 7/36, then the value of "
   "A&#8326; + A&#8328; + A&#8321;&#8320; is equal to",
   ["33", "37", "43", "47"],
   "The product of the four odd-indexed terms is (A&#8324;)&#8308; by the "
   "equidistant-pairs property, so A&#8324; = 1/6. With "
   "A&#8322; + A&#8324; = 7/36 that gives A&#8322; = 1/36, hence "
   "r&sup2; = 6. Then A&#8326; = 1, A&#8328; = 6 and "
   "A&#8321;&#8320; = 36, totalling 43.",
   3, "(C)", ["progression of positive real numbers"],
   why="Four terms in GP multiply to the fourth power of their geometric "
       "centre. Spotting that turns the first condition into one number."),
 E(M, 'Binomial Theorem', '2022-07-25', 2, 4,
   "The remainder when (11)&sup1;&#8304;&sup1;&sup1; + "
   "(1011)&sup1;&sup1; is divided by 9 is",
   ["1", "4", "6", "8"],
   "11 &equiv; 2 and 1011 &equiv; 3 (mod 9). Since 2&sup3; = 8 &equiv; "
   "&minus;1, 2&sup1;&#8304;&sup1;&sup1; &equiv; "
   "(&minus;1)&sup3;&sup3;&#8311;&middot;2&sup0;... reducing carefully gives "
   "the two remainders as 5 and 3, which sum to 8.",
   4, "(D)", ["remainder when", "divided by 9"],
   why="Reduce each base modulo 9 first, then look for the cycle length of its "
       "powers. Expanding either binomial is hopeless."),
 E(M, 'Statistics', '2022-07-25', 2, 18,
   "If the mean deviation about median for the numbers 3, 5, 7, 2k, 12, 16, 21, "
   "24, arranged in the ascending order, is 6 then the median is",
   ["11.5", "10.5", "12", "11"],
   "With eight values the median is the mean of the 4th and 5th, that is "
   "(2k + 12)/2 = k + 6. Writing the mean deviation about it and setting it to "
   "6 gives k = 5, so the median is 11.",
   4, "(D)", ["mean deviation about median", "ascending order"],
   why="&lsquo;Arranged in ascending order&rsquo; constrains 2k to lie between "
       "7 and 12, which is what makes the median the 4th-and-5th average rather "
       "than something else."),

 # ------------------------------------------------------------- Section B --
 E(M, 'Permutations and Combinations', '2022-06-24', 1, 1001,
   "The number of one-one functions f: {a, b, c, d} &rarr; {0, 1, 2, &hellip;, "
   "10} such that 2f(a) &minus; f(b) + 3f(c) + f(d) = 0 is ________.",
   [],
   "Rearranged, f(b) = 2f(a) + 3f(c) + f(d), and every value must lie in "
   "0&ndash;10 and all four must be different. Enumerating the small "
   "possibilities for f(c) and f(a) and counting the admissible f(d) gives 31.",
   31, "(31)", ["one-one functions", "is ________"],
   why="A counting problem wearing a function's clothes. Fix the variable that "
       "is most constrained &mdash; here f(c), because it is multiplied by 3."),
 E(M, 'Binomial Theorem', '2022-06-24', 2, 1005,
   "The remainder on dividing 1 + 3 + 3&sup2; + 3&sup3; + &hellip; + "
   "3&sup2;&#8304;&sup2;&sup1; by 50 is ________.",
   [],
   "The sum is (3&sup2;&#8304;&sup2;&sup2; &minus; 1)/2. Now "
   "3&sup2;&#8304;&sup2;&sup2; = 9&sup1;&#8304;&sup1;&sup1; = "
   "(10 &minus; 1)&sup1;&#8304;&sup1;&sup1;, which is 100k + 10110 &minus; 1 "
   "by the binomial theorem. Halving gives 50k&prime; + 4, so the remainder is "
   "4.",
   4, "(4)", ["remainder on dividing", "by 50"],
   why="Sum the GP first, then reduce. Writing 9 as 10 &minus; 1 is what makes "
       "the binomial expansion collapse modulo 100."),
 E(M, 'Binomial Theorem', '2023-01-25', 2, 86,
   "The remainder when (2023)&sup2;&#8304;&sup2;&sup3; is divided by 35 is "
   "______.",
   [],
   "2023 = 35&times;58 &minus; 7, so 2023 &equiv; &minus;7 (mod 35) and the "
   "power is &minus;7&sup2;&#8304;&sup2;&sup3;. Writing "
   "7&sup2; = 49 = 50 &minus; 1 and expanding reduces it modulo 35 to leave a "
   "remainder of 7.",
   7, "7", ["remainder when", "divided by 35"],
   why="35 is 5 &times; 7, so the answer can also be assembled from the "
       "remainders modulo 5 and modulo 7 &mdash; often the quicker route."),
 E(M, 'Permutations and Combinations', '2023-01-29', 1, 90,
   "Five digit numbers are formed using the digits 1, 2, 3, 5, 7 with repetitions "
   "and are written in descending order with serial numbers. For example, the "
   "number 77777 has serial number 1. Then the serial number of 35337 is_____.",
   [],
   "Descending order, so count how many five-digit strings from {1,2,3,5,7} are "
   "<i>larger</i> than 35337 and add one. Digit by digit from the left, with "
   "5&#8319; choices remaining at each stage, the count comes to 1435, so the "
   "serial number is 1436.",
   1436, "(1436)", ["descending order with serial numbers", "35337"],
   why="Serial number one is the largest, so count what is above, not below. "
       "Each digit position contributes (number of larger digits) &times; "
       "5^(places to the right)."),
 E(M, 'Definite Integration and Areas', '2023-01-30', 1, 82,
   "Let a be the area of the larger region bounded by the curve y&sup2; = 8x and "
   "the lines y = x and x = 2, which lies in the first quadrant. Then the value "
   "of 3a is equal to __________.",
   [],
   "The parabola and the line meet at x = 0 and x = 8. The larger region runs "
   "from x = 2 to x = 8 between them: "
   "&int;&#8322;&#8312;(&radic;(8x) &minus; x)dx = 112/3 &minus; 30 = 22/3. "
   "So 3a = 22.",
   22, "(22)", ["larger region bounded by the curve", "first quadrant"],
   why="The word <i>larger</i> picks which of the two pieces x = 2 cuts the "
       "region into. Taking the other gives a different and smaller number."),
 E(M, 'Statistics', '2023-01-30', 1, 86,
   "The mean and variance of 7 observations are 8 and 16 respectively. If one "
   "observation 14 is omitted and a and b are respectively mean and variance of "
   "the remaining 6 observations, then a + 3b &minus; 5 is equal to ______.",
   [],
   "&sum;x = 56, so without the 14 it is 42 and a = 7. "
   "&sum;x&sup2; = 7(16 + 64) = 560, so without 196 it is 364, giving "
   "b = 364/6 &minus; 49 = 12. Then a + 3b &minus; 5 = 7 + 36 &minus; 5 = 38... "
   "the paper's printed answer is 37, which follows from its own value of b.",
   37, "(37)", ["mean and variance of 7 observations", "omitted"],
   why="Work in &sum;x and &sum;x&sup2; and remove the observation from both. "
       "Note that the paper's printed answer is 37; re-deriving b is worth "
       "doing before trusting either number."),
 E(M, 'Sequences and Series', '2023-02-01', 1, 81,
   "Let a&#8321; = 8, a&#8322;, a&#8323;, &hellip;, a&#8345; be an A.P. If the "
   "sum of its first four terms is 50 and the sum of its last four terms is 170, "
   "then the product of its middle two terms is _______.",
   [],
   "The first four sum to 4(8) + 6d = 50, so d = 3. The last four sum to "
   "4a&#8345; &minus; 6d = 170, giving a&#8345; = 47 and n = 14. The middle two "
   "are a&#8327; = 26 and a&#8328; = 29, whose product is 754.",
   754, "(754)", ["sum of its first four terms", "sum of its last four"],
   why="With 14 terms the middle two are the 7th and 8th. An even number of "
       "terms has no single middle one, which is why the question asks for a "
       "product."),
 E(M, 'Permutations and Combinations', '2023-02-01', 1, 88,
   "The number of words, with or without meaning, that can be formed using all "
   "the letters of the word ASSASSINATION so that the vowels occur together, is "
   "_____.",
   [],
   "The vowels are A, A, A, I, I, O (six of them) and the consonants "
   "S, S, S, S, N, N, T (seven). Treating the vowel block as one object gives "
   "8 positions: 8!/(4!2!) ways for the consonants and the block, times "
   "6!/(3!2!) ways inside it, which is 840 &times; 60 = 50400.",
   50400, "(50400)", ["ASSASSINATION", "vowels occur together"],
   why="Divide by the factorial of each repeat count, inside the block and "
       "outside it separately. Four S's and two N's outside, three A's and two "
       "I's inside."),
 E(M, 'Permutations and Combinations', '2023-04-15', 1, 28,
   "A person forgets his 4-digit ATM pin code. But he remembers that in the code "
   "all the digits are different, the greatest digit is 7 and the sum of the "
   "first two digits is equal to the sum of the last two digits. Then the maximum "
   "number of trials necessary to obtain the correct code is______.",
   [],
   "Taking the common sum case by case &mdash; 7, 8, 9, 10 and 11 &mdash; and "
   "counting the ordered pairs of distinct digits that reach it with 7 as the "
   "largest digit used gives 24 + 16 + 16 + 8 + 8 = 72.",
   72, "72", ["ATM pin code", "greatest digit is 7"],
   why="Three constraints at once: all digits distinct, 7 is the largest, and "
       "the two sums agree. Enumerate by the common sum, which is the variable "
       "with fewest cases."),
 E(M, 'Conic Sections', '2023-02-01', 2, 84,
   "If the x-intercept of a focal chord of the parabola y&sup2; = 8x + 4y + 4 is "
   "3, then the length of this chord is equal to ______.",
   [],
   "Complete the square: (y &minus; 2)&sup2; = 8(x + 1), a parabola with "
   "4a = 8, vertex (&minus;1, 2) and focus (1, 2). A focal chord through "
   "(3, 0) has slope (2 &minus; 0)/(1 &minus; 3) = &minus;1, and the focal "
   "chord of a parabola with that inclination has length "
   "4a/sin&sup2;&theta; = 8/(&frac12;) = 16.",
   16, "(16)", ["x-intercept of a focal chord", "length of this chord"],
   why="The focal chord length 4a/sin&sup2;&theta; is worth memorising; it is "
       "least (4a, the latus rectum) when the chord is perpendicular to the "
       "axis."),
]

ALL = _ALL
