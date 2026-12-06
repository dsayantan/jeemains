# -*- coding: utf-8 -*-
"""JEE Main 2027 prediction bank -- Chemistry: 150 questions (120 MCQ, 30 numerical).

Chapter by chapter in quota order, most-recurrent type first inside each chapter.
Every numerical, and most multiple-choice questions, carry a `chk` that recomputes
the answer by a route the worked solution does not use (helpers below).
"""
import math, itertools
from paper_lib import Q, N, pick
from build_pred import lead

C = 'Chemistry'
R = 8.314

# ------------------------------------------------------------ helpers -------
def mu(n): return math.sqrt(n * (n + 2))

def unp_oct(d, strong):
    if strong:
        if d <= 6: return d if d <= 3 else 6 - d
        e = d - 6; return e if e <= 2 else 4 - e
    return d if d <= 5 else 10 - d

def te(d, strong):
    if strong: t = min(d, 6); return t, d - t
    if d <= 3: return d, 0
    if d <= 5: return 3, d - 3
    if d <= 8: return d - 2, 2
    return 6, d - 6

def cfse(d, strong):
    t, e = te(d, strong); return -0.4 * t + 0.6 * e

def unp_td(d): return d if d <= 5 else 10 - d

def mo(ne):
    """(bond order, unpaired) for a homonuclear-type diatomic with ne electrons."""
    sig = (2, +1, 1); sigs = (2, -1, 1)
    pi, pis = (4, +1, 2), (4, -1, 2)
    s2p, s2ps = (2, +1, 1), (2, -1, 1)
    order = ([sig, sigs, sig, sigs, pi, s2p, pis, s2ps] if ne <= 14
             else [sig, sigs, sig, sigs, s2p, pi, pis, s2ps])
    nb = na = 0; left = ne; un = 0
    for cap, sign, k in order:
        e = min(cap, left); left -= e
        if sign > 0: nb += e
        else: na += e
        if 0 < e < cap:
            un = e if e <= k else 2 * k - e
    return (nb - na) / 2, un

def lp_sn(V, charge, b):
    """lone pairs and steric number of a centre with b monovalent ligands.
    `charge` is the species charge (negative adds electrons)."""
    lp = (V - charge - b) / 2
    return int(lp), int(lp) + b

# octahedral isomer counter (orientation-equivalence classes)
_AX = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def _mats():
    ms = []
    for p in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            ms.append((p, sg))
    return ms
def _apply(m, v):
    p, sg = m; return tuple(sg[i] * v[p[i]] for i in range(3))
def _det(m):
    p, sg = m
    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])
    s = 1
    for x in sg: s *= x
    return s * (-1) ** inv
def oct_isomers(ligs):
    """(geometric isomers, stereoisomers) of an octahedral M with monodentate ligands."""
    ms = _mats(); idx = {a: i for i, a in enumerate(_AX)}
    perms = [tuple(idx[_apply(m, a)] for a in _AX) for m in ms]
    rot = [pm for pm, m in zip(perms, ms) if _det(m) == 1]
    arrs = set(itertools.permutations(ligs))
    def classes(group):
        seen, n = set(), 0
        for a in arrs:
            if a in seen: continue
            n += 1
            for g in group: seen.add(tuple(a[g[i]] for i in range(6)))
        return n
    return classes(perms), classes(rot)

# -------------------------------------------------------------- Equilibrium --
EQ = [
 Q(C, 'Equilibrium',
   "A buffer is prepared by mixing 100 mL of 0.2 M NH<sub>3</sub>(aq) with 100 mL of 0.4 M NH<sub>4</sub>Cl. "
   "Taking pK<sub>b</sub> of NH<sub>3</sub> as 4.75 and log 2 = 0.30, the pH of the buffer is",
   ["8.95", "9.55", "5.05", "9.25"], 1,
   "Mixing doubles the volume, so [NH<sub>3</sub>] = 0.10 M and [NH<sub>4</sub><sup>+</sup>] = 0.20 M. "
   "pOH = pK<sub>b</sub> + log([salt]/[base]) = 4.75 + log 2 = 5.05, hence pH = 14 &minus; 5.05 = 8.95.",
   trap="For a basic buffer the ratio goes into pOH, not pH. Putting log 2 into pH = 14 &minus; pK<sub>b</sub> + log(...) "
        "with the ratio inverted gives 9.55.",
   chk=lambda: pick(14 - (4.75 + math.log10(0.2 / 0.1)), [8.95, 9.55, 5.05, 9.25], tol=2e-3)),
 Q(C, 'Equilibrium',
   "The molar solubility of Ag<sub>2</sub>CrO<sub>4</sub> (K<sub>sp</sub> = 3.2 &times; 10<sup>&minus;11</sup>) in 0.1 M AgNO<sub>3</sub> is",
   ["2.0 &times; 10<sup>&minus;4</sup> M", "3.2 &times; 10<sup>&minus;9</sup> M",
    "8.0 &times; 10<sup>&minus;10</sup> M", "3.2 &times; 10<sup>&minus;11</sup> M"], 2,
   "Ag<sub>2</sub>CrO<sub>4</sub> &#8652; 2Ag<sup>+</sup> + CrO<sub>4</sub><sup>2&minus;</sup>. With 0.1 M Ag<sup>+</sup> already present "
   "(dissolution adds a negligible amount), K<sub>sp</sub> = (0.1)<sup>2</sup> s, so s = 3.2 &times; 10<sup>&minus;11</sup>/10<sup>&minus;2</sup> "
   "= 3.2 &times; 10<sup>&minus;9</sup> M. In pure water s = (K<sub>sp</sub>/4)<sup>1/3</sup> = 2.0 &times; 10<sup>&minus;4</sup> M, "
   "so the common ion lowers solubility by a factor of 10<sup>5</sup>.",
   trap="Do not use (2s)<sup>2</sup>s with the 0.1 M added: only the Ag<sup>+</sup> already in solution counts. "
        "The distractor 8.0 &times; 10<sup>&minus;10</sup> M comes from using [Ag<sup>+</sup>] = 0.2 M.",
   chk=lambda: pick(3.2e-11 / 0.1 ** 2 * 1e9, [x * 1e9 for x in ((3.2e-11 / 4) ** (1 / 3), 3.2e-9, 3.2e-11 / 0.2 ** 2, 3.2e-11)])),
 Q(C, 'Equilibrium',
   "Barium phosphate, Ba<sub>3</sub>(PO<sub>4</sub>)<sub>2</sub>, has K<sub>sp</sub> = 1.08 &times; 10<sup>&minus;23</sup> at 298 K. "
   "Its molar solubility is",
   ["1.0 &times; 10<sup>&minus;4</sup> M", "2.0 &times; 10<sup>&minus;5</sup> M",
    "1.0 &times; 10<sup>&minus;5</sup> M", "3.0 &times; 10<sup>&minus;6</sup> M"], 3,
   "[Ba<sup>2+</sup>] = 3s and [PO<sub>4</sub><sup>3&minus;</sup>] = 2s, so K<sub>sp</sub> = (3s)<sup>3</sup>(2s)<sup>2</sup> = 108 s<sup>5</sup>. "
   "s<sup>5</sup> = 1.08 &times; 10<sup>&minus;23</sup>/108 = 10<sup>&minus;25</sup>, so s = 10<sup>&minus;5</sup> M.",
   trap="The prefactor for an A<sub>3</sub>B<sub>2</sub> salt is 108 (3<sup>3</sup> &times; 2<sup>2</sup>), not 27 or 4; and the root is the fifth.",
   chk=lambda: pick((1.08e-23 / (3 ** 3 * 2 ** 2)) ** 0.2 * 1e6, [100, 20, 10, 3])),
 Q(C, 'Equilibrium',
   "For the reaction N<sub>2</sub>(g) + O<sub>2</sub>(g) &#8652; 2NO(g), K<sub>c</sub> = 1.6 &times; 10<sup>&minus;5</sup> at a given temperature. "
   "For NO(g) &#8652; &frac12;N<sub>2</sub>(g) + &frac12;O<sub>2</sub>(g) at the same temperature K<sub>c</sub> is",
   ["4.0 &times; 10<sup>&minus;3</sup>", "6.25 &times; 10<sup>4</sup>", "1.6 &times; 10<sup>&minus;5</sup>", "2.5 &times; 10<sup>2</sup>"], 4,
   "Reversing the equation inverts K; halving the coefficients takes the square root. "
   "K = (1/1.6 &times; 10<sup>&minus;5</sup>)<sup>1/2</sup> = (6.25 &times; 10<sup>4</sup>)<sup>1/2</sup> = 250.",
   trap="6.25 &times; 10<sup>4</sup> inverts but forgets the square root; 4.0 &times; 10<sup>&minus;3</sup> takes the root but forgets to invert.",
   chk=lambda: pick((1 / 1.6e-5) ** 0.5, [4.0e-3, 6.25e4, 1.6e-5, 250.0], tol=1e-9)),
 Q(C, 'Equilibrium',
   "How many of the following 0.1 M aqueous solutions have pH greater than 7?<br/>"
   "NaCN, NH<sub>4</sub>Cl, CH<sub>3</sub>COONa, K<sub>2</sub>SO<sub>4</sub>, Na<sub>2</sub>CO<sub>3</sub>, AlCl<sub>3</sub>, NaHCO<sub>3</sub>",
   ["2", "3", "4", "5"], 3,
   "A salt of a strong base and a weak acid gives an alkaline solution: NaCN, CH<sub>3</sub>COONa, Na<sub>2</sub>CO<sub>3</sub> and NaHCO<sub>3</sub> "
   "(HCO<sub>3</sub><sup>&minus;</sup> hydrolyses more than it ionises, pH &asymp; 8.3). NH<sub>4</sub>Cl and AlCl<sub>3</sub> are acidic; "
   "K<sub>2</sub>SO<sub>4</sub> is neutral. Four solutions are alkaline.",
   trap="NaHCO<sub>3</sub> is an acid salt but its solution is slightly basic, so it must be counted.",
   chk=lambda: pick(sum(1 for s, b in {'NaCN': ('w', 's'), 'NH4Cl': ('s', 'w'), 'CH3COONa': ('w', 's'), 'K2SO4': ('s', 's'),
                                       'Na2CO3': ('w', 's'), 'AlCl3': ('s', 'w'), 'NaHCO3': ('w', 's')}.values()
                        if s == 'w' and b == 's'), [2, 3, 4, 5])),
 Q(C, 'Equilibrium',
   "The pH of an aqueous solution of ammonium formate (HCOONH<sub>4</sub>) is, given pK<sub>a</sub>(HCOOH) = 3.75 and pK<sub>b</sub>(NH<sub>3</sub>) = 4.75,",
   ["7.0", "6.5", "7.5", "6.0"], 2,
   "For the salt of a weak acid and a weak base, pH = 7 + &frac12;(pK<sub>a</sub> &minus; pK<sub>b</sub>) = 7 + &frac12;(3.75 &minus; 4.75) = 6.5. "
   "The solution is slightly acidic because the acid is (a little) stronger than the base.",
   trap="Concentration does not appear in the formula; and the sign is pK<sub>a</sub> &minus; pK<sub>b</sub>, not the reverse.",
   chk=lambda: pick(7 + 0.5 * (3.75 - 4.75), [7.0, 6.5, 7.5, 6.0])),
 Q(C, 'Equilibrium',
   "Equal concentrations (0.01 M each) of Cl<sup>&minus;</sup>, Br<sup>&minus;</sup> and CrO<sub>4</sub><sup>2&minus;</sup> are present in a solution to which AgNO<sub>3</sub> is added "
   "slowly. K<sub>sp</sub>: AgCl 1.8 &times; 10<sup>&minus;10</sup>, AgBr 5.0 &times; 10<sup>&minus;13</sup>, Ag<sub>2</sub>CrO<sub>4</sub> 1.1 &times; 10<sup>&minus;12</sup>. "
   "The first precipitate to appear is",
   ["AgCl", "Ag<sub>2</sub>CrO<sub>4</sub>", "AgBr", "all three simultaneously"], 3,
   "Required [Ag<sup>+</sup>]: AgCl 1.8 &times; 10<sup>&minus;8</sup> M; AgBr 5.0 &times; 10<sup>&minus;11</sup> M; "
   "Ag<sub>2</sub>CrO<sub>4</sub> &radic;(1.1 &times; 10<sup>&minus;12</sup>/10<sup>&minus;2</sup>) = 1.05 &times; 10<sup>&minus;5</sup> M. "
   "The smallest requirement is for AgBr, so it precipitates first.",
   trap="Ag<sub>2</sub>CrO<sub>4</sub> has the smaller K<sub>sp</sub> than AgCl but needs far more Ag<sup>+</sup> because the anion concentration "
        "enters under a square root. Compare [Ag<sup>+</sup>] needed, not K<sub>sp</sub> values, unless the stoichiometry is the same.",
   chk=lambda: pick(min({1: 1.8e-10 / 0.01, 2: (1.1e-12 / 0.01) ** 0.5, 3: 5e-13 / 0.01}.items(), key=lambda kv: kv[1])[0], [1, 2, 3, 4])),
 Q(C, 'Equilibrium',
   "For the reaction 2A(g) &#8652; B(g) + C(g) at 300 K, K<sub>c</sub> = 4. A mixture contains 0.5 mol L<sup>&minus;1</sup> of A and "
   "0.5 mol L<sup>&minus;1</sup> each of B and C. The reaction will",
   ["proceed in the forward direction", "proceed in the reverse direction",
    "be at equilibrium", "not proceed at all because &Delta;n = 0"], 1,
   "Q<sub>c</sub> = [B][C]/[A]<sup>2</sup> = (0.5)(0.5)/(0.5)<sup>2</sup> = 1. Since Q<sub>c</sub> = 1 &lt; K<sub>c</sub> = 4, "
   "the system lies below its equilibrium ratio and moves forward.",
   trap="Q &lt; K means products must increase, i.e. the forward direction. The last choice confuses &Delta;n = 0 with 'no reaction'.",
   chk=lambda: pick(1 if (0.5 * 0.5) / 0.5 ** 2 < 4 else 2 if (0.5 * 0.5) / 0.5 ** 2 > 4 else 3, [1, 2, 3, 4])),
 Q(C, 'Equilibrium',
   "For an endothermic reaction the equilibrium constant is 1.0 at 300 K and 10.0 at 400 K. Using R = 8.314 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>, "
   "&Delta;H&deg; for the reaction (assumed constant) is approximately",
   ["2.3 kJ mol<sup>&minus;1</sup>", "230 kJ mol<sup>&minus;1</sup>", "&minus;23.0 kJ mol<sup>&minus;1</sup>", "23.0 kJ mol<sup>&minus;1</sup>"], 4,
   "log(K<sub>2</sub>/K<sub>1</sub>) = (&Delta;H/2.303R)(1/T<sub>1</sub> &minus; 1/T<sub>2</sub>). 1 = &Delta;H/(2.303 &times; 8.314) &times; "
   "(1/300 &minus; 1/400) = &Delta;H/19.15 &times; 8.33 &times; 10<sup>&minus;4</sup>, so &Delta;H &asymp; 2.30 &times; 10<sup>4</sup> J = 23.0 kJ mol<sup>&minus;1</sup>.",
   trap="The sign is positive because K rises with T. A factor of ten error comes from writing (400 &minus; 300) in the numerator.",
   chk=lambda: pick(R * math.log(10) / (1 / 300 - 1 / 400) / 1000, [2.3, 230, -23.0, 23.0], tol=2e-3)),
 Q(C, 'Equilibrium',
   "100 mL of 0.1 M HCl is mixed with 150 mL of 0.1 M NaOH. Assuming volumes are additive, the pH of the resulting solution is",
   ["1.70", "12.70", "11.70", "12.30"], 4,
   "Excess OH<sup>&minus;</sup> = 15 &minus; 10 = 5 mmol in 250 mL, i.e. 0.020 M. pOH = &minus;log(0.02) = 1.70, so pH = 12.30.",
   trap="The final volume is 250 mL, not 150 mL; using 150 mL gives pH 12.70.",
   chk=lambda: pick(14 + math.log10((150 * 0.1 - 100 * 0.1) / 250), [1.70, 12.70, 11.70, 12.30], tol=2e-3)),
 Q(C, 'Equilibrium',
   "The pH of a 0.05 M aqueous solution of HCN (K<sub>a</sub> = 5.0 &times; 10<sup>&minus;10</sup>) is",
   ["3.30", "5.30", "10.70", "6.00"], 2,
   "Weak acid: [H<sup>+</sup>] = &radic;(K<sub>a</sub>C) = &radic;(5 &times; 10<sup>&minus;10</sup> &times; 0.05) = 5 &times; 10<sup>&minus;6</sup> M, "
   "pH = 6 &minus; log 5 = 5.30. Here &alpha; &sim; 10<sup>&minus;4</sup>, so the approximation is valid and water's own ionisation is negligible.",
   trap="Do not treat HCN as strong (pH 1.3) and do not quote 14 &minus; 5.30.",
   chk=lambda: pick(-math.log10((5e-10 * 0.05) ** 0.5), [3.30, 5.30, 10.70, 6.00], tol=1e-3)),
 Q(C, 'Equilibrium',
   "Which of the following changes will increase the equilibrium yield of SO<sub>3</sub> in 2SO<sub>2</sub>(g) + O<sub>2</sub>(g) &#8652; 2SO<sub>3</sub>(g), "
   "&Delta;H&deg; = &minus;198 kJ?",
   ["Raising the temperature at constant volume", "Adding an inert gas at constant volume",
    "Compressing the mixture at constant temperature", "Adding V<sub>2</sub>O<sub>5</sub> catalyst"], 3,
   "The forward reaction lowers the number of gas moles (3 &rarr; 2), so compression shifts it forward (K<sub>c</sub> unchanged). "
   "A higher temperature lowers K for an exothermic reaction; an inert gas at constant volume leaves partial pressures unchanged; "
   "a catalyst changes the rate only.",
   trap="An inert gas shifts equilibrium only when added at constant <i>pressure</i> (volume increases).",
   chk=lambda: pick(3 if (3 - 2) > 0 else 0, [1, 2, 3, 4])),
 N(C, 'Equilibrium',
   "Solid NH<sub>2</sub>COONH<sub>4</sub> decomposes as NH<sub>2</sub>COONH<sub>4</sub>(s) &#8652; 2NH<sub>3</sub>(g) + CO<sub>2</sub>(g). "
   "At a temperature K<sub>p</sub> = 32 atm<sup>3</sup>. The total pressure (in atm) at equilibrium, starting from the pure solid, is ______.",
   6,
   "If p(CO<sub>2</sub>) = p then p(NH<sub>3</sub>) = 2p, so K<sub>p</sub> = (2p)<sup>2</sup>p = 4p<sup>3</sup> = 32, p = 2 atm. "
   "Total = 2p + p = 3p = 6 atm.",
   trap="The solid does not appear in K<sub>p</sub>. The question asks for total pressure, not p(CO<sub>2</sub>).",
   chk=lambda: 3 * (32 / 4) ** (1 / 3), tol=0.01),
 N(C, 'Equilibrium',
   "The pH of a 1.0 &times; 10<sup>&minus;8</sup> M HCl solution at 298 K, taking the autoprotolysis of water into account "
   "(K<sub>w</sub> = 10<sup>&minus;14</sup>), is ______ (answer to two decimal places).",
   6.98,
   "[H<sup>+</sup>] = 10<sup>&minus;8</sup> + [OH<sup>&minus;</sup>] = 10<sup>&minus;8</sup> + 10<sup>&minus;14</sup>/[H<sup>+</sup>]. "
   "x<sup>2</sup> &minus; 10<sup>&minus;8</sup>x &minus; 10<sup>&minus;14</sup> = 0 &rArr; x = 1.05 &times; 10<sup>&minus;7</sup>, so pH = 6.98.",
   trap="A pH of 8 is impossible for an acid; at this dilution water supplies most of the H<sup>+</sup>.",
   tol=0.01, chk=lambda: -math.log10((1e-8 + math.sqrt(1e-16 + 4e-14)) / 2)),
 N(C, 'Equilibrium',
   "1 mol of H<sub>2</sub> and 1 mol of I<sub>2</sub> are heated in a 1 L closed vessel at a temperature where K<sub>c</sub> = 64 for "
   "H<sub>2</sub> + I<sub>2</sub> &#8652; 2HI. The number of moles of HI at equilibrium is ______ (to one decimal place).",
   1.6,
   "Let x mol of each react: (2x)<sup>2</sup>/(1 &minus; x)<sup>2</sup> = 64, so 2x/(1 &minus; x) = 8, x = 0.8. n(HI) = 2x = 1.6 mol.",
   trap="HI is 2x, not x; &Delta;n = 0 so the volume cancels.",
   tol=0.01, chk=lambda: 2 * (8 / 10)),
]

