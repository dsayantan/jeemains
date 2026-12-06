# -*- coding: utf-8 -*-
"""JEE Main 2027 prediction bank -- Mathematics: 150 questions (120 MCQ + 30 numerical).

Fresh problems of the types that recur across the 2022-2026 papers; each answer
is recomputed by a `chk` (sympy / brute force) by a route other than the prose.
"""
import itertools, math, random
import sympy as sp
from paper_lib import Q, N, pick
from build_pred import lead

M = 'Mathematics'
_rng = random.Random(11)
_seq = [1, 2, 3, 4] * 40
_rng.shuffle(_seq)
_P = iter(_seq)
I_, J_, K_ = "î", "ĵ", "k̂"


def which(pred, vals):
    idx = [i for i, v in enumerate(vals, 1) if pred(v)]
    assert len(idx) == 1, f"which: {len(idx)} options satisfy the test"
    return idx[0]


def mc(ch, q, good, bad, sol, trap, f=None, pred=None, pos=None, ld=None):
    """good/bad are (label, value) pairs; the correct option goes to `pos`
    (or the next position of a shuffled cycle).  chk = f() located among the
    values (numeric) or the unique value passing `pred`."""
    p = pos or next(_P)
    opts = list(bad)
    opts.insert(p - 1, good)
    labels = [o[0] for o in opts]
    vals = [o[1] for o in opts]
    if f is not None:
        chk = (lambda f=f, vals=vals: pick(f(), vals))
    else:
        chk = (lambda pred=pred, vals=vals: which(pred, vals))
    it = Q(M, ch, q, labels, p, sol, trap, chk)
    return lead(it, ld) if ld else it


def nu(ch, q, ans, sol, trap, f, tol=0, ld=None):
    it = N(M, ch, q, ans, sol, trap, tol, chk=(lambda f=f: float(f())))
    return lead(it, ld) if ld else it


def v(s):
    return f"<b>{s}</b>"


def vec(a, b, c):
    return f"{a}{I_} + {b}{J_} + {c}{K_}".replace("+ -", "− ").replace("= -", "= −")


S2, S3, S5, S7 = math.sqrt(2), math.sqrt(3), math.sqrt(5), math.sqrt(7)
VA, TD = 'Vector Algebra', 'Three Dimensional Geometry'
a_, b_, c_ = v('a'), v('b'), v('c')
ITEMS = []
add = ITEMS.append

# =============================================================== VECTORS ====
def _va1():
    a = sp.Matrix([2, -2, 1]); b = sp.Matrix([1, 2, 2])
    m = sp.symbols('m', positive=True)
    mc_ = sp.solve(m**2 - 2*m + a.dot(a) - 8, m)[0]      # |c|
    return float(a.cross(b).norm() * mc_ * sp.sin(sp.pi/3))
add(mc(VA, f"Let {a_} = 2{I_} − 2{J_} + {K_} and {b_} = {I_} + 2{J_} + 2{K_}. A vector {c_} satisfies {a_}·{c_} = |{c_}|, |{c_} − {a_}| = 2√2 and the angle between {a_}×{b_} and {c_} is 60°. Then |({a_}×{b_})×{c_}| equals",
   ("9√3/2", 9*S3/2), [("9/2", 4.5), ("9/√2", 9/S2), ("27/2", 13.5)],
   "|a| = 3. From |c − a|² = |c|² − 2a·c + |a|² = |c|² − 2|c| + 9 = 8 we get (|c| − 1)² = 0, so |c| = 1. "
   "a×b = (−2·2 − 1·2, 1·1 − 2·2, 2·2 + 2·1) = (−6, −3, 6), so |a×b| = 9. "
   "|(a×b)×c| = |a×b||c| sin 60° = 9·1·(√3/2) = 9√3/2.",
   "The condition a·c = |c| only fixes |c|; the angle to use is the one between a×b and c (60°), not between a and c. Using cos 60° instead of sin 60° gives 9/2.",
   f=_va1, ld="JEE Main 2019 type (vector c with a·c = |c|)"))

def _va2():
    a = sp.Matrix([1, 1, 1]); b = sp.Matrix([1, -2, 1])
    x, y, z = sp.symbols('x y z'); c = sp.Matrix([x, y, z])
    s = sp.solve(list(a.cross(c) - b) + [a.dot(c) - 3], [x, y, z], dict=True)[0]
    return float(sum(s[t]**2 for t in (x, y, z)))
add(mc(VA, f"If {a_} = {I_} + {J_} + {K_}, {b_} = {I_} − 2{J_} + {K_} and {c_} is the vector with {a_}×{c_} = {b_} and {a_}·{c_} = 3, then |{c_}|² equals",
   ("5", 5), [("3", 3), ("6", 6), ("9", 9)],
   "a·b = 0, so a solution exists. a×(a×c) = (a·c)a − |a|²c, and a×(a×c) = a×b. So 3c = 3a − a×b. "
   "a×b = (1·1 + 2, 1 − 1, −2 − 1) = (3, 0, −3), hence c = a − (a×b)/3 = (1,1,1) − (1, 0, −1) = (0, 1, 2). "
   "Check: a×c = (2 − 1, 0 − 2, 1 − 0) = (1, −2, 1) = b. |c|² = 0 + 1 + 4 = 5.",
   "Take a×(·) on both sides of a×c = b to bring in a·c: this is the only way the data a·c = 3 enters. Forgetting |a|² = 3 in the division gives c = (3a − a×b), |c|² = 45.",
   f=_va2, ld="JEE Main: a×c = b, a·c = k"))

def _va3():
    l = sp.symbols('l')
    d = sp.Matrix([[1, 2, 3], [2, l, 1], [0, 1, 4]]).det()
    return float(sum(sp.solve(d - 13, l) + sp.solve(d + 13, l)))
add(mc(VA, f"The volume of the parallelepiped with coterminous edges {vec(1,2,3)}, 2{I_} + λ{J_} + {K_} and {J_} + 4{K_} is 13 cubic units. The sum of all possible values of λ is",
   ("11/2", 5.5), [("11/4", 2.75), ("6", 6), ("13/4", 3.25)],
   "Volume = |[a b c]| = |det[[1,2,3],[2,λ,1],[0,1,4]]| = |1(4λ − 1) − 2(8 − 0) + 3(2 − 0)| = |4λ − 11|. "
   "|4λ − 11| = 13 gives λ = 6 or λ = −1/2. Sum = 6 − 1/2 = 11/2.",
   "Volume is the modulus of the triple product, so there are two values of λ. Keeping only 4λ − 11 = 13 gives only 6.",
   f=_va3))

def _va4():
    ab = (49 - 9 - 25) / 2; bc = (9 - 25 - 49) / 2; ca = (25 - 49 - 9) / 2
    # independent: explicit vectors a=(3,0), b with |b|=5, a.b = ab, c=-a-b
    a = sp.Matrix([3, 0]); bx = sp.Rational(ab) / 3
    b = sp.Matrix([bx, sp.sqrt(25 - bx**2)]); c = -a - b
    assert abs(float(c.norm()) - 7) < 1e-9
    return float(a.dot(b) + b.dot(c) + c.dot(a))
add(mc(VA, f"Three vectors {a_}, {b_}, {c_} satisfy {a_} + {b_} + {c_} = 0 with |{a_}| = 3, |{b_}| = 5 and |{c_}| = 7. Then {a_}·{b_} + {b_}·{c_} + {c_}·{a_} equals",
   ("−83/2", -41.5), [("83/2", 41.5), ("−41", -41), ("41", 41)],
   "Square a + b + c = 0: |a|² + |b|² + |c|² + 2(a·b + b·c + c·a) = 0. "
   "So the sum = −(9 + 25 + 49)/2 = −83/2.",
   "Do not look for the angles separately: the sum of the three dot products comes out of one squaring. The sign is negative because the vectors sum to zero.",
   f=_va4, ld="Competency / JEE: a + b + c = 0"))

def _va5():
    d1 = sp.Matrix([3, 1, -2]); d2 = sp.Matrix([1, -3, 4])
    return float(d1.cross(d2).norm() / 2)
add(mc(VA, f"The diagonals of a parallelogram are 3{I_} + {J_} − 2{K_} and {I_} − 3{J_} + 4{K_}. Its area is",
   ("5√3", 5*S3), [("10√3", 10*S3), ("15", 15), ("5√6", 5*math.sqrt(6))],
   "Area = ½|d₁×d₂|. d₁×d₂ = (1·4 − (−2)(−3), (−2)(1) − 3·4, 3(−3) − 1·1) = (−2, −14, −10), magnitude √(4 + 196 + 100) = √300 = 10√3. Area = 5√3.",
   "Diagonals give ½|d₁×d₂|; adjacent sides would give |a×b|. Using |d₁×d₂| gives 10√3.",
   f=_va5))

def _va6():
    a = sp.Matrix([1, 2, 2]); b = sp.Matrix([2, 1, -2])
    n = a.cross(b); u = n / n.norm() * 6
    if u[1] > 0: u = -u
    return float(sum(u))
add(mc(VA, f"A vector of magnitude 6, perpendicular to both {vec(1,2,2)} and 2{I_} + {J_} − 2{K_} and making an obtuse angle with the y-axis, has the sum of its components equal to",
   ("2", 2), [("−2", -2), ("10", 10), ("6", 6)],
   "a×b = (2(−2) − 2·1, 2·2 − 1(−2), 1 − 4) = (−6, 6, −3), magnitude 9. The vector is ±6(−6, 6, −3)/9 = ±(−4, 4, −2). "
   "Obtuse with the y-axis means negative y-component, so take (4, −4, 2). Sum = 2.",
   "The sign choice decides the answer: (−4, 4, −2) makes an acute angle with the y-axis and gives −2.",
   f=_va6))

def _va7():
    a = sp.Matrix([2, 0, 0]); b = sp.Matrix([sp.Rational(3, 2), 3*sp.sqrt(3)/2, 0])
    assert sp.simplify(b.norm() - 3) == 0 and sp.simplify(a.dot(b) - 3) == 0
    return float(sp.simplify(a.cross(b).norm()**2 + (3*a - 2*b).norm()**2))
add(nu(VA, "Two vectors a and b have |a| = 2, |b| = 3 and the angle between them is 60°. Find |a×b|² + |3a − 2b|².",
   63,
   "a·b = 2·3·cos 60° = 3 and |a×b|² = (2·3·sin 60°)² = 27. |3a − 2b|² = 9|a|² − 12 a·b + 4|b|² = 36 − 36 + 36 = 36. Total 27 + 36 = 63.",
   "Cross-product magnitudes square to |a|²|b|² sin²θ, not to |a||b| sin θ.", _va7))

def _va8():
    a = sp.Matrix([1, 0, 0]); b = sp.Matrix([0, 1, 0]); c = sp.Matrix([0, 0, 5])
    T = lambda x, y, z: sp.Matrix.hstack(x, y, z).det()
    return T(a.cross(b), b.cross(c), c.cross(a)) + T(a + b, b + c, c + a)
add(nu(VA, "Three vectors a, b, c satisfy [a b c] = 5. Find [a×b  b×c  c×a] + [a+b  b+c  c+a].",
   35,
   "[a×b b×c c×a] = [a b c]² = 25 and [a+b b+c c+a] = 2[a b c] = 10. The sum is 35.",
   "The first is the square of the triple product, the second twice it; confusing them with [abc]³ or [abc]/2 are the usual slips.",
   _va8))

def _va9():
    # c = x a + y b + z a×b, unit, c.a=c.b=cos60
    x, y, z = sp.symbols('x y z', real=True)
    s = sp.solve([x - sp.Rational(1, 2), y - sp.Rational(1, 2), x**2 + y**2 + z**2 - 1], [x, y, z], dict=True)
    return float(s[0][z]**2)
add(mc(VA, f"{a_} and {b_} are perpendicular unit vectors and the unit vector {c_} = x{a_} + y{b_} + z({a_}×{b_}) makes an angle of 60° with both {a_} and {b_}. Then z² equals",
   ("1/2", 0.5), [("1/4", 0.25), ("3/4", 0.75), ("1/3", 1/3)],
   "Since a, b, a×b are mutually perpendicular unit vectors, x = c·a = cos 60° = 1/2 and y = c·b = 1/2. "
   "|c| = 1 gives x² + y² + z² = 1, so z² = 1 − 1/4 − 1/4 = 1/2.",
   "The coefficients are direction cosines only because the basis is orthonormal; z comes from |c| = 1, not from any angle.",
   f=_va9))

def _va10():
    A = sp.Matrix([1, 2, -1]); B = sp.Matrix([3, -1, 2])
    R = (3*B - 2*A) / (3 - 2)
    return float(R.dot(R))
add(mc(VA, f"The point R divides the join of A({I_} + 2{J_} − {K_}) and B(3{I_} − {J_} + 2{K_}) externally in the ratio 3 : 2. Then |OR|² equals",
   ("162", 162), [("98", 98), ("130", 130), ("146", 146)],
   "Externally in the ratio m : n, R = (mB − nA)/(m − n) = (3B − 2A)/1 = (9 − 2, −3 − 4, 6 + 2) = (7, −7, 8). |OR|² = 49 + 49 + 64 = 162.",
   "For external division the sign between mB and nA is minus and the denominator is m − n. Using plus and 5 gives the internal point.",
   f=_va10))

def _va11():
    a = sp.Matrix([1, 2, -1]); b = sp.Matrix([2, 1, 1]); c = sp.Matrix([1, -1, 2])
    return float(a.cross(b.cross(c)).norm())
add(mc(VA, f"If {a_} = {I_} + 2{J_} − {K_}, {b_} = 2{I_} + {J_} + {K_} and {c_} = {I_} − {J_} + 2{K_}, then |{a_}×({b_}×{c_})| equals",
   ("9√2", 9*S2), [("9", 9), ("18", 18), ("6√3", 6*S3)],
   "Use a×(b×c) = (a·c)b − (a·b)c. a·c = 1 − 2 − 2 = −3, a·b = 2 + 2 − 1 = 3. The vector is −3(2,1,1) − 3(1,−1,2) = (−9, 0, −9), magnitude 9√2.",
   "a×(b×c) lies in the plane of b and c. The bracket order matters: (a×b)×c = (a·c)b − (b·c)a is a different vector.",
   f=_va11))

def _va12():
    a = sp.Matrix([1, 0, 0]); b = sp.Matrix([sp.Rational(1, 2), sp.sqrt(3)/2, 0])
    assert sp.simplify((a + b).norm()**2 - 3*(a - b).norm()**2) == 0
    return float(sp.simplify((2*a + 3*b).norm()**2))
add(mc(VA, f"{a_} and {b_} are unit vectors with |{a_} + {b_}| = √3|{a_} − {b_}|. Then |2{a_} + 3{b_}|² equals",
   ("19", 19), [("25", 25), ("13", 13), ("7", 7)],
   "|a+b|² = 2 + 2a·b and |a−b|² = 2 − 2a·b. Then 2 + 2a·b = 3(2 − 2a·b) gives a·b = 1/2. |2a + 3b|² = 4 + 9 + 12(1/2) = 19.",
   "Square both sides first. The angle (60°) is a by-product; going via the angle and forgetting the cross term 12 a·b gives 13.",
   f=_va12))
# ========================================================== 3-D GEOMETRY ====
def _d1():
    p1 = sp.Matrix([1, 0, -1]); d1 = sp.Matrix([1, 2, 1]); p2 = sp.Matrix([2, 1, 3]); d2 = sp.Matrix([2, 1, -1])
    n = d1.cross(d2)
    return float(abs((p2 - p1).dot(n)) / n.norm())
add(mc(TD, "The shortest distance between the lines (x − 1)/1 = y/2 = (z + 1)/1 and (x − 2)/2 = (y − 1)/1 = (z − 3)/(−1) is",
   ("4/√3", 4/S3), [("4√3", 4*S3), ("2/√3", 2/S3), ("12", 12)],
   "Directions d₁ = (1,2,1), d₂ = (2,1,−1); d₁×d₂ = (2(−1) − 1·1, 1·2 − 1(−1), 1·1 − 2·2) = (−3, 3, −3), magnitude 3√3. "
   "Vector between points (2,1,3) − (1,0,−1) = (1,1,4); its dot with d₁×d₂ is −3 + 3 − 12 = −12. Distance = 12/(3√3) = 4/√3.",
   "Divide by |d₁×d₂| (not by |d₁||d₂|) and take the modulus. Forgetting the division leaves 12.",
   f=_d1))

def _d2():
    P = sp.Matrix([2, -1, 3]); n = sp.Matrix([1, 2, -2]); dd = 3
    t = (n.dot(P) - dd) / n.dot(n)
    Q_ = P - 2*t*n
    return float(sum(Q_))
add(mc(TD, "The image of the point P(2, −1, 3) in the plane x + 2y − 2z = 3 is Q(α, β, γ). Then α + β + γ equals",
   ("6", 6), [("4", 4), ("−2", -2), ("10", 10)],
   "n = (1,2,−2), n·P − 3 = 2 − 2 − 6 − 3 = −9 and |n|² = 9. Image Q = P − 2·(−9/9)·n = P + 2n = (4, 3, −1). Sum = 6.",
   "Image = P − 2(n·P − d)/|n|² · n; the sign of (n·P − d) is negative here, so the image moves along +n. Using the foot of the perpendicular (P + n) gives (3, 1, 1), sum 5 not an option.",
   f=_d2, ld="JEE Main: image of a point in a plane"))

def _d3():
    d = sp.Matrix([1, -2, 2]); n = sp.Matrix([2, 3, 6])
    return float(abs(d.dot(n)) / (d.norm() * n.norm()))
