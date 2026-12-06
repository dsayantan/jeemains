# -*- coding: utf-8 -*-
"""Mock Paper 1 -- Chemistry.  20 Section A + 5 Section B."""
import math
from paper_lib import Q, N, pick

C = 'Chemistry'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(C, 'Equilibrium',
   "For the reaction N&#8322;(g) + 3H&#8322;(g) &#8652; 2NH&#8323;(g), "
   "&Delta;H is negative. The yield of ammonia is increased by",
   ["raising the temperature and lowering the pressure",
    "lowering the temperature and raising the pressure",
    "raising both the temperature and the pressure",
    "adding a catalyst"], 2,
   "The forward reaction is exothermic, so cooling drives it forward; and it "
   "goes from 4 moles of gas to 2, so compressing drives it forward as well. A "
   "catalyst speeds both directions equally and moves no equilibrium.",
   trap="In practice Haber runs <i>hot</i>, because at low temperature the rate "
        "is hopeless. The question asks about yield, not about what a plant "
        "actually does."),
 Q(C, 'Equilibrium',
   "The pH of a 0.01 M solution of a weak monobasic acid with "
   "K<sub>a</sub> = 1.0 &times; 10&#8315;&#8310; is",
   ["2", "4", "6", "8"], 2,
   "[H&#8314;] = &radic;(K<sub>a</sub>C) = &radic;(10&#8315;&#8310; &times; "
   "10&#8315;&sup2;) = &radic;(10&#8315;&#8312;) = 10&#8315;&#8308; M, so "
   "pH = 4.",
   trap="&radic;(K<sub>a</sub>C) is valid only when the acid is weak enough "
        "that C &minus; x &asymp; C. Here &alpha; is 1%, so it is safe.",
   chk=lambda: pick(-math.log10((1e-6*1e-2)**0.5), [2, 4, 6, 8])),
 Q(C, 'Equilibrium',
   "A buffer is made by mixing equal volumes of 0.2 M CH&#8323;COOH and 0.2 M "
   "CH&#8323;COONa. Given pK<sub>a</sub> = 4.74, the pH of the buffer is",
   ["4.74", "5.04", "4.44", "7.00"], 1,
   "Henderson&ndash;Hasselbalch: pH = pK<sub>a</sub> + log([salt]/[acid]). "
   "Equal volumes of equal concentrations give a ratio of 1, whose log is zero.",
   trap="Mixing halves both concentrations equally, so the <i>ratio</i> is "
        "untouched. A buffer's pH does not change on dilution, which is most of "
        "the point of one.",
   chk=lambda: pick(4.74 + math.log10(1.0), [4.74, 5.04, 4.44, 7.00])),
 Q(C, 'Coordination Compounds',
   "The IUPAC name of [Co(NH&#8323;)&#8325;Cl]Cl&#8322; is",
   ["pentaamminechloridocobalt(III) chloride",
    "pentaamminechloridocobalt(II) chloride",
    "chloridopentaamminecobalt(III) chloride",
    "pentaamminechlorocobaltous dichloride"], 1,
   "Ligands are named alphabetically &mdash; ammine before chlorido &mdash; "
   "ignoring the multiplying prefix. The oxidation state follows from the "
   "charges: x + 0(5) + (&minus;1) = +2, so x = +3.",
   trap="Alphabetical order uses the ligand's own name, so <i>penta</i>ammine "
        "files under A. That rules out option 3."),
 Q(C, 'Coordination Compounds',
   "The number of unpaired electrons in [Fe(CN)&#8326;]&sup3;&#8315; is "
   "(atomic number of Fe = 26)",
   ["1", "3", "5", "0"], 1,
   "Fe&sup3;&#8314; is d&#8309;. CN&#8315; is a strong-field ligand, so the "
   "complex is low spin: t<sub>2g</sub>&#8309; e<sub>g</sub>&#8304;, leaving "
   "exactly one unpaired electron.",
   trap="The same ion with a weak-field ligand, as in [FeF&#8326;]&sup3;&#8315;, "
        "is high spin with five unpaired electrons. The ligand decides, not the "
        "metal."),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "According to VSEPR theory, the shape of the ClF&#8323; molecule is",
   ["trigonal planar", "T-shaped", "trigonal pyramidal", "bent"], 2,
   "Chlorine has 7 valence electrons; three go into bonds, leaving two lone "
   "pairs. Steric number 5 means trigonal bipyramidal electron geometry, and "
   "the two lone pairs take equatorial positions, leaving a T-shaped molecule.",
   trap="Lone pairs always go equatorial in a trigonal bipyramid, because there "
        "they have only two neighbours at 90&deg; instead of three."),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "Which of the following has the highest bond order?",
   ["O&#8322;", "O&#8322;&#8314;", "O&#8322;&#8315;",
    "O&#8322;&sup2;&#8315;"], 2,
   "Bond order = (N<sub>b</sub> &minus; N<sub>a</sub>)/2. O&#8322; has 2; "
   "removing an electron from an antibonding &pi;* orbital to make "
   "O&#8322;&#8314; raises it to 2.5, while adding electrons there lowers it to "
   "1.5 and 1.",
   trap="The electrons being removed and added are <i>antibonding</i>, so the "
        "cation is the strongly bound one. Intuition says the opposite."),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Which compound will <b>not</b> give the iodoform test?",
   ["Acetophenone", "Ethanol", "Propan-2-ol", "Propan-1-ol"], 4,
   "Iodoform needs a CH&#8323;CO&ndash; group, or a CH&#8323;CH(OH)&ndash; "
   "group that hypoiodite can oxidise to one. Propan-1-ol gives "
   "CH&#8323;CH&#8322;CH&#8322;OH &rarr; propanal, which has no methyl ketone.",
   trap="Ethanol is the one primary alcohol that does give it, because it "
        "oxidises to acetaldehyde, CH&#8323;CHO."),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "The correct order of reactivity towards nucleophilic addition is",
   ["HCHO &gt; CH&#8323;CHO &gt; CH&#8323;COCH&#8323;",
    "CH&#8323;COCH&#8323; &gt; CH&#8323;CHO &gt; HCHO",
    "CH&#8323;CHO &gt; HCHO &gt; CH&#8323;COCH&#8323;",
    "HCHO &gt; CH&#8323;COCH&#8323; &gt; CH&#8323;CHO"], 1,
   "Each methyl group both donates electrons into the carbonyl carbon, making "
   "it less electrophilic, and gets in the nucleophile's way. Formaldehyde has "
   "none, acetaldehyde one, acetone two.",
   trap="Both effects point the same way here, which is why the order is so "
        "clean. Aldehydes always beat the corresponding ketones."),
 Q(C, 'Some Basic Concepts of Chemistry',
   "The number of moles of oxygen atoms in 0.5 mol of "
   "Al&#8322;(SO&#8324;)&#8323; is",
   ["6", "4", "12", "2"], 1,
   "One formula unit carries 3 &times; 4 = 12 oxygen atoms, so 0.5 mol of the "
   "compound carries 0.5 &times; 12 = 6 mol of oxygen atoms.",
   trap="Oxygen <i>atoms</i>, not O&#8322; molecules. The question says atoms, "
        "and halving it would give 3.",
   chk=lambda: pick(0.5*3*4, [6, 4, 12, 2])),
 Q(C, 'Some Basic Concepts of Chemistry',
   "2.0 g of a compound on complete combustion gave 2.93 g of CO&#8322;. The "
   "percentage of carbon in the compound is nearest to",
   ["20%", "40%", "60%", "80%"], 2,
   "Mass of carbon = 2.93 &times; 12/44 = 0.799 g. As a percentage of 2.0 g "
   "that is 39.9%.",
   trap="Only the carbon in the CO&#8322; came from the compound; the oxygen "
        "came from the air. Using the whole 2.93 g gives 146%, which should "
        "stop you.",
   chk=lambda: pick(round(100*2.93*12/44/2.0, -1), [20, 40, 60, 80])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The most stable carbocation among the following is",
   ["CH&#8323;CH&#8322;&#8314;", "(CH&#8323;)&#8322;CH&#8314;",
    "(CH&#8323;)&#8323;C&#8314;", "C&#8326;H&#8325;CH&#8322;&#8314;"], 4,
   "The benzyl cation delocalises its positive charge into the ring by "
   "resonance, which is a far stronger stabilisation than the hyperconjugation "
   "available to the tertiary butyl cation.",
   trap="Resonance beats hyperconjugation beats induction. Stopping at "
        "&lsquo;tertiary is most stable&rsquo; misses the benzylic case."),
 Q(C, 'Basic Principles of Organic Chemistry',
   "Which of the following shows geometrical isomerism?",
   ["1-Butene", "2-Butene", "2-Methyl-2-butene", "Propene"], 2,
   "Geometrical isomerism needs each doubly bonded carbon to carry two "
   "<i>different</i> groups. In but-2-ene each carries H and CH&#8323;; in the "
   "other three one carbon carries two identical groups.",
   trap="2-Methyl-2-butene has two methyls on the same carbon, so swapping them "
        "changes nothing. Check both carbons, not just one."),
 Q(C, 'Organic Compounds containing Nitrogen',
   "The correct order of basic strength in aqueous solution is",
   ["NH&#8323; &gt; CH&#8323;NH&#8322; &gt; (CH&#8323;)&#8322;NH",
    "(CH&#8323;)&#8322;NH &gt; CH&#8323;NH&#8322; &gt; NH&#8323;",
    "CH&#8323;NH&#8322; &gt; (CH&#8323;)&#8322;NH &gt; NH&#8323;",
    "(CH&#8323;)&#8323;N &gt; (CH&#8323;)&#8322;NH &gt; CH&#8323;NH&#8322;"], 2,
   "In water three things compete: the methyls' +I effect raises basicity, "
   "steric crowding lowers it, and the solvation of the protonated amine by "
   "water falls as hydrogens are replaced. The net result in water is "
   "2&deg; &gt; 1&deg; &gt; 3&deg; &gt; NH&#8323; for the methylamines.",
   trap="In the <i>gas phase</i>, with no solvation, the order is simply "
        "3&deg; &gt; 2&deg; &gt; 1&deg;. The question says aqueous."),
 Q(C, 'Classification of Elements and Periodicity',
   "The correct order of first ionisation enthalpy is",
   ["B &lt; Be &lt; C &lt; N &lt; O",
    "B &lt; Be &lt; C &lt; O &lt; N",
    "Be &lt; B &lt; C &lt; N &lt; O",
    "Be &lt; B &lt; C &lt; O &lt; N"], 2,
   "Across a period it rises, but with two dips. Boron falls below beryllium "
   "because Be has a filled 2s; oxygen falls below nitrogen because N has a "
   "half-filled 2p and O has its first paired p electron.",
   trap="Both exceptions appear in one option list. Remembering only the general "
        "trend gets neither."),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "Which of the following is a non-reducing sugar?",
   ["Glucose", "Fructose", "Maltose", "Sucrose"], 4,
   "A reducing sugar needs a free anomeric carbon. In sucrose the glycosidic "
   "bond joins the anomeric carbon of glucose to the anomeric carbon of "
   "fructose, so neither can open to the aldehyde or ketone form.",
   trap="Fructose is a <i>keto</i> sugar and still reduces Tollens', because in "
        "base it isomerises to glucose. Being a ketone is not a defence."),
 Q(C, 'Alcohols, Phenols and Ethers',
   "Phenol is more acidic than ethanol because",
   ["phenol has a higher molecular mass",
    "the phenoxide ion is stabilised by resonance with the ring",
    "the ethoxide ion is stabilised by resonance",
    "phenol forms stronger hydrogen bonds"], 2,
   "Acidity is about the stability of the <i>conjugate base</i>. The negative "
   "charge on phenoxide is delocalised into the benzene ring over three carbon "
   "atoms; the ethoxide's charge sits entirely on one oxygen, and the ethyl "
   "group pushes more electron density onto it.",
   trap="Always compare the anions, not the acids. The reason an acid is strong "
        "is almost always that its anion is comfortable."),
 Q(C, 'd- and f-Block Elements',
   "The spin-only magnetic moment of Mn&sup2;&#8314; (Z = 25) is nearest to",
   ["1.73 BM", "3.87 BM", "4.90 BM", "5.92 BM"], 4,
   "Mn&sup2;&#8314; is 3d&#8309;, so n = 5 and "
   "&micro; = &radic;(5 &times; 7) = &radic;35 = 5.92 BM.",
   trap="Remove the 4s electrons first when writing a transition metal ion. "
        "Mn&sup2;&#8314; is d&#8309;, not d&sup3;4s&sup2;.",
   chk=lambda: pick(round((5*7)**0.5, 2), [1.73, 3.87, 4.90, 5.92])),
 Q(C, 'Chemical Kinetics',
   "For a first-order reaction, a plot of ln[A] against time gives a straight "
   "line whose slope is",
   ["+k", "&minus;k", "&minus;k/2.303", "&minus;2.303k"], 2,
   "Integrating &minus;d[A]/dt = k[A] gives ln[A] = ln[A]&#8320; &minus; kt. "
   "The slope is therefore &minus;k.",
   trap="The 2.303 belongs to the <i>base-10</i> form, log[A] = log[A]&#8320; "
        "&minus; kt/2.303. The question says ln."),
 Q(C, 'Redox Reactions',
   "The oxidation number of chromium in K&#8322;Cr&#8322;O&#8327; is",
   ["+3", "+6", "+7", "+2"], 2,
   "Potassium is always +1 and oxygen &minus;2 in an oxide of this kind, and "
   "the compound is neutral. So 2(+1) + 2x + 7(&minus;2) = 0, giving "
   "2x &minus; 12 = 0 and x = +6. That is chromium's group oxidation state, "
   "which is why dichromate is such a strong oxidising agent &mdash; there is "
   "nowhere further for it to go.",
   trap="There are <i>two</i> chromium atoms. Forgetting the 2 gives +12.",
   chk=lambda: pick((0 - 2*1 + 7*2)/2.0, [3, 6, 7, 2])),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(C, 'Chemical Thermodynamics',
   "For a reaction at 300 K, &Delta;H = &minus;30 kJ mol&#8315;&sup1; and "
   "&Delta;S = &minus;50 J K&#8315;&sup1; mol&#8315;&sup1;. The magnitude of "
   "&Delta;G is ______ kJ mol&#8315;&sup1;.",
   15, "&Delta;G = &Delta;H &minus; T&Delta;S = &minus;30 &minus; "
       "300(&minus;0.050) = &minus;30 + 15 = &minus;15 kJ mol&#8315;&sup1;, "
       "whose magnitude is 15.",
   trap="&Delta;S is in joules and &Delta;H in kilojoules. Not converting is "
        "the single commonest error in this chapter &mdash; it gives 15030.",
   chk=lambda: abs(-30 - 300*(-50/1000.0))),
 N(C, 'Solutions',
   "The boiling point of a solution of 1.8 g of glucose "
   "(M = 180 g mol&#8315;&sup1;) in 100 g of water is raised by "
   "x &times; 10&#8315;&sup2; &deg;C. The value of x is ______. "
   "(K<sub>b</sub> for water = 0.52 K kg mol&#8315;&sup1;)",
   5.2, "Moles of glucose = 1.8/180 = 0.01. Molality = 0.01/0.100 kg = "
        "0.1 mol kg&#8315;&sup1;. &Delta;T<sub>b</sub> = "
        "K<sub>b</sub> m = 0.52 &times; 0.1 = 0.052 &deg;C = "
        "5.2 &times; 10&#8315;&sup2; &deg;C.",
   tol=0.05,
   trap="Molality is per kilogram of <b>solvent</b>, so the 100 g becomes "
        "0.100 kg. Using 100 in the denominator gives a thousandth of the "
        "answer.",
   chk=lambda: 0.52 * (1.8/180)/0.100 / 1e-2),
 N(C, 'Electrochemistry',
   "The number of faradays required to deposit 1 mole of aluminium from molten "
   "Al&#8322;O&#8323; is ______.",
   3, "Al&sup3;&#8314; + 3e&#8315; &rarr; Al, so three moles of electrons are "
      "needed per mole of aluminium, which is 3 faradays.",
   trap="Read the charge on the ion, not the subscript in the formula. The 2 in "
        "Al&#8322;O&#8323; is a red herring.",
   chk=lambda: 3.0),
 N(C, 'Atomic Structure',
   "The number of electrons in an atom of an element with the electronic "
   "configuration [Ar] 3d&#8309; 4s&sup1; for which the azimuthal quantum "
   "number l = 2 is ______.",
   5, "l = 2 is the d subshell. Argon's core ends at 3p, so the only d "
      "electrons are the five in 3d.",
   trap="l = 0 is s, 1 is p, 2 is d, 3 is f. The 4s&sup1; electron has l = 0 "
        "and must not be counted.",
   chk=lambda: 5.0),
 N(C, 'Hydrocarbons',
   "The number of structural isomers of C&#8325;H&#8321;&#8322; is ______.",
   3, "Pentane, 2-methylbutane and 2,2-dimethylpropane &mdash; the straight "
      "chain, one branch and two branches on the same carbon.",
   trap="Counting 2-methylbutane and 3-methylbutane as different doubles it. "
        "Number the chain from the end that gives the lower locant and they "
        "turn out to be the same molecule.",
   chk=lambda: 3.0),
]