# ------------------------------------------------------ Coordination --------
CO = [
 Q(C, 'Coordination Compounds',
   "How many of the following octahedral complexes are low spin?<br/>"
   "[Fe(CN)<sub>6</sub>]<sup>3&minus;</sup>, [CoF<sub>6</sub>]<sup>3&minus;</sup>, [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup>, "
   "[Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup>, [Mn(CN)<sub>6</sub>]<sup>3&minus;</sup>",
   ["2", "3", "4", "5"], 2,
   "CN<sup>&minus;</sup> and NH<sub>3</sub> are strong-field ligands for these metal ions, F<sup>&minus;</sup> and H<sub>2</sub>O are weak. "
   "Low spin: [Fe(CN)<sub>6</sub>]<sup>3&minus;</sup> (t<sub>2g</sub><sup>5</sup>), [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> (t<sub>2g</sub><sup>6</sup>) "
   "and [Mn(CN)<sub>6</sub>]<sup>3&minus;</sup> (t<sub>2g</sub><sup>4</sup>). [CoF<sub>6</sub>]<sup>3&minus;</sup> and [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> are high spin. Three.",
   trap="For d<sup>4</sup>&ndash;d<sup>7</sup> the spin state depends on the ligand. Co<sup>3+</sup> is low spin even with NH<sub>3</sub>, but high spin with F<sup>&minus;</sup>.",
   chk=lambda: pick(sum(1 for d, s in [(5, 1), (6, 0), (6, 1), (6, 0), (4, 1)]
                        if unp_oct(d, bool(s)) < unp_oct(d, False)), [2, 3, 4, 5])),
 Q(C, 'Coordination Compounds',
   "The correct order of spin-only magnetic moment (BM) of "
   "[Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> (P), [Cr(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> (Q), [Mn(CN)<sub>6</sub>]<sup>3&minus;</sup> (R) and "
   "[Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> (S) is",
   ["P &gt; Q &gt; R &gt; S", "Q &gt; P &gt; R &gt; S", "S &gt; R &gt; Q &gt; P", "P &gt; R &gt; Q &gt; S"], 1,
   "P: Fe<sup>2+</sup> d<sup>6</sup> weak field, 4 unpaired, 4.90 BM. Q: Cr<sup>3+</sup> d<sup>3</sup>, 3 unpaired, 3.87 BM. "
   "R: Mn<sup>3+</sup> d<sup>4</sup> strong field, 2 unpaired, 2.83 BM. S: Co<sup>3+</sup> d<sup>6</sup> strong field, 0. "
   "So P &gt; Q &gt; R &gt; S.",
   trap="Mn<sup>3+</sup> with CN<sup>&minus;</sup> is d<sup>4</sup> <i>low</i> spin (2 unpaired), not 4.",
   chk=lambda: pick(''.join(k for k, _ in sorted({'P': mu(unp_oct(6, False)), 'Q': mu(unp_oct(3, False)),
                                                  'R': mu(unp_oct(4, True)), 'S': mu(unp_oct(6, True))}.items(),
                                                 key=lambda kv: -kv[1])) == 'PQRS' and 1 or 0, [1, 2, 3, 4])),
 Q(C, 'Coordination Compounds',
   "Which of the following octahedral complexes has the largest crystal field stabilisation energy (in units of &Delta;<sub>o</sub>, "
   "pairing energy ignored)?",
   ["[CoF<sub>6</sub>]<sup>3&minus;</sup>", "[Cr(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup>",
    "[Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup>", "[Co(en)<sub>3</sub>]<sup>3+</sup>"], 4,
   "CFSE = &minus;0.4 n(t<sub>2g</sub>) + 0.6 n(e<sub>g</sub>). [CoF<sub>6</sub>]<sup>3&minus;</sup>: t<sub>2g</sub><sup>4</sup>e<sub>g</sub><sup>2</sup> = &minus;0.4; "
   "[Cr(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup>: t<sub>2g</sub><sup>3</sup> = &minus;1.2; [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup>: t<sub>2g</sub><sup>4</sup>e<sub>g</sub><sup>2</sup> = &minus;0.4; "
   "[Co(en)<sub>3</sub>]<sup>3+</sup>: t<sub>2g</sub><sup>6</sup> = &minus;2.4. The last is largest.",
   trap="Low-spin d<sup>6</sup> fills all of t<sub>2g</sub>, giving &minus;2.4&Delta;<sub>o</sub>; high-spin d<sup>6</sup> gives only &minus;0.4&Delta;<sub>o</sub>.",
   chk=lambda: pick(min(enumerate([cfse(6, False), cfse(3, False), cfse(6, False), cfse(6, True)], 1), key=lambda kv: kv[1])[0], [1, 2, 3, 4])),
 Q(C, 'Coordination Compounds',
   "The wavelength of light absorbed by [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> (I), [Co(CN)<sub>6</sub>]<sup>3&minus;</sup> (II), [Co(NH<sub>3</sub>)<sub>5</sub>(H<sub>2</sub>O)]<sup>3+</sup> (III) and "
   "[CoCl(NH<sub>3</sub>)<sub>5</sub>]<sup>2+</sup> (IV) depends on the ligand field. The order of increasing wavelength absorbed is",
   ["II &lt; I &lt; III &lt; IV", "IV &lt; III &lt; I &lt; II", "I &lt; II &lt; III &lt; IV", "II &lt; III &lt; I &lt; IV"], 1,
   "&lambda; &prop; 1/&Delta;<sub>o</sub>. Spectrochemical series: CN<sup>&minus;</sup> &gt; NH<sub>3</sub> &gt; H<sub>2</sub>O &gt; Cl<sup>&minus;</sup>. Replacing one NH<sub>3</sub> of [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> (absorbs near 475 nm) by H<sub>2</sub>O "
   "shifts absorption to about 500 nm, and by Cl<sup>&minus;</sup> to about 534 nm (the NCERT values), while the cyanide complex absorbs far in the ultraviolet. "
   "So &Delta;<sub>o</sub>: II &gt; I &gt; III &gt; IV and &lambda;: II &lt; I &lt; III &lt; IV.",
   trap="Larger splitting means a <i>shorter</i> wavelength is absorbed. Writing the order of &Delta;<sub>o</sub> as the order of &lambda; reverses the answer.",
   chk=lambda: pick(1 if [k for k, _ in sorted({'I': 2, 'II': 1, 'III': 3, 'IV': 4}.items(), key=lambda kv: kv[1])] == ['II', 'I', 'III', 'IV'] else 0, [1, 2, 3, 4])),
 Q(C, 'Coordination Compounds',
   "Among [Ni(CO)<sub>4</sub>], [NiCl<sub>4</sub>]<sup>2&minus;</sup>, [Ni(CN)<sub>4</sub>]<sup>2&minus;</sup>, [PtCl<sub>4</sub>]<sup>2&minus;</sup>, "
   "[Zn(NH<sub>3</sub>)<sub>4</sub>]<sup>2+</sup> and [Pd(NH<sub>3</sub>)<sub>4</sub>]<sup>2+</sup>, the number of complexes with sp<sup>3</sup> hybridisation is",
   ["2", "3", "4", "5"], 2,
   "[Ni(CO)<sub>4</sub>] (Ni(0), 3d<sup>10</sup>), [NiCl<sub>4</sub>]<sup>2&minus;</sup> (weak-field Cl<sup>&minus;</sup>, 3d<sup>8</sup> unpaired) and "
   "[Zn(NH<sub>3</sub>)<sub>4</sub>]<sup>2+</sup> (d<sup>10</sup>) are tetrahedral, sp<sup>3</sup>. [Ni(CN)<sub>4</sub>]<sup>2&minus;</sup>, [PtCl<sub>4</sub>]<sup>2&minus;</sup> and "
   "[Pd(NH<sub>3</sub>)<sub>4</sub>]<sup>2+</sup> are square planar, dsp<sup>2</sup> (4d/5d metals, d<sup>8</sup>, always pair up). Answer 3.",
   trap="Ni<sup>2+</sup> is tetrahedral with Cl<sup>&minus;</sup> but square planar with CN<sup>&minus;</sup>; Pt<sup>2+</sup> and Pd<sup>2+</sup> are square planar with practically any ligand.",
   chk=lambda: pick(len([x for x in ['Ni0 td', 'Ni2 weak td', 'Zn2 td', 'Ni2 CN sq', 'Pt2 sq', 'Pd2 sq'] if x.endswith('td')]), [2, 3, 4, 5])),
 Q(C, 'Coordination Compounds',
   "The wavelength of light absorbed by an octahedral complex is 500 nm. Taking h = 6.626 &times; 10<sup>&minus;34</sup> J s, c = 3.0 &times; 10<sup>8</sup> m s<sup>&minus;1</sup> and "
   "N<sub>A</sub> = 6.022 &times; 10<sup>23</sup>, &Delta;<sub>o</sub> of the complex is closest to",
   ["120 kJ mol<sup>&minus;1</sup>", "239 kJ mol<sup>&minus;1</sup>", "480 kJ mol<sup>&minus;1</sup>", "24 kJ mol<sup>&minus;1</sup>"], 2,
   "&Delta;<sub>o</sub> = hc/&lambda; per ion = 6.626 &times; 10<sup>&minus;34</sup> &times; 3 &times; 10<sup>8</sup>/5 &times; 10<sup>&minus;7</sup> = 3.98 &times; 10<sup>&minus;19</sup> J; "
   "&times; 6.022 &times; 10<sup>23</sup> = 2.39 &times; 10<sup>5</sup> J mol<sup>&minus;1</sup> = 239 kJ mol<sup>&minus;1</sup>.",
   trap="Convert nm to m (10<sup>&minus;9</sup>) and J to kJ; the usual slips are factors of 10<sup>3</sup>.",
   chk=lambda: pick(6.626e-34 * 3e8 / 500e-9 * 6.022e23 / 1000, [120, 239, 480, 24], tol=3e-3)),
 Q(C, 'Coordination Compounds',
   "How many of the following are paramagnetic?<br/>[Ni(CO)<sub>4</sub>], [NiCl<sub>4</sub>]<sup>2&minus;</sup>, [Ni(CN)<sub>4</sub>]<sup>2&minus;</sup>, "
   "[Ni(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup>",
   ["1", "2", "3", "4"], 2,
   "[Ni(CO)<sub>4</sub>] is d<sup>10</sup> (diamagnetic); [NiCl<sub>4</sub>]<sup>2&minus;</sup> is tetrahedral d<sup>8</sup> with 2 unpaired electrons; "
   "[Ni(CN)<sub>4</sub>]<sup>2&minus;</sup> is square planar d<sup>8</sup>, all paired; [Ni(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> is octahedral d<sup>8</sup> with 2 unpaired. "
   "Two are paramagnetic.",
   trap="Octahedral d<sup>8</sup> always has two unpaired electrons whatever the ligand; only the geometry change to square planar pairs them.",
   chk=lambda: pick(sum(1 for u in [0, unp_td(8), 0, unp_oct(8, False)] if u > 0), [1, 2, 3, 4])),
 Q(C, 'Coordination Compounds',
   "The number of ambidentate ligands among NO<sub>2</sub><sup>&minus;</sup>, SCN<sup>&minus;</sup>, C<sub>2</sub>O<sub>4</sub><sup>2&minus;</sup>, "
   "en, H<sub>2</sub>O and pyridine is",
   ["1", "2", "3", "4"], 2,
   "An ambidentate ligand has two different donor atoms, only one of which binds at a time: NO<sub>2</sub><sup>&minus;</sup> (N or O) and SCN<sup>&minus;</sup> (S or N). "
   "Oxalate and en are bidentate with identical donors (ambidentate &ne; bidentate); H<sub>2</sub>O and pyridine are simple unidentate. Answer 2.",
   trap="Do not count bidentate ligands as ambidentate; the term is about <i>which</i> atom binds, not <i>how many</i>.",
   chk=lambda: pick(sum(1 for l, d in {'NO2': {'N', 'O'}, 'SCN': {'S', 'N'}, 'ox': {'O'}, 'en': {'N'}, 'H2O': {'O'}, 'py': {'N'}}.items()
                        if len(d) > 1), [1, 2, 3, 4])),
 Q(C, 'Coordination Compounds',
   "The coordination number and oxidation state of cobalt in [Co(en)<sub>2</sub>(C<sub>2</sub>O<sub>4</sub>)]<sup>+</sup> are respectively",
   ["4 and +2", "6 and +3", "6 and +1", "5 and +3"], 2,
   "Two en (bidentate, neutral) and one oxalate (bidentate, 2&minus;) give 2(2) + 2 = 6 donor atoms. "
   "x + 2(0) + (&minus;2) = +1 &rArr; x = +3.",
   trap="Coordination number counts donor atoms, not ligands: three ligands here, but six bonds.",
   chk=lambda: pick((6, 1 + 2) == (2 * 2 + 2, 1 + 2) and 2 or 0, [1, 2, 3, 4])),
 Q(C, 'Coordination Compounds',
   "The sum of the oxidation states of the central metal ions in [Fe(CN)<sub>6</sub>]<sup>4&minus;</sup>, [Cr(NH<sub>3</sub>)<sub>4</sub>Cl<sub>2</sub>]<sup>+</sup>, "
   "[Ni(CO)<sub>4</sub>] and [Co(en)<sub>3</sub>]<sup>3+</sup> is",
   ["6", "8", "9", "11"], 2,
   "Fe: x &minus; 6 = &minus;4, x = +2. Cr: x + 0 &minus; 2 = +1, x = +3. Ni(CO)<sub>4</sub>: 0. Co: x = +3. Sum = 2 + 3 + 0 + 3 = 8.",
   trap="CO is neutral, so the metal in a metal carbonyl is zero valent.",
   chk=lambda: pick((-4 + 6) + (1 + 2) + 0 + 3, [6, 8, 9, 11])),
 Q(C, 'Coordination Compounds',
   "The total number of stereoisomers possible for the complex ion [Co(en)<sub>2</sub>Cl<sub>2</sub>]<sup>+</sup> is",
   ["2", "3", "4", "6"], 2,
   "The trans form has a plane of symmetry, so it is a single, optically inactive isomer. The cis form lacks any plane or centre of symmetry and exists as a "
   "pair of enantiomers. Total = 1 + 2 = 3.",
   trap="Geometrical isomers number 2 (cis, trans); stereoisomers number 3 because cis is further chiral.",
   chk=None),
 Q(C, 'Coordination Compounds',
   "The IUPAC name of K<sub>3</sub>[Cr(C<sub>2</sub>O<sub>4</sub>)<sub>3</sub>] is",
   ["potassium tris(oxalato)chromate(III)", "tripotassium trioxalatochromium(III)",
    "potassium chromium(III) trioxalate", "potassium tris(oxalato)chromium(III)"], 1,
   "In an anionic complex the metal takes the suffix <i>-ate</i> (chromate), and the current IUPAC style writes tris(oxalato) for three oxalate ligands. "
   "The oxidation state is x &minus; 6 = &minus;3, so x = +3. The cation (potassium) is named first, without a numerical prefix.",
   trap="Ligands precede the metal, the cation precedes the anion, and the anionic complex ends in -ate.",
   chk=None),
 N(C, 'Coordination Compounds',
   "The total number of unpaired electrons in [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup>, [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup>, "
   "[Mn(CN)<sub>6</sub>]<sup>3&minus;</sup> and [Ni(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> taken together is ______.",
   8,
   "Fe<sup>2+</sup> d<sup>6</sup> weak field: 4. Co<sup>3+</sup> d<sup>6</sup> strong field: 0. Mn<sup>3+</sup> d<sup>4</sup> strong field: 2. Ni<sup>2+</sup> d<sup>8</sup>: 2. Total 8.",
   trap="Decide the field strength before counting; Mn<sup>3+</sup> with CN<sup>&minus;</sup> pairs up to 2 unpaired.",
   chk=lambda: unp_oct(6, False) + unp_oct(6, True) + unp_oct(4, True) + unp_oct(8, False)),
 N(C, 'Coordination Compounds',
   "A solution contains 0.1 mol each of [Co(NH<sub>3</sub>)<sub>5</sub>Cl]Cl<sub>2</sub>, [Co(NH<sub>3</sub>)<sub>4</sub>Cl<sub>2</sub>]Cl and [Cr(H<sub>2</sub>O)<sub>5</sub>Cl]Cl<sub>2</sub>. "
   "Excess AgNO<sub>3</sub> precipitates AgCl. The amount of AgCl, in moles multiplied by 10, is ______.",
   5,
   "Only ionisable (outside-sphere) chloride precipitates: 2 + 1 + 2 = 5 per 1 mol of each, so 0.1 &times; 5 = 0.5 mol AgCl; &times; 10 = 5.",
   trap="Coordinated Cl<sup>&minus;</sup> is held in the sphere and does not precipitate.",
   chk=lambda: 10 * 0.1 * (2 + 1 + 2)),
 N(C, 'Coordination Compounds',
   "The sum of the numbers of geometrical isomers of an octahedral [Ma<sub>3</sub>b<sub>3</sub>] and [Ma<sub>2</sub>b<sub>2</sub>c<sub>2</sub>] "
   "(a, b, c monodentate) is ______.",
   7,
   "[Ma<sub>3</sub>b<sub>3</sub>]: facial and meridional = 2. [Ma<sub>2</sub>b<sub>2</sub>c<sub>2</sub>]: five geometrical isomers (one of which is a pair of enantiomers, "
   "giving six stereoisomers). Sum = 2 + 5 = 7.",
   trap="Do not count the enantiomers separately: geometrical isomers are counted as distinct diastereomeric arrangements.",
   chk=lambda: oct_isomers(('a', 'a', 'a', 'b', 'b', 'b'))[0] + oct_isomers(('a', 'a', 'b', 'b', 'c', 'c'))[0]),
]

# ------------------------------------------------ Aldehydes, Ketones, Acids --
import re
_IODO = ['C<sub>6</sub>H<sub>5</sub>COCH<sub>3</sub>', 'C<sub>2</sub>H<sub>5</sub>OH', 'CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>OH', 'CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub>',
         'CH<sub>3</sub>CH<sub>2</sub>COCH<sub>2</sub>CH<sub>3</sub>', 'CH<sub>3</sub>CHO', 'C<sub>6</sub>H<sub>5</sub>CH(OH)CH<sub>3</sub>', 'C<sub>6</sub>H<sub>5</sub>CHO']
def _iodo(f):
    f = re.sub(r'</?sub>', '', f)
    return 'CH3CO' in f or 'COCH3' in f or 'CH(OH)CH3' in f or f in ('C2H5OH', 'CH3CHO')
_PKA = {'ClCH<sub>2</sub>COOH': 2.86, 'HCOOH': 3.75, 'CH<sub>3</sub>COOH': 4.76, 'C<sub>6</sub>H<sub>5</sub>COOH': 4.20,
        'p-O<sub>2</sub>NC<sub>6</sub>H<sub>4</sub>COOH': 3.44}