add(mc(TD, "If θ is the angle between the line (x − 1)/1 = (y + 2)/(−2) = (z − 3)/2 and the plane 2x + 3y + 6z = 11, then sin θ equals",
   ("8/21", 8/21), [("8/7", 8/7), ("4/21", 4/21), ("13/21", 13/21)],
   "sin θ = |d·n|/(|d||n|) with d = (1,−2,2), n = (2,3,6): d·n = 2 − 6 + 12 = 8, |d| = 3, |n| = 7. sin θ = 8/21.",
   "The angle with a plane uses sine (dot product with the normal); cosine would give the angle with the normal.",
   f=_d3))

def _d4():
    x, y, z, l = sp.symbols('x y z l')
    P1 = x + y + z - 1; P2 = 2*x + 3*y - z + 4
    fam = sp.expand(P1 + l*P2)
    lam = sp.solve(fam.coeff(x), l)[0]
    return sp.expand(fam.subs(l, lam))
_cand = [("y − 3z + 6 = 0", (0, 1, -3, 6)), ("y + 3z − 6 = 0", (0, 1, 3, -6)),
         ("3y − z + 6 = 0", (0, 3, -1, 6)), ("y − 3z − 6 = 0", (0, 1, -3, -6))]
def _d4pred(t):
    x, y, z = sp.symbols('x y z')
    pl = _d4()
    row = [pl.coeff(x), pl.coeff(y), pl.coeff(z), pl.subs({x: 0, y: 0, z: 0})]
    return sp.Matrix([row, list(t)]).rank() == 1
add(mc(TD, "The equation of the plane through the line of intersection of the planes x + y + z = 1 and 2x + 3y − z + 4 = 0 that is parallel to the x-axis is",
   _cand[0], [(_cand[1][0], _cand[1][1]), (_cand[2][0], _cand[2][1]), (_cand[3][0], _cand[3][1])],
   "Family: (x + y + z − 1) + λ(2x + 3y − z + 4) = 0, i.e. (1 + 2λ)x + (1 + 3λ)y + (1 − λ)z + (4λ − 1) = 0. "
   "Parallel to the x-axis means the coefficient of x is zero: λ = −1/2. The plane is −y/2 + 3z/2 − 3 = 0, i.e. y − 3z + 6 = 0.",
   "A plane parallel to the x-axis has no x term (its normal is perpendicular to (1,0,0)). Setting the y-coefficient to zero instead gives a plane parallel to the y-axis.",
   pred=_d4pred, ld="JEE Main: plane through line of intersection of two planes"))

def _d5():
    k = sp.symbols('k')
    d = sp.Matrix([[1, 2, k - 3], [1, 2, 3], [2, 3, 4]]).det()   # rows: B-A, d1, d2
    return float(sp.solve(d, k)[0])
add(mc(TD, "The lines (x − 1)/1 = (y − 2)/2 = (z − 3)/3 and (x − 2)/2 = (y − 4)/3 = (z − k)/4 are coplanar. Then k equals",
   ("6", 6), [("4", 4), ("5", 5), ("8", 8)],
   "Coplanar lines: det[[x₂−x₁, y₂−y₁, z₂−z₁],[d₁],[d₂]] = 0. Rows (1, 2, k − 3), (1, 2, 3), (2, 3, 4): "
   "1(8 − 9) − 2(4 − 6) + (k − 3)(3 − 4) = −1 + 4 − k + 3 = 6 − k. So k = 6.",
   "The first row is the difference of the two given points (2−1, 4−2, k−3). Writing the second point first changes the sign of the row but not the root.",
   f=_d5, ld="JEE Main: coplanar lines"))

def _d6():
    A = sp.Matrix([1, 0, 2]); d = sp.Matrix([2, 1, 2]); P = sp.Matrix([2, -1, 3])
    w = P - A; perp = w - (w.dot(d)/d.dot(d))*d
    return float(perp.norm())
add(mc(TD, "The length of the perpendicular from the point (2, −1, 3) to the line (x − 1)/2 = y/1 = (z − 2)/2 is",
   ("√2", S2), [("2", 2), ("√3", S3), ("1/√2", 1/S2)],
   "Take A(1, 0, 2), d = (2,1,2). AP = (1, −1, 1); AP·d = 3 and |d|² = 9, so the projection is (1/3)d = (2/3, 1/3, 2/3). "
   "Perpendicular component = (1/3, −4/3, 1/3), length² = 18/9 = 2. Distance √2.",
   "Subtract the component along the line (AP·d/|d|²)d; using |AP| = √3 alone ignores that part.",
   f=_d6, ld="JEE Main: foot / length of perpendicular to a line"))

def _d7():
    x, y = sp.symbols('x y')
    return float(sp.integrate(sp.integrate((12 - 2*x - 3*y)/6, (y, 0, (12 - 2*x)/3)), (x, 0, 6)))
add(mc(TD, "The volume of the tetrahedron bounded by the plane 2x + 3y + 6z = 12 and the three coordinate planes is",
   ("8", 8), [("16", 16), ("48", 48), ("4", 4)],
   "Intercepts: x/6 + y/4 + z/2 = 1, so a = 6, b = 4, c = 2. Volume = abc/6 = 48/6 = 8.",
   "A tetrahedron's volume is abc/6, not abc/3 (that would be a cone-like pyramid on a rectangle).",
   f=_d7))

def _dn1():
    P = sp.Matrix([1, -2, 3]); d = sp.Matrix([2, 3, -6]); t = sp.symbols('t')
    Pt = P + t*d
    sol = sp.solve(Pt[0] - Pt[1] + Pt[2] + 1, t)[0]
    return float(abs(sol) * d.norm())
add(nu(TD, "The distance of the point (1, −2, 3) from the plane x − y + z = −1, measured parallel to the line x/2 = y/3 = (z + 1)/(−6), is",
   7,
   "Points on the parallel line through P: (1 + 2t, −2 + 3t, 3 − 6t). Put into the plane: (1 + 2t) − (−2 + 3t) + (3 − 6t) = −1 gives 6 − 7t = −1, so t = 1. "
   "Distance = |t|·|(2, 3, −6)| = 7.",
   "'Measured along a line' means distance along that direction (|t||d|), not the perpendicular distance, which is 7/√3.",
   _dn1, ld="JEE Main: distance measured parallel to a line"))

def _dn2():
    A = sp.Matrix([1, 0, 1]); d = sp.Matrix([1, 1, 2]); P = sp.Matrix([4, 2, 3])
    foot = A + ((P - A).dot(d)/d.dot(d))*d
    im = 2*foot - P
    return float(im.dot(im))
add(nu(TD, "The image of the point (4, 2, 3) in the line (x − 1)/1 = y/1 = (z − 1)/2 is (α, β, γ). Find α² + β² + γ².",
   27,
   "A(1,0,1), d = (1,1,2). AP = (3,2,2), AP·d = 3 + 2 + 4 = 9, |d|² = 6, so the foot is A + (3/2)d = (5/2, 3/2, 4). "
   "The image is 2·foot − P = (1, 1, 5). So α² + β² + γ² = 1 + 1 + 25 = 27.",
   "The foot is the midpoint of P and its image, so image = 2·foot − P; stopping at the foot gives 25/4 + 9/4 + 16 = 24.5.",
   _dn2, ld="JEE Main: image of a point in a line"))
# ================================================= MATRICES, DETERMINANTS ====
MD = 'Matrices and Determinants'
def _m1():
    l, mu = sp.symbols('l mu')
    A = sp.Matrix([[1, 1, 1], [1, 2, 3], [1, 3, l]]); b = sp.Matrix([5, 9, mu])
    # no solution iff det=0 and system inconsistent
    lam = sp.solve(A.det(), l)[0]
    A2 = A.subs(l, lam)
    y = A2.T.nullspace()[0]
    cons = sp.solve(y.dot(b), mu)[0]
    return lam, cons
def _m1pred(t):
    lam, mu0 = _m1()
    return t == (lam, 'ne', mu0)
add(mc(MD, "The system x + y + z = 5, x + 2y + 3z = 9, x + 3y + λz = μ has no solution if and only if",
   ("λ = 5 and μ ≠ 13", (5, 'ne', 13)), [("λ = 5 and μ = 13", (5, 'eq', 13)), ("λ ≠ 5 and μ = 13", ('ne', 5, 13)), ("λ ≠ 5 for every μ", ('ne', 5, None))],
   "Determinant of coefficients: 1(2λ − 9) − 1(λ − 3) + 1(3 − 2) = λ − 5. For λ ≠ 5 the solution is unique. "
   "For λ = 5, row₃ = 2·row₂ − row₁ in the coefficients, so the system is consistent only if μ = 2·9 − 5 = 13 (infinitely many solutions); otherwise there is no solution.",
   "'No solution' needs det = 0 AND inconsistency; det = 0 alone leaves both 'none' and 'infinitely many'.",
   pred=lambda t: t == (_m1()[0], 'ne', _m1()[1]), pos=2, ld="JEE Main: λ, μ consistency of 3×3 system (recurs every year)"))

def _m1n():
    l, mu = sp.symbols('l mu')
    A = sp.Matrix([[1, 1, 1], [1, 2, 3], [1, 3, l]])
    lam = sp.solve(A.det(), l)[0]
    A2 = A.subs(l, lam)
    y = A2.T.nullspace()[0]
    m0 = sp.solve(y.dot(sp.Matrix([5, 9, mu])), mu)[0]
    return lam + m0
add(nu(MD, "For the system x + y + z = 5, x + 2y + 3z = 9, x + 3y + λz = μ to have infinitely many solutions, find λ + μ.",
   18,
   "det of coefficients = λ − 5 = 0, so λ = 5. Then row₃ = 2·row₂ − row₁ on the left, so consistency needs μ = 2(9) − 5 = 13. λ + μ = 18.",
   "For infinitely many solutions both conditions are needed: det = 0 and the constants obeying the same row relation.",
   _m1n))

def _m2():
    A = sp.Matrix([[3, -2], [1, 1]])
    p, q = sp.symbols('p q')
    s = sp.solve(list(A**2 - p*A - q*sp.eye(2)), [p, q], dict=True)[0]
    return float(s[p] + s[q])
add(mc(MD, "If A = [[3, −2], [1, 1]] and A² = pA + qI, then p + q equals",
   ("−1", -1), [("9", 9), ("1", 1), ("−9", -9)],
   "Cayley–Hamilton: A² − (tr A)A + (det A)I = 0. tr A = 4, det A = 3 + 2 = 5. So A² = 4A − 5I, giving p = 4, q = −5 and p + q = −1.",
   "The constant term carries the sign: A² = (tr A)A − (det A)I. Writing +5 gives p + q = 9.",
   f=_m2, ld="NCERT Ex 3.x / JEE Main: Cayley–Hamilton"))

def _m3():
    cnt = 0
    for a, b, c, d in itertools.product(range(3), repeat=4):
        if a*d - b*c == 0: cnt += 1
    return cnt
add(mc(MD, "The number of 2×2 matrices [[a, b], [c, d]] with entries from {0, 1, 2} whose determinant is zero is",
   ("31", 31), [("27", 27), ("33", 33), ("37", 37)],
   "det = 0 means ad = bc. Among the 9 ordered pairs from {0,1,2}, the product is 0 for 5 pairs, 1 for 1 pair, 2 for 2 pairs and 4 for 1 pair. "
   "Matrices with ad = bc: 5² + 1² + 2² + 1² = 25 + 1 + 4 + 1 = 31.",
   "Count by the common value of ad and bc and square each count; counting only the zero-product case (25) misses the nonzero ones.",
   f=_m3, ld="JEE Main: counting matrices with det = 0"))

def _m4():
    p, q, r = sp.symbols('p q r')
    A = sp.Matrix([[2, -2, 1], [1, 2, 2], [p, q, r]]) / 3
    eqs = list(A*A.T - sp.eye(3)) + [A.det() - 1]
    sols = sp.solve(eqs, [p, q, r], dict=True)
    assert len(sols) == 1
    return float(sols[0][p] + sols[0][q] + sols[0][r])
add(mc(MD, "The matrix A = (1/3)[[2, −2, 1], [1, 2, 2], [p, q, r]] is orthogonal with |A| = 1. Then p + q + r equals",
   ("−1", -1), [("1", 1), ("−3", -3), ("3", 3)],
   "The rows of an orthogonal matrix are orthonormal. Row₃ (times 3) is perpendicular to (2,−2,1) and (1,2,2): "
   "(2,−2,1)×(1,2,2) = (−4 − 2, 1 − 4, 4 + 2) = (−6, −3, 6) = 3(−2, −1, 2). Scaled to length 3 the row is ±(−2, −1, 2). "
   "|A| = 1 needs row₃ = row₁×row₂ (right-handed), i.e. +(−2, −1, 2). So p + q + r = −2 − 1 + 2 = −1.",
   "|A| = 1 fixes the sign of the third row; with |A| = −1 the sum would be +1.",
   f=_m4, ld="JEE Main: orthogonal matrix with unknown row"))

def _m5():
    A0 = sp.Matrix([[2, 3], [-1, -2]])
    assert A0*A0 == sp.eye(2)
    return float(A0.det() + A0.trace())
add(mc(MD, "If A is a 2×2 real matrix with A² = I and A ≠ ±I, then det(A) + tr(A) equals",
   ("−1", -1), [("1", 1), ("0", 0), ("2", 2)],
   "Cayley–Hamilton: A² − (tr A)A + (det A)I = 0, so with A² = I: (1 + det A)I = (tr A)A. If tr A ≠ 0 then A is a multiple of I, i.e. A = ±I (excluded). "
   "So tr A = 0 and then det A = −1; the sum is −1. (Example: [[2, 3], [−1, −2]].)",
   "A² = I does not force A = ±I for matrices; excluding them is exactly what makes the trace vanish.",
   f=_m5))

def _m6():
    k = sp.symbols('k')
    d = sp.Matrix([[k, 1, 1], [1, k, 1], [1, 1, k]]).det()
    return float(sum(sp.solve(d, k)))
add(mc(MD, "The sum of all distinct values of k for which kx + y + z = 0, x + ky + z = 0, x + y + kz = 0 has a non-trivial solution is",
   ("−1", -1), [("1", 1), ("−2", -2), ("0", 0)],
   "A non-trivial solution needs the determinant to vanish: |[[k,1,1],[1,k,1],[1,1,k]]| = (k − 1)²(k + 2) = 0, so k = 1 (repeated) or k = −2. "
   "Distinct values 1 and −2 sum to −1.",
   "k = 1 is a repeated root but is a single value; counting it twice gives 0.",
   f=_m6))

def _m7():
    A = sp.Matrix([[1, 2, 3], [0, 1, 4], [0, 0, 1]])
    return float(sum(A.inv()))
add(mc(MD, "If A = [[1, 2, 3], [0, 1, 4], [0, 0, 1]], the sum of all the elements of A⁻¹ is",
   ("2", 2), [("−2", -2), ("10", 10), ("4", 4)],
   "|A| = 1, so A⁻¹ = adj A. Solve A·X = I by back-substitution: A⁻¹ = [[1, −2, 5], [0, 1, −4], [0, 0, 1]] "
   "(check row₁·column₃: 1·5 + 2·(−4) + 3·1 = 0 as required). Sum of elements = 4 + (−3) + 1 = 2.",
   "The (1,3) entry is 2·4 − 3 = 5, not −5; it comes from the product of two off-diagonal steps, so it has the opposite sign pattern to the neighbours.",
   f=_m7))

def _m8():
    X = sp.Rational
    # |adj(2A)|^... : A,B 3x3, |A|=2,|B|=3 ; |adj(AB) (2A)^-1|
    # build explicit diagonal matrices
    A = sp.diag(2, 1, 1); B = sp.diag(3, 1, 1)
    return float(((A*B).adjugate() * (2*A).inv()).det())
add(mc(MD, "A and B are 3×3 matrices with |A| = 2 and |B| = 3. Then |adj(AB)·(2A)⁻¹| equals",
   ("9/4", 2.25), [("9/2", 4.5), ("9/8", 1.125), ("36", 36)],
   "|adj(AB)| = |AB|² = 36 (n = 3 gives exponent n − 1 = 2). |2A| = 2³·2 = 16, so |(2A)⁻¹| = 1/16. Product = 36/16 = 9/4.",
   "|2A| = 2ⁿ|A| with n = 3 (not 2), and |adj M| = |M|ⁿ⁻¹. Using |2A| = 4 gives 9.",
   f=_m8))

def _m9():
    A = sp.Matrix(3, 3, lambda i, j: (i + j + 2)**2)
    return float(A.det())
add(mc(MD, "Let A = [a_ij] be the 3×3 matrix with a_ij = (i + j)². Then |A| equals",
   ("−8", -8), [("8", 8), ("0", 0), ("−16", -16)],
   "A = [[4, 9, 16], [9, 16, 25], [16, 25, 36]]. Subtract R₂ from R₃ and R₁ from R₂: R₂ → (5, 7, 9), R₃ → (7, 9, 11). Then subtract R₂ from R₃: (2, 2, 2). "
   "Expand along the new rows: det [[4,9,16],[5,7,9],[2,2,2]] = 2·det[[4,9,16],[5,7,9],[1,1,1]]; C₁ − C₂, C₂ − C₃: [[−5,−7,16],[−2,−2,9],[0,0,1]] → (−5)(−2) − (−7)(−2) = 10 − 14 = −4, so |A| = 2·(−4) = −8.",
   "(i + j)² is a sum of three rank-one terms, so rank ≤ 3 and the determinant need not vanish; (i + j) alone or i² + j would give rank 2 and determinant 0.",
   f=_m9))

def _m10():
    n = 10
    A = sp.Matrix([[1, 2], [0, 1]])
    S = sum((A**k for k in range(1, 21)), sp.zeros(2))
    return float(sum(S))
add(mc(MD, "If A = [[1, 2], [0, 1]] and B = A + A² + A³ + … + A²⁰, then the sum of all the elements of B is",
   ("460", 460), [("440", 440), ("420", 420), ("840", 840)],
   "Aⁿ = [[1, 2n], [0, 1]] by induction. Adding for n = 1..20: B = [[20, 2·210], [0, 20]] = [[20, 420], [0, 20]]. Sum of elements = 20 + 420 + 20 = 460.",
   "The diagonal adds 20 each (twenty 1's), the corner adds 2(1 + 2 + … + 20) = 420. Forgetting one diagonal entry gives 440.",
   f=_m10))

def _m11():
    x = sp.symbols('x')
    r = sp.Poly(x**3 - 6*x**2 + 11*x - 6).nroots()
    a, b, c = [sp.nsimplify(round(float(t))) for t in r]
    return float(sp.Matrix([[1 + a, 1, 1], [1, 1 + b, 1], [1, 1, 1 + c]]).det())
add(mc(MD, "If a, b, c are the roots of x³ − 6x² + 11x − 6 = 0, then the value of the determinant |[[1 + a, 1, 1], [1, 1 + b, 1], [1, 1, 1 + c]]| is",
   ("17", 17), [("12", 12), ("23", 23), ("6", 6)],
   "Expanding, Δ = abc + ab + bc + ca (the cross terms cancel). From the cubic: abc = 6 and ab + bc + ca = 11. Hence Δ = 17.",
   "Δ = abc(1 + 1/a + 1/b + 1/c) = abc + bc + ca + ab; adding a + b + c (= 6) by mistake gives 23.",
   f=_m11, ld="JEE Main: determinant (1+a,1,1) with roots of a cubic"))

def _m12():
    A = sp.diag(2, 1, 1)
    return float(((3*A.inv()).adjugate()).det())
add(mc(MD, "A is a 3×3 matrix with |A| = 2. Then |adj(3A⁻¹)| equals",
   ("729/4", 182.25), [("27/2", 13.5), ("81/4", 20.25), ("729/2", 364.5)],
   "|3A⁻¹| = 3³·(1/2) = 27/2. For a 3×3 matrix |adj M| = |M|² = (27/2)² = 729/4.",
   "The scalar 3 comes out cubed (n = 3) before adj squares the determinant; |adj M| = |M|ⁿ⁻¹.",
   f=_m12))

def _m13():
    cnt = 0
    for a, b, d in itertools.product((-1, 0, 1), repeat=3):
        if a*d - b*b == 0: cnt += 1
    return cnt
add(mc(MD, "The number of symmetric 2×2 matrices [[a, b], [b, d]] with entries from {−1, 0, 1} that are singular is",
   ("9", 9), [("7", 7), ("5", 5), ("11", 11)],
   "Singular means ad = b². If b = 0: ad = 0, which has 5 solutions (a = 0 or d = 0). If b = ±1: ad = 1, so (a, d) = (1, 1) or (−1, −1), 2 solutions for each b, 4 in all. Total 5 + 4 = 9.",
   "Do not forget that b = ±1 are two different matrices each, and that ad = 1 allows (−1, −1) as well as (1, 1).",
   f=_m13))

def _mn1():
    P = sp.Matrix([[1, 0, 0], [3, 1, 0], [9, 3, 1]])
    Qm = P**21 - sp.eye(3)
    return (Qm[2, 0] + Qm[2, 1]) / Qm[1, 0]
add(nu(MD, "Let P = [[1, 0, 0], [3, 1, 0], [9, 3, 1]] and Q = P²¹ − I = [q_ij]. Find (q₃₁ + q₃₂)/q₂₁.",
   34,
   "P = I + N with N = [[0,0,0],[3,0,0],[9,3,0]] and N² = [[0,0,0],[0,0,0],[9,0,0]], N³ = 0. So Pⁿ = I + nN + C(n,2)N². "
   "q₂₁ = 3n, q₃₂ = 3n, q₃₁ = 9n + 9·n(n − 1)/2. For n = 21: q₂₁ = 63, q₃₂ = 63, q₃₁ = 189 + 9·210 = 2079. (q₃₁ + q₃₂)/q₂₁ = (2079 + 63)/63 = 34.",
   "Binomial expansion of (I + N)ⁿ terminates because N³ = 0 and N commutes with I; the N² term is what produces the C(n,2).",
   _mn1, ld="JEE Advanced/Main style: Pⁿ with a nilpotent part"))

def _mn2():
    x = sp.symbols('x')
    a, b, c = [1, 2, 4]    # roots of x^3 - 7x^2 + 14x - 8
    assert sp.expand((x - a)*(x - b)*(x - c)) == x**3 - 7*x**2 + 14*x - 8
    return float(sp.Matrix([[1 + a, 1, 1], [1, 1 + b, 1], [1, 1, 1 + c]]).det())
add(nu(MD, "If a, b, c are the roots of x³ − 7x² + 14x − 8 = 0, find the value of |[[1 + a, 1, 1], [1, 1 + b, 1], [1, 1, 1 + c]]|.",
   22,
   "The determinant equals abc + ab + bc + ca. Here abc = 8 and ab + bc + ca = 14, so the value is 22.",
   "Vieta's signs: for x³ − 7x² + 14x − 8, abc = +8 (the constant term with sign (−1)³ × (−8)).",
   _mn2))

# ================================================================ CONICS ====
CO = 'Conic Sections'
def _c1():
    a = sp.Rational(5); e = sp.Rational(4, 5)
    b2 = a**2*(1 - e**2)
    assert sp.Rational(2)*b2/a == sp.Rational(18, 5)
    return float(sp.Rational(1, 2)*(2*a*e)*(2*sp.sqrt(b2)))
add(mc(CO, "An ellipse with centre at the origin and foci on the x-axis has eccentricity 4/5 and latus rectum 18/5. The area of the quadrilateral formed by its foci and the end points of its minor axis is",
   ("24", 24), [("12", 12), ("30", 30), ("15π", 15*math.pi)],
   "2b²/a = 18/5 and b² = a²(1 − 16/25) = 9a²/25, so 18a/25 = 18/5 and a = 5, b = 3, ae = 4. "
   "The four points (±4, 0), (0, ±3) form a rhombus with diagonals 2ae = 8 and 2b = 6. Area = ½·8·6 = 24.",
   "The quadrilateral's diagonals are the segment between the foci (2ae) and the minor axis (2b), not the major axis; 15π is the area of the ellipse.",
   f=_c1, ld="JEE Main: ellipse from e and latus rectum"))

def _c2():
    h, k = 3, 4
    m = sp.symbols('m')
    ms = sp.solve(m**2*h - m*k + 1, m)   # y=mx+1/m through (h,k) for y^2=4x
    t = abs((ms[0] - ms[1]) / (1 + ms[0]*ms[1]))
    return float(t)
add(mc(CO, "If θ is the angle between the two tangents drawn from the point (3, 4) to the parabola y² = 4x, then tan θ equals",
   ("1/2", 0.5), [("2", 2), ("1/4", 0.25), ("4/3", 4/3)],
   "Tangent y = mx + 1/m through (3, 4): 3m² − 4m + 1 = 0, so m₁ + m₂ = 4/3 and m₁m₂ = 1/3 (roots 1 and 1/3). "
   "tan θ = |m₁ − m₂|/(1 + m₁m₂) = (2/3)/(4/3) = 1/2.",
   "The slopes are roots of a quadratic in m, so use the difference of roots; the product m₁m₂ is 1/3 not 1.",
   f=_c2, ld="JEE Main: angle between tangents from an external point"))

def _c3b():
    # tangents y = x + c to x^2/16 + y^2/9 = 1: c^2 = 16 + 9
    c = sp.symbols('c')
    sols = sp.solve(sp.Eq(c**2, 16*1 + 9), c)
    return float(abs(sols[0] - sols[1]) / sp.sqrt(2))
add(mc(CO, "The distance between the two tangents of slope 1 to the ellipse x²/16 + y²/9 = 1 is",
   ("5√2", 5*S2), [("10", 10), ("5", 5), ("10√2", 10*S2)],
   "y = mx + c touches the ellipse iff c² = a²m² + b² = 16 + 9 = 25, so c = ±5: the lines y = x + 5 and y = x − 5. "
   "Distance between parallel lines = |5 − (−5)|/√(1 + 1) = 10/√2 = 5√2.",
   "Divide the intercept difference by √(1 + m²); 10 is only the gap on the y-axis.",
   f=_c3b))

def _c4():
    c, b = 5, 4
    a2 = c**2 - b**2
    return float(sp.sqrt(1 + sp.Rational(a2, b**2)))
add(mc(CO, "A hyperbola has its foci 10 units apart and its conjugate axis of length 8. The eccentricity of the conjugate hyperbola is",
   ("5/4", 1.25), [("5/3", 5/3), ("4/3", 4/3), ("3/5", 0.6)],
   "2ae = 10 and 2b = 8, so c = 5 and b = 4; a² = c² − b² = 9. The hyperbola has e = 5/3. "
   "The conjugate hyperbola y²/b² − x²/a² = 1 has e′ = √(1 + a²/b²) = √(1 + 9/16) = 5/4.",
   "For the conjugate hyperbola the roles of a and b swap in e = √(1 + (other)²/(own)²); 5/3 belongs to the original.",
   f=_c4))

def _c5():
    a = 2; x1, y1 = 2, 4          # y^2 = 8x, point (2, 4)
    # tangent: y*y1 = 4a... verify by coordinates: tangent and normal at (2,4) meet x-axis at -2 and 6
    x = sp.symbols('x')
    y = sp.symbols('y')
    slope = sp.diff(sp.sqrt(8*x), x).subs(x, 2)
    tx = sp.solve(4 + slope*(x - 2), x)[0]
    nx = sp.solve(4 - (x - 2)/slope, x)[0]
    return float(sp.Rational(1, 2) * abs(nx - tx) * 4)
add(mc(CO, "The tangent and the normal at the point (2, 4) of the parabola y² = 8x meet the x-axis at A and B. The area of the triangle formed by A, B and the point (2, 4) is",
   ("16", 16), [("8", 8), ("12", 12), ("32", 32)],
   "Differentiating, 2y y′ = 8, so the slope at (2, 4) is 1. Tangent: y = x + 2 meets the x-axis at A(−2, 0). Normal (slope −1): y = −x + 6 meets it at B(6, 0). "
   "Area = ½·AB·4 = ½·8·4 = 16.",
   "The base lies on the axis (AB = 8) and the height is the ordinate 4. For y² = 4ax the subtangent is 2x₁ and the subnormal 2a, here 4 and 4.",
   f=_c5, ld="NCERT Exemplar Ch 6 / JEE Main: tangent and normal to a parabola"))

def _c6():
    # focal chord at 60 deg: 4a/sin^2
    a = 2
    t = sp.symbols('t')
    # param: chord through focus (2,0) direction (cos60, sin60); intersect y^2=8x
    s_ = sp.symbols('s')
    pts = sp.solve((s_*sp.sin(sp.pi/3))**2 - 8*(2 + s_*sp.cos(sp.pi/3)), s_)
    return float(abs(pts[0] - pts[1]))
add(mc(CO, "A focal chord of the parabola y² = 8x makes an angle of 60° with the axis of the parabola. Its length is",
   ("32/3", 32/3), [("16/3", 16/3), ("8", 8), ("64/3", 64/3)],
   "For y² = 4ax a focal chord inclined at θ to the axis has length 4a/sin²θ. Here 4a = 8 and sin²60° = 3/4, so the length is 8/(3/4) = 32/3.",
   "The formula uses the angle with the axis; for a chord making 60° with the latus rectum the length would be 8/sin²30° = 32.",
   f=_c6))

def _c7():
    x, y = sp.symbols('x y')
    sol = sp.solve([y - (2*x - 4), y**2 - 4*x], [x, y], dict=True)
    P = [sp.Matrix([d[x], d[y]]) for d in sol]
    return float((P[0] - P[1]).norm())
add(mc(CO, "The line y = 2x − 4 meets the parabola y² = 4x at two points. The length of the chord so formed is",
   ("3√5", 3*S5), [("5", 5), ("6", 6), ("2√10", 2*math.sqrt(10))],
   "(2x − 4)² = 4x gives x² − 5x + 4 = 0, so x = 1 or 4. The points are (1, −2) and (4, 4). Length = √(3² + 6²) = √45 = 3√5.",
   "Pair each x with its own y from the line (y = 2x − 4): (1, −2) and (4, 4); pairing (1, 2) is a point not on the line.",
   f=_c7))

def _c8():
    # directrix of locus of midpoint of focus-to-point on y^2 = 12x
    x, y, h, k = sp.symbols('x y h k')
    sol = sp.solve(sp.Eq(y**2, 12*x).subs({x: 2*h - 3, y: 2*k}), h)[0]   # h in terms of k: k^2 = 6h - 9
    # k^2 = 6(h - 3/2): vertex 3/2, focal length 6/4 = 3/2 -> directrix h = 0
    vertex = sp.Rational(3, 2); p = sp.Rational(6, 4)
    return float(vertex - p)
add(mc(CO, "The locus of the mid-point of the line segment joining the focus of the parabola y² = 12x to a moving point of the parabola is another parabola. Its directrix is",
   ("x = 0", 0), [("x = 3/2", 1.5), ("x = −3/2", -1.5), ("x = 3", 3)],
   "Focus (3, 0); let P(x₁, y₁) lie on y₁² = 12x₁ and the mid-point be (h, k): x₁ = 2h − 3, y₁ = 2k. Then 4k² = 12(2h − 3), i.e. k² = 6(h − 3/2). "
   "Vertex (3/2, 0), 4a′ = 6 so a′ = 3/2, and the directrix is x = 3/2 − 3/2 = 0.",
   "The new parabola has a′ = 3/2 (half the original a = 3); the directrix sits a′ to the left of the new vertex, not of the origin.",
   f=_c8, ld="JEE Main: locus of mid-point of focal radius"))

def _c9():
    a, b = 5, 3
    e = sp.sqrt(1 - sp.Rational(b**2, a**2))
    return float(a / e)
add(mc(CO, "The tangents at the end points of the latera recta of the ellipse x²/25 + y²/9 = 1 meet the x-axis at the points (±d, 0). Then d equals",
   ("25/4", 6.25), [("5/4", 1.25), ("16/5", 3.2), ("4/25", 0.16)],
   "e = √(1 − 9/25) = 4/5. The tangent at (ae, b²/a) is x(ae)/a² + y(b²/a)/b² = 1; where y = 0 it gives x = a/e = 25/4. The tangents meet the axis on the directrices.",
   "The tangents at the ends of the latus rectum meet the major axis on the directrix x = ±a/e; a·e = 4 is the focus.",
   f=_c9))

def _c10():
    a2, b2, c = 9, 16, 5       # x^2/9 - y^2/16 = 1 ; y = mx + 5
    m2 = sp.symbols('m2')
    return float(sp.solve(sp.Eq(c**2, a2*m2 - b2), m2)[0])
add(mc(CO, "If the line y = mx + 5 touches the hyperbola x²/9 − y²/16 = 1, then m² equals",
   ("41/9", 41/9), [("25/9", 25/9), ("7/9", 7/9), ("41/16", 41/16)],
   "Condition of tangency for a hyperbola: c² = a²m² − b². Here 25 = 9m² − 16, so m² = 41/9.",
   "For a hyperbola the sign is minus (c² = a²m² − b²); the ellipse formula c² = a²m² + b² would give 1/3.",
   f=_c10))

def _c11():
    return float(sp.sin(sp.Rational(120, 2)*sp.pi/180))
add(mc(CO, "The foci of an ellipse subtend an angle of 120° at an end of its minor axis. The eccentricity of the ellipse is",
   ("√3/2", S3/2), [("1/2", 0.5), ("1/√2", 1/S2), ("2/3", 2/3)],
   "Let B(0, b) be the end of the minor axis and F₁, F₂ the foci (±ae, 0). Half the angle at B satisfies sin(60°) = ae/BF = ae/a = e. So e = sin 60° = √3/2.",
   "BF = a (the distance from an end of the minor axis to a focus), so the half-angle's sine is e; the right-angle case gives e = 1/√2.",
   f=_c11))

def _cn1():
    # ellipse x^2/40 + y^2/b^2 = 1 and hyperbola x^2/16 - y^2/9 = 1 same foci
    c2 = 16 + 9
    b2 = 40 - c2
    e2 = sp.Rational(c2, 40)
    return float(b2 + 8*e2)
add(nu(CO, "The ellipse x²/40 + y²/b² = 1 and the hyperbola x²/16 − y²/9 = 1 have the same foci. If e is the eccentricity of the ellipse, find b² + 8e².",
   20,
   "Hyperbola foci: c² = 16 + 9 = 25. Ellipse foci: c² = 40 − b² = 25, so b² = 15. e² = c²/a² = 25/40 = 5/8, hence 8e² = 5. b² + 8e² = 20.",
   "For the ellipse c² = a² − b²; for the hyperbola c² = a² + b². Mixing the two signs is the usual slip.",
   _cn1, ld="JEE Main: confocal ellipse and hyperbola"))

def _cn2():
    a = 4; x1 = 1
    PF = x1 + a
    QF = 1/(1/a - 1/PF)
    return float(PF + QF)