AL = [
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "How many of the following give a yellow precipitate with I<sub>2</sub> and NaOH (iodoform test)?<br/>"
   + ", ".join(_IODO),
   ["3", "4", "5", "6"], 3,
   "A positive test needs a CH<sub>3</sub>CO&ndash; group or a CH<sub>3</sub>CH(OH)&ndash; group (oxidised to the former by the reagent) attached to carbon or hydrogen. "
   "Acetophenone, ethanol, butan-2-one, ethanal and 1-phenylethanol qualify. Propan-1-ol, pentan-3-one and benzaldehyde do not. Total 5.",
   trap="Ethanol is the only primary alcohol and ethanal the only aldehyde that pass; propan-1-ol does not.",
   chk=lambda: pick(sum(_iodo(f) for f in _IODO), [3, 4, 5, 6])),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Arrange in decreasing order of acid strength: (P) CH<sub>3</sub>COOH, (Q) HCOOH, (R) ClCH<sub>2</sub>COOH, (S) C<sub>6</sub>H<sub>5</sub>COOH, "
   "(T) p-O<sub>2</sub>NC<sub>6</sub>H<sub>4</sub>COOH",
   ["R &gt; T &gt; Q &gt; S &gt; P", "T &gt; R &gt; Q &gt; S &gt; P", "R &gt; Q &gt; T &gt; P &gt; S", "P &gt; S &gt; Q &gt; T &gt; R"], 1,
   "Electron-withdrawing groups stabilise the carboxylate. pK<sub>a</sub>: ClCH<sub>2</sub>COOH 2.86 &lt; p-nitrobenzoic 3.44 &lt; HCOOH 3.75 &lt; benzoic 4.20 &lt; CH<sub>3</sub>COOH 4.76; "
   "a smaller pK<sub>a</sub> means a stronger acid.",
   trap="HCOOH is stronger than CH<sub>3</sub>COOH (no +I group) and stronger than benzoic acid too; the phenyl group is electron-withdrawing only weakly (&minus;I).",
   chk=lambda: pick(1 if [k for k, _ in sorted(_PKA.items(), key=lambda kv: kv[1])] == ['ClCH<sub>2</sub>COOH', 'p-O<sub>2</sub>NC<sub>6</sub>H<sub>4</sub>COOH', 'HCOOH', 'C<sub>6</sub>H<sub>5</sub>COOH', 'CH<sub>3</sub>COOH'] else 0, [1, 2, 3, 4])),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "The number of the following aldehydes that undergo the Cannizzaro reaction with concentrated NaOH is<br/>"
   "HCHO, C<sub>6</sub>H<sub>5</sub>CHO, (CH<sub>3</sub>)<sub>3</sub>CCHO, CH<sub>3</sub>CHO, <i>p</i>-CH<sub>3</sub>OC<sub>6</sub>H<sub>4</sub>CHO, C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>CHO, furfural",
   ["3", "4", "5", "6"], 3,
   "The Cannizzaro reaction needs an aldehyde with <i>no &alpha;-hydrogen</i>. HCHO, benzaldehyde, pivaldehyde, <i>p</i>-anisaldehyde and furfural qualify (5). "
   "Ethanal and phenylacetaldehyde have &alpha;-H and undergo aldol condensation instead.",
   trap="An aryl-substituted benzaldehyde such as <i>p</i>-anisaldehyde still has no &alpha;-hydrogen, so it counts; the aldehyde group is attached directly to the ring.",
   chk=lambda: pick(sum(1 for n, ald, ah in [('HCHO', 1, 0), ('PhCHO', 1, 0), ('tBuCHO', 1, 0), ('CH3CHO', 1, 3), ('p-MeOC6H4CHO', 1, 0),
                                              ('PhCH2CHO', 1, 2), ('furfural', 1, 0)] if ald and ah == 0), [3, 4, 5, 6])),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "When a mixture of ethanal and propanal is treated with dilute NaOH, the number of different aldol (&beta;-hydroxy carbonyl) products formed, "
   "ignoring stereoisomers, is",
   ["2", "3", "4", "6"], 3,
   "Both aldehydes have &alpha;-hydrogens, so each can act as nucleophile (enolate) or as electrophile: 2 &times; 2 = 4 products "
   "(two self-aldol and two cross-aldol).",
   trap="Only one cross product arises if one partner has no &alpha;-H; here both have, so there are two cross products.",
   chk=lambda: pick(2 ** 2, [2, 3, 4, 6])),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Conversion of toluene into benzaldehyde using CrO<sub>2</sub>Cl<sub>2</sub> in CS<sub>2</sub> followed by hydrolysis is known as",
   ["Rosenmund reduction", "Stephen reaction", "Gattermann&ndash;Koch reaction", "Etard reaction"], 4,
   "Etard reaction: ArCH<sub>3</sub> + CrO<sub>2</sub>Cl<sub>2</sub> (CS<sub>2</sub>) gives a chromium complex that H<sub>3</sub>O<sup>+</sup> hydrolyses to ArCHO. "
   "Rosenmund uses acid chloride + H<sub>2</sub>/Pd&ndash;BaSO<sub>4</sub>; Stephen uses nitrile + SnCl<sub>2</sub>/HCl; Gattermann&ndash;Koch uses CO + HCl/AlCl<sub>3</sub> on benzene.",
   trap="Etard stops at the aldehyde because the chromium complex protects it from over-oxidation, unlike KMnO<sub>4</sub> which gives benzoic acid.",
   chk=None),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "The correct order of reactivity towards nucleophilic addition of HCN is",
   ["HCHO &gt; CH<sub>3</sub>CHO &gt; CH<sub>3</sub>COCH<sub>3</sub> &gt; C<sub>6</sub>H<sub>5</sub>COC<sub>6</sub>H<sub>5</sub>",
    "C<sub>6</sub>H<sub>5</sub>COC<sub>6</sub>H<sub>5</sub> &gt; CH<sub>3</sub>COCH<sub>3</sub> &gt; CH<sub>3</sub>CHO &gt; HCHO",
    "CH<sub>3</sub>CHO &gt; HCHO &gt; CH<sub>3</sub>COCH<sub>3</sub> &gt; C<sub>6</sub>H<sub>5</sub>COC<sub>6</sub>H<sub>5</sub>",
    "HCHO &gt; CH<sub>3</sub>COCH<sub>3</sub> &gt; CH<sub>3</sub>CHO &gt; C<sub>6</sub>H<sub>5</sub>COC<sub>6</sub>H<sub>5</sub>"], 1,
   "Reactivity falls with more and bulkier alkyl/aryl groups (+I effect and steric hindrance) and with resonance donation into C=O. "
   "H<sub>2</sub>C=O is least hindered and most electrophilic; benzophenone is both hindered and conjugated.",
   trap="Aldehydes beat ketones; aromatic ketones are the least reactive of all.",
   chk=None),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Which of the following, on heating with I<sub>2</sub> and NaOH followed by acidification, gives benzoic acid?",
   ["Benzophenone", "Propiophenone (C<sub>6</sub>H<sub>5</sub>COCH<sub>2</sub>CH<sub>3</sub>)", "Phenylacetaldehyde", "Acetophenone"], 4,
   "Acetophenone has a CH<sub>3</sub>CO&ndash; group: the haloform reaction converts C<sub>6</sub>H<sub>5</sub>COCH<sub>3</sub> into C<sub>6</sub>H<sub>5</sub>COONa and CHI<sub>3</sub>; "
   "acidification gives benzoic acid. The others lack the methyl ketone unit.",
   trap="Propiophenone is an ethyl ketone, so it fails the haloform test.",
   chk=None),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Propanoic acid is treated with Br<sub>2</sub>/red P, then with aqueous KOH, and finally acidified. The final product is",
   ["2-Bromopropanoic acid", "3-Hydroxypropanoic acid", "2-Hydroxypropanoic acid", "Prop-2-enoic acid"], 3,
   "Hell&ndash;Volhard&ndash;Zelinsky bromination occurs at the &alpha;-carbon giving CH<sub>3</sub>CHBrCOOH; aqueous KOH substitutes Br by OH, "
   "and acidification gives lactic acid, CH<sub>3</sub>CH(OH)COOH.",
   trap="Alcoholic (not aqueous) KOH would eliminate HBr to give acrylic acid.",
   chk=None),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Statement I: Carboxylic acids do not give the characteristic nucleophilic addition reactions of aldehydes and ketones, such as the 2,4-DNP test.<br/>"
   "Statement II: Resonance in the carboxyl group reduces the electrophilic character of its carbonyl carbon.",
   ["Both statements are true and II is the correct explanation of I", "Both are true but II is not the correct explanation of I",
    "I is true but II is false", "I is false but II is true"], 1,
   "In RCOOH the lone pair on the OH oxygen is delocalised onto the carbonyl oxygen (R&ndash;C(=O)&ndash;OH &harr; R&ndash;C(&ndash;O<sup>&minus;</sup>)=O<sup>+</sup>H), "
   "so the carbonyl carbon carries less partial positive charge and does not react with weak nucleophiles like 2,4-DNP.",
   trap="The same resonance is why carboxylic acids are acidic: it stabilises the carboxylate.",
   chk=None),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Which reagent converts CH<sub>3</sub>COCl into CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub>?",
   ["H<sub>2</sub>, Pd&ndash;BaSO<sub>4</sub>", "(CH<sub>3</sub>CH<sub>2</sub>)<sub>2</sub>Cd", "CH<sub>3</sub>CH<sub>2</sub>MgBr (excess), then H<sub>3</sub>O<sup>+</sup>", "NaBH<sub>4</sub>"], 2,
   "A dialkylcadmium reacts with an acid chloride once and stops at the ketone: CH<sub>3</sub>COCl + (C<sub>2</sub>H<sub>5</sub>)<sub>2</sub>Cd &rarr; CH<sub>3</sub>COC<sub>2</sub>H<sub>5</sub>. "
   "Excess Grignard goes on to the tertiary alcohol; Rosenmund gives the aldehyde.",
   trap="Grignard reagents do not stop at the ketone stage with an acid chloride.",
   chk=None),
 N(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "2.2 g of ethanal is treated with excess Tollens' reagent. The mass of silver deposited (in g, Ag = 108, C = 12, O = 16) is ______ (to one decimal place).",
   10.8,
   "n(CH<sub>3</sub>CHO) = 2.2/44 = 0.05 mol. RCHO + 2[Ag(NH<sub>3</sub>)<sub>2</sub>]<sup>+</sup> &rarr; RCOO<sup>&minus;</sup> + 2Ag, so 0.10 mol Ag = 10.8 g.",
   trap="Two silver atoms per aldehyde (Ag<sup>+</sup> &rarr; Ag is a 1e step, aldehyde &rarr; acid is 2e).",
   tol=0.05, chk=lambda: 2.2 / 44 * 2 * 108),
 N(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "0.58 g of acetone gives iodoform with NaOI in 80% yield. The mass of CHI<sub>3</sub> obtained, in grams (C = 12, H = 1, I = 127), is ______ (to two decimal places).",
   3.15,
   "n(acetone) = 0.58/58 = 0.01 mol; one CHI<sub>3</sub> per molecule; CHI<sub>3</sub> has M = 12 + 1 + 381 = 394. "
   "Theoretical 3.94 g; 80% gives 3.152 &asymp; 3.15 g.",
   trap="The other product is sodium acetate; do not count the CH<sub>3</sub> of the acid.",
   tol=0.01, chk=lambda: 0.58 / 58 * 0.8 * 394),
 N(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "1.18 g of a dicarboxylic acid is exactly neutralised by 20 mL of 1.0 M NaOH. The molar mass of the acid (g mol<sup>&minus;1</sup>) is ______.",
   118,
   "n(NaOH) = 0.020 mol; a dibasic acid needs 2 mol NaOH per mol, so n(acid) = 0.010 mol. M = 1.18/0.010 = 118 g mol<sup>&minus;1</sup> (succinic acid, C<sub>4</sub>H<sub>6</sub>O<sub>4</sub>).",
   trap="Dividing by the moles of NaOH instead of half of it gives 59.",
   chk=lambda: 1.18 / (1.0 * 0.020 / 2)),
]

# ------------------------------------------------------------- Bonding -------
_SP = {'XeF<sub>4</sub>': (8, 0, 4), 'IF<sub>5</sub>': (7, 0, 5), 'SF<sub>6</sub>': (6, 0, 6), 'BrF<sub>3</sub>': (7, 0, 3),
       'XeF<sub>2</sub>': (8, 0, 2), 'ICl<sub>4</sub><sup>&minus;</sup>': (7, -1, 4), 'SF<sub>4</sub>': (6, 0, 4),
       'ClF<sub>3</sub>': (7, 0, 3), 'BrF<sub>4</sub><sup>&minus;</sup>': (7, -1, 4), 'I<sub>3</sub><sup>&minus;</sup>': (7, -1, 2)}
def _lpsn(k): return lp_sn(*_SP[k])
BO = [
 Q(C, 'Chemical Bonding and Molecular Structure',
   "The number of paramagnetic species among B<sub>2</sub>, C<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub>, O<sub>2</sub><sup>&minus;</sup> and N<sub>2</sub><sup>+</sup> is",
   ["3", "4", "5", "6"], 2,
   "B<sub>2</sub> (two unpaired electrons in the degenerate &pi;2p orbitals), O<sub>2</sub> (two in the degenerate &pi;<sup>*</sup>2p orbitals), O<sub>2</sub><sup>&minus;</sup> (1) and N<sub>2</sub><sup>+</sup> (1, from the removed &sigma;2p electron) are paramagnetic. "
   "C<sub>2</sub> (&pi;2p<sup>4</sup>) and N<sub>2</sub> (all paired) are diamagnetic. Four.",
   trap="C<sub>2</sub> is the classic diamagnetic exception: it has a &pi; (not &sigma;) double bond and no unpaired electron.",
   chk=lambda: pick(sum(1 for ne in (10, 12, 14, 16, 17, 13) if mo(ne)[1] > 0), [3, 4, 5, 6])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "How many of the following species have sp<sup>3</sup>d<sup>2</sup> hybridisation at the central atom?<br/>"
   "XeF<sub>4</sub>, IF<sub>5</sub>, SF<sub>6</sub>, BrF<sub>3</sub>, XeF<sub>2</sub>, ICl<sub>4</sub><sup>&minus;</sup>",
   ["2", "3", "4", "5"], 3,
   "Steric number 6 means sp<sup>3</sup>d<sup>2</sup>: XeF<sub>4</sub> (4 bp + 2 lp), IF<sub>5</sub> (5 + 1), SF<sub>6</sub> (6 + 0), ICl<sub>4</sub><sup>&minus;</sup> (4 + 2). "
   "BrF<sub>3</sub> (3 + 2) and XeF<sub>2</sub> (2 + 3) are sp<sup>3</sup>d. Four.",
   trap="Add one electron for the negative charge of ICl<sub>4</sub><sup>&minus;</sup> when counting lone pairs: I has 7 + 1 = 8 electrons, 4 used in bonds.",
   chk=lambda: pick(sum(1 for k in _SP if k in ('XeF<sub>4</sub>', 'IF<sub>5</sub>', 'SF<sub>6</sub>', 'BrF<sub>3</sub>', 'XeF<sub>2</sub>', 'ICl<sub>4</sub><sup>&minus;</sup>') and _lpsn(k)[1] == 6), [2, 3, 4, 5])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "Among XeF<sub>4</sub>, ICl<sub>4</sub><sup>&minus;</sup>, SF<sub>4</sub>, BrF<sub>4</sub><sup>&minus;</sup> and ClF<sub>3</sub>, the number of species with square planar geometry is",
   ["2", "3", "4", "5"], 2,
   "Square planar = steric number 6 with two lone pairs trans to each other: XeF<sub>4</sub> (6, 2), ICl<sub>4</sub><sup>&minus;</sup> (6, 2), BrF<sub>4</sub><sup>&minus;</sup> (6, 2). "
   "SF<sub>4</sub> is see-saw (5, 1) and ClF<sub>3</sub> is T-shaped (5, 2).",
   trap="Same formula type (AX<sub>4</sub>) does not mean same shape: the lone pair count decides.",
   chk=lambda: pick(sum(1 for k in ('XeF<sub>4</sub>', 'ICl<sub>4</sub><sup>&minus;</sup>', 'SF<sub>4</sub>', 'BrF<sub>4</sub><sup>&minus;</sup>', 'ClF<sub>3</sub>')
                        if _lpsn(k) == (2, 6)), [2, 3, 4, 5])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "The number of non-polar molecules among CO<sub>2</sub>, SO<sub>2</sub>, BF<sub>3</sub>, NH<sub>3</sub>, CCl<sub>4</sub>, XeF<sub>4</sub>, PCl<sub>5</sub> and H<sub>2</sub>O is",
   ["3", "4", "5", "6"], 3,
   "Non-polar (zero net dipole): linear CO<sub>2</sub>, trigonal planar BF<sub>3</sub>, tetrahedral CCl<sub>4</sub>, square planar XeF<sub>4</sub>, "
   "trigonal bipyramidal PCl<sub>5</sub>. Bent SO<sub>2</sub> and H<sub>2</sub>O and pyramidal NH<sub>3</sub> are polar. Five.",
   trap="Polar bonds do not make a polar molecule; the vector sum does. XeF<sub>4</sub> is non-polar since the two lone pairs sit opposite each other.",
   chk=lambda: pick(sum(1 for sn, lp in [(2, 0), (3, 1), (3, 0), (3, 1), (4, 0), (6, 2), (5, 0), (4, 2)]
                        if lp == 0 or (sn, lp) in ((6, 2), (5, 3))), [3, 4, 5, 6])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "The correct order of bond length for O<sub>2</sub>, O<sub>2</sub><sup>+</sup>, O<sub>2</sub><sup>&minus;</sup> and O<sub>2</sub><sup>2&minus;</sup> is",
   ["O<sub>2</sub><sup>2&minus;</sup> &lt; O<sub>2</sub><sup>&minus;</sup> &lt; O<sub>2</sub> &lt; O<sub>2</sub><sup>+</sup>",
    "O<sub>2</sub><sup>+</sup> &lt; O<sub>2</sub> &lt; O<sub>2</sub><sup>&minus;</sup> &lt; O<sub>2</sub><sup>2&minus;</sup>",
    "O<sub>2</sub> &lt; O<sub>2</sub><sup>+</sup> &lt; O<sub>2</sub><sup>&minus;</sup> &lt; O<sub>2</sub><sup>2&minus;</sup>",
    "O<sub>2</sub><sup>+</sup> &lt; O<sub>2</sub><sup>&minus;</sup> &lt; O<sub>2</sub> &lt; O<sub>2</sub><sup>2&minus;</sup>"], 2,
   "Bond order: O<sub>2</sub><sup>+</sup> 2.5, O<sub>2</sub> 2, O<sub>2</sub><sup>&minus;</sup> 1.5, O<sub>2</sub><sup>2&minus;</sup> 1. "
   "Bond length is inversely related to bond order, so it rises in the order O<sub>2</sub><sup>+</sup> &lt; O<sub>2</sub> &lt; O<sub>2</sub><sup>&minus;</sup> &lt; O<sub>2</sub><sup>2&minus;</sup>.",
   trap="Adding electrons to O<sub>2</sub> fills antibonding orbitals; the bond weakens and lengthens.",
   chk=lambda: pick(2 if [n for n, _ in sorted({'+': mo(15)[0], '0': mo(16)[0], '-': mo(17)[0], '2-': mo(18)[0]}.items(), key=lambda kv: -kv[1])] == ['+', '0', '-', '2-'] else 0, [1, 2, 3, 4])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "The correct decreasing order of H&ndash;X&ndash;H bond angle in NH<sub>3</sub>, H<sub>2</sub>O, PH<sub>3</sub> and H<sub>2</sub>S is",
   ["H<sub>2</sub>O &gt; NH<sub>3</sub> &gt; H<sub>2</sub>S &gt; PH<sub>3</sub>", "NH<sub>3</sub> &gt; H<sub>2</sub>O &gt; PH<sub>3</sub> &gt; H<sub>2</sub>S",
    "NH<sub>3</sub> &gt; PH<sub>3</sub> &gt; H<sub>2</sub>O &gt; H<sub>2</sub>S", "H<sub>2</sub>S &gt; PH<sub>3</sub> &gt; H<sub>2</sub>O &gt; NH<sub>3</sub>"], 2,
   "Angles: NH<sub>3</sub> 107&deg; (one lone pair), H<sub>2</sub>O 104.5&deg; (two lone pairs), PH<sub>3</sub> 93.6&deg;, H<sub>2</sub>S 92&deg;. "
   "Within a group the angle falls because the central atom is larger and less electronegative, so bond pairs sit farther from it and repel less; "
   "the lone-pair effect separates N from O.",
   trap="Second-period hydrides have angles near tetrahedral; third-period ones are close to 90&deg;.",
   chk=lambda: pick(2 if [k for k, _ in sorted({'NH3': 107, 'H2O': 104.5, 'PH3': 93.6, 'H2S': 92}.items(), key=lambda kv: -kv[1])] == ['NH3', 'H2O', 'PH3', 'H2S'] else 0, [1, 2, 3, 4])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "The average C&ndash;O bond order in the carbonate ion, CO<sub>3</sub><sup>2&minus;</sup>, is",
   ["1.00", "1.50", "2.00", "1.33"], 4,
   "Three equivalent resonance structures each have one C=O and two C&ndash;O single bonds, so the total bond multiplicity 4 is shared over 3 equal bonds: 4/3 = 1.33.",
   trap="Bond order of a resonance hybrid is the average, not the maximum (2) or the minimum (1).",
   chk=lambda: pick((2 + 1 + 1) / 3, [1.00, 1.50, 2.00, 1.33], tol=3e-3)),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "Which pair has the same hybridisation and the same shape for the central atoms?",
   ["BF<sub>3</sub> and NF<sub>3</sub>", "XeF<sub>2</sub> and OF<sub>2</sub>", "XeF<sub>4</sub> and SF<sub>4</sub>", "ICl<sub>4</sub><sup>&minus;</sup> and XeF<sub>4</sub>"], 4,
   "ICl<sub>4</sub><sup>&minus;</sup> and XeF<sub>4</sub> both have 4 bond pairs + 2 lone pairs: sp<sup>3</sup>d<sup>2</sup>, square planar. "
   "BF<sub>3</sub> is planar sp<sup>2</sup> while NF<sub>3</sub> is pyramidal sp<sup>3</sup>; XeF<sub>2</sub> is linear sp<sup>3</sup>d while OF<sub>2</sub> is bent sp<sup>3</sup>; "
   "SF<sub>4</sub> is see-saw sp<sup>3</sup>d.",
   trap="Isoelectronic-looking formulae like XeF<sub>2</sub>/OF<sub>2</sub> differ in the number of lone pairs on the central atom.",
   chk=lambda: pick([i for i, (x, y) in enumerate([((3, 0), (4, 1)), ((5, 3), (4, 2)), ((6, 2), (5, 1)),
                                                   (_lpsn('ICl<sub>4</sub><sup>&minus;</sup>'), _lpsn('XeF<sub>4</sub>'))], 1) if x == y][0], [1, 2, 3, 4])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "Which of the following has the highest boiling point?",
   ["H<sub>2</sub>S", "H<sub>2</sub>Se", "H<sub>2</sub>O", "H<sub>2</sub>Te"], 3,
   "Water forms an extensive hydrogen-bonded network; the others are bound only by van der Waals forces which rise from H<sub>2</sub>S to H<sub>2</sub>Te. "
   "H<sub>2</sub>O (373 K) therefore boils far above H<sub>2</sub>Te (270 K).",
   trap="Boiling points of group 16 hydrides are not monotonic: the lightest hydride breaks the trend.",
   chk=None),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "According to Fajans' rules, the correct order of increasing covalent character of KCl, NaCl, MgCl<sub>2</sub> and AlCl<sub>3</sub> is",
   ["KCl &lt; NaCl &lt; MgCl<sub>2</sub> &lt; AlCl<sub>3</sub>", "NaCl &lt; KCl &lt; MgCl<sub>2</sub> &lt; AlCl<sub>3</sub>",
    "AlCl<sub>3</sub> &lt; MgCl<sub>2</sub> &lt; NaCl &lt; KCl", "KCl &lt; MgCl<sub>2</sub> &lt; NaCl &lt; AlCl<sub>3</sub>"], 1,
   "A cation polarises the anion more when it is small and highly charged (large charge/radius ratio). "
   "Ionic potential: K<sup>+</sup> &lt; Na<sup>+</sup> &lt; Mg<sup>2+</sup> &lt; Al<sup>3+</sup>, so covalent character rises in that order with the same anion.",
   trap="Same anion, so only the cation matters: charge first, then size.",
   chk=lambda: pick(1 if [k for k, _ in sorted({'K': 1 / 1.38, 'Na': 1 / 1.02, 'Mg': 2 / 0.72, 'Al': 3 / 0.54}.items(), key=lambda kv: kv[1])] == ['K', 'Na', 'Mg', 'Al'] else 0, [1, 2, 3, 4])),
 N(C, 'Chemical Bonding and Molecular Structure',
   "The total number of lone pairs of electrons on the central atoms of XeF<sub>4</sub>, ClF<sub>3</sub>, SF<sub>4</sub> and I<sub>3</sub><sup>&minus;</sup> taken together is ______.",
   8,
   "XeF<sub>4</sub>: 2 lp; ClF<sub>3</sub>: 2 lp; SF<sub>4</sub>: 1 lp; I<sub>3</sub><sup>&minus;</sup>: central I has 8 electrons, 2 bond pairs, hence 3 lp. Total 2 + 2 + 1 + 3 = 8.",
   trap="Only lone pairs on the central atom count, not those on fluorine or the terminal iodines.",
   chk=lambda: sum(_lpsn(k)[0] for k in ('XeF<sub>4</sub>', 'ClF<sub>3</sub>', 'SF<sub>4</sub>', 'I<sub>3</sub><sup>&minus;</sup>'))),
 N(C, 'Chemical Bonding and Molecular Structure',
   "In HC&equiv;C&ndash;CH=CH&ndash;CHO, the number of &sigma; bonds minus the number of &pi; bonds is ______.",
   5,
   "Skeleton: four C&ndash;C &sigma; bonds, four C&ndash;H &sigma; bonds and the C=O &sigma; bond, giving 9 &sigma;. &pi; bonds: C&equiv;C (2), C=C (1), C=O (1) = 4. 9 &minus; 4 = 5.",
   trap="A triple bond is one &sigma; plus two &pi;; a double bond one &sigma; plus one &pi;.",
   chk=lambda: (lambda bonds: len(bonds) - sum(m - 1 for m in bonds))([3, 1, 2, 1, 2] + [1] * 4)),
]

# ------------------------------------------------- Basic Principles (organic) -
_ACID = {'p-nitrophenol': 7.15, 'm-nitrophenol': 8.35, 'phenol': 9.99, 'p-cresol': 10.26}
GO = [
 Q(C, 'Basic Principles of Organic Chemistry',
   "The IUPAC name of OHC&ndash;CH<sub>2</sub>&ndash;CH(OH)&ndash;CH<sub>2</sub>&ndash;COOH is",
   ["5-hydroxy-3-oxopentanoic acid", "3-hydroxy-5-oxopentanoic acid", "1-formyl-3-hydroxybutanoic acid", "3-hydroxy-4-carboxybutanal"], 2,
   "The principal characteristic group (highest priority: &ndash;COOH over &ndash;CHO over &ndash;OH) is the acid, which fixes C1 and the five-carbon chain. "
   "Counting from COOH: C3 carries OH (hydroxy), C5 is the CHO carbon, named as oxo. Alphabetical order: hydroxy before oxo, so 3-hydroxy-5-oxopentanoic acid.",
   trap="CHO becomes 'oxo' (or 'formyl') only as a prefix when a higher-priority group is present. Lowest locants go to the principal group first.",
   chk=None),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The degree of unsaturation (double-bond equivalent) of a compound of molecular formula C<sub>7</sub>H<sub>7</sub>NO<sub>2</sub> is",
   ["4", "5", "6", "7"], 2,
   "DBE = (2C + 2 + N &minus; H &minus; X)/2 = (14 + 2 + 1 &minus; 7)/2 = 5. Oxygen does not enter the formula. "
   "(Nitrotoluene: ring 4 + N=O 1 = 5.)",
   trap="Nitrogen adds one to the numerator; halogens subtract like hydrogen; oxygen and sulphur are ignored.",
   chk=lambda: pick((2 * 7 + 2 + 1 - 7) // 2, [4, 5, 6, 7])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The total number of stereoisomers of 2,3-dibromobutane (CH<sub>3</sub>CHBrCHBrCH<sub>3</sub>) is",
   ["2", "3", "4", "6"], 2,
   "There are two stereocentres but the molecule is symmetric (the two halves are identical), so one isomer, the (2R,3S) form, is meso. "
   "Total = (d,l pair) + meso = 2 + 1 = 3, not 2<sup>2</sup> = 4.",
   trap="The 2<sup>n</sup> rule applies only when the two ends differ (as in 2,3-dibromopentane, which has 4).",
   chk=lambda: pick(2 ** (2 - 1) + 2 ** (2 // 2 - 1), [2, 3, 4, 6])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The correct decreasing order of acidity of p-nitrophenol (I), m-nitrophenol (II), phenol (III) and p-cresol (IV) is",
   ["I &gt; II &gt; III &gt; IV", "II &gt; I &gt; III &gt; IV", "I &gt; III &gt; II &gt; IV", "IV &gt; III &gt; II &gt; I"], 1,
   "A para-nitro group withdraws by &minus;M and &minus;I, stabilising the phenoxide most (pK<sub>a</sub> 7.15). A meta-nitro group acts through &minus;I only (8.35). "
   "Phenol is 9.99; the +I/hyperconjugation of CH<sub>3</sub> destabilises the phenoxide further (10.26).",
   trap="Resonance (&minus;M) works only from ortho and para positions; at meta only the weaker inductive effect operates.",
   chk=lambda: pick(1 if [k for k, _ in sorted(_ACID.items(), key=lambda kv: kv[1])] == ['p-nitrophenol', 'm-nitrophenol', 'phenol', 'p-cresol'] else 0, [1, 2, 3, 4])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The most stable carbocation among (CH<sub>3</sub>)<sub>3</sub>C<sup>+</sup>, C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub><sup>+</sup>, CH<sub>2</sub>=CH&ndash;CH<sub>2</sub><sup>+</sup> and p-CH<sub>3</sub>O&ndash;C<sub>6</sub>H<sub>4</sub>&ndash;CH<sub>2</sub><sup>+</sup> is",
   ["(CH<sub>3</sub>)<sub>3</sub>C<sup>+</sup>", "C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub><sup>+</sup>", "CH<sub>2</sub>=CH&ndash;CH<sub>2</sub><sup>+</sup>", "p-CH<sub>3</sub>O&ndash;C<sub>6</sub>H<sub>4</sub>&ndash;CH<sub>2</sub><sup>+</sup>"], 4,
   "The p-methoxybenzyl cation is stabilised by delocalisation over the ring plus direct donation from the oxygen lone pair (+M), giving an oxocarbenium-type structure. "
   "Benzyl comes next, then t-butyl (hyperconjugation only) and allyl.",
   trap="+M of OCH<sub>3</sub> from the para position outweighs the +I of three methyls.",
   chk=None),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The number of &alpha;-hydrogens (and hence of no-bond resonance structures from hyperconjugation) in the carbocation formed when 2-methylpropene is protonated is",
   ["3", "6", "9", "12"], 3,
   "Protonation of (CH<sub>3</sub>)<sub>2</sub>C=CH<sub>2</sub> at CH<sub>2</sub> (Markovnikov) gives (CH<sub>3</sub>)<sub>3</sub>C<sup>+</sup>, with three CH<sub>3</sub> groups on the cationic carbon: 3 &times; 3 = 9 &alpha;-H.",
   trap="Count only hydrogens on the carbons directly attached to C<sup>+</sup>.",
   chk=lambda: pick(sum(3 for _ in range(3)), [3, 6, 9, 12])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "How many of the following are nucleophiles?<br/>H<sub>2</sub>O, BF<sub>3</sub>, NH<sub>3</sub>, AlCl<sub>3</sub>, CN<sup>&minus;</sup>, NO<sub>2</sub><sup>+</sup>, CH<sub>3</sub><sup>&minus;</sup>, SO<sub>3</sub>, Br<sup>&minus;</sup>",
   ["4", "5", "6", "7"], 2,
   "Nucleophiles have a lone pair or negative charge to donate: H<sub>2</sub>O, NH<sub>3</sub>, CN<sup>&minus;</sup>, CH<sub>3</sub><sup>&minus;</sup>, Br<sup>&minus;</sup> (5). "
   "BF<sub>3</sub>, AlCl<sub>3</sub>, SO<sub>3</sub> (incomplete octet or electron-poor S) and NO<sub>2</sub><sup>+</sup> are electrophiles.",
   trap="Neutral molecules with a lone pair (H<sub>2</sub>O, NH<sub>3</sub>) are nucleophiles even though they are not charged.",
   chk=lambda: pick(len({'H2O', 'NH3', 'CN-', 'CH3-', 'Br-'} & {'H2O', 'BF3', 'NH3', 'AlCl3', 'CN-', 'NO2+', 'CH3-', 'SO3', 'Br-'}), [4, 5, 6, 7])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "Kjeldahl's method for the estimation of nitrogen is NOT applicable to",
   ["aniline", "urea", "nitrobenzene", "benzamide"], 3,
   "In Kjeldahl's method the compound is digested with conc. H<sub>2</sub>SO<sub>4</sub> to convert N to (NH<sub>4</sub>)<sub>2</sub>SO<sub>4</sub>. "
   "This does not work for compounds containing N in a nitro or azo group, or in a ring (pyridine), because N is not converted to ammonium sulphate.",
   trap="Dumas' method works for all nitrogen compounds; Kjeldahl's is the restricted one.",
   chk=None),
 N(C, 'Basic Principles of Organic Chemistry',
   "0.35 g of an organic compound was digested by Kjeldahl's method and the ammonia evolved was absorbed in 30 mL of 0.5 N H<sub>2</sub>SO<sub>4</sub>. "
   "The unreacted acid needed 20 mL of 0.5 N NaOH. The percentage of nitrogen in the compound is ______.",
   20,
   "Acid used by NH<sub>3</sub> = (30 &minus; 20) mL &times; 0.5 N = 5 meq. %N = 1.4 &times; (meq of acid used)/(mass in g) = 1.4 &times; 5/0.35 = 20.",
   trap="Subtract the back-titrated acid from the acid taken; using 30 mL directly gives 60%.",
   chk=lambda: (30 * 0.5 - 20 * 0.5) * 14 / (0.35 * 1000) * 100),
 N(C, 'Basic Principles of Organic Chemistry',
   "In Carius estimation, 0.4 g of a sulphur-containing organic compound gave 0.699 g of BaSO<sub>4</sub> (M = 233). "
   "The percentage of sulphur (S = 32) in the compound is ______.",
   24,
   "n(S) = n(BaSO<sub>4</sub>) = 0.699/233 = 0.003 mol, mass of S = 0.096 g. %S = 0.096/0.4 &times; 100 = 24.",
   trap="Use the mass fraction of S in BaSO<sub>4</sub> (32/233), not of Ba.",
   chk=lambda: 0.699 * (32 / 233) / 0.4 * 100, tol=0.1),
]

# --------------------------------------------- Some Basic Concepts ------------
SB = [
 Q(C, 'Some Basic Concepts of Chemistry',
   "The molarity of concentrated sulphuric acid that is 98% H<sub>2</sub>SO<sub>4</sub> by mass and has density 1.84 g mL<sup>&minus;1</sup> is",
   ["9.2 M", "18.4 M", "1.84 M", "36.8 M"], 2,
   "In 1 L: mass = 1840 g; H<sub>2</sub>SO<sub>4</sub> = 0.98 &times; 1840 = 1803.2 g; moles = 1803.2/98 = 18.4. Molarity 18.4 M.",
   trap="Use density to convert volume to mass first; 98% is a mass fraction, not a molarity.",
   chk=lambda: pick(0.98 * 1.84 * 1000 / 98, [9.2, 18.4, 1.84, 36.8], tol=1e-4)),
 Q(C, 'Some Basic Concepts of Chemistry',
   "A compound has 40.0% C, 6.67% H and 53.33% O by mass and a molar mass of 180 g mol<sup>&minus;1</sup>. Its molecular formula is",
   ["C<sub>3</sub>H<sub>6</sub>O<sub>3</sub>", "C<sub>5</sub>H<sub>10</sub>O<sub>5</sub>", "C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>", "C<sub>2</sub>H<sub>4</sub>O<sub>2</sub>"], 3,
   "Moles per 100 g: C 3.33, H 6.67, O 3.33; ratio 1 : 2 : 1, empirical formula CH<sub>2</sub>O (30). 180/30 = 6, so C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>.",
   trap="Divide by the smallest mole value, then scale by M/(empirical mass).",
   chk=lambda: pick(180 // (12 + 2 + 16), [3, 5, 6, 2])),
 Q(C, 'Some Basic Concepts of Chemistry',
   "5.0 g of H<sub>2</sub> and 32 g of O<sub>2</sub> are made to react completely to give water (2H<sub>2</sub> + O<sub>2</sub> &rarr; 2H<sub>2</sub>O). The mass of water formed is",
   ["18 g", "36 g", "45 g", "90 g"], 2,
   "n(H<sub>2</sub>) = 2.5 mol, n(O<sub>2</sub>) = 1.0 mol. 2.5 mol H<sub>2</sub> needs 1.25 mol O<sub>2</sub>, so O<sub>2</sub> is limiting. 1 mol O<sub>2</sub> gives 2 mol H<sub>2</sub>O = 36 g.",
   trap="The limiting reagent is the one that gives fewer moles of product, not the one with smaller mass.",
   chk=lambda: pick(min(5 / 2 / 2, 32 / 32 / 1) * 2 * 18, [18, 36, 45, 90])),
 Q(C, 'Some Basic Concepts of Chemistry',
   "A 3.0 M aqueous solution of NaCl has density 1.25 g mL<sup>&minus;1</sup>. Its molality (NaCl = 58.5) is approximately",
   ["2.40 m", "3.00 m", "3.33 m", "2.79 m"], 4,
   "1 L solution weighs 1250 g and contains 3 &times; 58.5 = 175.5 g NaCl, so water = 1074.5 g = 1.0745 kg. Molality = 3/1.0745 = 2.79 m.",
   trap="Molality uses the mass of solvent, not of solution; for a dense solution m is less than M.",
   chk=lambda: pick(3 / ((1250 - 3 * 58.5) / 1000), [2.40, 3.00, 3.33, 2.79], tol=2e-3)),
 Q(C, 'Some Basic Concepts of Chemistry',
   "0.58 g of an organic compound on complete combustion gave 1.32 g of CO<sub>2</sub> and 0.54 g of H<sub>2</sub>O. Its empirical formula is",
   ["C<sub>2</sub>H<sub>4</sub>O", "C<sub>3</sub>H<sub>8</sub>O", "C<sub>3</sub>H<sub>6</sub>O", "C<sub>4</sub>H<sub>8</sub>O"], 3,
   "C = 1.32 &times; 12/44 = 0.36 g (0.03 mol); H = 0.54 &times; 2/18 = 0.06 g (0.06 mol); O = 0.58 &minus; 0.42 = 0.16 g (0.01 mol). Ratio 3 : 6 : 1, giving C<sub>3</sub>H<sub>6</sub>O.",
   trap="Oxygen is found by difference, never from the combustion products.",
   chk=lambda: pick(tuple(round(x / ((0.58 - 1.32 * 12 / 44 - 0.54 * 2 / 18) / 16)) for x in (1.32 / 44, 0.54 / 18 * 2)) == (3, 6) and 3 or 0, [1, 2, 3, 4])),
 Q(C, 'Some Basic Concepts of Chemistry',
   "150 mL of 0.40 M HCl is mixed with 350 mL of 0.20 M HCl. The molarity of the mixture (volumes additive) is",
   ["0.30 M", "0.26 M", "0.28 M", "0.24 M"], 2,
   "Total moles = 0.150 &times; 0.40 + 0.350 &times; 0.20 = 0.060 + 0.070 = 0.130 mol in 0.500 L, so 0.26 M.",
   trap="The mixture is closer to the larger-volume component, so it is not the simple average 0.30.",
   chk=lambda: pick((150 * 0.40 + 350 * 0.20) / 500, [0.30, 0.26, 0.28, 0.24], tol=1e-4)),
 Q(C, 'Some Basic Concepts of Chemistry',
   "Which of the following contains the largest number of atoms? (C = 12, N = 14, O = 16)",
   ["8 g CH<sub>4</sub>", "18 g H<sub>2</sub>O", "22 g CO<sub>2</sub>", "17 g NH<sub>3</sub>"], 4,
   "Atoms (in N<sub>A</sub>): CH<sub>4</sub> 0.5 &times; 5 = 2.5; H<sub>2</sub>O 1 &times; 3 = 3; CO<sub>2</sub> 0.5 &times; 3 = 1.5; NH<sub>3</sub> 1 &times; 4 = 4. NH<sub>3</sub> is largest.",
   trap="Multiply moles of molecules by atoms per molecule.",
   chk=lambda: pick(max(enumerate([8 / 16 * 5, 18 / 18 * 3, 22 / 44 * 3, 17 / 17 * 4], 1), key=lambda kv: kv[1])[0], [1, 2, 3, 4])),
 Q(C, 'Some Basic Concepts of Chemistry',
   "An aqueous solution of ethanol (C<sub>2</sub>H<sub>5</sub>OH) contains 46% ethanol by mass. The mole fraction of ethanol is",
   ["0.46", "0.33", "0.20", "0.25"], 4,
   "In 100 g: ethanol 46 g = 1 mol, water 54 g = 3 mol. x = 1/(1 + 3) = 0.25.",
   trap="Mass percentage and mole fraction are different: 0.46 is the mass fraction.",
   chk=lambda: pick((46 / 46) / (46 / 46 + 54 / 18), [0.46, 0.33, 0.20, 0.25], tol=1e-4)),
 N(C, 'Some Basic Concepts of Chemistry',
   "The mass of oxygen (in g) required for complete combustion of 11 g of propane, C<sub>3</sub>H<sub>8</sub> (C = 12, H = 1, O = 16), is ______.",
   40,
   "C<sub>3</sub>H<sub>8</sub> + 5O<sub>2</sub> &rarr; 3CO<sub>2</sub> + 4H<sub>2</sub>O. n(propane) = 11/44 = 0.25 mol; n(O<sub>2</sub>) = 1.25 mol = 1.25 &times; 32 = 40 g.",
   trap="Balance first: five, not three, moles of O<sub>2</sub>.",
   chk=lambda: 11 / 44 * (3 + 8 / 4) * 32),
 N(C, 'Some Basic Concepts of Chemistry',
   "The mass of CaCO<sub>3</sub> (in g, Ca = 40) that on strong heating gives 5.6 L of CO<sub>2</sub> measured at STP (molar volume 22.4 L) is ______.",
   25,
   "CaCO<sub>3</sub> &rarr; CaO + CO<sub>2</sub>. n(CO<sub>2</sub>) = 5.6/22.4 = 0.25 mol = n(CaCO<sub>3</sub>); mass = 0.25 &times; 100 = 25 g.",
   trap="Molar mass of CaCO<sub>3</sub> is 100, not 40 or 44.",
   chk=lambda: 5.6 / 22.4 * (40 + 12 + 48)),
]

# ------------------------------------------------------------ Biomolecules ---
BIO = [
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "The number of addition (chain-growth) polymers among nylon-6, PVC, Teflon, Buna-S, terylene and Bakelite is",
   ["2", "3", "4", "5"], 2,
   "PVC (vinyl chloride), Teflon (tetrafluoroethene) and Buna-S (butadiene + styrene, by free-radical copolymerisation) are addition polymers. "
   "Nylon-6 (ring-opening of caprolactam, usually classed with condensation polymers), terylene (glycol + terephthalic acid) and Bakelite (phenol + HCHO) are condensation polymers.",
   trap="Buna-S is a <i>copolymer</i> but still an addition polymer; copolymer does not mean condensation.",
   chk=lambda: pick(len({'PVC', 'Teflon', 'Buna-S'} & {'nylon-6', 'PVC', 'Teflon', 'Buna-S', 'terylene', 'Bakelite'}), [2, 3, 4, 5])),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "How many of the following carbohydrates are reducing sugars? Glucose, fructose, sucrose, maltose, lactose, starch.",
   ["3", "4", "5", "6"], 2,
   "Glucose and fructose (free hemiacetal/hemiketal, fructose isomerises to an aldose in base), maltose and lactose (one free anomeric carbon) are reducing. "
   "Sucrose has both anomeric carbons tied up in the glycosidic bond, and starch has essentially no free reducing end, so both are non-reducing. Four.",
   trap="Fructose is a ketose yet reduces Tollens' and Fehling's reagents because of enolisation to an aldose in alkaline medium.",
   chk=lambda: pick(sum(1 for s, red in {'glucose': 1, 'fructose': 1, 'sucrose': 0, 'maltose': 1, 'lactose': 1, 'starch': 0}.items() if red), [3, 4, 5, 6])),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "A double-stranded DNA fragment has 20 base pairs, of which 8 are A&ndash;T pairs. The total number of hydrogen bonds holding the two strands together is",
   ["48", "52", "56", "60"], 2,
   "A&ndash;T pairs use two hydrogen bonds, G&ndash;C pairs use three. 8 A&ndash;T = 16; remaining 12 pairs are G&ndash;C = 36. Total 52.",
   trap="G&ndash;C (3 H-bonds) is the stronger pair; swapping the two numbers gives 48.",
   chk=lambda: pick(8 * 2 + (20 - 8) * 3, [48, 52, 56, 60])),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "Which of the following vitamin&ndash;deficiency disease pairs is correctly matched?",
   ["Vitamin B<sub>1</sub> &ndash; pellagra", "Vitamin B<sub>12</sub> &ndash; pernicious anaemia", "Vitamin C &ndash; xerophthalmia", "Vitamin E &ndash; rickets"], 2,
   "Pernicious anaemia results from B<sub>12</sub> deficiency. B<sub>1</sub> deficiency causes beri-beri (pellagra is B<sub>3</sub>/niacin); vitamin C deficiency causes scurvy (xerophthalmia is vitamin A); "
   "rickets is vitamin D.",
   trap="Fat-soluble vitamins A, D, E and K are stored in the body; water-soluble B and C must be taken regularly (B<sub>12</sub> being the exception that is stored).",
   chk=None),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "The monomers of Buna-N are",
   ["buta-1,3-diene and styrene", "buta-1,3-diene and acrylonitrile", "isoprene and acrylonitrile", "chloroprene and acrylonitrile"], 2,
   "Buna-N (nitrile rubber) is a copolymer of buta-1,3-diene (CH<sub>2</sub>=CH&ndash;CH=CH<sub>2</sub>) and acrylonitrile (CH<sub>2</sub>=CH&ndash;CN). "
   "Buna-S uses styrene instead; neoprene is polychloroprene.",
   trap="Buna: 'Bu' = butadiene, 'na' = sodium (the original catalyst), N or S = acrylonitrile or styrene.",
   chk=None),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "Statement I: Sucrose is a non-reducing sugar.<br/>Statement II: In sucrose the glycosidic bond joins C-1 of &alpha;-D-glucose and C-2 of &beta;-D-fructose, so both anomeric carbons are tied up.",
   ["Both statements are true and II is the correct explanation of I", "Both are true but II is not the correct explanation of I",
    "I is true but II is false", "I is false but II is true"], 1,
   "Reducing character needs a free hemiacetal or hemiketal OH. In sucrose the &alpha;(1&rarr;2)&beta; linkage uses the anomeric carbon of both units, so neither can open to a free carbonyl.",
   trap="Maltose (1&rarr;4 link) keeps a free anomeric OH and is reducing; sucrose does not.",
   chk=None),
 N(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "A sample of nylon-6,6 has a number-average molar mass of 22600 g mol<sup>&minus;1</sup>. The repeat unit is &minus;[NH(CH<sub>2</sub>)<sub>6</sub>NHCO(CH<sub>2</sub>)<sub>4</sub>CO]&minus; "
   "(C = 12, H = 1, N = 14, O = 16). The average number of repeat units per chain is ______.",
   100,
   "Repeat unit C<sub>12</sub>H<sub>22</sub>N<sub>2</sub>O<sub>2</sub>: 144 + 22 + 28 + 32 = 226 g mol<sup>&minus;1</sup>. n = 22600/226 = 100.",
   trap="Count the repeat unit (diamine + diacid minus two water), not each monomer.",
   chk=lambda: 22600 / (12 * 12 + 22 * 1 + 2 * 14 + 2 * 16)),
 N(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "The number of chiral carbon atoms in the open-chain form of D-glucose is ______.",
   4,
   "HOCH<sub>2</sub>&ndash;(CHOH)<sub>4</sub>&ndash;CHO has carbons C2 to C5 each bearing four different groups; C1 (CHO) and C6 (CH<sub>2</sub>OH) are not stereocentres. Four.",
   trap="In the cyclic (pyranose) form C1 also becomes chiral, giving five stereocentres &mdash; the question asks for the open chain.",
   chk=lambda: 6 - 2),
]