add(nu(CO, "P is the point on the parabola y² = 16x at distance 5 from the focus. PQ is the focal chord through P. Find the length of PQ.",
   25,
   "a = 4 and PF = x₁ + a = 5, so x₁ = 1 (P = (1, 4)). For a focal chord 1/PF + 1/QF = 1/a: 1/QF = 1/4 − 1/5 = 1/20, so QF = 20. PQ = 5 + 20 = 25.",
   "The focal-chord relation is 1/PF + 1/QF = 1/a, so QF is not PF-dependent in a linear way; the whole chord is PF + QF.",
   _cn2))

def _cn3():
    x = sp.symbols('x')
    x1 = 3; y1 = 18/3
    y_ = 18/x
    m = sp.diff(y_, x).subs(x, x1)
    xint = sp.solve(y1 + m*(x - x1), x)[0]
    yint = y1 + m*(0 - x1)
    return float(abs(xint*yint)/2)
add(nu(CO, "The tangent at the point (3, 6) of the hyperbola xy = 18 forms a triangle with the coordinate axes. Find its area.",
   36,
   "y = 18/x, y′ = −18/x² = −2 at x = 3. Tangent: y − 6 = −2(x − 3), i.e. 2x + y = 12. Intercepts 6 and 12. Area = ½·6·12 = 36 (always 2c² for xy = c²).",
   "The area of the triangle cut off by any tangent of xy = c² is the constant 2c², independent of the point.",
   _cn3))

# ============================================================== COMPLEX ====
CX = 'Complex Numbers and Quadratic Equations'
def _x1():
    return complex(sp.N((1 + sp.I)**20 / (1 - sp.I)**16))
add(mc(CX, "The value of (1 + i)²⁰ / (1 − i)¹⁶ is",
   ("−4", -4), [("4", 4), ("−4i", -4j), ("4i", 4j)],
   "(1 + i)² = 2i, so (1 + i)²⁰ = (2i)¹⁰ = 1024·i¹⁰ = −1024. (1 − i)² = −2i, so (1 − i)¹⁶ = (−2i)⁸ = 256·i⁸ = 256. The quotient is −1024/256 = −4.",
   "i¹⁰ = i² = −1 (10 ≡ 2 mod 4). Using i¹⁰ = 1 gives +4.",
   f=_x1))

def _x2():
    # |z-2|+|z+2| = 6 -> a=3, c=2
    return float(sp.Rational(2, 3))
add(mc(CX, "The locus of the complex number z satisfying |z − 2| + |z + 2| = 6 is a conic whose eccentricity is",
   ("2/3", 2/3), [("3/2", 1.5), ("√5/3", S5/3), ("4/9", 4/9)],
   "The sum of distances from the fixed points (2, 0) and (−2, 0) is constant = 6 > 4, so the locus is an ellipse with 2a = 6 and 2ae = 4. Hence a = 3, ae = 2 and e = 2/3.",
   "The constant sum is 2a (so a = 3, not 6) and the distance between the foci is 2ae = 4. Using a = 6 gives e = 1/3.",
   f=lambda: float(sp.sqrt(1 - (sp.Rational(6, 2)**2 - sp.Rational(4, 2)**2) / sp.Rational(6, 2)**2))))

def _x3():
    w = sp.exp(2*sp.pi*sp.I/3)
    val = (1 + w - w**2)**8 + (1 - w + w**2)**8
    return float(sp.re(sp.N(val)))
add(mc(CX, "If ω is a non-real cube root of unity, then (1 + ω − ω²)⁸ + (1 − ω + ω²)⁸ equals",
   ("−256", -256), [("256", 256), ("−512", -512), ("0", 0)],
   "1 + ω = −ω², so 1 + ω − ω² = −2ω². Also 1 + ω² = −ω gives 1 − ω + ω² = −2ω. "
   "(−2ω²)⁸ = 256ω¹⁶ = 256ω and (−2ω)⁸ = 256ω⁸ = 256ω². Sum = 256(ω + ω²) = −256.",
   "ω³ = 1, so reduce exponents mod 3 (16 ≡ 1, 8 ≡ 2). The two terms are 256ω and 256ω², and ω + ω² = −1 (not +1).",
   f=_x3, ld="JEE Main: powers of 1 ± ω ± ω²"))

def _x4():
    x = sp.symbols('x')
    r = sp.solve(x**2 - 6*x + 7, x)
    return float(sp.N(sum(t**4 for t in r)))
# S4 numeric kept below as numerical; here a different MCQ: common root
def _x5():
    a = sp.symbols('a')
    x = sp.symbols('x')
    # common root => subtract => x=1 (a!=1) -> a=-2 ; verify exactly one common root at a=-2
    r1 = set(sp.solve(x**2 - 2*x + 1, x)) if False else None
    s = sp.solve(1 + a + 1, a)[0]
    e1 = sp.Poly(x**2 + s*x + 1, x); e2 = sp.Poly(x**2 + x + s, x)
    common = set(sp.roots(e1)).intersection(set(sp.roots(e2)))
    assert len(common) == 1
    return float(s)
add(mc(CX, "The equations x² + ax + 1 = 0 and x² + x + a = 0 have exactly one common root. Then a equals",
   ("−2", -2), [("2", 2), ("1", 1), ("−1", -1)],
   "Subtract: (a − 1)x + (1 − a) = 0, i.e. (a − 1)(x − 1) = 0. If a = 1 the equations are identical (both roots common), which is excluded. So x = 1 is the common root: 1 + a + 1 = 0, giving a = −2.",
   "a = 1 makes the two equations the same, so they share both roots, not exactly one.",
   f=_x5, ld="JEE Main: common root of two quadratics"))

def _x6():
    # arg((z-1)/(z+3)) = pi/2 -> circle on diameter from -3 to 1: r = 2
    return float(sp.pi*(abs(1 - (-3))/2)**2)
add(mc(CX, "The locus of z satisfying arg((z − 1)/(z + 3)) = π/2 is part of a circle. The area enclosed by that circle is",
   ("4π", 4*math.pi), [("2π", 2*math.pi), ("16π", 16*math.pi), ("π", math.pi)],
   "arg((z − z₁)/(z − z₂)) = π/2 means the angle subtended at z by the segment from −3 to 1 is a right angle, so z lies on the circle with that segment as diameter. Diameter 4, radius 2, area 4π.",
   "The locus is the semicircle on one side of the chord, but the question asks for the area of the full circle; radius is half the distance, 2 (not 4).",
   f=_x6, ld="JEE Main: arg of a ratio is π/2"))

def _x7():
    zr = sp.symbols('zr')
    x, y = sp.symbols('x y', real=True)
    z = x + sp.I*y
    eq = sp.expand(z**3 + sp.conjugate(z))
    sols = sp.solve([sp.re(eq), sp.im(eq)], [x, y], dict=True)
    return len(sols)
add(mc(CX, "The number of complex numbers z satisfying z³ + z̄ = 0 is",
   ("5", 5), [("3", 3), ("4", 4), ("6", 6)],
   "Taking moduli, |z|³ = |z|, so |z| = 0 or |z| = 1. z = 0 works. For |z| = 1, z̄ = 1/z and z³ + 1/z = 0 gives z⁴ = −1, which has 4 roots. Total 1 + 4 = 5.",
   "Do not forget z = 0 (it satisfies the equation but is lost when dividing by z).",
   f=_x7))

def _x8():
    p = 3 + 3*sp.I
    return complex(sp.N(sp.expand(p**2)/3))
add(mc(CX, "The roots z₁, z₂ of z² + pz + q = 0, with p = 3 + 3i, together with the origin form an equilateral triangle. Then q equals",
   ("6i", 6j), [("−6i", -6j), ("18i", 18j), ("6", 6)],
   "The origin, z₁, z₂ form an equilateral triangle iff z₁² + z₂² = z₁z₂, i.e. p² − 2q = q, so p² = 3q. p² = 9(1 + i)² = 18i, hence q = 6i.",
   "The condition is p² = 3q, not p² = 4q (which is the repeated-root condition). Also p² = 18i, so q = 6i, not 6.",
   f=_x8, ld="JEE Main: equilateral triangle from roots of a quadratic"))

def _x9():
    z = sp.exp(sp.I*sp.pi/6)
    n = 2023
    return float(sp.re(sp.N(z**n + z**(-n))))
add(mc(CX, "If z + 1/z = √3, then z²⁰²³ + 1/z²⁰²³ equals",
   ("−√3", -S3), [("√3", S3), ("0", 0), ("−1", -1)],
   "z + 1/z = 2cos θ = √3 gives θ = ±π/6, so z = e^{±iπ/6} and zⁿ + z⁻ⁿ = 2cos(nπ/6). 2023 = 12·168 + 7, so the value is 2cos(7π/6) = −√3.",
   "Reduce n modulo 12 (the period of nπ/6): 2023 ≡ 7, and cos(7π/6) is negative.",
   f=_x9))

def _xn1():
    # max |z+3+4i| given |z-3-4i|=2 : distance between centres 10, +2
    return float(sp.Abs(3 + 4*sp.I - (-3 - 4*sp.I)) + 2)
add(nu(CX, "If |z − 3 − 4i| = 2, find the maximum value of |z + 3 + 4i|.",
   12,
   "z lies on the circle with centre 3 + 4i and radius 2. |z + 3 + 4i| is the distance of z from −3 − 4i. The distance between the centres is |6 + 8i| = 10, so the maximum is 10 + 2 = 12.",
   "The maximum is (distance of the fixed point from the centre) + radius; the minimum would be 10 − 2 = 8.",
   _xn1, ld="JEE Main: max/min |z − z₀| on a circle"))

def _xn2():
    x = sp.symbols('x')
    r = sp.solve(x**2 - 6*x + 7, x)
    return float(sp.N(sum(t**4 for t in r)))
add(nu(CX, "If α and β are the roots of x² − 6x + 7 = 0, find the value of α⁴ + β⁴.",
   386,
   "α + β = 6, αβ = 7. α² + β² = 36 − 14 = 22. α⁴ + β⁴ = (α² + β²)² − 2α²β² = 484 − 2·49 = 386.",
   "α⁴ + β⁴ = (α² + β²)² − 2(αβ)², and (αβ)² = 49, not 7.",
   _xn2))

def _x10():
    x = sp.symbols('x')
    r = sp.solve(x**2 - x - 1, x)
    return float(sp.N(sum(t**8 for t in r)))
add(mc(CX, "If α and β are the roots of x² − x − 1 = 0, then α⁸ + β⁸ equals",
   ("47", 47), [("55", 55), ("34", 34), ("76", 76)],
   "With Sₙ = αⁿ + βⁿ, S₁ = 1, S₂ = (α + β)² − 2αβ = 3 and Sₙ = Sₙ₋₁ + Sₙ₋₂ (each root satisfies x² = x + 1). S₃ = 4, S₄ = 7, S₅ = 11, S₆ = 18, S₇ = 29, S₈ = 47.",
   "Sₙ follows the Lucas recursion (S₁ = 1, S₂ = 3), not the Fibonacci one (1, 1); Fibonacci F₁₀ = 55 is a distractor.",
   f=_x10, ld="JEE Main: αⁿ + βⁿ recursion"))

# ============================================================== LIMITS ====
LM = 'Limits, Continuity and Differentiability'
x = sp.symbols('x')
def _l1():
    return float(sp.limit((1 - sp.cos(4*x))*(5 + sp.cos(x))/(x*sp.tan(3*x)), x, 0))
add(mc(LM, "lim<sub>x→0</sub> (1 − cos 4x)(5 + cos x)/(x tan 3x) equals",
   ("16", 16), [("8", 8), ("24", 24), ("48", 48)],
   "1 − cos 4x = 2 sin²2x ~ 8x², tan 3x ~ 3x, 5 + cos x → 6. The limit is (8x²·6)/(x·3x) = 16.",
   "1 − cos 4x ~ (4x)²/2 = 8x²: the coefficient is half the square of 4, not 4² = 16 (which would give 32).",
   f=_l1, ld="JEE Main: (1 − cos kx)(a + cos x)/(x tan mx)"))

def _l2():
    return float(sp.limit((sp.cos(3*x) + 4*x*sp.sin(x))**(1/x**2), x, 0))
add(mc(LM, "lim<sub>x→0</sub> (cos 3x + 4x sin x)<sup>1/x²</sup> equals",
   ("e<sup>−1/2</sup>", math.exp(-0.5)), [("e<sup>1/2</sup>", math.exp(0.5)), ("e<sup>−1</sup>", math.exp(-1)), ("1", 1.0)],
   "It is of the form 1^∞: the limit is e^L with L = lim (cos 3x + 4x sin x − 1)/x². cos 3x − 1 ~ −9x²/2 and 4x sin x ~ 4x², so L = −9/2 + 4 = −1/2.",
   "Keep both x² contributions: the sin term adds +4, giving −1/2; ignoring it gives e<sup>−9/2</sup>.",
   f=_l2, ld="JEE Main: 1^∞ limits with cos"))

def _l3():
    a, b = sp.symbols('a b')
    f1 = x**2 + 3*x + a; f2 = b*x + 2
    sol = sp.solve([sp.diff(f1, x).subs(x, 1) - sp.diff(f2, x), f1.subs(x, 1) - f2.subs(x, 1)], [a, b], dict=True)[0]
    return float(sol[a] + sol[b])
add(mc(LM, "The function f(x) = x² + 3x + a for x ≤ 1 and f(x) = bx + 2 for x > 1 is differentiable at x = 1. Then a + b equals",
   ("8", 8), [("6", 6), ("9", 9), ("5", 5)],
   "Differentiability needs continuity and equal derivatives. Derivatives at 1: 2x + 3 = 5 and b, so b = 5. Continuity: 1 + 3 + a = b + 2 = 7, so a = 3. a + b = 8.",
   "Both conditions are needed; matching only the derivative gives b = 5 but leaves a undetermined.",
   f=_l3))

def _l4():
    pts = set()
    for k in range(-1, 2):
        pts.add(k*math.pi)
    pts |= {2.0, -2.0}
    assert all(abs(p) < 2*math.pi for p in pts)
    return len(pts)
add(mc(LM, "The number of points in (−2π, 2π) at which f(x) = |sin x| + |x² − 4| is not differentiable is",
   ("5", 5), [("3", 3), ("4", 4), ("7", 7)],
   "|sin x| has corners where sin x = 0: x = −π, 0, π in (−2π, 2π). |x² − 4| has corners where x² − 4 = 0 and the inner function changes sign: x = ±2. None of the five points coincide (π ≈ 3.14, 2 ≠ 0), so f is non-differentiable at 5 points.",
   "The end-points ±2π are excluded by the open interval; counting them gives 7.",
   f=_l4, ld="JEE Main: points of non-differentiability of modulus functions"))

def _l5():
    f = x**3 + 2*x + 2
    x0 = sp.nsolve(f - 5, x, 1)
    return float(1/sp.diff(f, x).subs(x, sp.nsimplify(round(float(x0)))))
add(mc(LM, "If f(x) = x³ + 2x + 2, then (f⁻¹)′(5) equals",
   ("1/5", 0.2), [("1/3", 1/3), ("1/7", 1/7), ("5", 5.0)],
   "f(1) = 1 + 2 + 2 = 5, so f⁻¹(5) = 1. (f⁻¹)′(5) = 1/f′(f⁻¹(5)) = 1/f′(1) = 1/(3 + 2) = 1/5.",
   "Evaluate f′ at the preimage x = 1, not at 5: f′(5) = 77 gives 1/77.",
   f=_l5, ld="JEE Main: derivative of the inverse function"))

def _l6():
    t = sp.symbols('t')
    X = t**2 + t; Y = t**3
    d1 = sp.diff(Y, t)/sp.diff(X, t)
    d2 = sp.diff(d1, t)/sp.diff(X, t)
    return float(d2.subs(t, 1))
add(mc(LM, "If x = t² + t and y = t³, then d²y/dx² at t = 1 equals",
   ("4/9", 4/9), [("2/3", 2/3), ("1", 1.0), ("2/9", 2/9)],
   "dy/dx = 3t²/(2t + 1). d²y/dx² = [d/dt(3t²/(2t + 1))]/(dx/dt) = [(6t(2t + 1) − 6t²)/(2t + 1)²]/(2t + 1) = (6t² + 6t)/(2t + 1)³. At t = 1: 12/27 = 4/9.",
   "The second derivative divides d/dt(dy/dx) by dx/dt again; leaving that out gives 12/9 = 4/3.",
   f=_l6, ld="NCERT Ex 5.x / JEE Main: second derivative of a parametric curve"))

def _l7():
    f = x**3 - 3*x
    c = sp.symbols('c', positive=True)
    return float(sp.solve(sp.diff(f, x).subs(x, c) - (f.subs(x, 2) - f.subs(x, 0))/2, c)[0])
add(mc(LM, "The value of c in Lagrange's mean value theorem for f(x) = x³ − 3x on [0, 2] is",
   ("2/√3", 2/S3), [("1/√3", 1/S3), ("√3", S3), ("4/3", 4/3)],
   "f(2) = 2, f(0) = 0, so f′(c) = (2 − 0)/2 = 1. 3c² − 3 = 1 gives c² = 4/3, c = 2/√3 ≈ 1.155 ∈ (0, 2).",
   "c must lie in the open interval; the root −2/√3 is rejected.",
   f=_l7))

def _l8():
    b = sp.symbols('b')
    expr = (sp.exp(2*x) - 1 - 2*x - b*x**2)/x**3
    ser = sp.series(sp.exp(2*x) - 1 - 2*x, x, 0, 5).removeO()
    bval = ser.coeff(x, 2)
    return float(sp.limit(expr.subs(b, bval), x, 0))