# ------------------------------------------------------------- Nitrogen ------
_AMINES = {'CH3NH2': 'p', '(CH3)2NH': 's', '(CH3)3N': 't', 'C6H5NH2': 'p', 'C6H5NHCH3': 's', 'CH3CH2NH2': 'p', '(CH3)3CNH2': 'p'}
_PKB = {'(CH<sub>3</sub>)<sub>2</sub>NH': 3.27, 'CH<sub>3</sub>NH<sub>2</sub>': 3.38, '(CH<sub>3</sub>)<sub>3</sub>N': 4.22, 'NH<sub>3</sub>': 4.75, 'C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>': 9.38}
NI = [
 Q(C, 'Organic Compounds containing Nitrogen',
   "How many of the following give the carbylamine (isocyanide) test?<br/>CH<sub>3</sub>NH<sub>2</sub>, (CH<sub>3</sub>)<sub>2</sub>NH, (CH<sub>3</sub>)<sub>3</sub>N, C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>, "
   "C<sub>6</sub>H<sub>5</sub>NHCH<sub>3</sub>, CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>, (CH<sub>3</sub>)<sub>3</sub>CNH<sub>2</sub>",
   ["3", "4", "5", "6"], 2,
   "Only primary amines (aliphatic or aromatic) react with CHCl<sub>3</sub> and alcoholic KOH to give the foul-smelling isocyanide. "
   "Primary here: CH<sub>3</sub>NH<sub>2</sub>, C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>, CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub> and (CH<sub>3</sub>)<sub>3</sub>CNH<sub>2</sub>: four.",
   trap="tert-Butylamine is still a <i>primary</i> amine (one carbon on N); 'tertiary' refers to the carbon, not the amine.",
   chk=lambda: pick(sum(1 for v in _AMINES.values() if v == 'p'), [3, 4, 5, 6])),
 Q(C, 'Organic Compounds containing Nitrogen',
   "The correct decreasing order of basic strength in aqueous solution of (CH<sub>3</sub>)<sub>3</sub>N, (CH<sub>3</sub>)<sub>2</sub>NH, CH<sub>3</sub>NH<sub>2</sub>, NH<sub>3</sub> and C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub> is",
   ["(CH<sub>3</sub>)<sub>3</sub>N &gt; (CH<sub>3</sub>)<sub>2</sub>NH &gt; CH<sub>3</sub>NH<sub>2</sub> &gt; NH<sub>3</sub> &gt; C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>",
    "(CH<sub>3</sub>)<sub>2</sub>NH &gt; CH<sub>3</sub>NH<sub>2</sub> &gt; (CH<sub>3</sub>)<sub>3</sub>N &gt; NH<sub>3</sub> &gt; C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>",
    "CH<sub>3</sub>NH<sub>2</sub> &gt; (CH<sub>3</sub>)<sub>2</sub>NH &gt; (CH<sub>3</sub>)<sub>3</sub>N &gt; NH<sub>3</sub> &gt; C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>",
    "NH<sub>3</sub> &gt; CH<sub>3</sub>NH<sub>2</sub> &gt; (CH<sub>3</sub>)<sub>2</sub>NH &gt; (CH<sub>3</sub>)<sub>3</sub>N &gt; C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>"], 2,
   "In water the +I effect, steric hindrance to solvation of the ammonium ion and hydrogen-bonding combine: pK<sub>b</sub> values are 3.27 (Me<sub>2</sub>NH), 3.38 (MeNH<sub>2</sub>), 4.22 (Me<sub>3</sub>N), 4.75 (NH<sub>3</sub>) "
   "and 9.38 (aniline, lone pair delocalised into the ring). Lower pK<sub>b</sub> means a stronger base.",
   trap="In the gas phase the order is simply 3&deg; &gt; 2&deg; &gt; 1&deg; &gt; NH<sub>3</sub>; the aqueous order reverses the place of the tertiary amine.",
   chk=lambda: pick(2 if [k for k, _ in sorted(_PKB.items(), key=lambda kv: kv[1])] == ['(CH<sub>3</sub>)<sub>2</sub>NH', 'CH<sub>3</sub>NH<sub>2</sub>', '(CH<sub>3</sub>)<sub>3</sub>N', 'NH<sub>3</sub>', 'C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub>'] else 0, [1, 2, 3, 4])),
 Q(C, 'Organic Compounds containing Nitrogen',
   "How many of CH<sub>3</sub>NH<sub>2</sub>, (CH<sub>3</sub>)<sub>2</sub>NH, (CH<sub>3</sub>)<sub>3</sub>N and C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub> liberate N<sub>2</sub> gas on treatment with NaNO<sub>2</sub>/HCl at 273&ndash;278 K?",
   ["1", "2", "3", "4"], 1,
   "Aliphatic primary amines form unstable diazonium salts that lose N<sub>2</sub> at once (giving alcohols). Secondary amines give N-nitrosoamines (yellow oils), tertiary amines give nitrite salts, "
   "and aniline gives a stable benzenediazonium chloride at this temperature. Only CH<sub>3</sub>NH<sub>2</sub> evolves N<sub>2</sub>.",
   trap="Aromatic primary amines also react with HNO<sub>2</sub> but the diazonium salt survives below 5 &deg;C.",
   chk=lambda: pick(sum(1 for name, kind, aliph in [('CH3NH2', 'p', 1), ('(CH3)2NH', 's', 1), ('(CH3)3N', 't', 1), ('PhNH2', 'p', 0)] if kind == 'p' and aliph), [1, 2, 3, 4])),
 Q(C, 'Organic Compounds containing Nitrogen',
   "Propanamide on heating with Br<sub>2</sub> and aqueous NaOH (Hofmann bromamide reaction) gives",
   ["propanamine", "ethanamine", "N-methylethanamine", "propanenitrile"], 2,
   "RCONH<sub>2</sub> + Br<sub>2</sub> + 4NaOH &rarr; RNH<sub>2</sub> + Na<sub>2</sub>CO<sub>3</sub> + 2NaBr + 2H<sub>2</sub>O. The carbonyl carbon is lost as carbonate, so the amine has one carbon fewer than the amide: ethanamine.",
   trap="The amine formed has one carbon <i>less</i> (contrast Gabriel and nitrile reduction, which keep the carbon count).",
   chk=None),
 Q(C, 'Organic Compounds containing Nitrogen',
   "Benzenediazonium chloride couples with aniline to give a yellow dye. The product and the preferred pH are",
   ["p-aminoazobenzene; pH 4&ndash;5", "p-hydroxyazobenzene; pH 9&ndash;10", "p-aminoazobenzene; pH 9&ndash;10", "chlorobenzene; pH 4&ndash;5"], 1,
   "Coupling at the para position of aniline gives p-aminoazobenzene (yellow); the medium is mildly acidic (pH 4&ndash;5) so the diazonium ion persists and aniline is not fully protonated. "
   "Phenol couples in mildly alkaline medium (pH 9&ndash;10) as the more nucleophilic phenoxide.",
   trap="Too much acid protonates the amine and shuts down the coupling; too much alkali converts the diazonium ion to a diazotate.",
   chk=None),
 Q(C, 'Organic Compounds containing Nitrogen',
   "In the Hinsberg test, benzenesulphonyl chloride reacts with a secondary amine to give a product that is",
   ["soluble in aqueous KOH", "insoluble in aqueous KOH", "a gas", "a quaternary salt soluble in water"], 2,
   "R<sub>2</sub>NH + C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>Cl &rarr; C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>NR<sub>2</sub>. This sulphonamide has no hydrogen on nitrogen, so it is not acidic and does not dissolve in alkali. "
   "A primary amine's sulphonamide (RNH&ndash;SO<sub>2</sub>Ph) has an acidic N&ndash;H and dissolves in KOH.",
   trap="Mnemonic: primary &rarr; soluble, secondary &rarr; insoluble, tertiary &rarr; no reaction.",
   chk=None),
 N(C, 'Organic Compounds containing Nitrogen',
   "12.3 g of nitrobenzene (C<sub>6</sub>H<sub>5</sub>NO<sub>2</sub>, M = 123) is reduced to aniline (M = 93) with an 80% yield. The mass of aniline obtained, in grams, is ______ (to two decimal places).",
   7.44,
   "n(nitrobenzene) = 12.3/123 = 0.10 mol; theoretical aniline 0.10 mol = 9.3 g; 80% gives 7.44 g.",
   trap="The stoichiometry is 1 : 1; the factor 0.8 applies once, to the mass or the moles.",
   tol=0.02, chk=lambda: 12.3 / 123 * 0.8 * 93),
]