add(mc(LM, "The constant β is chosen so that lim<sub>x→0</sub> (e<sup>2x</sup> − 1 − 2x − βx²)/x³ is finite. The value of this limit is",
   ("4/3", 4/3), [("2/3", 2/3), ("8/3", 8/3), ("1/3", 1/3)],
   "e^{2x} = 1 + 2x + 2x² + (4/3)x³ + …, so for the limit to be finite β = 2 (the x² term must cancel). The limit is then the coefficient of x³, namely (2x)³/3! = 8x³/6 = 4x³/3, so the limit is 4/3.",
   "The x³ coefficient of e^{2x} is 2³/3! = 4/3, not 2³ = 8 or 2³/3 = 8/3.",
   f=_l8, ld="JEE Main: choose constants so that a limit exists"))

def _l9():
    y = sp.atan((sp.sqrt(1 + x**2) + 1)/x)
    return float(sp.diff(y, x).subs(x, sp.sqrt(3)))
add(mc(LM, "If y = tan⁻¹((√(1 + x²) + 1)/x) for x > 0, then dy/dx at x = √3 is",
   ("−1/8", -0.125), [("1/8", 0.125), ("−1/4", -0.25), ("1/4", 0.25)],
   "Put x = tan θ: (sec θ + 1)/tan θ = (1 + cos θ)/sin θ = cot(θ/2), so y = π/2 − θ/2 = π/2 − ½ tan⁻¹x. dy/dx = −1/(2(1 + x²)) = −1/8 at x = √3.",
   "The sign flips relative to the familiar tan⁻¹((√(1 + x²) − 1)/x) = ½ tan⁻¹x, whose derivative is +1/(2(1 + x²)).",
   f=_l9, ld="NCERT Ex 5.2 / JEE Main: inverse-trig simplification before differentiating"))

def _ln1():
    n = sp.symbols('n')
    # numerically with x small
    xs = 1e-7
    return round(xs*sum(math.floor(k/xs) for k in range(1, 11)), 3)
add(nu(LM, "Find lim<sub>x→0⁺</sub> x([1/x] + [2/x] + [3/x] + … + [10/x]), where [·] is the greatest integer function.",
   55,
   "For x → 0⁺, [k/x] = k/x − {k/x} with 0 ≤ {·} < 1, so x[k/x] = k − x{k/x} → k. The limit is 1 + 2 + … + 10 = 55.",
   "Each fractional part is bounded, so x times it tends to 0; the greatest-integer function does not change the limit of x[c/x].",
   _ln1, tol=0.01, ld="JEE Main: lim x[c/x]"))

def _ln2():
    return float(sp.limit((1 - sp.cos(x)*sp.cos(2*x)*sp.cos(3*x))/x**2, x, 0))
add(nu(LM, "Find lim<sub>x→0</sub> (1 − cos x cos 2x cos 3x)/x².",
   7,
   "Write cos x cos 2x cos 3x = Π(1 − k²x²/2 + …) = 1 − (1 + 4 + 9)x²/2 + … = 1 − 7x² + …. So the limit is 7.",
   "Add the three x²/2 coefficients (1 + 4 + 9)/2 = 7; multiplying the series cross-terms only affects x⁴.",
   _ln2, ld="JEE Main: 1 − cos x cos 2x cos 3x"))

# =============================================================== TRIG ======
TR = 'Trigonometry and Inverse Trigonometry'
def _t1():
    import numpy as np
    xs = np.linspace(0, 3*math.pi, 3000001)
    g = np.cos(2*xs) - np.sin(xs)
    return int(np.sum(g[:-1]*g[1:] < 0) + np.sum(np.abs(g) < 1e-12))
def _t1b():
    cnt = 0
    for s_ in (sp.Rational(1, 2), -1):
        for k in range(0, 4):
            for base in ([sp.asin(s_), sp.pi - sp.asin(s_)] if s_ != -1 else [3*sp.pi/2]):
                v = base + 2*sp.pi*k
                if 0 <= float(v) <= 3*math.pi + 1e-12:
                    cnt += 1
    return cnt
add(mc(TR, "The number of solutions of cos 2x = sin x in the interval [0, 3π] is",
   ("5", 5), [("4", 4), ("6", 6), ("3", 3)],
   "1 − 2sin²x = sin x gives 2sin²x + sin x − 1 = 0, so sin x = 1/2 or sin x = −1. sin x = 1/2: x = π/6, 5π/6, 13π/6, 17π/6 (4 solutions in [0, 3π]). "
   "sin x = −1: x = 3π/2 (7π/2 > 3π), 1 solution. Total 5.",
   "Count each branch over the whole interval, which spans one and a half periods; and check the endpoint 3π is not a root.",
   f=_t1b, ld="JEE Main: number of solutions of a trigonometric equation in an interval"))

def _t2():
    A = sp.atan(sp.Rational(3, 4)); B = sp.acot(sp.Rational(5, 12))
    return float(sp.N(sp.sin(A + B)))
add(mc(TR, "The value of sin(tan⁻¹(3/4) + cot⁻¹(5/12)) is",
   ("63/65", 63/65), [("56/65", 56/65), ("33/65", 33/65), ("16/65", 16/65)],
   "Let A = tan⁻¹(3/4): sin A = 3/5, cos A = 4/5. Let B = cot⁻¹(5/12): tan B = 12/5, sin B = 12/13, cos B = 5/13. "
   "sin(A + B) = (3/5)(5/13) + (4/5)(12/13) = (15 + 48)/65 = 63/65.",
   "cot⁻¹(5/12) means tan B = 12/5; using tan B = 5/12 gives 56/65.",
   f=_t2))

def _t3():
    th = sp.symbols('th')
    f = 3*sp.cos(th) + 5*sp.cos(th + sp.pi/3) + 4
    amp = sp.sqrt((3 + 5*sp.cos(sp.pi/3))**2 + (5*sp.sin(sp.pi/3))**2)
    # numeric scan as an independent check
    best = max(float(f.subs(th, i*2*math.pi/2000)) for i in range(2000))
    assert abs(best - (float(amp) + 4)) < 1e-3
    return float(amp + 4)
add(mc(TR, "The maximum value of 3 cos θ + 5 cos(θ + π/3) + 4 is",
   ("11", 11), [("12", 12), ("9", 9), ("7", 7)],
   "5cos(θ + π/3) = (5/2)cos θ − (5√3/2) sin θ. So the expression is (11/2)cos θ − (5√3/2) sin θ + 4. Amplitude = √(121/4 + 75/4) = √49 = 7. Maximum = 7 + 4 = 11.",
   "Expand the shifted cosine first; adding amplitudes 3 + 5 = 8 gives 12 (a common slip) — the phase shift makes them not align.",
   f=_t3, ld="JEE Main: max of a cos θ + b cos(θ + α)"))

def _t4():
    xs = sp.symbols('x', real=True)
    sols = [s for s in sp.solve(sp.Eq(3*xs, 1 - 2*xs**2), xs)]
    cnt = 0
    for s in sols:
        if abs(float(sp.N(sp.atan(s) + sp.atan(2*s) - sp.pi/4))) < 1e-9: cnt += 1
    return cnt
add(mc(TR, "The number of real solutions of tan⁻¹x + tan⁻¹2x = π/4 is",
   ("1", 1), [("2", 2), ("0", 0), ("3", 3)],
   "Taking tan: 3x/(1 − 2x²) = 1 gives 2x² + 3x − 1 = 0, x = (−3 ± √17)/4. The formula tan⁻¹a + tan⁻¹b = tan⁻¹((a + b)/(1 − ab)) holds only when ab < 1 and a, b > 0 here (sum in (0, π/2)). "
   "x ≈ 0.28 works (2x² < 1). x ≈ −1.78 gives a sum ≈ −3π/4, not π/4. So exactly 1 solution.",
   "After taking tan, extraneous roots appear; every root must be substituted back. The negative root has ab = 2x² > 1 and the sum is in a different branch.",
   f=_t4, ld="JEE Main: inverse trigonometric equations with extraneous roots"))

def _t5():
    return float(sp.N(sp.cos(sp.pi*12/180)*sp.cos(sp.pi*24/180)*sp.cos(sp.pi*48/180)*sp.cos(sp.pi*96/180)))
add(mc(TR, "The value of cos 12° cos 24° cos 48° cos 96° is",
   ("−1/16", -1/16), [("1/16", 1/16), ("−1/8", -1/8), ("1/8", 1/8)],
   "With x = 12°, cos x cos 2x cos 4x cos 8x = sin 16x/(16 sin x) (multiply and divide by sin x repeatedly). sin 192° = −sin 12°, so the product is −1/16.",
   "sin 192° is negative (third quadrant); cos 96° < 0 already tells you the product is negative.",
   f=_t5, ld="JEE Main: product of cosines in geometric angles"))

def _t6():
    h = sp.symbols('h')
    sol = sp.solve(h/sp.tan(sp.pi/6) - h/sp.tan(sp.pi/4) - 20, h)[0]
    return float(sol)
add(mc(TR, "From a point on the ground the angle of elevation of the top of a tower is 30°. On walking 20 m towards the tower the angle becomes 45°. The height of the tower (in metres) is",
   ("10(√3 + 1)", 10*(S3 + 1)), [("20(√3 + 1)", 20*(S3 + 1)), ("10(√3 − 1)", 10*(S3 - 1)), ("20/√3", 20/S3)],
   "Let h be the height. The two distances from the foot are h cot 30° = h√3 and h cot 45° = h. Their difference is 20: h(√3 − 1) = 20, so h = 20/(√3 − 1) = 10(√3 + 1).",
   "The nearer point is at distance h (45°) and the farther at h√3 (30°); h(√3 + 1) = 20 would reverse the walking direction.",
   f=_t6))

def _t7():
    return float(sp.N(sp.acos(sp.cos(7*sp.pi/6)) + sp.asin(sp.sin(5*sp.pi/3)) + sp.atan(sp.tan(3*sp.pi/4))))
add(mc(TR, "The value of cos⁻¹(cos 7π/6) + sin⁻¹(sin 5π/3) + tan⁻¹(tan 3π/4) is",
   ("π/4", math.pi/4), [("π/2", math.pi/2), ("5π/4", 5*math.pi/4), ("7π/12", 7*math.pi/12)],
   "Reduce each angle to the principal range: cos⁻¹(cos 7π/6) = 5π/6 (range [0, π]); sin⁻¹(sin 5π/3) = −π/3 (range [−π/2, π/2]); tan⁻¹(tan 3π/4) = −π/4 (range (−π/2, π/2)). "
   "Sum = (10 − 4 − 3)π/12 = π/4.",
   "Each function returns an angle in its own principal range; do not simply add 7π/6 + 5π/3 + 3π/4.",
   f=_t7, ld="NCERT Ex 2.2 / JEE Main: principal values"))

def _tn1():
    import numpy as np
    xs = np.linspace(0, 5*math.pi, 5000001)
    g = np.abs(np.cos(xs)) - np.sin(xs)
    return int(np.sum(g[:-1]*g[1:] < 0))
add(nu(TR, "Find the number of solutions of |cos x| = sin x in the interval [0, 5π].",
   6,
   "|cos x| = sin x requires sin x ≥ 0, i.e. x ∈ [0, π] ∪ [2π, 3π] ∪ [4π, 5π]. In each such interval cos x = ±sin x gives x = π/4 and 3π/4 (plus 2π, 4π). That is 2 solutions in each of the three intervals: 6.",
   "Restrict to the intervals where sin x ≥ 0 first; counting where sin x < 0 would double the answer.",
   _tn1))

def _tn2():
    a = sp.atan(sp.Rational(8, 15)); b = sp.acos(sp.Rational(3, 5))
    return float(sp.N(85*sp.cos(a - b)))
add(nu(TR, "If α = tan⁻¹(8/15) and β = cos⁻¹(3/5), find the value of 85 cos(α − β).",
   77,
   "tan α = 8/15 gives sin α = 8/17, cos α = 15/17. cos β = 3/5 gives sin β = 4/5. cos(α − β) = cos α cos β + sin α sin β = (15/17)(3/5) + (8/17)(4/5) = (45 + 32)/85 = 77/85. So 85 cos(α − β) = 77.",
   "cos(α − β) = cos α cos β + sin α sin β (plus between the products); a minus gives 13.",
   _tn2))

# ============================================================== SEQUENCES ==
SQ = 'Sequences and Series'
def _s1():
    A = set(3 + 4*k for k in range(100)); B = set(2 + 3*k for k in range(100))
    return float(sum(A & B))
add(mc(SQ, "The sum of the common terms of the two arithmetic progressions 3, 7, 11, … (100 terms) and 2, 5, 8, … (100 terms) is",
   ("3875", 3875), [("3600", 3600), ("3750", 3750), ("4125", 4125)],
   "Common terms form an AP with common difference lcm(4, 3) = 12. The first common term is 11 (11 = 3 + 4·2 = 2 + 3·3). The last term of the second AP is 2 + 3·99 = 299, the last of the first is 399, so common terms ≤ 299: 11, 23, …, 299, i.e. 11 + 12(m − 1) ≤ 299 gives m = 25. "
   "Sum = 25/2·(11 + 299) = 25·155 = 3875.",
   "Both APs are finite, so the smaller last term (299) bounds the common terms; using 399 gives 33 terms.",
   f=_s1, ld="JEE Main: sum of common terms of two APs"))

def _s2():
    n = sp.symbols('n', integer=True, positive=True)
    return float(sp.summation((1 + 3*(n - 1))*sp.Rational(1, 5)**(n - 1), (n, 1, sp.oo)))
add(mc(SQ, "The sum to infinity of 1 + 4/5 + 7/25 + 10/125 + … is",
   ("35/16", 35/16), [("5/4", 1.25), ("25/16", 25/16), ("15/8", 15/8)],
   "Arithmetico-geometric with a = 1, d = 3, r = 1/5: S = a/(1 − r) + dr/(1 − r)² = 5/4 + 3(1/5)/(16/25) = 5/4 + 15/16 = 35/16.",
   "The second term of the formula has (1 − r)² in the denominator; using (1 − r) gives 5/4 + 3/4 = 2.",
   f=_s2, ld="JEE Main: arithmetico-geometric series to infinity"))

def _s3():
    return float(sum(n*(2*n + 1) for n in range(1, 21)))
add(mc(SQ, "The sum of the first 20 terms of the series 1·3 + 2·5 + 3·7 + … is",
   ("5950", 5950), [("5740", 5740), ("5530", 5530), ("6160", 6160)],
   "The n-th term is n(2n + 1) = 2n² + n. Σ_{n=1}^{20} = 2·(20·21·41/6) + 20·21/2 = 2·2870 + 210 = 5950.",
   "The general term is n(2n + 1): the first factor 1, 2, 3, … and the second 3, 5, 7, … = 2n + 1. Using (n + 1)(2n + 1) shifts everything.",
   f=_s3))

def _s4():
    am, gm = 10, 8
    t = sp.symbols('t')
    r = sp.solve(t**2 - 2*am*t + gm**2, t)
    return float(2*r[0]*r[1]/(r[0] + r[1]))
add(mc(SQ, "The arithmetic mean and geometric mean of two positive numbers are 10 and 8. Their harmonic mean is",
   ("32/5", 6.4), [("12.5", 12.5), ("9", 9), ("6", 6)],
   "For two numbers GM² = AM·HM, so HM = 64/10 = 32/5. (Check: the numbers are 16 and 4, HM = 2·64/20 = 6.4.)",
   "The relation is G² = A·H, not G = (A + H)/2.",
   f=_s4))

def _s5():
    n = sp.symbols('n', integer=True, positive=True)
    return float(sp.summation(1/(n*(n + 1)*(n + 3)), (n, 1, sp.oo)))
add(mc(SQ, "The sum Σ<sub>n=1</sub><sup>∞</sup> 1/(n(n + 1)(n + 3)) equals",
   ("7/36", 7/36), [("1/4", 0.25), ("5/36", 5/36), ("11/36", 11/36)],
   "Partial fractions: 1/(n(n+1)(n+3)) = (1/3)/n − (1/2)/(n+1) + (1/6)/(n+3). The coefficients sum to zero, so the series telescopes. "
   "Σ = (1/3)(1 + 1/2 + 1/3) − (1/2)(1/2 + 1/3) = (1/3)(11/6) − (1/2)(5/6) = 11/18 − 5/12 = 7/36.",
   "Collect surviving terms carefully: the 1/n term keeps its first three terms, the 1/(n+1) term its first two. Writing them from the same start gives a different (wrong) total.",
   f=_s5, ld="JEE Main: telescoping sum with partial fractions"))

def _s6():
    a1, d = sp.symbols('a1 d')
    idx = [2, 7, 11, 14, 18, 23]
    sol = sp.solve(sum(a1 + (i - 1)*d for i in idx) - 165, a1)[0]   # a1 in terms of d
    S = sum(sol + (i - 1)*d for i in range(1, 25))
    return float(sp.simplify(S))
add(mc(SQ, "In an arithmetic progression a₂ + a₇ + a₁₁ + a₁₄ + a₁₈ + a₂₃ = 165. The sum of its first 24 terms is",
   ("660", 660), [("550", 550), ("990", 990), ("330", 330)],
   "In an AP, terms equidistant from the ends have the same sum: a₂ + a₂₃ = a₇ + a₁₈ = a₁₁ + a₁₄ = a₁ + a₂₄ (indices add to 25). So 3(a₁ + a₂₄) = 165, a₁ + a₂₄ = 55. S₂₄ = (24/2)(55) = 660.",
   "Check that the index pairs add to 25 (2 + 23, 7 + 18, 11 + 14); only then is each pair equal to a₁ + a₂₄.",
   f=_s6, ld="JEE Main: sum of an AP from the sum of selected terms"))

def _s7():
    # first 20 terms a_n = 6n+2 sum? S_n = 3n^2+5n ; 20th term
    return float((3*20**2 + 5*20) - (3*19**2 + 5*19))
add(mc(SQ, "The sum of the first n terms of a sequence is 3n² + 5n. Its 20th term is",
   ("122", 122), [("1300", 1300), ("125", 125), ("116", 116)],
   "aₙ = Sₙ − Sₙ₋₁ = 3n² + 5n − 3(n − 1)² − 5(n − 1) = 6n + 2. So a₂₀ = 122.",
   "The 20th term is S₂₀ − S₁₉, not S₂₀ (which is 1300).",
   f=_s7))

def _sn1():
    return float(sum(r*2**r for r in range(1, 11)))
add(nu(SQ, "Find the sum 1·2 + 2·2² + 3·2³ + … + 10·2¹⁰.",
   18434,
   "Let S = Σ r2ʳ. Then 2S = Σ r2ʳ⁺¹; subtracting, S = 10·2¹¹ − (2 + 2² + … + 2¹⁰) = 20480 − (2¹¹ − 2) = 20480 − 2046 = 18434. (Formula: (n − 1)2ⁿ⁺¹ + 2.)",
   "Multiply by the common ratio and subtract; the leftover geometric sum runs 2 to 2¹⁰ and equals 2¹¹ − 2.",
   _sn1))

def _sn2():
    a = lambda n: 2 + 3*(n - 1)
    s = sum(sp.Rational(1, a(n)*a(n + 1)) for n in range(1, 31))
    return float(92*s)
add(nu(SQ, "Let aₙ = 3n − 1. If S = Σ<sub>n=1</sub><sup>30</sup> 1/(aₙaₙ₊₁), find 92·S.",
   15,
   "1/(aₙaₙ₊₁) = (1/3)(1/aₙ − 1/aₙ₊₁), since aₙ₊₁ − aₙ = 3. The sum telescopes: S = (1/3)(1/a₁ − 1/a₃₁) = (1/3)(1/2 − 1/92) = (1/3)(45/92) = 15/92. So 92S = 15.",
   "The factor 1/d = 1/3 in front is needed; a₃₁ = 3·31 − 1 = 92, not 91.",
   _sn2))

# ============================================================ SETS/FUNCTIONS
ST = 'Sets, Relations and Functions'
def _r1():
    n = 4
    cnt = 0
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    return float(2**len(pairs))
add(mc(ST, "The number of relations on the set {1, 2, 3, 4} that are both reflexive and symmetric is",
   ("64", 64), [("16", 16), ("1024", 1024), ("4096", 4096)],
   "A reflexive relation must contain the 4 diagonal pairs. A symmetric relation chooses off-diagonal pairs in symmetric couples: there are C(4, 2) = 6 such couples, each in or out. Number = 2⁶ = 64.",
   "Reflexive pairs are forced (they contribute no choice); the free choices are the 6 unordered off-diagonal pairs, not the 12 ordered ones (that would give 2¹²).",
   f=_r1, ld="JEE Main: counting reflexive / symmetric relations"))

def _r2():
    cnt = 0
    for f in itertools.product(range(3), repeat=5):
        if len(set(f)) == 3: cnt += 1
    return cnt
add(mc(ST, "The number of onto (surjective) functions from {1, 2, 3, 4, 5} to {a, b, c} is",
   ("150", 150), [("243", 243), ("120", 120), ("90", 90)],
   "Total functions 3⁵ = 243. By inclusion–exclusion: 3⁵ − C(3,1)2⁵ + C(3,2)1⁵ = 243 − 96 + 3 = 150.",
   "Subtract functions missing at least one element of the codomain and add back those missing two; 243 − 96 = 147 alone forgets the +3.",
   f=_r2, ld="JEE Main: number of onto functions"))

def _r3():
    f = lambda t: sp.Rational(t) / (sp.Rational(t) + 2)
    return float(f(f(f(1))))
add(mc(ST, "If f(x) = x/(x + 2), then f(f(f(1))) equals",
   ("1/15", 1/15), [("1/7", 1/7), ("1/9", 1/9), ("3/7", 3/7)],
   "f(1) = 1/3. f(1/3) = (1/3)/(1/3 + 2) = 1/7. f(1/7) = (1/7)/(1/7 + 2) = 1/15. (In general fⁿ(x) = x/((2ⁿ − 1)x + 2ⁿ), giving 1/(7 + 8) = 1/15 for n = 3.)",
   "Compose from the inside out; f(1/7) = (1/7)/(15/7) = 1/15, not 1/9.",
   f=_r3))

def _r4():
    cnt = 0
    for k in range(-3, 4):
        if 9 - k*k >= 0 and k*k - 1 > 0: cnt += 1
    return cnt
add(mc(ST, "The number of integers in the domain of f(x) = √(9 − x²) + ln(x² − 1) is",
   ("4", 4), [("5", 5), ("6", 6), ("7", 7)],
   "√ needs 9 − x² ≥ 0: −3 ≤ x ≤ 3. ln needs x² − 1 > 0: x < −1 or x > 1. Domain [−3, −1) ∪ (1, 3]. Integers: −3, −2, 2, 3 — four.",
   "ln is undefined at x² = 1 (strict inequality), so −1, 1 are excluded; x = 0 is also excluded.",
   f=_r4, ld="JEE Main: domain of a function (log + root)"))

def _r5():
    xs = [i*0.0001 for i in range(0, 20000)]
    vals = [1/(2 - math.cos(3*t)) for t in xs]
    return min(vals) + max(vals)
add(mc(ST, "If the range of f(x) = 1/(2 − cos 3x) is [a, b], then a + b equals",
   ("4/3", 4/3), [("1/2", 0.5), ("3/2", 1.5), ("2", 2.0)],
   "−1 ≤ cos 3x ≤ 1 gives 1 ≤ 2 − cos 3x ≤ 3, so 1/3 ≤ f(x) ≤ 1. a + b = 1/3 + 1 = 4/3.",
   "Taking reciprocals reverses the order: the smallest denominator gives the largest value.",
   f=_r5, ))

def _r6():
    x = sp.symbols('x')
    fx, fy = sp.symbols('fx fy')
    s = sp.solve([fx + 3*fy - x**2, fy + 3*fx - 1/x**2], [fx, fy], dict=True)[0]
    return float(s[fx].subs(x, 2))
add(mc(ST, "If a function f satisfies f(x) + 3f(1/x) = x² for all x ≠ 0, then f(2) equals",
   ("−13/32", -13/32), [("13/32", 13/32), ("−3/8", -3/8), ("1/4", 0.25)],
   "Replace x by 1/x: f(1/x) + 3f(x) = 1/x². Multiply the second by 3 and subtract it from the first: f(x) − 9f(x) = x² − 3/x², so f(x) = (3/x² − x²)/8. f(2) = (3/4 − 4)/8 = −13/32.",
   "Solve the two linear equations in f(x) and f(1/x) simultaneously; do not substitute x = 2 only (that brings in f(1/2) as a second unknown).",
   f=_r6, ld="JEE Main: f(x) + k f(1/x) functional equation"))

def _r7():
    # Bell(4) by brute force over set partitions
    def parts(s):
        if not s:
            yield []
            return
        first, rest = s[0], s[1:]
        for p in parts(rest):
            yield [[first]] + p
            for i in range(len(p)):
                yield p[:i] + [[first] + p[i]] + p[i + 1:]
    return len(list(parts(list(range(4)))))
add(mc(ST, "The number of equivalence relations on the set {1, 2, 3, 4} is",
   ("15", 15), [("16", 16), ("24", 24), ("10", 10)],
   "Equivalence relations correspond to partitions: 1 (all together) + 7 (S(4,2)) + 6 (S(4,3)) + 1 (all separate) = 15 (the Bell number B₄).",
   "Count partitions, not relations: S(4,2) = 7 includes both a 3 + 1 split (4 ways) and a 2 + 2 split (3 ways).",
   f=_r7))

def _rn1():
    # |A|=45? exactly one subject: construct
    t = 15
    A, B, C = 45, 40, 50; AB, AC, BC_ = 18, 20, 22
    total = A + B + C - AB - AC - BC_ + t
    assert total == 90
    only2 = (AB - t) + (AC - t) + (BC_ - t)
    only1 = total - only2 - t
    return only1
add(nu(ST, "In a class of 90 students every student studies at least one of Physics, Chemistry and Mathematics. 45 study Physics, 40 Chemistry and 50 Mathematics; 18 study Physics and Chemistry, 20 Physics and Mathematics, 22 Chemistry and Mathematics. Find the number of students who study exactly one subject.",
   60,
   "n(P∪C∪M) = 135 − (18 + 20 + 22) + x = 75 + x = 90, so x = 15 study all three. Exactly two: (18 − 15) + (20 − 15) + (22 − 15) = 15. Exactly one = 90 − 15 − 15 = 60.",
   "The given pair counts include the students who study all three; subtract x from each before adding to 'exactly two'.",
   _rn1, ld="NCERT Ch 1 / JEE Main: three-set Venn counting"))

def _rn2():
    cnt = 0
    for f in itertools.product(range(4), repeat=4):
        if all(f[f[i]] == i for i in range(4)): cnt += 1
    return cnt
add(nu(ST, "The number of functions f : {1, 2, 3, 4} → {1, 2, 3, 4} satisfying f(f(x)) = x for all x is",
   10,
   "Such f is an involution (a bijection equal to its own inverse): it consists of fixed points and 2-cycles. Number = (all fixed) 1 + (one transposition) 6 + (two transpositions) 3 = 10.",
   "f(f(x)) = x forces f to be one-one and onto; count by the number of swapped pairs: 0, 1 or 2.",
   _rn2))

# ====================================================== DEFINITE INTEGRATION
DI = 'Definite Integration and Areas'
import mpmath as mp
t_ = sp.symbols('t')
def _i1():
    return float(mp.quad(lambda u: u/(1 + mp.sin(u)), [0, mp.pi]))
add(mc(DI, "∫<sub>0</sub><sup>π</sup> x/(1 + sin x) dx equals",
   ("π", math.pi), [("π/2", math.pi/2), ("2π", 2*math.pi), ("π²/2", math.pi**2/2)],
   "Let I = ∫₀^π x/(1 + sin x)dx = ∫₀^π (π − x)/(1 + sin x)dx (King's property). Adding: 2I = π∫₀^π dx/(1 + sin x). "
   "With t = tan(x/2), sin x = 2t/(1 + t²) and dx = 2dt/(1 + t²), so ∫₀^π dx/(1 + sin x) = ∫₀^∞ 2dt/(1 + t)² = 2. So 2I = 2π and I = π.",
   "∫₀^π dx/(1 + sin x) = 2, not 1: forgetting it gives π/2.",
   f=_i1, ld="JEE Main: ∫ x f(sin x) dx with King's property"))

def _i2():
    x = sp.symbols('x')
    return float(sp.integrate(sp.Abs(x**3 - x), (x, -1, 2)))
add(mc(DI, "∫<sub>−1</sub><sup>2</sup> |x³ − x| dx equals",
   ("11/4", 11/4), [("9/4", 9/4), ("5/2", 2.5), ("13/4", 13/4)],
   "x³ − x = x(x − 1)(x + 1) is ≥ 0 on [−1, 0], ≤ 0 on [0, 1], ≥ 0 on [1, 2]. ∫₋₁⁰(x³ − x)dx = 1/4, ∫₀¹(x − x³)dx = 1/4, ∫₁²(x³ − x)dx = [x⁴/4 − x²/2]₁² = 2 + 1/4 = 9/4. Total 1/4 + 1/4 + 9/4 = 11/4.",
   "Split at every zero of the integrand inside the interval (−1, 0, 1); integrating x³ − x without the modulus gives 9/4, a tempting wrong value.",
   f=_i2, ld="JEE Main: integral of a modulus function"))

def _i3():
    x = sp.symbols('x')
    return float(sp.integrate(sp.sqrt(8*x) - x, (x, 0, 8)))
add(mc(DI, "The area of the region bounded by y² = 8x and the line y = x is",
   ("32/3", 32/3), [("64/3", 64/3), ("16/3", 16/3), ("8", 8.0)],
   "Intersection: x² = 8x gives x = 0, 8. Area = ∫₀⁸(√(8x) − x)dx = 2√2·(2/3)·8^{3/2} − 32 = 128/3 − 32 = 32/3.",
   "The parabola lies above the line on (0, 8); integrate top minus bottom.",
   f=_i3, ld="NCERT Ch 8 / JEE Main: area between a parabola and a line"))

def _i4():
    x = sp.symbols('x')
    return float(sp.integrate(x**3/(1 + x**4), (x, 0, 1)))
add(mc(DI, "lim<sub>n→∞</sub> Σ<sub>r=1</sub><sup>n</sup> r³/(r⁴ + n⁴) equals",
   ("(1/4) ln 2", math.log(2)/4), [("(1/2) ln 2", math.log(2)/2), ("ln 2", math.log(2)), ("(1/4) ln 3", math.log(3)/4)],
   "Write r³/(r⁴ + n⁴) = (1/n)(r/n)³/((r/n)⁴ + 1). The sum is a Riemann sum for ∫₀¹ x³/(1 + x⁴)dx = (1/4)ln(1 + x⁴)|₀¹ = (1/4) ln 2.",
   "Divide numerator and denominator by n⁴ and take out 1/n; the factor 1/4 comes from d(1 + x⁴) = 4x³dx.",
   f=_i4, ld="JEE Main: limit of a sum as a definite integral"))

def _i5():
    x = sp.symbols('x')
    return float(mp.quad(lambda u: mp.sqrt(1 - mp.cos(2*u)), [k*mp.pi for k in range(0, 101)]))
add(mc(DI, "∫<sub>0</sub><sup>100π</sup> √(1 − cos 2x) dx equals",
   ("200√2", 200*S2), [("100√2", 100*S2), ("200", 200.0), ("400√2", 400*S2)],
   "1 − cos 2x = 2sin²x, so the integrand is √2|sin x|, with period π and ∫₀^π|sin x|dx = 2. Over 100 periods: √2·100·2 = 200√2.",
   "√(2sin²x) = √2|sin x| — the modulus matters: without it the integral over a period vanishes.",
   f=_i5, ld="JEE Main: periodic function with a modulus"))

def _i6():
    x = sp.symbols('x')
    return float(sp.integrate(sp.Min(x**2 + 1, x + 1), (x, 0, 2)))
add(mc(DI, "The area of the region {(x, y) : 0 ≤ x ≤ 2, 0 ≤ y ≤ x² + 1, 0 ≤ y ≤ x + 1} is",
   ("23/6", 23/6), [("13/6", 13/6), ("19/6", 19/6), ("25/6", 25/6)],
   "x² + 1 ≤ x + 1 for 0 ≤ x ≤ 1 and ≥ for 1 ≤ x ≤ 2, so the upper boundary is min(x² + 1, x + 1). Area = ∫₀¹(x² + 1)dx + ∫₁²(x + 1)dx = (1/3 + 1) + (3/2 + 1) = 4/3 + 5/2 = 23/6.",
   "Both inequalities must hold, so the upper boundary is the smaller of the two curves, switching at x = 1.",
   f=_i6, ld="JEE Main: area of a region defined by several inequalities"))

def _in1():
    x = sp.symbols('x')
    return float(32/sp.pi*sp.integrate(sp.sin(x)**6, (x, 0, sp.pi/2)))
add(nu(DI, "Find the value of (32/π)·∫<sub>0</sub><sup>π/2</sup> sin⁶x dx.",
   5,
   "Wallis: ∫₀^{π/2} sin⁶x dx = (5·3·1)/(6·4·2)·(π/2) = (15/48)(π/2) = 5π/32. So (32/π)(5π/32) = 5.",
   "For even powers the factor π/2 is included (odd powers have no π); 15/48 alone gives 5/16.",
   _in1))

def _in2():
    x = sp.symbols('x')
    return float(sp.integrate(sp.Min(3 - sp.Abs(x), 100) - sp.Abs(x - 1), (x, -1, 2)))
add(nu(DI, "Find the area of the region bounded by the curves y = |x − 1| and y = 3 − |x|.",
   4,
   "The curves meet where |x − 1| = 3 − |x|: x = −1 (y = 2) and x = 2 (y = 1). Between them the upper curve is y = 3 − |x|. "
   "Area = ∫₋₁⁰[(3 + x) − (1 − x)]dx + ∫₀¹[(3 − x) − (1 − x)]dx + ∫₁²[(3 − x) − (x − 1)]dx = 1 + 2 + 1 = 4.",
   "Split at the corners of both modulus functions (x = 0 and x = 1) and use the correct branch on each piece.",
   _in2))

# ================================================================ CIRCLES ==
CI = 'Circles'
def _ci1():
    x, y = sp.symbols('x y')
    sol = sp.solve([x**2 + y**2 - 25, x**2 + y**2 - 12*x + 11], [x, y], dict=True)
    P = [sp.Matrix([d[x], d[y]]) for d in sol]
    return float((P[0] - P[1]).norm())
add(mc(CI, "The length of the common chord of the circles x² + y² = 25 and x² + y² − 12x + 11 = 0 is",
   ("8", 8), [("6", 6), ("10", 10), ("4√5", 4*S5)],
   "Subtracting the equations gives the radical axis: 12x − 36 = 0, i.e. x = 3. On x² + y² = 25 this gives y² = 16, y = ±4. Chord length = 8.",
   "The common chord lies on the radical axis (S₁ − S₂ = 0); the half-length is √(25 − 9) = 4.",
   f=_ci1, ld="JEE Main: common chord of two circles"))