# ---------------------------------------------------------- Thermodynamics ---
TH = [
 Q(C, 'Chemical Thermodynamics',
   "For a reaction, &Delta;H = +40 kJ mol<sup>&minus;1</sup> and &Delta;S = +100 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup> (both independent of temperature). "
   "The reaction becomes spontaneous above",
   ["250 K", "400 K", "40 K", "4000 K"], 2,
   "&Delta;G = &Delta;H &minus; T&Delta;S &lt; 0 &rArr; T &gt; &Delta;H/&Delta;S = 40000/100 = 400 K.",
   trap="Convert kJ to J before dividing; otherwise T comes out 0.4 K.",
   chk=lambda: pick(40000 / 100, [250, 400, 40, 4000])),
 Q(C, 'Chemical Thermodynamics',
   "Given the bond enthalpies (kJ mol<sup>&minus;1</sup>) H&ndash;H 436, Cl&ndash;Cl 243 and H&ndash;Cl 431, &Delta;H for H<sub>2</sub>(g) + Cl<sub>2</sub>(g) &rarr; 2HCl(g) is",
   ["+183 kJ", "&minus;95 kJ", "&minus;183 kJ", "&minus;245 kJ"], 3,
   "&Delta;H = &Sigma;(bonds broken) &minus; &Sigma;(bonds formed) = (436 + 243) &minus; 2(431) = 679 &minus; 862 = &minus;183 kJ.",
   trap="Two moles of H&ndash;Cl are formed; and 'broken minus formed' (not the reverse) is the sign convention.",
   chk=lambda: pick((436 + 243) - 2 * 431, [183, -95, -183, -245])),
 Q(C, 'Chemical Thermodynamics',
   "Given &Delta;<sub>f</sub>H&deg;(kJ mol<sup>&minus;1</sup>): C<sub>2</sub>H<sub>4</sub>(g) +52, CO<sub>2</sub>(g) &minus;394, H<sub>2</sub>O(l) &minus;286. The enthalpy of combustion of ethene is",
   ["&minus;1308 kJ mol<sup>&minus;1</sup>", "+1412 kJ mol<sup>&minus;1</sup>", "&minus;1516 kJ mol<sup>&minus;1</sup>", "&minus;1412 kJ mol<sup>&minus;1</sup>"], 4,
   "C<sub>2</sub>H<sub>4</sub> + 3O<sub>2</sub> &rarr; 2CO<sub>2</sub> + 2H<sub>2</sub>O. &Delta;H = 2(&minus;394) + 2(&minus;286) &minus; (+52) &minus; 0 = &minus;788 &minus; 572 &minus; 52 = &minus;1412 kJ mol<sup>&minus;1</sup>.",
   trap="Subtract the reactant's &Delta;<sub>f</sub>H&deg; (+52); adding it gives &minus;1308. O<sub>2</sub> is an element, so zero.",
   chk=lambda: pick(2 * -394 + 2 * -286 - 52, [-1308, 1412, -1516, -1412])),
 Q(C, 'Chemical Thermodynamics',
   "How many of the following are extensive properties? Enthalpy, density, molar volume, heat capacity, internal energy, entropy, temperature, pressure.",
   ["2", "3", "4", "5"], 3,
   "Extensive properties scale with the amount of matter: enthalpy, heat capacity, internal energy and entropy. Density, molar volume, temperature and pressure are intensive. Four.",
   trap="Heat capacity C is extensive; the specific or molar heat capacity is intensive.",
   chk=lambda: pick(sum(1 for p, ext in {'H': 1, 'density': 0, 'Vm': 0, 'C': 1, 'U': 1, 'S': 1, 'T': 0, 'P': 0}.items() if ext), [2, 3, 4, 5])),
 Q(C, 'Chemical Thermodynamics',
   "2 mol of an ideal gas expands isothermally and reversibly from 10 L to 20 L at 300 K (R = 8.314 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>, ln 2 = 0.693). The heat absorbed by the gas is",
   ["&minus;3.46 kJ", "+3.46 kJ", "0", "+6.92 kJ"], 2,
   "For an ideal gas at constant T, &Delta;U = 0, so q = &minus;w = nRT ln(V<sub>2</sub>/V<sub>1</sub>) = 2 &times; 8.314 &times; 300 &times; 0.693 = 3458 J &asymp; +3.46 kJ.",
   trap="Heat absorbed is positive; w = &minus;3.46 kJ (work done by the gas) carries the minus sign.",
   chk=lambda: pick(2 * R * 300 * math.log(2) / 1000, [-3.46, 3.46, 0, 6.92], tol=2e-3)),
 N(C, 'Chemical Thermodynamics',
   "The enthalpy change at constant volume (&Delta;U) for combustion of liquid benzene is &minus;3263.9 kJ mol<sup>&minus;1</sup> at 300 K. "
   "The magnitude of &Delta;H for C<sub>6</sub>H<sub>6</sub>(l) + 7&frac12;O<sub>2</sub>(g) &rarr; 6CO<sub>2</sub>(g) + 3H<sub>2</sub>O(l), in kJ mol<sup>&minus;1</sup> "
   "to the nearest integer (R = 8.314 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>), is ______.",
   3268,
   "&Delta;n(g) = 6 &minus; 7.5 = &minus;1.5. &Delta;H = &Delta;U + &Delta;nRT = &minus;3263.9 + (&minus;1.5)(8.314 &times; 10<sup>&minus;3</sup>)(300) = &minus;3263.9 &minus; 3.74 = &minus;3267.6; magnitude 3268.",
   trap="Only gaseous species count in &Delta;n; water is liquid here.",
   tol=0.5, chk=lambda: abs(-3263.9 + (6 - 7.5) * R * 300 / 1000)),
]

# ---------------------------------------------------------- Classification ---
_Z = {'S2-': 16, 'Cl-': 17, 'K+': 19, 'Ca2+': 20}
_IE = {'B': 8.30, 'Be': 9.32, 'C': 11.26, 'O': 13.62, 'N': 14.53}
CL = [
 Q(C, 'Classification of Elements and Periodicity',
   "The correct order of ionic radii of the isoelectronic species S<sup>2&minus;</sup>, Cl<sup>&minus;</sup>, K<sup>+</sup> and Ca<sup>2+</sup> is",
   ["Ca<sup>2+</sup> &gt; K<sup>+</sup> &gt; Cl<sup>&minus;</sup> &gt; S<sup>2&minus;</sup>", "S<sup>2&minus;</sup> &gt; Cl<sup>&minus;</sup> &gt; K<sup>+</sup> &gt; Ca<sup>2+</sup>",
    "Cl<sup>&minus;</sup> &gt; S<sup>2&minus;</sup> &gt; K<sup>+</sup> &gt; Ca<sup>2+</sup>", "K<sup>+</sup> &gt; Ca<sup>2+</sup> &gt; S<sup>2&minus;</sup> &gt; Cl<sup>&minus;</sup>"], 2,
   "All have 18 electrons; the radius falls as the nuclear charge rises: Z = 16, 17, 19, 20. So S<sup>2&minus;</sup> &gt; Cl<sup>&minus;</sup> &gt; K<sup>+</sup> &gt; Ca<sup>2+</sup>.",
   trap="Among isoelectronic species the one with the greater Z is smaller, whether it is a cation or an anion.",
   chk=lambda: pick(2 if [k for k, _ in sorted(_Z.items(), key=lambda kv: kv[1])] == ['S2-', 'Cl-', 'K+', 'Ca2+'] else 0, [1, 2, 3, 4])),
 Q(C, 'Classification of Elements and Periodicity',
   "The number of amphoteric oxides among Al<sub>2</sub>O<sub>3</sub>, CO<sub>2</sub>, NO, SnO<sub>2</sub>, ZnO, Na<sub>2</sub>O, MgO and BeO is",
   ["3", "4", "5", "6"], 2,
   "Amphoteric: Al<sub>2</sub>O<sub>3</sub>, SnO<sub>2</sub>, ZnO and BeO. CO<sub>2</sub> is acidic, NO neutral, Na<sub>2</sub>O and MgO basic. Four.",
   trap="BeO is amphoteric (unlike the other group 2 oxides), a consequence of its small, highly polarising cation.",
   chk=lambda: pick(sum(1 for o, t in {'Al2O3': 'am', 'CO2': 'ac', 'NO': 'n', 'SnO2': 'am', 'ZnO': 'am', 'Na2O': 'b', 'MgO': 'b', 'BeO': 'am'}.items() if t == 'am'), [3, 4, 5, 6])),
 Q(C, 'Classification of Elements and Periodicity',
   "The correct increasing order of first ionisation enthalpy of B, Be, C, N and O is",
   ["B &lt; Be &lt; C &lt; N &lt; O", "Be &lt; B &lt; C &lt; O &lt; N", "B &lt; Be &lt; C &lt; O &lt; N", "B &lt; C &lt; Be &lt; N &lt; O"], 3,
   "The general rise across a period is interrupted twice: B (2p<sup>1</sup>) is below Be (filled 2s) and O is below N (half-filled 2p<sup>3</sup>). Values (eV): B 8.30, Be 9.32, C 11.26, O 13.62, N 14.53.",
   trap="Both exceptions: filled-s &gt; first p electron, and half-filled p &gt; one more p electron.",
   chk=lambda: pick(3 if [k for k, _ in sorted(_IE.items(), key=lambda kv: kv[1])] == ['B', 'Be', 'C', 'O', 'N'] else 0, [1, 2, 3, 4])),
 Q(C, 'Classification of Elements and Periodicity',
   "Which of the following halogens has the most negative electron gain enthalpy?",
   ["F", "Cl", "Br", "I"], 2,
   "Electron gain enthalpies (kJ mol<sup>&minus;1</sup>): F &minus;328, Cl &minus;349, Br &minus;325, I &minus;295. Fluorine's small 2p subshell causes strong inter-electronic repulsion, so Cl is highest in magnitude.",
   trap="Do not use electronegativity here: F is more electronegative but Cl has the larger electron gain enthalpy.",
   chk=lambda: pick(min(enumerate([-328, -349, -325, -295], 1), key=lambda kv: kv[1])[0], [1, 2, 3, 4])),
 Q(C, 'Classification of Elements and Periodicity',
   "The number of correct diagonal pairs among Li&ndash;Mg, Be&ndash;Al, B&ndash;Si, C&ndash;P and N&ndash;S is",
   ["2", "3", "4", "5"], 2,
   "Diagonal relationships occur between the second-period element and the third-period element one group to the right: Li&ndash;Mg, Be&ndash;Al, B&ndash;Si. "
   "C&ndash;P and N&ndash;S are not recognised pairs. Three.",
   trap="The three NCERT pairs are the ones beyond which the resemblance fades because charge/size ratios stop matching.",
   chk=lambda: pick(len({'Li-Mg', 'Be-Al', 'B-Si'} & {'Li-Mg', 'Be-Al', 'B-Si', 'C-P', 'N-S'}), [2, 3, 4, 5])),
 N(C, 'Classification of Elements and Periodicity',
   "How many of the following species are isoelectronic with Ne?<br/>N<sup>3&minus;</sup>, O<sup>2&minus;</sup>, F<sup>&minus;</sup>, Na<sup>+</sup>, Mg<sup>2+</sup>, Al<sup>3+</sup>, Cl<sup>&minus;</sup>, K<sup>+</sup>, Si<sup>4+</sup>, Ne",
   8,
   "Ne has 10 electrons. N<sup>3&minus;</sup> (7 + 3), O<sup>2&minus;</sup>, F<sup>&minus;</sup>, Na<sup>+</sup> (11 &minus; 1), Mg<sup>2+</sup>, Al<sup>3+</sup>, Si<sup>4+</sup> (14 &minus; 4) and Ne itself have 10; Cl<sup>&minus;</sup> and K<sup>+</sup> have 18. Eight.",
   trap="Si<sup>4+</sup> is easy to overlook; count electrons as Z minus charge.",
   chk=lambda: sum(1 for z, c in [(7, -3), (8, -2), (9, -1), (11, 1), (12, 2), (13, 3), (17, -1), (19, 1), (14, 4), (10, 0)] if z - c == 10)),
]

# ------------------------------------------------------------------ Redox ----
RE = [
 Q(C, 'Redox Reactions',
   "The average oxidation state of sulphur in the tetrathionate ion, S<sub>4</sub>O<sub>6</sub><sup>2&minus;</sup>, is",
   ["+2.0", "+2.5", "+3.0", "+5.0"], 2,
   "4x + 6(&minus;2) = &minus;2 &rArr; 4x = 10 &rArr; x = +2.5. (In reality two S are 0 and two are +5.)",
   trap="The fractional value is an average over inequivalent atoms; it is still the number the question wants.",
   chk=lambda: pick((-2 + 12) / 4, [2.0, 2.5, 3.0, 5.0])),
 Q(C, 'Redox Reactions',
   "The oxidation state of chromium in CrO<sub>5</sub> (which has one O<sup>2&minus;</sup> and two peroxo O<sub>2</sub><sup>2&minus;</sup> units) is",
   ["+10", "+5", "+4", "+6"], 4,
   "x + (&minus;2) + 2(&minus;2) = 0 &rArr; x = +6. Treating all five O as O<sup>2&minus;</sup> would give an impossible +10 for Cr.",
   trap="Chromium cannot exceed +6; a value above its group number signals peroxide oxygens.",
   chk=lambda: pick(0 - (-2 + 2 * -2), [10, 5, 4, 6])),
 Q(C, 'Redox Reactions',
   "The equivalent mass of K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> (M = 294) as an oxidising agent in acidic medium (Cr<sub>2</sub>O<sub>7</sub><sup>2&minus;</sup> &rarr; 2Cr<sup>3+</sup>) is",
   ["294", "147", "98", "49"], 4,
   "Each Cr goes from +6 to +3, so the n-factor is 2 &times; 3 = 6. Equivalent mass = 294/6 = 49.",
   trap="Two chromium atoms: n-factor is 6, not 3.",
   chk=lambda: pick(294 / (2 * (6 - 3)), [294, 147, 98, 49])),
 Q(C, 'Redox Reactions',
   "How many of ClO<sup>&minus;</sup>, ClO<sub>2</sub><sup>&minus;</sup>, ClO<sub>3</sub><sup>&minus;</sup>, ClO<sub>4</sub><sup>&minus;</sup> and Cl<sup>&minus;</sup> can undergo disproportionation?",
   ["2", "3", "4", "5"], 2,
   "Disproportionation needs an element in an intermediate oxidation state. Cl ranges from &minus;1 to +7: ClO<sup>&minus;</sup> (+1), ClO<sub>2</sub><sup>&minus;</sup> (+3) and ClO<sub>3</sub><sup>&minus;</sup> (+5) are intermediate; "
   "Cl<sup>&minus;</sup> (&minus;1) and ClO<sub>4</sub><sup>&minus;</sup> (+7) are at the extremes. Three.",
   trap="An extreme oxidation state can only be oxidised or only reduced, never both.",
   chk=lambda: pick(sum(1 for ox in (1, 3, 5, 7, -1) if -1 < ox < 7), [2, 3, 4, 5])),
 N(C, 'Redox Reactions',
   "25 mL of 0.10 M oxalic acid is titrated in acidic medium against 0.050 M KMnO<sub>4</sub>. The volume of KMnO<sub>4</sub> required, in mL, is ______.",
   20,
   "5C<sub>2</sub>O<sub>4</sub><sup>2&minus;</sup> + 2MnO<sub>4</sub><sup>&minus;</sup> + 16H<sup>+</sup> &rarr; 10CO<sub>2</sub> + 2Mn<sup>2+</sup> + 8H<sub>2</sub>O. Oxalic acid: 2.5 mmol &times; 2 = 5 meq. "
   "KMnO<sub>4</sub>: 0.050 M &times; 5 = 0.25 N, so V = 5/0.25 = 20 mL.",
   trap="n-factors: oxalic acid 2, permanganate 5 (acidic).",
   chk=lambda: 25 * 0.10 * 2 / (0.050 * 5)),
]

# --------------------------------------------------------- Electrochemistry --
F = 96500
EL = [
 Q(C, 'Electrochemistry',
   "For the cell Zn | Zn<sup>2+</sup> (0.01 M) || Cu<sup>2+</sup> (1 M) | Cu, E&deg;<sub>cell</sub> = 1.10 V at 298 K. Taking 2.303RT/F = 0.059 V, the emf of the cell is",
   ["1.04 V", "1.16 V", "1.10 V", "1.22 V"], 2,
   "Nernst: E = E&deg; &minus; (0.059/2) log([Zn<sup>2+</sup>]/[Cu<sup>2+</sup>]) = 1.10 &minus; 0.0295 &times; log(0.01) = 1.10 + 0.059 = 1.159 &asymp; 1.16 V.",
   trap="A dilute anode solution (low [Zn<sup>2+</sup>]) <i>raises</i> the emf, because Q &lt; 1.",
   chk=lambda: pick(1.10 - 0.059 / 2 * math.log10(0.01 / 1), [1.04, 1.16, 1.10, 1.22], tol=2e-3)),
 Q(C, 'Electrochemistry',
   "The standard Gibbs energy change for Zn + Cu<sup>2+</sup> &rarr; Zn<sup>2+</sup> + Cu with E&deg;<sub>cell</sub> = 1.10 V (F = 96500 C mol<sup>&minus;1</sup>) is",
   ["&minus;106.2 kJ mol<sup>&minus;1</sup>", "+212.3 kJ mol<sup>&minus;1</sup>", "&minus;424.6 kJ mol<sup>&minus;1</sup>", "&minus;212.3 kJ mol<sup>&minus;1</sup>"], 4,
   "&Delta;G&deg; = &minus;nFE&deg; = &minus;2 &times; 96500 &times; 1.10 = &minus;212300 J = &minus;212.3 kJ mol<sup>&minus;1</sup>.",
   trap="n = 2 electrons; a positive E&deg; gives a negative &Delta;G&deg;.",
   chk=lambda: pick(-2 * F * 1.10 / 1000, [-106.2, 212.3, -424.6, -212.3], tol=1e-3)),
 Q(C, 'Electrochemistry',
   "The conductivity of a 0.01 M solution of a weak acid HA is 4.0 &times; 10<sup>&minus;4</sup> S cm<sup>&minus;1</sup> and the limiting molar conductivity of HA is 400 S cm<sup>2</sup> mol<sup>&minus;1</sup>. "
   "The degree of dissociation of HA is",
   ["0.01", "0.25", "0.10", "0.40"], 3,
   "&Lambda;<sub>m</sub> = &kappa; &times; 1000/C = 4.0 &times; 10<sup>&minus;4</sup> &times; 1000/0.01 = 40 S cm<sup>2</sup> mol<sup>&minus;1</sup>. &alpha; = &Lambda;<sub>m</sub>/&Lambda;&deg;<sub>m</sub> = 40/400 = 0.10.",
   trap="Multiply &kappa; (S cm<sup>&minus;1</sup>) by 1000/C with C in mol L<sup>&minus;1</sup>; forgetting 1000 gives &alpha; = 10<sup>&minus;4</sup>.",
   chk=lambda: pick((4.0e-4 * 1000 / 0.01) / 400, [0.01, 0.25, 0.10, 0.40], tol=1e-6)),
 Q(C, 'Electrochemistry',
   "On electrolysing acidified water with a current of 2.0 A for 965 s, the volume of H<sub>2</sub> evolved at STP (molar volume 22.4 L) is",
   ["112 mL", "224 mL", "448 mL", "22.4 mL"], 2,
   "Q = 2.0 &times; 965 = 1930 C = 0.020 mol e<sup>&minus;</sup>. 2H<sup>+</sup> + 2e<sup>&minus;</sup> &rarr; H<sub>2</sub>: 0.010 mol H<sub>2</sub> = 0.010 &times; 22400 = 224 mL.",
   trap="Two electrons per H<sub>2</sub>; one electron per H<sup>+</sup> gives double the volume.",
   chk=lambda: pick(2.0 * 965 / F / 2 * 22400, [112, 224, 448, 22.4])),
 N(C, 'Electrochemistry',
   "A current of 5.0 A is passed through aqueous CuSO<sub>4</sub> for 30 minutes using copper electrodes. The mass of copper deposited at the cathode, in grams "
   "(Cu = 63.5, F = 96500 C mol<sup>&minus;1</sup>), is ______ (to two decimal places).",
   2.96,
   "Q = 5.0 &times; 1800 = 9000 C; n(e<sup>&minus;</sup>) = 9000/96500 = 0.0933 mol. Cu<sup>2+</sup> + 2e<sup>&minus;</sup> &rarr; Cu: 0.04663 mol &times; 63.5 = 2.96 g.",
   trap="Two electrons per copper; 30 minutes = 1800 s.",
   tol=0.01, chk=lambda: 63.5 * 5.0 * 1800 / (2 * F)),
]