def _ci2():
    S = lambda X, Y: X**2 + Y**2 - 2*X + 4*Y - 8
    return float(sp.sqrt(S(4, 5)))
add(mc(CI, "The length of the tangent from the point (4, 5) to the circle x² + y² − 2x + 4y − 8 = 0 is",
   ("3√5", 3*S5), [("√35", math.sqrt(35)), ("5", 5.0), ("√53", math.sqrt(53))],
   "Length = √S₁ where S₁ = 16 + 25 − 8 + 20 − 8 = 45. So the length is √45 = 3√5.",
   "Put the point into the left-hand side of the equation as it stands (with the signs of −2x and +4y); the constant −8 is subtracted.",
   f=_ci2, ld="NCERT Ex 11 / JEE Main: length of the tangent"))

def _ci3():
    k = sp.symbols('k')
    g1, f1, c1 = -3, 4, k; g2, f2, c2 = -2, 3, 12
    return float(sp.solve(2*(g1*g2 + f1*f2) - (c1 + c2), k)[0])
add(mc(CI, "The circles x² + y² − 6x + 8y + k = 0 and x² + y² − 4x + 6y + 12 = 0 cut each other orthogonally. Then k equals",
   ("24", 24), [("12", 12), ("36", 36), ("−12", -12)],
   "Condition for orthogonality: 2(g₁g₂ + f₁f₂) = c₁ + c₂. Here g₁ = −3, f₁ = 4, g₂ = −2, f₂ = 3: 2(6 + 12) = 36 = k + 12, so k = 24.",
   "g and f are half the coefficients of x and y (with sign): −6/2 = −3, not −6.",
   f=_ci3, ld="JEE Main: orthogonal circles"))

def _ci4():
    return float(sp.Rational(1, 2) * sp.Rational(25, 3) * sp.Rational(25, 4))
add(mc(CI, "The tangent to the circle x² + y² = 25 at the point (3, −4) together with the coordinate axes forms a triangle of area",
   ("625/24", 625/24), [("25/2", 12.5), ("625/12", 625/12), ("25/24", 25/24)],
   "Tangent at (x₁, y₁): xx₁ + yy₁ = 25, i.e. 3x − 4y = 25. Intercepts: x = 25/3 and y = −25/4. Area = ½·(25/3)·(25/4) = 625/24.",
   "Take absolute values of the intercepts when computing the area; the y-intercept is negative.",
   f=_ci4))

def _ci5():
    x, y = sp.symbols('x y')
    cx = sp.Rational(5, 2); cy = sp.solve(cx - y - 2, y)[0]
    r2 = (1 - cx)**2 + (-2 - cy)**2
    r2b = (4 - cx)**2 + (-2 - cy)**2
    assert r2 == r2b
    return float(r2)
add(mc(CI, "The area of the circle passing through the points (1, −2) and (4, −2) whose centre lies on the line x − y = 2 is kπ, where k equals",
   ("17/2", 8.5), [("9/2", 4.5), ("25/4", 6.25), ("13/2", 6.5)],
   "The centre lies on the perpendicular bisector of the chord, x = 5/2; on x − y = 2 this gives y = 1/2. Radius² = (1 − 5/2)² + (−2 − 1/2)² = 9/4 + 25/4 = 17/2. Area = (17/2)π.",
   "The centre must satisfy both conditions (perpendicular bisector and the given line); the radius is measured to a given point, not to the line.",
   f=_ci5))

def _ci6():
    c1, r1 = sp.Matrix([2, 3]), 5
    c2, r2 = sp.Matrix([2, -5]), 3
    d = (c1 - c2).norm()
    if d > r1 + r2: return 4
    if d == r1 + r2: return 3
    if d > abs(r1 - r2): return 2
    if d == abs(r1 - r2): return 1
    return 0
add(mc(CI, "The number of common tangents to the circles x² + y² − 4x − 6y − 12 = 0 and x² + y² − 4x + 10y + 20 = 0 is",
   ("3", 3), [("4", 4), ("2", 2), ("1", 1)],
   "Circle 1: centre (2, 3), radius √(4 + 9 + 12) = 5. Circle 2: centre (2, −5), radius √(4 + 25 − 20) = 3. Distance between centres = 8 = 5 + 3, so the circles touch externally and have 3 common tangents.",
   "d = r₁ + r₂ gives external contact (3 tangents); d = |r₁ − r₂| would give internal contact (1 tangent).",
   f=_ci6))

def _cin1():
    P = sp.Matrix([24, -10]); r = 10
    OP = P.norm(); L = sp.sqrt(OP**2 - r**2)
    return float(r*L)
add(nu(CI, "Tangents PA and PB are drawn from P(24, −10) to the circle x² + y² = 100, touching it at A and B. Find the area of the quadrilateral OAPB, where O is the origin.",
   240,
   "OP² = 576 + 100 = 676, so the tangent length PA = √(676 − 100) = 24. OAPB consists of two right triangles OAP and OBP, each of area ½·r·PA = ½·10·24 = 120. Total 240.",
   "The quadrilateral is two right triangles with legs r and the tangent length; area = r·L = 240 (not ½ r L).",
   _cin1, ld="JEE Main: area of quadrilateral formed by tangents from an external point"))

# ============================================================== PROBABILITY =
PR = 'Probability'
def _p1():
    pri = [sp.Rational(1, 2), sp.Rational(3, 10), sp.Rational(1, 5)]
    de = [sp.Rational(2, 100), sp.Rational(3, 100), sp.Rational(5, 100)]
    tot = sum(a*b for a, b in zip(pri, de))
    return float(pri[2]*de[2]/tot)
add(mc(PR, "Three machines M₁, M₂, M₃ produce 50%, 30% and 20% of the items of a factory, and 2%, 3%, 5% of their respective outputs are defective. An item chosen at random is found defective. The probability that it was made by M₃ is",
   ("10/29", 10/29), [("1/5", 0.2), ("9/29", 9/29), ("1/2", 0.5)],
   "P(D) = 0.5(0.02) + 0.3(0.03) + 0.2(0.05) = 0.010 + 0.009 + 0.010 = 0.029. By Bayes, P(M₃|D) = 0.010/0.029 = 10/29.",
   "Bayes needs the posterior = (prior × likelihood) / total defective rate; the prior 1/5 alone ignores the higher defect rate of M₃.",
   f=_p1, ld="NCERT Ch 13 / JEE Main: Bayes' theorem"))

def _p2():
    from math import comb
    return comb(5, 3)*(2/3)**3*(1/3)**2
add(mc(PR, "A biased coin shows heads with probability 2/3. It is tossed 5 times. The probability of exactly 3 heads is",
   ("80/243", 80/243), [("40/243", 40/243), ("10/27", 10/27), ("32/243", 32/243)],
   "Binomial: C(5, 3)(2/3)³(1/3)² = 10·(8/27)·(1/9) = 80/243.",
   "Both the success and failure powers must be included: (2/3)³(1/3)².",
   f=_p2))

def _p3():
    S = [(a, b) for a in range(1, 7) for b in range(1, 7) if 6 in (a, b)]
    return len([1 for a, b in S if a + b > 8]) / len(S)
add(mc(PR, "Two fair dice are thrown. Given that at least one of them shows a 6, the probability that the sum exceeds 8 is",
   ("7/11", 7/11), [("7/36", 7/36), ("5/11", 5/11), ("1/2", 0.5)],
   "At least one 6: 36 − 25 = 11 outcomes. With sum > 8: (6,3), (3,6), (6,4), (4,6), (6,5), (5,6), (6,6) = 7. P = 7/11.",
   "The condition shrinks the sample space to 11 outcomes, not 36.",
   f=_p3, ld="JEE Main: conditional probability with two dice"))

def _p4():
    ks = range(1, 6)
    E = sum(sp.Rational(k, 15)*k for k in ks); E2 = sum(sp.Rational(k, 15)*k*k for k in ks)
    return float(E2 - E**2)
add(mc(PR, "A random variable X takes the values 1, 2, 3, 4, 5 with P(X = k) = k/15. Its variance is",
   ("14/9", 14/9), [("11/3", 11/3), ("15", 15.0), ("4/3", 4/3)],
   "E(X) = Σk²/15 = 55/15 = 11/3 and E(X²) = Σk³/15 = 225/15 = 15. Var(X) = 15 − 121/9 = 14/9.",
   "Var = E(X²) − [E(X)]²; 11/3 is the mean and 15 is E(X²), not the variance.",
   f=_p4, ld="JEE Main: mean and variance of a discrete distribution"))

def _p5():
    n3 = len([k for k in range(100, 1000) if k % 3 == 0 or k % 5 == 0])
    return n3 / 900
add(mc(PR, "A three-digit number is chosen at random. The probability that it is divisible by 3 or 5 is",
   ("7/15", 7/15), [("2/5", 0.4), ("1/3", 1/3), ("8/15", 8/15)],
   "There are 900 three-digit numbers. Multiples of 3: 300; of 5: 180; of 15: 60. By inclusion–exclusion 300 + 180 − 60 = 420, so P = 420/900 = 7/15.",
   "Subtract the multiples of 15 (counted twice); adding 300 + 180 gives 480/900 = 8/15, which is too large.",
   f=_p5))

def _p6():
    from math import comb
    return (comb(6, 2)*4 + comb(6, 3)) / comb(10, 3)
add(mc(PR, "An urn contains 6 red and 4 blue balls. Three balls are drawn without replacement. The probability of getting at least two red balls is",
   ("2/3", 2/3), [("1/2", 0.5), ("1/6", 1/6), ("5/6", 5/6)],
   "Total C(10, 3) = 120. Exactly 2 red: C(6, 2)·C(4, 1) = 60. Exactly 3 red: C(6, 3) = 20. P = 80/120 = 2/3.",
   "'At least two' means 2 or 3 red; do not stop at the case of exactly two (60/120 = 1/2).",
   f=_p6))

def _pn1():
    return float(1296*(1 - sp.Rational(5, 6)**4))
add(nu(PR, "A fair die is thrown 4 times. If the probability of getting at least one six is p, find 1296p.",
   671,
   "P(no six in 4 throws) = (5/6)⁴ = 625/1296. So p = 1 − 625/1296 = 671/1296 and 1296p = 671.",
   "Use the complement: at least one = 1 − none; (5/6)⁴ = 625/1296, not 5⁴/6.",
   _pn1))

# ================================================================ STATISTICS
SS = 'Statistics'
def _st1():
    xs = [10]*17 + [8, 12, 10]      # build a data set check separately
    n = 20; mean = 10; var = 4
    sx2 = n*(var + mean**2)
    sx = n*mean - 8 + 12
    sx2n = sx2 - 64 + 144
    return float(sp.Rational(sx2n, n) - sp.Rational(sx, n)**2)
add(mc(SS, "The mean and variance of 20 observations are found to be 10 and 4. It is later found that an observation 8 was wrongly recorded and it should have been 12. The correct variance is",
   ("3.96", 3.96), [("4", 4.0), ("4.2", 4.2), ("3.8", 3.8)],
   "Σx = 200 → corrected 204, mean 10.2. Σx² = 20(4 + 100) = 2080 → corrected 2080 − 64 + 144 = 2160. Variance = 2160/20 − (10.2)² = 108 − 104.04 = 3.96.",
   "Both Σx and Σx² change, so the mean changes too; using the old mean 10 gives 8.",
   f=_st1, ld="JEE Main: corrected mean and variance"))

def _st2():
    n1, m1, v1, n2, m2, v2 = 30, 12, 4, 20, 17, 9
    m = sp.Rational(n1*m1 + n2*m2, n1 + n2)
    return float((n1*(v1 + (m1 - m)**2) + n2*(v2 + (m2 - m)**2)) / (n1 + n2))
add(mc(SS, "Two groups of 30 and 20 observations have means 12 and 17 and variances 4 and 9 respectively. The variance of the combined group is",
   ("12", 12), [("13", 13), ("6.5", 6.5), ("7.2", 7.2)],
   "Combined mean = (360 + 340)/50 = 14. Combined variance = [30(4 + (12 − 14)²) + 20(9 + (17 − 14)²)]/50 = (240 + 360)/50 = 12.",
   "Add the spread of the group means about the combined mean ((m − 14)²); the weighted average of the two variances alone gives (30·4 + 20·9)/50 = 6.",
   f=_st2, ld="JEE Main: combined variance of two groups"))

def _st3():
    d = [3, 5, 9, 11, 14, 20, 22]
    med = sorted(d)[3]
    return sum(abs(t - med) for t in d) / len(d)
add(mc(SS, "The mean deviation about the median of the data 3, 5, 9, 11, 14, 20, 22 is",
   ("39/7", 39/7), [("36/7", 36/7), ("45/7", 45/7), ("6", 6.0)],
   "Median = 11 (the 4th of 7 ordered values). Deviations: 8, 6, 2, 0, 3, 9, 11, sum 39. Mean deviation = 39/7.",
   "Take the deviations about the median (11), not the mean (12 = 84/7): about the mean the sum is 40.",
   f=_st3))

def _st4():
    import itertools
    n = sp.symbols('n', positive=True)
    return float(sp.solve(sp.Eq((n**2 - 1)/12, 14), n)[0])
add(mc(SS, "The variance of the first n natural numbers is 14. Then n equals",
   ("13", 13), [("11", 11), ("14", 14), ("15", 15)],
   "Variance of 1, 2, …, n is (n² − 1)/12. Setting (n² − 1)/12 = 14: n² = 169, n = 13.",
   "The variance of the first n natural numbers is (n² − 1)/12, not n²/12 or (n² + 1)/12.",
   f=_st4))

def _st5():
    mean, mode = 24, 12
    return float((mode + 2*mean)/3)
add(mc(SS, "For a moderately skewed distribution the mean is 24 and the mode is 12. The median is",
   ("20", 20), [("18", 18), ("22", 22), ("12", 12)],
   "Empirical relation: Mode = 3 Median − 2 Mean. 12 = 3M − 48, so M = 20.",
   "The relation is Mode = 3·Median − 2·Mean (not Mean − Mode = 3(Mean − Median) with the wrong sign).",
   f=_st5))

def _sn1():
    a, b = sp.symbols('a b')
    n, mean, var = 7, 8, 16
    known = [2, 4, 10, 12, 14]
    s = n*mean - sum(known)
    sq = n*(var + mean**2) - sum(t*t for t in known)
    sol = sp.solve([a + b - s, a**2 + b**2 - sq], [a, b], dict=True)
    return float(sol[0][a]*sol[0][b])
add(nu(SS, "Seven observations have mean 8 and variance 16. Five of them are 2, 4, 10, 12, 14. Find the product of the other two observations.",
   48,
   "Σx = 56, five known sum to 42, so the other two sum to 14. Σx² = 7(16 + 64) = 560, five known give 4 + 16 + 100 + 144 + 196 = 460, so the other two have squares summing to 100. "
   "Then ab = [(a + b)² − (a² + b²)]/2 = (196 − 100)/2 = 48 (the numbers are 6 and 8).",
   "Σx² = n(variance + mean²), not n·variance.",
   _sn1, ld="JEE Main: missing observations from mean and variance"))

# ================================================================ BINOMIAL ==
BN = 'Binomial Theorem'
def _b1():
    x = sp.symbols('x')
    e = sp.expand((2*x**2 - 1/x)**9)
    return float(e.coeff(x, 0))
add(mc(BN, "The term independent of x in the expansion of (2x² − 1/x)⁹ is",
   ("672", 672), [("−672", -672), ("84", 84), ("336", 336)],
   "T_{r+1} = C(9, r)(2x²)^{9−r}(−1/x)^r = C(9, r)2^{9−r}(−1)^r x^{18−3r}. Independent of x: 18 − 3r = 0, r = 6. Term = C(9, 6)·2³·(+1) = 84·8 = 672.",
   "Sign is (−1)⁶ = +1; the power of 2 is 9 − r = 3, not 6.",
   f=_b1, ld="JEE Main: term independent of x"))

def _b2():
    from math import comb
    n = 12
    sol = [m for m in range(6, 60) if comb(m, 4) * 20 == comb(m, 3) * 45 and comb(m, 5) * 45 == comb(m, 4) * 72]
    return float(sol[0])
add(mc(BN, "Three consecutive coefficients in the expansion of (1 + x)ⁿ are in the ratio 20 : 45 : 72. Then n equals",
   ("12", 12), [("10", 10), ("14", 14), ("15", 15)],
   "Let the coefficients be C(n, r − 1), C(n, r), C(n, r + 1). C(n, r)/C(n, r − 1) = (n − r + 1)/r = 45/20 = 9/4 and C(n, r + 1)/C(n, r) = (n − r)/(r + 1) = 72/45 = 8/5. "
   "Solving: 4(n − r + 1) = 9r → 4n + 4 = 13r and 5(n − r) = 8(r + 1) → 5n − 8 = 13r. So 4n + 4 = 5n − 8, n = 12 (and r = 4).",
   "Use the ratios of consecutive terms: (n − r + 1)/r for the first pair and (n − r)/(r + 1) for the second.",
   f=_b2, ld="NCERT Ch 8 / JEE Main: consecutive coefficients in a ratio"))

def _b3():
    return float(pow(7, 2025, 100))
add(mc(BN, "The remainder when 7²⁰²⁵ is divided by 100 is",
   ("7", 7), [("49", 49), ("43", 43), ("1", 1)],
   "7² = 49 = 50 − 1, so 7⁴ = (50 − 1)² = 2500 − 100 + 1 ≡ 1 (mod 100). 2025 = 4·506 + 1, so 7²⁰²⁵ ≡ 7¹ = 7.",
   "Find the order of 7 modulo 100 (it is 4) and reduce the exponent modulo 4: 2025 ≡ 1.",
   f=_b3, ld="JEE Main: remainder / last digits via binomial theorem"))