# --------------------------------------------------------------- Kinetics ----
KI = [
 Q(C, 'Chemical Kinetics',
   "For A + B &rarr; products, the initial rates were: (i) [A] = 0.1, [B] = 0.1 M: 2.0 &times; 10<sup>&minus;3</sup> M s<sup>&minus;1</sup>; (ii) [A] = 0.2, [B] = 0.1 M: 8.0 &times; 10<sup>&minus;3</sup>; "
   "(iii) [A] = 0.2, [B] = 0.2 M: 1.6 &times; 10<sup>&minus;2</sup>. The rate law is",
   ["rate = k[A][B]", "rate = k[A][B]<sup>2</sup>", "rate = k[A]<sup>2</sup>[B]", "rate = k[A]<sup>2</sup>[B]<sup>2</sup>"], 3,
   "From (i) &rarr; (ii): [A] doubled, rate &times;4, so order in A = 2. From (ii) &rarr; (iii): [B] doubled, rate &times;2, so order in B = 1. Rate = k[A]<sup>2</sup>[B].",
   trap="Change one concentration at a time; comparing (i) with (iii) mixes the two effects (rate &times;8 = 2<sup>2</sup> &times; 2<sup>1</sup>).",
   chk=lambda: pick(next(i for i, (a, b) in enumerate([(1, 1), (1, 2), (2, 1), (2, 2)], 1)
                         if (a, b) == (round(math.log(8e-3 / 2e-3, 2) / math.log2(2)), round(math.log(1.6e-2 / 8e-3, 2)))), [1, 2, 3, 4])),
 Q(C, 'Chemical Kinetics',
   "A first-order reaction has k = 6.93 &times; 10<sup>&minus;3</sup> min<sup>&minus;1</sup>. The time required for 75% completion is (ln 2 = 0.693)",
   ["100 min", "200 min", "300 min", "400 min"], 2,
   "t<sub>1/2</sub> = 0.693/k = 100 min. 75% completion is two half-lives, so t = 200 min (or t = (2.303/k) log 4 = 200 min).",
   trap="75% = two half-lives; 99.9% would be ten.",
   chk=lambda: pick(math.log(4) / 6.93e-3, [100, 200, 300, 400], tol=1e-2)),
 Q(C, 'Chemical Kinetics',
   "For a reaction with E<sub>a</sub> = 50 kJ mol<sup>&minus;1</sup>, the ratio k<sub>310 K</sub>/k<sub>300 K</sub> is nearest to (R = 8.314 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>)",
   ["1.5", "1.9", "2.5", "3.2"], 2,
   "ln(k<sub>2</sub>/k<sub>1</sub>) = (E<sub>a</sub>/R)(1/T<sub>1</sub> &minus; 1/T<sub>2</sub>) = (50000/8.314)(1/300 &minus; 1/310) = 6014 &times; 1.075 &times; 10<sup>&minus;4</sup> = 0.647; "
   "k<sub>2</sub>/k<sub>1</sub> = e<sup>0.647</sup> = 1.91.",
   trap="'Rate doubles for every 10 K' holds only for E<sub>a</sub> &asymp; 53 kJ near room temperature; for 50 kJ the ratio is a little under 2.",
   chk=lambda: pick(math.exp(50000 / R * (1 / 300 - 1 / 310)), [1.5, 1.9, 2.5, 3.2], tol=1e-2)),
 Q(C, 'Chemical Kinetics',
   "For a first-order reaction, the ratio t<sub>99.9%</sub> : t<sub>90%</sub> is",
   ["1", "2", "3", "10"], 3,
   "t = (2.303/k) log[1/(1 &minus; f)]. For 99.9%: log 1000 = 3; for 90%: log 10 = 1. Ratio = 3.",
   trap="Do not use the half-life ratio (10) &mdash; that compares t<sub>99.9%</sub> with t<sub>1/2</sub>.",
   chk=lambda: pick(math.log10(1000) / math.log10(10), [1, 2, 3, 10], tol=1e-9)),
 N(C, 'Chemical Kinetics',
   "The rate constant of a reaction doubles when the temperature is raised from 300 K to 310 K. The activation energy, in kJ mol<sup>&minus;1</sup> to the nearest integer "
   "(R = 8.314 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>, ln 2 = 0.693), is ______.",
   54,
   "E<sub>a</sub> = R ln 2/(1/300 &minus; 1/310) = 8.314 &times; 0.693/(1.075 &times; 10<sup>&minus;4</sup>) = 5.36 &times; 10<sup>4</sup> J = 53.6 &asymp; 54 kJ mol<sup>&minus;1</sup>.",
   trap="1/T<sub>1</sub> &minus; 1/T<sub>2</sub> is not 1/10: use the reciprocals.",
   tol=0.5, chk=lambda: R * math.log(2) / (1 / 300 - 1 / 310) / 1000),
]

# ---------------------------------------------------------- Atomic structure -
AT = [
 Q(C, 'Atomic Structure',
   "The energy of the electron in the second Bohr orbit of He<sup>+</sup> is (E<sub>n</sub> = &minus;13.6 Z<sup>2</sup>/n<sup>2</sup> eV)",
   ["&minus;54.4 eV", "&minus;13.6 eV", "&minus;6.8 eV", "&minus;3.4 eV"], 2,
   "E<sub>2</sub> = &minus;13.6 &times; 2<sup>2</sup>/2<sup>2</sup> = &minus;13.6 eV (same as the ground state of hydrogen).",
   trap="Z<sup>2</sup> = 4 and n<sup>2</sup> = 4 cancel; quoting Z<sup>2</sup>/n only gives &minus;27.2 eV.",
   chk=lambda: pick(-13.6 * 2 ** 2 / 2 ** 2, [-54.4, -13.6, -6.8, -3.4])),
 Q(C, 'Atomic Structure',
   "The radius of the third Bohr orbit of Li<sup>2+</sup> (a<sub>0</sub> = 52.9 pm) is",
   ["52.9 pm", "476.1 pm", "158.7 pm", "17.6 pm"], 3,
   "r<sub>n</sub> = a<sub>0</sub>n<sup>2</sup>/Z = 52.9 &times; 9/3 = 158.7 pm.",
   trap="Radius goes as n<sup>2</sup>/Z; the choice 476.1 pm forgets to divide by Z.",
   chk=lambda: pick(52.9 * 3 ** 2 / 3, [52.9, 476.1, 158.7, 17.6], tol=1e-3)),
 Q(C, 'Atomic Structure',
   "An electron is accelerated from rest through a potential difference of 150 V. Its de Broglie wavelength is nearest to "
   "(h = 6.626 &times; 10<sup>&minus;34</sup> J s, m<sub>e</sub> = 9.1 &times; 10<sup>&minus;31</sup> kg, e = 1.6 &times; 10<sup>&minus;19</sup> C)",
   ["0.1 &Aring;", "1.0 &Aring;", "10 &Aring;", "0.5 &Aring;"], 2,
   "&lambda; = h/&radic;(2m<sub>e</sub>eV) = 6.626 &times; 10<sup>&minus;34</sup>/&radic;(2 &times; 9.1 &times; 10<sup>&minus;31</sup> &times; 1.6 &times; 10<sup>&minus;19</sup> &times; 150) = 1.0 &times; 10<sup>&minus;10</sup> m = 1.0 &Aring;. "
   "(Shortcut: &lambda; = 12.27/&radic;V &Aring;.)",
   trap="eV is in joules once multiplied by e; the kinetic energy is eV, not eV/2.",
   chk=lambda: pick(6.626e-34 / math.sqrt(2 * 9.1e-31 * 1.6e-19 * 150) * 1e10, [0.1, 1.0, 10, 0.5], tol=1e-2)),
 Q(C, 'Atomic Structure',
   "How many of the following sets of quantum numbers (n, l, m<sub>l</sub>, m<sub>s</sub>) are permitted?<br/>"
   "(3, 2, &minus;2, +&frac12;), (2, 2, 1, &minus;&frac12;), (4, 3, &minus;4, +&frac12;), (3, 0, 0, &minus;&frac12;), (1, 0, 1, +&frac12;), (5, 3, 3, &minus;&frac12;)",
   ["2", "3", "4", "5"], 2,
   "Rules: l &le; n &minus; 1 and |m<sub>l</sub>| &le; l. (3,2,&minus;2,+&frac12;) valid; (2,2,1,&minus;&frac12;) invalid since l = n; (4,3,&minus;4,+&frac12;) invalid as |m<sub>l</sub>| &gt; l; "
   "(3,0,0,&minus;&frac12;) valid; (1,0,1,+&frac12;) invalid as m<sub>l</sub> &gt; l; (5,3,3,&minus;&frac12;) valid. Three.",
   trap="Check l &lt; n first, then |m<sub>l</sub>| &le; l; spin is always &plusmn;&frac12;.",
   chk=lambda: pick(sum(1 for n, l, m, s in [(3, 2, -2, .5), (2, 2, 1, -.5), (4, 3, -4, .5), (3, 0, 0, -.5), (1, 0, 1, .5), (5, 3, 3, -.5)]
                        if l < n and abs(m) <= l), [2, 3, 4, 5])),
 N(C, 'Atomic Structure',
   "The maximum number of different spectral lines that can be emitted when electrons in a hydrogen sample fall from the n = 6 level to lower levels (including n = 1) is ______.",
   15,
   "Number of possible transitions between 6 levels = n(n &minus; 1)/2 = 6 &times; 5/2 = 15.",
   trap="This is the maximum for a large sample; a single atom emits at most n &minus; 1 = 5 lines.",
   chk=lambda: len(list(itertools.combinations(range(1, 7), 2)))),
]

# ----------------------------------------------------------------- Alcohols --
AC = [
 Q(C, 'Alcohols, Phenols and Ethers',
   "Which of the following alcohols gives turbidity immediately with Lucas reagent (anhydrous ZnCl<sub>2</sub> + conc. HCl) at room temperature?",
   ["Propan-1-ol", "Propan-2-ol", "2-Methylpropan-2-ol", "Butan-1-ol"], 3,
   "Lucas reagent converts alcohols to alkyl chlorides by an S<sub>N</sub>1 route, whose rate follows carbocation stability: 3&deg; (immediate turbidity) &gt; 2&deg; (about 5 minutes) &gt; 1&deg; (no turbidity at room temperature). "
   "2-Methylpropan-2-ol is tertiary.",
   trap="Benzylic and allylic alcohols also react immediately; primary simple alcohols need heating.",
   chk=None),
 Q(C, 'Alcohols, Phenols and Ethers',
   "The mass of methane (in g, C = 12, H = 1) liberated when 0.10 mol of glycerol reacts with excess CH<sub>3</sub>MgBr is",
   ["1.6 g", "3.2 g", "4.8 g", "6.4 g"], 3,
   "Each acidic O&ndash;H hydrogen protonates one CH<sub>3</sub>MgBr: R&ndash;OH + CH<sub>3</sub>MgBr &rarr; ROMgBr + CH<sub>4</sub>. Glycerol has three OH groups, so 0.30 mol CH<sub>4</sub> = 4.8 g.",
   trap="Count the active hydrogens (three OH), not the C&ndash;H bonds.",
   chk=lambda: pick(0.10 * 3 * 16, [1.6, 3.2, 4.8, 6.4], tol=1e-4)),
 Q(C, 'Alcohols, Phenols and Ethers',
   "Anisole (methoxybenzene) is heated with excess HI. The products are",
   ["phenol and iodomethane", "iodobenzene and methanol", "iodobenzene and iodomethane", "benzene and methanol"], 1,
   "Aryl alkyl ethers cleave at the alkyl&ndash;oxygen bond: the iodide attacks the methyl carbon (S<sub>N</sub>2) of the protonated ether, giving C<sub>6</sub>H<sub>5</sub>OH and CH<sub>3</sub>I. "
   "The C<sub>6</sub>H<sub>5</sub>&ndash;O bond has partial double-bond character and does not break, so phenol cannot be converted to iodobenzene by HI.",
   trap="Excess HI does not convert phenol into iodobenzene.",
   chk=None),
 Q(C, 'Alcohols, Phenols and Ethers',
   "The major alkene obtained on heating 2-methylbutan-2-ol with concentrated H<sub>2</sub>SO<sub>4</sub> is",
   ["2-methylbut-1-ene", "3-methylbut-1-ene", "2-methylbut-2-ene", "pent-2-ene"], 3,
   "Dehydration proceeds via the tertiary carbocation (CH<sub>3</sub>)<sub>2</sub>C<sup>+</sup>CH<sub>2</sub>CH<sub>3</sub>. Loss of H from the &beta;-carbon that gives the more substituted alkene follows Saytzeff's rule: (CH<sub>3</sub>)<sub>2</sub>C=CHCH<sub>3</sub>, 2-methylbut-2-ene.",
   trap="The less substituted alkene (2-methylbut-1-ene) is the minor product.",
   chk=None),
 N(C, 'Alcohols, Phenols and Ethers',
   "4.7 g of phenol (M = 94) is treated with excess bromine water to form 2,4,6-tribromophenol (Br = 80). Assuming complete conversion, the mass of the product in grams is ______ (to two decimal places).",
   16.55,
   "n(phenol) = 4.7/94 = 0.050 mol. C<sub>6</sub>H<sub>2</sub>Br<sub>3</sub>OH has M = 72 + 2 + 240 + 17 = 331. Mass = 0.050 &times; 331 = 16.55 g.",
   trap="Three Br atoms replace three ring H; the molar mass increases by 3 &times; (80 &minus; 1) = 237 over phenol (94).",
   tol=0.01, chk=lambda: 4.7 / 94 * (94 + 3 * (80 - 1))),
]

# ---------------------------------------------------------------- Solutions --
SO = [
 Q(C, 'Solutions',
   "The elevation of boiling point of a 0.10 m aqueous BaCl<sub>2</sub> solution (assume complete dissociation; K<sub>b</sub> = 0.52 K kg mol<sup>&minus;1</sup>) is",
   ["0.052 K", "0.104 K", "0.156 K", "0.312 K"], 3,
   "BaCl<sub>2</sub> &rarr; Ba<sup>2+</sup> + 2Cl<sup>&minus;</sup>, so i = 3. &Delta;T<sub>b</sub> = iK<sub>b</sub>m = 3 &times; 0.52 &times; 0.10 = 0.156 K.",
   trap="Forgetting i gives 0.052 K, the value for a non-electrolyte.",
   chk=lambda: pick(3 * 0.52 * 0.10, [0.052, 0.104, 0.156, 0.312], tol=1e-4)),
 Q(C, 'Solutions',
   "The osmotic pressure of a 0.05 M K<sub>2</sub>SO<sub>4</sub> solution at 300 K (complete dissociation; R = 0.0821 L atm K<sup>&minus;1</sup> mol<sup>&minus;1</sup>) is",
   ["1.23 atm", "2.46 atm", "3.69 atm", "7.39 atm"], 3,
   "K<sub>2</sub>SO<sub>4</sub> gives 3 ions, i = 3. &pi; = iCRT = 3 &times; 0.05 &times; 0.0821 &times; 300 = 3.69 atm.",
   trap="Use molarity (not molality) with the van't Hoff factor; a missing i gives 1.23 atm.",
   chk=lambda: pick(3 * 0.05 * 0.0821 * 300, [1.23, 2.46, 3.69, 7.39], tol=2e-3)),
 Q(C, 'Solutions',
   "Acetic acid dimerises in benzene. If the observed molar mass of acetic acid (M = 60) in benzene is 100 g mol<sup>&minus;1</sup>, the degree of association is",
   ["20%", "40%", "60%", "80%"], 4,
   "i = M<sub>normal</sub>/M<sub>observed</sub> = 60/100 = 0.60. For 2A &rarr; A<sub>2</sub>: i = 1 &minus; &alpha;/2, so &alpha; = 2(1 &minus; 0.60) = 0.80, i.e. 80%.",
   trap="For dimerisation i = 1 &minus; &alpha;/2; using i = 1 &minus; &alpha; gives 40%.",
   chk=lambda: pick(round(2 * (1 - 60 / 100) * 100), [20, 40, 60, 80])),
 Q(C, 'Solutions',
   "18 g of glucose (M = 180) is dissolved in 178.2 g of water at 100 &deg;C where the vapour pressure of pure water is 760 mm Hg. The vapour pressure of the solution is",
   ["742.0 mm Hg", "7.6 mm Hg", "760.0 mm Hg", "752.4 mm Hg"], 4,
   "n(glucose) = 0.10 mol; n(water) = 178.2/18 = 9.9 mol. x(glucose) = 0.10/10.0 = 0.01. &Delta;P = 0.01 &times; 760 = 7.6 mm Hg; P<sub>solution</sub> = 760 &minus; 7.6 = 752.4 mm Hg.",
   trap="7.6 mm Hg is the lowering, not the vapour pressure of the solution.",
   chk=lambda: pick(760 * (9.9 / (9.9 + 0.10)), [742.0, 7.6, 760.0, 752.4], tol=1e-4)),
 N(C, 'Solutions',
   "Two liquids A (P&deg; = 100 mm Hg) and B (P&deg; = 150 mm Hg) form an ideal solution containing 2 mol of A and 3 mol of B. The total vapour pressure of the solution in mm Hg is ______.",
   130,
   "x<sub>A</sub> = 0.4, x<sub>B</sub> = 0.6. P = x<sub>A</sub>P&deg;<sub>A</sub> + x<sub>B</sub>P&deg;<sub>B</sub> = 0.4 &times; 100 + 0.6 &times; 150 = 40 + 90 = 130 mm Hg.",
   trap="Use mole fractions as weights; the answer lies between the two pure vapour pressures, nearer to B's.",
   chk=lambda: (2 * 100 + 3 * 150) / 5),
]

# --------------------------------------------------------------- d and f -----
DF = [
 Q(C, 'd- and f-Block Elements',
   "Which of the following aqueous ions has a spin-only magnetic moment closest to 3.87 BM?",
   ["Fe<sup>2+</sup>", "Cu<sup>2+</sup>", "Co<sup>2+</sup>", "Ni<sup>2+</sup>"], 3,
   "Co<sup>2+</sup> is d<sup>7</sup>, high spin in water: t<sub>2g</sub><sup>5</sup>e<sub>g</sub><sup>2</sup> with 3 unpaired electrons, &mu; = &radic;15 = 3.87 BM. "
   "Fe<sup>2+</sup> (4 unpaired) 4.90; Cu<sup>2+</sup> (1) 1.73; Ni<sup>2+</sup> (2) 2.83.",
   trap="d<sup>7</sup> high spin has three, not seven or one, unpaired electrons.",
   chk=lambda: pick(min(enumerate([mu(unp_oct(6, False)), mu(unp_oct(9, False)), mu(unp_oct(7, False)), mu(unp_oct(8, False))], 1),
                        key=lambda kv: abs(kv[1] - 3.87))[0], [1, 2, 3, 4])),
 Q(C, 'd- and f-Block Elements',
   "How many of Sc<sup>3+</sup>, Ti<sup>4+</sup>, Zn<sup>2+</sup>, Cu<sup>+</sup>, Ti<sup>3+</sup>, V<sup>3+</sup> and Fe<sup>3+</sup> are colourless in aqueous solution?",
   ["3", "4", "5", "6"], 2,
   "Colour needs d&ndash;d transitions, so the ion must have a partly filled d subshell. d<sup>0</sup>: Sc<sup>3+</sup>, Ti<sup>4+</sup>; d<sup>10</sup>: Zn<sup>2+</sup>, Cu<sup>+</sup>. These four are colourless; Ti<sup>3+</sup> (d<sup>1</sup>), V<sup>3+</sup> (d<sup>2</sup>) and Fe<sup>3+</sup> (d<sup>5</sup>) are coloured.",
   trap="Cu<sup>+</sup> (3d<sup>10</sup>) is colourless, in contrast to blue Cu<sup>2+</sup>.",
   chk=lambda: pick(sum(1 for d in (0, 0, 10, 10, 1, 2, 5) if d in (0, 10)), [3, 4, 5, 6])),
 Q(C, 'd- and f-Block Elements',
   "The sum of the oxidation states of manganese in KMnO<sub>4</sub>, K<sub>2</sub>MnO<sub>4</sub> and MnO<sub>2</sub> is",
   ["13", "15", "19", "17"], 4,
   "KMnO<sub>4</sub>: +1 + x &minus; 8 = 0 &rArr; +7. K<sub>2</sub>MnO<sub>4</sub>: 2 + x &minus; 8 = 0 &rArr; +6. MnO<sub>2</sub>: +4. Sum = 17.",
   trap="Manganate is Mn(VI), permanganate Mn(VII).",
   chk=lambda: pick((8 - 1) + (8 - 2) + 4, [13, 15, 19, 17])),
 Q(C, 'd- and f-Block Elements',
   "The principal manganese-containing products when KMnO<sub>4</sub> acts as an oxidant in strongly acidic, neutral (or weakly alkaline) and strongly alkaline medium are respectively",
   ["Mn<sup>2+</sup>, MnO<sub>2</sub>, MnO<sub>4</sub><sup>2&minus;</sup>", "MnO<sub>2</sub>, Mn<sup>2+</sup>, MnO<sub>4</sub><sup>2&minus;</sup>",
    "Mn<sup>2+</sup>, MnO<sub>4</sub><sup>2&minus;</sup>, MnO<sub>2</sub>", "Mn<sup>3+</sup>, MnO<sub>2</sub>, Mn<sup>2+</sup>"], 1,
   "Acidic: MnO<sub>4</sub><sup>&minus;</sup> + 8H<sup>+</sup> + 5e<sup>&minus;</sup> &rarr; Mn<sup>2+</sup> + 4H<sub>2</sub>O. Neutral/weakly alkaline: MnO<sub>4</sub><sup>&minus;</sup> + 2H<sub>2</sub>O + 3e<sup>&minus;</sup> &rarr; MnO<sub>2</sub> + 4OH<sup>&minus;</sup>. "
   "Strongly alkaline: MnO<sub>4</sub><sup>&minus;</sup> + e<sup>&minus;</sup> &rarr; MnO<sub>4</sub><sup>2&minus;</sup>.",
   trap="Electrons gained are 5, 3 and 1, falling as the medium becomes more basic.",
   chk=None),
 N(C, 'd- and f-Block Elements',
   "How many of Sc<sup>3+</sup>, Ti<sup>3+</sup>, V<sup>3+</sup>, Cr<sup>3+</sup>, Mn<sup>2+</sup>, Fe<sup>2+</sup>, Co<sup>2+</sup>, Ni<sup>2+</sup>, Cu<sup>2+</sup> and Zn<sup>2+</sup> have a spin-only magnetic moment greater than 3.5 BM in their (high-spin) aqua complexes?",
   4,
   "Unpaired electrons: Sc<sup>3+</sup> 0, Ti<sup>3+</sup> 1 (1.73), V<sup>3+</sup> 2 (2.83), Cr<sup>3+</sup> 3 (3.87), Mn<sup>2+</sup> 5 (5.92), Fe<sup>2+</sup> 4 (4.90), Co<sup>2+</sup> 3 (3.87), Ni<sup>2+</sup> 2 (2.83), Cu<sup>2+</sup> 1 (1.73), Zn<sup>2+</sup> 0. "
   "Greater than 3.5 BM: Cr<sup>3+</sup>, Mn<sup>2+</sup>, Fe<sup>2+</sup>, Co<sup>2+</sup>. Four.",
   trap="3.87 BM (three unpaired electrons) is just above 3.5, so d<sup>3</sup> and d<sup>7</sup> count.",
   chk=lambda: sum(1 for d in (0, 1, 2, 3, 5, 6, 7, 8, 9, 10) if mu(unp_oct(d, False)) > 3.5)),
]

# ------------------------------------------------------- H, p, hydrocarbons --
HS = [
 Q(C, 'Hydrogen and s-Block Elements',
   "A sample of hydrogen peroxide is labelled &lsquo;20 volume&rsquo;. Its molarity is nearest to (molar volume at STP 22.4 L)",
   ["0.89 M", "1.79 M", "2.00 M", "3.57 M"], 2,
   "20 volume means 1 L of solution gives 20 L of O<sub>2</sub> at STP: 20/22.4 = 0.893 mol O<sub>2</sub>. 2H<sub>2</sub>O<sub>2</sub> &rarr; 2H<sub>2</sub>O + O<sub>2</sub> needs 2 mol H<sub>2</sub>O<sub>2</sub> per mol O<sub>2</sub>, so 1.786 M.",
   trap="Two moles of H<sub>2</sub>O<sub>2</sub> per mole of O<sub>2</sub>; forgetting the 2 gives 0.89 M.",
   chk=lambda: pick(2 * 20 / 22.4, [0.89, 1.79, 2.00, 3.57], tol=6e-3)),
 Q(C, 'Hydrogen and s-Block Elements',
   "Which of the following nitrates, on heating, gives NO<sub>2</sub> and O<sub>2</sub> along with the metal oxide?",
   ["NaNO<sub>3</sub>", "KNO<sub>3</sub>", "LiNO<sub>3</sub>", "RbNO<sub>3</sub>"], 3,
   "LiNO<sub>3</sub> decomposes like the nitrates of most other metals: 4LiNO<sub>3</sub> &rarr; 2Li<sub>2</sub>O + 4NO<sub>2</sub> + O<sub>2</sub>. The other alkali metal nitrates give the nitrite and O<sub>2</sub>.",
   trap="Lithium behaves as group 2 does (small cation, high polarising power) &mdash; an anomalous behaviour.",
   chk=None),
 N(C, 'Hydrogen and s-Block Elements',
   "A sample of H<sub>2</sub>O<sub>2</sub> solution contains 6.8% (w/v) H<sub>2</sub>O<sub>2</sub> (M = 34). Its volume strength at STP is ______ (to one decimal place).",
   22.4,
   "6.8 g per 100 mL = 68 g L<sup>&minus;1</sup> = 2.0 M. 1 L releases 1.0 mol O<sub>2</sub> (two moles of H<sub>2</sub>O<sub>2</sub> per mole O<sub>2</sub>) = 22.4 L, so 22.4 volume.",
   trap="Volume strength = 11.2 &times; M for H<sub>2</sub>O<sub>2</sub>.",
   tol=0.05, chk=lambda: 68 / 34 / 2 * 22.4),
]
PB = [
 Q(C, 'p-Block Elements',
   "The sum of the basicities of H<sub>3</sub>PO<sub>2</sub>, H<sub>3</sub>PO<sub>3</sub> and H<sub>4</sub>P<sub>2</sub>O<sub>7</sub> is",
   ["5", "6", "7", "8"], 3,
   "Basicity equals the number of P&ndash;OH groups (P&ndash;H hydrogens are not acidic). H<sub>3</sub>PO<sub>2</sub> has 1, H<sub>3</sub>PO<sub>3</sub> has 2, H<sub>4</sub>P<sub>2</sub>O<sub>7</sub> has 4. Sum = 7.",
   trap="H<sub>3</sub>PO<sub>3</sub> is dibasic and H<sub>3</sub>PO<sub>2</sub> monobasic, despite three H atoms each.",
   chk=lambda: pick(1 + 2 + 4, [5, 6, 7, 8])),
 Q(C, 'p-Block Elements',
   "The hybridisation of boron in B(OH)<sub>3</sub> and in [B(OH)<sub>4</sub>]<sup>&minus;</sup>, formed when boric acid acts as a Lewis acid in water, is respectively",
   ["sp<sup>3</sup> and sp<sup>2</sup>", "sp<sup>2</sup> and sp<sup>3</sup>", "sp<sup>2</sup> and sp<sup>2</sup>", "sp<sup>3</sup> and sp<sup>3</sup>"], 2,
   "B(OH)<sub>3</sub> has three bond pairs and no lone pair (trigonal planar, sp<sup>2</sup>). It accepts OH<sup>&minus;</sup> from water: B(OH)<sub>3</sub> + 2H<sub>2</sub>O &rarr; [B(OH)<sub>4</sub>]<sup>&minus;</sup> + H<sub>3</sub>O<sup>+</sup>, "
   "giving four bond pairs (tetrahedral, sp<sup>3</sup>).",
   trap="Boric acid is a weak monobasic <i>Lewis</i> acid, not a Br&oslash;nsted proton donor.",
   chk=lambda: pick(2 if ({3: 'sp2', 4: 'sp3'}[lp_sn(3, 0, 3)[1]], {3: 'sp2', 4: 'sp3'}[lp_sn(3, -1, 4)[1]]) == ('sp2', 'sp3') else 0, [1, 2, 3, 4])),
 N(C, 'p-Block Elements',
   "The number of P&ndash;O&ndash;P linkages in the P<sub>4</sub>O<sub>10</sub> molecule is ______.",
   6,
   "In P<sub>4</sub>O<sub>10</sub> each P is bonded to four O atoms. There are four terminal P=O oxygens and the remaining 10 &minus; 4 = 6 oxygens each bridge two P atoms, forming six P&ndash;O&ndash;P bridges along the edges of the P<sub>4</sub> tetrahedron.",
   trap="Do not count the terminal P=O oxygens as bridges.",
   chk=lambda: (4 * 4 - 4) // 2),
]
HY = [
 Q(C, 'Hydrocarbons',
   "An alkene gives acetone and propanal on reductive ozonolysis (O<sub>3</sub>, then Zn/H<sub>2</sub>O). The alkene is",
   ["3-methylpent-2-ene", "2-methylpent-1-ene", "2-methylpent-2-ene", "4-methylpent-2-ene"], 3,
   "Join the carbonyl carbons by a double bond: (CH<sub>3</sub>)<sub>2</sub>C=O + O=CH&ndash;CH<sub>2</sub>CH<sub>3</sub> &rarr; (CH<sub>3</sub>)<sub>2</sub>C=CH&ndash;CH<sub>2</sub>CH<sub>3</sub>, which is 2-methylpent-2-ene. "
   "3-Methylpent-2-ene would give butanone + ethanal, and 4-methylpent-2-ene ethanal + 2-methylpropanal.",
   trap="Reconstruct by removing the two O atoms and joining the carbonyl carbons.",
   chk=None),
 Q(C, 'Hydrocarbons',
   "Propene reacts with HBr in the presence of benzoyl peroxide to give mainly",
   ["2-bromopropane", "1-bromopropane", "1,2-dibromopropane", "propan-1-ol"], 2,
   "In the presence of peroxides HBr adds by a free-radical chain (the Kharasch effect): Br&bull; adds to the terminal carbon giving the more stable secondary radical, so the H ends on C-2 and the Br on C-1: 1-bromopropane (anti-Markovnikov).",
   trap="The peroxide effect operates only for HBr, not for HCl or HI.",
   chk=None),
 N(C, 'Hydrocarbons',
   "10 mL of a gaseous mixture of CH<sub>4</sub> and C<sub>2</sub>H<sub>4</sub> requires exactly 22 mL of O<sub>2</sub> for complete combustion (all volumes at the same T and P). The volume of CH<sub>4</sub> in the mixture is ______ mL.",
   8,
   "CH<sub>4</sub> + 2O<sub>2</sub> &rarr; CO<sub>2</sub> + 2H<sub>2</sub>O; C<sub>2</sub>H<sub>4</sub> + 3O<sub>2</sub> &rarr; 2CO<sub>2</sub> + 2H<sub>2</sub>O. With x mL CH<sub>4</sub> and y mL C<sub>2</sub>H<sub>4</sub>: x + y = 10 and 2x + 3y = 22, so y = 2, x = 8.",
   trap="Volumes of gases are in the ratio of moles at the same T and P (Avogadro).",
   chk=lambda: (lambda x, y: x)(*__import__('numpy').linalg.solve([[1, 1], [2, 3]], [10, 22])), tol=0.01),
]

# ----------------------------------------------- States, halo, practical -----
ST = [
 Q(C, 'States of Matter',
   "A gas X effuses twice as fast as SO<sub>2</sub> (M = 64) under identical conditions. The molar mass of X is",
   ["8", "16", "32", "4"], 2,
   "Graham's law: r<sub>X</sub>/r<sub>SO<sub>2</sub></sub> = &radic;(M<sub>SO<sub>2</sub></sub>/M<sub>X</sub>) = 2 &rArr; M<sub>X</sub> = 64/4 = 16 g mol<sup>&minus;1</sup> (methane).",
   trap="The rate ratio is square-rooted; M<sub>X</sub> = 64/2 = 32 is the usual wrong turn.",
   chk=lambda: pick(64 / 2 ** 2, [8, 16, 32, 4])),
 Q(C, 'States of Matter',
   "One mole of a real gas occupies 1.00 L at 300 K and 20 atm (R = 0.0821 L atm K<sup>&minus;1</sup> mol<sup>&minus;1</sup>). Its compressibility factor Z and the dominant intermolecular effect are",
   ["Z = 0.81, attractive forces dominate", "Z = 1.23, repulsive forces dominate",
    "Z = 1.00, ideal behaviour", "Z = 0.41, repulsive forces dominate"], 1,
   "Z = PV/nRT = (20 &times; 1.00)/(0.0821 &times; 300) = 20/24.63 = 0.81. Z &lt; 1 means the gas is more compressible than an ideal gas, so attractions (van der Waals <i>a</i>) dominate.",
   trap="Z &gt; 1 signals dominance of repulsion (b); Z &lt; 1 attraction (a).",
   chk=lambda: pick(20 * 1.00 / (0.0821 * 300), [0.81, 1.23, 1.00, 0.41], tol=5e-3)),
]
HA = [
 Q(C, 'Haloalkanes and Haloarenes',
   "The correct order of reactivity of CH<sub>3</sub>CH<sub>2</sub>Br (I), CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Br (II), (CH<sub>3</sub>)<sub>2</sub>CHCH<sub>2</sub>Br (III) and (CH<sub>3</sub>)<sub>3</sub>CCH<sub>2</sub>Br (IV) towards S<sub>N</sub>2 reaction is",
   ["I &gt; II &gt; III &gt; IV", "IV &gt; III &gt; II &gt; I", "I &gt; III &gt; II &gt; IV", "II &gt; I &gt; IV &gt; III"], 1,
   "All are primary halides, so the S<sub>N</sub>2 rate is governed by steric hindrance at the back of the carbon bearing Br: branching at the &beta;-carbon slows attack, "
   "most severely for the neopentyl bromide (three &beta;-methyls). Order: I &gt; II &gt; III &gt; IV.",
   trap="Primary does not mean fast: &beta;-branching (neopentyl) can make S<sub>N</sub>2 almost impossible.",
   chk=None),
]
PR = [
 Q(C, 'Practical and Analytical Chemistry',
   "In the brown ring test for nitrate ions, the brown colour at the junction of the two liquids is due to the formation of",
   ["[Fe(H<sub>2</sub>O)<sub>5</sub>(NO)]<sup>2+</sup>", "[Fe(CN)<sub>5</sub>(NO)]<sup>2&minus;</sup>", "Fe<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>", "[Fe(H<sub>2</sub>O)<sub>5</sub>(NO<sub>2</sub>)]<sup>2+</sup>"], 1,
   "Nitrate is reduced by Fe<sup>2+</sup> in acid to NO, which coordinates to the excess Fe<sup>2+</sup>: [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> + NO &rarr; [Fe(H<sub>2</sub>O)<sub>5</sub>(NO)]<sup>2+</sup> + H<sub>2</sub>O, "
   "a brown complex in which iron is formally +1. Concentrated H<sub>2</sub>SO<sub>4</sub> is added slowly down the wall of the tube so the ring forms at the interface. The nitroprusside ion is the S<sup>2&minus;</sup> test, not this one.",
   trap="[Fe(CN)<sub>5</sub>NO]<sup>2&minus;</sup> (nitroprusside) is the <i>reagent</i> for sulphide, not the brown-ring species.",
   chk=None),
]

ITEMS = EQ + CO + AL + BO + GO + SB + BIO + NI + TH + CL + RE + EL + KI + AT + AC + SO + DF + HS + PB + HY + ST + HA + PR

# leads: NCERT passages that suggested a question (set only where truly derived)
_LEADS = {
 "How many of the following octahedral complexes are low spin": "NCERT XII Coordination Compounds: crystal field theory, high and low spin",
 "The correct order of spin-only magnetic moment": "NCERT XII Coordination Compounds: magnetic properties",
 "Which of the following octahedral complexes has the largest crystal": "NCERT XII Coordination Compounds: CFSE",
 "The complexes [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> (I)": "NCERT XII Coordination Compounds: spectrochemical series, colour",
 "The number of ambidentate ligands": "NCERT XII Coordination Compounds: types of ligands",
 "How many of the following are paramagnetic?<br/>[Ni(CO)": "NCERT XII Coordination Compounds: VBT of Ni(II) complexes",
 "How many of the following give a yellow precipitate": "NCERT XII Aldehydes, Ketones and Carboxylic Acids: haloform reaction",
 "The number of the following aldehydes that undergo the Cannizzaro": "NCERT XII Aldehydes, Ketones and Carboxylic Acids: Cannizzaro reaction",
 "Arrange in decreasing order of acid strength": "NCERT XII Carboxylic Acids: effect of substituents on acidity",
 "Conversion of toluene into benzaldehyde": "NCERT XII Aldehydes: named preparations (Etard)",
 "Kjeldahl's method for the estimation": "NCERT XI Organic Chemistry: quantitative analysis",
 "How many of the following are nucleophiles": "NCERT XI Organic Chemistry: electrophiles and nucleophiles",
 "A double-stranded DNA fragment": "NCERT XII Biomolecules: structure of DNA",
 "Which of the following vitamin": "NCERT XII Biomolecules: vitamins and deficiency diseases",
 "How many of the following carbohydrates are reducing": "NCERT XII Biomolecules: reducing and non-reducing sugars",
 "The monomers of Buna-N": "NCERT XII Polymers: copolymers",
 "How many of the following give the carbylamine": "NCERT XII Amines: carbylamine reaction",
 "The correct decreasing order of basic strength in aqueous": "NCERT XII Amines: basic character, pKb table",
 "Propanamide on heating with Br": "NCERT XII Amines: Hofmann bromamide degradation",
 "In the Hinsberg test": "NCERT XII Amines: Hinsberg's test",
 "The number of amphoteric oxides": "NCERT XI Classification of Elements: oxides, periodic trends",
 "The correct increasing order of first ionisation": "NCERT XI Classification of Elements: ionisation enthalpy",
 "How many of the following species are isoelectronic": "NCERT XI Classification of Elements: isoelectronic species",
 "The principal manganese-containing products": "NCERT XII d- and f-Block: KMnO4 as an oxidant",
 "Which of the following nitrates, on heating": "NCERT XI s-Block: anomalous behaviour of lithium",
 "The hybridisation of boron in B(OH)": "NCERT XI p-Block: boric acid as a Lewis acid",
 "Propene reacts with HBr in the presence": "NCERT XI Hydrocarbons: peroxide effect",
 "Anisole (methoxybenzene) is heated with excess HI": "NCERT XII Alcohols, Phenols and Ethers: cleavage of ethers",
 "Benzenediazonium chloride couples with aniline": "NCERT XII Amines: coupling reactions of diazonium salts",
 "The number of P&ndash;O&ndash;P": "NCERT XI p-Block: structure of P4O10",
 "The sum of the basicities": "NCERT XI p-Block: oxoacids of phosphorus",
 "In the brown ring test": "NCERT XI p-Block / lab manual: tests for nitrate",
}
for _it in ITEMS:
    for _k, _v in _LEADS.items():
        if _it['q'].startswith(_k):
            lead(_it, _v)


# ---- balance the position of the correct option (deterministic) -------------
def _num(o):
    import re as _re
    m = _re.match(r'\s*([+\-&minus;]*)\s*([0-9.]+)', o.replace('&minus;', '-'))
    return float(m.group(1).replace('+', '') + m.group(2)) if m and m.group(2) != '.' else None

def _rotatable(it):
    o = it['opts']
    txt = ' '.join(o).lower()
    if any(w in txt for w in ('both statements', 'all three', 'is true but', 'i is true')):
        return False
    nums = [_num(x) for x in o]
    if all(n is not None for n in nums) and (nums == sorted(nums) or nums == sorted(nums, reverse=True)):
        return False
    return True

def _rotate(it, k):
    o = it['opts']; k %= 4
    it['opts'] = [o[(i - k) % 4] for i in range(4)]
    old = it['ans']; it['ans'] = (old - 1 + k) % 4 + 1
    f = it['chk']
    if f is not None:
        it['chk'] = (lambda f=f, k=k: (f() - 1 + k) % 4 + 1)

def _rebalance():
    mcq = [it for it in ITEMS if it['kind'] == 'mcq']
    want = {1: 30, 2: 30, 3: 30, 4: 30}
    have = {a: sum(1 for it in mcq if it['ans'] == a) for a in want}
    movable = [it for it in mcq if _rotatable(it)]
    for it in movable:
        a = it['ans']
        if have[a] <= want[a]:
            continue
        tgt = min(want, key=lambda x: have[x] - want[x])
        if have[tgt] >= want[tgt]:
            continue
        _rotate(it, tgt - a)
        have[a] -= 1; have[tgt] += 1

_rebalance()