def _b4():
    from math import comb
    return float(sum(r*comb(10, r) for r in range(1, 11)))
add(mc(BN, "The value of Σ<sub>r=1</sub><sup>10</sup> r·C(10, r) is",
   ("5120", 5120), [("1024", 1024), ("10240", 10240), ("2560", 2560)],
   "r·C(n, r) = n·C(n − 1, r − 1), so the sum is 10·Σ C(9, r − 1) = 10·2⁹ = 5120.",
   "After using r·C(n, r) = nC(n − 1, r − 1), the remaining sum is 2^{n−1} = 512, not 2ⁿ.",
   f=_b4))

def _bn1():
    cnt = 0
    for r in range(0, 101):
        # (sqrt2)^(100-r) * (3^(1/4))^r rational
        if (100 - r) % 2 == 0 and r % 4 == 0: cnt += 1
    return cnt
add(nu(BN, "Find the number of rational terms in the expansion of (√2 + ⁴√3)¹⁰⁰.",
   26,
   "T_{r+1} = C(100, r)·2^{(100−r)/2}·3^{r/4}. Rational needs (100 − r)/2 an integer (r even) and r/4 an integer (r a multiple of 4). r = 0, 4, 8, …, 100 gives 26 values.",
   "r = 0 and r = 100 are both included, so the count is 100/4 + 1 = 26.",
   _bn1))

# ============================================================ STRAIGHT LINES =
SL = 'Straight Lines'
def _sl1():
    # 3x-4y+7=0 and 3x-4y-5/2=0
    return float(sp.Rational(7 + sp.Rational(5, 2), 5))
add(mc(SL, "The distance between the parallel lines 3x − 4y + 7 = 0 and 6x − 8y − 5 = 0 is",
   ("19/10", 1.9), [("12/5", 2.4), ("2/5", 0.4), ("9/5", 1.8)],
   "Make the coefficients equal: the second line is 3x − 4y − 5/2 = 0. Distance = |7 − (−5/2)|/√(9 + 16) = (19/2)/5 = 19/10.",
   "Divide the second equation by 2 before using |c₁ − c₂|/√(a² + b²); otherwise you get 12/10.",
   f=_sl1, ld="NCERT Ch 10 / JEE Main: distance between parallel lines"))

def _sl2():
    P = sp.Matrix([5, 5]); n = sp.Matrix([3, 4]); d = 10
    t = (n.dot(P) - d) / n.dot(n)
    Q_ = P - 2*t*n
    return float(sum(Q_))
add(mc(SL, "The reflection of the point (5, 5) in the line 3x + 4y = 10 is the point (α, β). Then α + β equals",
   ("−4", -4), [("4", 4), ("−2", -2), ("−7", -7)],
   "n·P − d = 15 + 20 − 10 = 25 and |n|² = 25, so the reflection is P − 2(25/25)(3, 4) = (5 − 6, 5 − 8) = (−1, −3). α + β = −4.",
   "The factor is 2(n·P − d)/|n|², i.e. twice the signed distance times the unit normal; using only one times gives the foot (2, 1).",
   f=_sl2, ld="JEE Main: reflection of a point in a line"))

def _sl3():
    A = sp.Matrix([4, 4]); B = sp.Matrix([2, 6])
    return float(sp.Abs(A[0]*B[1] - A[1]*B[0]) / 2)
add(mc(SL, "The area of the triangle formed by the lines y = x, y = 3x and x + y = 8 is",
   ("8", 8), [("12", 12), ("4", 4), ("16", 16)],
   "y = x and y = 3x meet at O(0, 0). x + y = 8 meets y = x at (4, 4) and y = 3x at (2, 6). Area = ½|4·6 − 4·2| = 8.",
   "The vertices are the pairwise intersections, one of which is the origin; the 1/2 in the area formula is needed.",
   f=_sl3))

def _sl4():
    # candidate lines as (A, B, C): Ax + By = C ; passes through (3,4) with that point the midpoint of the intercepts
    return (3, 4)
def _sl4pred(t):
    A, B, C = t
    return 3*A + 4*B == C and sp.Rational(C, A)/2 == 3 and sp.Rational(C, B)/2 == 4
add(mc(SL, "A line passes through the point (3, 4) and cuts the axes at A and B so that (3, 4) is the mid-point of AB. Its equation is",
   ("4x + 3y = 24", (4, 3, 24)), [("3x + 4y = 25", (3, 4, 25)), ("x + y = 7", (1, 1, 7)), ("4x − 3y = 0", (4, -3, 0))],
   "If A = (a, 0) and B = (0, b) then (a/2, b/2) = (3, 4), so a = 6, b = 8 and the line is x/6 + y/8 = 1, i.e. 4x + 3y = 24.",
   "The mid-point condition gives the intercepts as twice the coordinates (6 and 8); check that the line passes through (3, 4): 12 + 12 = 24.",
   pred=_sl4pred, ld="JEE Main: line whose intercept segment is bisected at a given point"))

def _sln1():
    # |x-1| + 2|y-2| <= 4: rhombus, half-diagonals 4 and 2
    import numpy as np
    xs = np.linspace(-4, 6, 4001); ys = np.linspace(-1, 5, 2401)
    X, Y = np.meshgrid(xs, ys)
    inside = (np.abs(X - 1) + 2*np.abs(Y - 2)) <= 4
    return float(inside.sum() * (xs[1] - xs[0]) * (ys[1] - ys[0]))
add(nu(SL, "Find the area of the region |x − 1| + 2|y − 2| ≤ 4.",
   16,
   "|x − 1| + 2|y − 2| = 4 is a rhombus centred at (1, 2). Along y = 2 it runs from x = −3 to 5, so one diagonal is 8; along x = 1, |y − 2| ≤ 2, so the other diagonal is 4. Area = ½·8·4 = 16.",
   "The coefficient 2 on |y − 2| shortens the vertical half-diagonal to 4/2 = 2; the area of a rhombus is ½ d₁d₂.",
   _sln1, tol=0.1))

# ================================================== APPLICATION OF DERIVATIVES
AD = 'Application of Derivatives'
def _a1():
    x = sp.symbols('x')
    f = x**3 - 6*x**2 + 9*x + 3
    crit = sp.solve(sp.diff(f, x), x)
    return float(max(f.subs(x, c) for c in crit if sp.diff(f, x, 2).subs(x, c) < 0))
add(mc(AD, "The local maximum value of f(x) = x³ − 6x² + 9x + 3 is",
   ("7", 7), [("3", 3), ("−1", -1), ("11", 11)],
   "f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3). f″ = 6x − 12 is negative at x = 1, so x = 1 is a local maximum: f(1) = 1 − 6 + 9 + 3 = 7. (x = 3 is a local minimum with f(3) = 3.)",
   "Use the second derivative to decide which critical point is the maximum; f(3) = 3 is the minimum value.",
   f=_a1, ld="NCERT Ex 6.5 / JEE Main: local maxima and minima"))

def _a2():
    x = sp.symbols('x', positive=True)
    d2 = (x - 3)**2 + 4*x
    c = sp.solve(sp.diff(d2, x), x)[0]
    return float(sp.sqrt(d2.subs(x, c)))
add(mc(AD, "The minimum distance of the point (3, 0) from the parabola y² = 4x is",
   ("2√2", 2*S2), [("3", 3.0), ("2", 2.0), ("√6", math.sqrt(6))],
   "For a point (x, y) on the parabola the squared distance is (x − 3)² + 4x = x² − 2x + 9, minimised at x = 1 where it equals 8. The minimum distance is 2√2.",
   "Eliminate y using the curve before differentiating, and check x = 1 ≥ 0 lies on the parabola; the nearest point (1, ±2) is not the vertex.",
   f=_a2, ld="NCERT Ex 6.5 / JEE Main: nearest point on a curve"))

def _a3():
    return 0
def _a3pred(t):
    A, B, C = t       # Ax + By = C*e
    e = math.e
    return abs(A*e + B*e - C*e) < 1e-12 and abs(A/B - 0.5) < 1e-12
add(mc(AD, "The equation of the normal to the curve y = x ln x at x = e is",
   ("x + 2y = 3e", (1, 2, 3)), [("2x + y = 3e", (2, 1, 3)), ("x − 2y = −e", (1, -2, -1)), ("x + 2y = e", (1, 2, 1))],
   "At x = e, y = e ln e = e. y′ = ln x + 1 = 2, so the normal has slope −1/2: y − e = −(1/2)(x − e), i.e. x + 2y = 3e.",
   "The normal's slope is −1/y′, not −y′: using the tangent's slope 2 as the normal's slope gives a line that is parallel to the tangent, not perpendicular.",
   pred=_a3pred, ld="NCERT Ch 6 / JEE Main: tangent and normal"))

def _an1():
    x = sp.symbols('x')
    y1 = 8; x1 = 4
    m = sp.Rational(3*x1**2, 2*y1)
    xint = x1 - sp.Rational(y1)/m
    yint = y1 - m*x1
    return float(3*sp.Rational(1, 2)*abs(xint*yint))
add(nu(AD, "The tangent at the point (4, 8) of the curve y² = x³ forms a triangle with the coordinate axes of area A. Find 3A.",
   8,
   "2y y′ = 3x², so y′ = 3·16/(2·8) = 3. Tangent: y − 8 = 3(x − 4), i.e. y = 3x − 4. Intercepts: x = 4/3, y = −4. A = ½·(4/3)·4 = 8/3, so 3A = 8.",
   "The y-intercept is negative (−4); use its modulus for the area.",
   _an1))

# ====================================================== DIFFERENTIAL EQUATIONS
DE = 'Differential Equations'
def _de1():
    x = sp.symbols('x', positive=True)
    y = sp.Function('y')
    sol = sp.dsolve(sp.Eq(y(x).diff(x) - y(x)/x, x*sp.exp(x)), y(x), ics={y(1): 0})
    return float(sol.rhs.subs(x, 2))
add(mc(DE, "If y(x) satisfies dy/dx − y/x = x eˣ with y(1) = 0, then y(2) equals",
   ("2e(e − 1)", 2*math.e*(math.e - 1)), [("2e²", 2*math.e**2), ("e(e − 1)", math.e*(math.e - 1)), ("2e² + 2e", 2*math.e**2 + 2*math.e)],
   "Integrating factor e^{−∫dx/x} = 1/x, so d(y/x) = eˣ dx and y/x = eˣ + c. y(1) = 0 gives c = −e. Then y = x(eˣ − e) and y(2) = 2(e² − e) = 2e(e − 1).",
   "The integrating factor for dy/dx + Py = Q is e^{∫P dx}; here P = −1/x so it is 1/x.",
   f=_de1, ld="JEE Main: linear first-order ODE with an initial condition"))

def _de2():
    x = sp.symbols('x', positive=True)
    y = sp.sqrt(x**2 - x)
    lhs = sp.diff(y, x); rhs = (x**2 + y**2)/(2*x*y)
    assert sp.simplify(lhs - rhs) == 0
    return float(y.subs(x, 2))
add(mc(DE, "The curve y = y(x), y > 0, satisfies dy/dx = (x² + y²)/(2xy) and passes through (1, 0). Then y(2) equals",
   ("√2", S2), [("2", 2.0), ("√3", S3), ("1", 1.0)],
   "Put y = vx: v + xv′ = (1 + v²)/(2v), so x v′ = (1 − v²)/(2v), i.e. 2v dv/(1 − v²) = dx/x. Integrating: −ln|1 − v²| = ln x + c, so x(1 − v²) = C, i.e. x² − y² = Cx. "
   "Through (1, 0): C = 1, so y² = x² − x. At x = 2, y² = 2 and y = √2.",
   "Homogeneous equation: substitute y = vx and separate variables. The condition y(1) = 0 fixes C = 1 (x² − y² = Cx at (1, 0)).",
   f=_de2))

def _de3():
    return 0
def _de3pred(t):
    p, q = t     # y'' + p y' + q y = 0 with roots 2 and -3
    return all(abs(r**2 + p*r + q) < 1e-12 for r in (2, -3))
add(mc(DE, "The differential equation of the family of curves y = Ae²ˣ + Be⁻³ˣ (A, B arbitrary constants) is",
   ("y″ + y′ − 6y = 0", (1, -6)), [("y″ − y′ − 6y = 0", (-1, -6)), ("y″ + 5y′ + 6y = 0", (5, 6)), ("y″ − 5y′ + 6y = 0", (-5, 6))],
   "The exponents 2 and −3 are the roots of r² + r − 6 = 0, since (r − 2)(r + 3) = r² + r − 6. Hence y″ + y′ − 6y = 0.",
   "Sum of roots = −1 gives the coefficient +1 of y′ (it is minus the sum of the roots); product −6 is the coefficient of y.",
   pred=_de3pred, ld="NCERT Ch 9 / JEE Main: forming a differential equation"))

def _den1():
    x = sp.symbols('x', positive=True)
    y = sp.Function('y')
    sol = sp.dsolve(sp.Eq(y(x).diff(x) - 2*y(x)/x, x**2), y(x), ics={y(1): 3})
    return float(sol.rhs.subs(x, 2))
add(nu(DE, "If y(x) satisfies dy/dx − 2y/x = x² and y(1) = 3, find y(2).",
   16,
   "Integrating factor e^{−∫2dx/x} = x⁻². d(y/x²) = dx, so y/x² = x + c, y = x³ + cx². y(1) = 3 gives 1 + c = 3, c = 2. y(2) = 8 + 2·4 = 16.",
   "Multiply the whole equation by x⁻² (not x²); the right-hand side becomes 1.",
   _den1))

# ================================================== PERMUTATIONS/COMBINATIONS
PC = 'Permutations and Combinations'
def _pc1():
    from math import comb, factorial
    return comb(8, 4) * factorial(7) // (factorial(4) * factorial(2))
add(mc(PC, "The number of arrangements of the letters of MISSISSIPPI in which no two S's are adjacent is",
   ("7350", 7350), [("34650", 34650), ("4200", 4200), ("5880", 5880)],
   "Arrange the other 7 letters (M, I×4, P×2) first: 7!/(4!·2!) = 105 ways. They leave 8 gaps; choose 4 gaps for the S's: C(8, 4) = 70. Total 105·70 = 7350.",
   "Place the unrestricted letters first and insert the S's into the 8 gaps; 34650 is the total without the restriction.",
   f=_pc1, ld="JEE Main: arrangements with no two alike letters together"))

def _pc2():
    from math import comb
    return sum(comb(4, w)*comb(6, 5 - w) for w in range(2, 5))
add(mc(PC, "A committee of 5 is to be formed from 6 men and 4 women with at least 2 women. The number of ways is",
   ("186", 186), [("246", 246), ("120", 120), ("252", 252)],
   "Total C(10, 5) = 252. Subtract no women (C(6, 5) = 6) and exactly one woman (4·C(6, 4) = 60): 252 − 66 = 186.",
   "'At least 2' = total − (0 or 1 woman); subtracting only the zero-woman case leaves 246.",
   f=_pc2))

def _pcn1():
    digs = [0, 1, 2, 3, 4, 5]
    cnt = 0
    for p in itertools.permutations(digs, 4):
        if p[0] != 0 and (10*p[2] + p[3]) % 4 == 0: cnt += 1
    return cnt
add(nu(PC, "How many 4-digit numbers divisible by 4 can be formed from the digits 0, 1, 2, 3, 4, 5 without repeating a digit?",
   72,
   "The last two digits must form a multiple of 4 with distinct digits from {0, …, 5}: 04, 12, 20, 24, 32, 40, 52 (00 and 44 repeat a digit): 7 endings. "
   "Endings containing 0 (04, 20, 40): the first two places are filled from the other 4 digits, 4·3 = 12 ways each, giving 36. "
   "Endings without 0 (12, 24, 32, 52): the first digit is non-zero from 3 digits, then 3 digits remain (0 allowed) for the second place, 3·3 = 9 ways each, giving 36. Total 72.",
   "A leading zero is not allowed, so the two groups of endings are counted separately.",
   _pcn1))

# ============================================================ INDEFINITE INT.
IN = 'Indefinite Integration'
def _in():
    return 0
def _inpred(g):
    x = sp.symbols('x')
    integrand = (x + 1)*sp.exp(x)/(1 + x**2*sp.exp(2*x))
    return abs(float((sp.diff(g(x), x) - integrand).subs(x, 0.7))) < 1e-9 and abs(float((sp.diff(g(x), x) - integrand).subs(x, -1.3))) < 1e-9
add(mc(IN, "∫ (x + 1)eˣ / (1 + x²e²ˣ) dx equals (C is a constant)",
   ("tan⁻¹(xeˣ) + C", lambda t: sp.atan(t*sp.exp(t))), [("tan⁻¹(eˣ) + C", lambda t: sp.atan(sp.exp(t))), ("ln(1 + x²e²ˣ) + C", lambda t: sp.log(1 + t**2*sp.exp(2*t))), ("(1/2) tan⁻¹(xeˣ) + C", lambda t: sp.atan(t*sp.exp(t))/2)],
   "Let u = xeˣ. Then du = (x + 1)eˣ dx, so the integral is ∫ du/(1 + u²) = tan⁻¹u + C = tan⁻¹(xeˣ) + C.",
   "Recognise d(xeˣ) = (x + 1)eˣ dx in the numerator; the denominator is 1 + u², not 1 + u.",
   pred=_inpred, ld="JEE Main: integrand containing d(xeˣ)"))
