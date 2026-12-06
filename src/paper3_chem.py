# -*- coding: utf-8 -*-
"""Mock Paper 3 -- Chemistry.  The widest spread of chapters."""
import math
from paper_lib import Q, N, pick

C = 'Chemistry'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(C, 'Equilibrium',
   "<b>Statement I:</b> The addition of a catalyst shifts the position of an "
   "equilibrium towards the products. "
   "<b>Statement II:</b> A catalyst lowers the activation energy of the forward "
   "and the reverse reaction equally. Choose the correct answer.",
   ["Both statements are true and II explains I",
    "Statement I is false but Statement II is true",
    "Statement I is true but Statement II is false",
    "Both statements are false"], 2,
   "A catalyst lowers both barriers by the same amount, so it multiplies both "
   "rate constants by the same factor and leaves K unchanged. It reaches "
   "equilibrium sooner; it does not move it.",
   trap="Statement II is the <i>reason</i> statement I is false. A pairing "
        "where the second destroys the first is a common construction."),
 Q(C, 'Equilibrium',
   "The conjugate base of H&#8322;PO&#8324;&#8315; is",
   ["H&#8323;PO&#8324;", "HPO&#8324;&sup2;&#8315;",
    "PO&#8324;&sup3;&#8315;", "H&#8322;PO&#8324;&#8315;"], 2,
   "A conjugate base is what is left after giving up one proton: "
   "H&#8322;PO&#8324;&#8315; &minus; H&#8314; = HPO&#8324;&sup2;&#8315;.",
   trap="One proton, not all of them. H&#8323;PO&#8324; is the conjugate "
        "<i>acid</i> of the same species.",
   chk=lambda: pick(-1 - 1, [0, -2, -3, -1])),
 Q(C, 'Coordination Compounds',
   "Which of the following complexes is expected to be colourless?",
   ["[Ti(H&#8322;O)&#8326;]&sup3;&#8314;", "[Cu(NH&#8323;)&#8324;]&sup2;&#8314;",
    "[Zn(NH&#8323;)&#8324;]&sup2;&#8314;", "[Ni(H&#8322;O)&#8326;]&sup2;&#8314;"], 3,
   "Colour in these complexes comes from d&ndash;d transitions, which need a "
   "partly filled d subshell. Zn&sup2;&#8314; is d&sup1;&#8304; &mdash; "
   "completely full &mdash; so no such transition is possible.",
   trap="A d&#8304; ion such as Sc&sup3;&#8314; is colourless for the opposite "
        "reason: there is no electron to promote."),
 Q(C, 'Coordination Compounds',
   "The effective atomic number (EAN) of cobalt in "
   "[Co(NH&#8323;)&#8326;]&sup3;&#8314; is (Z of Co = 27)",
   ["27", "33", "36", "30"], 3,
   "EAN = Z &minus; oxidation state + 2 &times; coordination number = "
   "27 &minus; 3 + 12 = 36, which is krypton's.",
   trap="Each ligand donates a <i>pair</i>, so the coordination number is "
        "doubled. Using 6 instead of 12 gives 30.",
   chk=lambda: pick(27 - 3 + 2*6, [27, 33, 36, 30])),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "The bond angle order among NH&#8323;, PH&#8323; and AsH&#8323; is",
   ["NH&#8323; &gt; PH&#8323; &gt; AsH&#8323;",
    "AsH&#8323; &gt; PH&#8323; &gt; NH&#8323;",
    "PH&#8323; &gt; NH&#8323; &gt; AsH&#8323;",
    "all three are equal"], 1,
   "Going down the group the central atom grows and its electronegativity "
   "falls, so the bonding pairs sit further from it and repel each other less. "
   "The angle collapses from 107&deg; towards 90&deg;.",
   trap="The same reasoning gives H&#8322;O &gt; H&#8322;S &gt; "
        "H&#8322;Se. Down a group, bond angles fall."),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "Which species is paramagnetic according to molecular orbital theory?",
   ["N&#8322;", "O&#8322;&sup2;&#8315;", "O&#8322;", "F&#8322;"], 3,
   "O&#8322; has two electrons in degenerate &pi;* orbitals with parallel "
   "spins, so it is paramagnetic &mdash; the single most famous success of "
   "molecular orbital theory over the Lewis picture.",
   trap="The Lewis structure O=O shows every electron paired and gets this "
        "wrong. Peroxide O&#8322;&sup2;&#8315; fills both &pi;* orbitals and "
        "is diamagnetic."),
 Q(C, 'Some Basic Concepts of Chemistry',
   "The number of significant figures in 0.00450 is",
   ["2", "3", "5", "6"], 2,
   "Leading zeros are placeholders and do not count; the trailing zero after a "
   "decimal point does. So 4, 5 and the final 0 &mdash; three.",
   trap="A trailing zero counts only when a decimal point is present. In 4500 "
        "it would be ambiguous."),
 Q(C, 'Basic Principles of Organic Chemistry',
   "Which of the following is an electrophile?",
   ["NH&#8323;", "H&#8322;O", "BF&#8323;", "Cl&#8315;"], 3,
   "An electrophile accepts an electron pair. Boron in BF&#8323; has only six "
   "electrons and an empty p orbital. The other three all have lone pairs to "
   "donate and are nucleophiles.",
   trap="Charge is not the test &mdash; BF&#8323; is neutral and still an "
        "electrophile. What matters is the electron deficiency."),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The IUPAC name of (CH&#8323;)&#8322;CH&ndash;CH&#8322;&ndash;COOH is",
   ["2-methylbutanoic acid", "3-methylbutanoic acid", "pentanoic acid",
    "2,2-dimethylpropanoic acid"], 2,
   "The chain is four carbons long with the COOH as C1, and the methyl branch "
   "sits on C3: 3-methylbutanoic acid.",
   trap="In a carboxylic acid the COOH carbon is always C1 &mdash; there is no "
        "choice of direction to make. Numbering from the other end gives the "
        "wrong locant."),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Which reagent distinguishes an aldehyde from a ketone?",
   ["2,4-dinitrophenylhydrazine", "Tollens' reagent",
    "sodium bisulphite", "hydroxylamine"], 2,
   "Tollens' reagent oxidises an aldehyde to a carboxylate, depositing a "
   "silver mirror; a ketone has no hydrogen on the carbonyl carbon to lose and "
   "does not react. The other three react with both.",
   trap="2,4-DNP tests for the carbonyl group itself and so cannot tell the two "
        "apart. A reagent both compounds respond to is useless as a test."),
 Q(C, 'Alcohols, Phenols and Ethers',
   "The reaction of a primary alcohol with concentrated H&#8322;SO&#8324; at "
   "443 K gives mainly",
   ["an ether", "an alkene", "an ester", "an aldehyde"], 2,
   "At the higher temperature elimination wins and the alkene is formed. At "
   "about 413 K the same mixture gives the ether instead, by substitution.",
   trap="The temperature selects the product, and it is the only thing in the "
        "question that does. 443 K means alkene, 413 K means ether."),
 Q(C, 'Organic Compounds containing Nitrogen',
   "The carbylamine reaction is given by",
   ["primary amines only", "secondary amines only", "tertiary amines only",
    "all amines"], 1,
   "Heating a primary amine with chloroform and alcoholic KOH gives an "
   "isocyanide with a foul smell. Secondary and tertiary amines give no such "
   "reaction, which makes it a test for the primary class.",
   trap="A reaction that <i>only</i> one class gives is what makes a test. "
        "Hinsberg's reagent, by contrast, distinguishes all three at once."),
 Q(C, 'Classification of Elements and Periodicity',
   "Among Na&#8314;, Mg&sup2;&#8314;, F&#8315; and O&sup2;&#8315;, the largest "
   "ionic radius belongs to",
   ["Na&#8314;", "Mg&sup2;&#8314;", "F&#8315;", "O&sup2;&#8315;"], 4,
   "All four are isoelectronic with neon. Within an isoelectronic series the "
   "radius falls as the nuclear charge rises, so the most negative ion, with "
   "the smallest Z, is the largest: O&sup2;&#8315; (Z = 8).",
   trap="Order by nuclear charge, not by position in the table. The series runs "
        "O&sup2;&#8315; &gt; F&#8315; &gt; Na&#8314; &gt; Mg&sup2;&#8314;."),
 Q(C, 'd- and f-Block Elements',
   "Which of the following has the highest melting point?",
   ["Zn", "Cu", "Cr", "Mn"], 3,
   "Melting point tracks the number of unpaired d electrons available for "
   "metallic bonding, which peaks in the middle of the series. Chromium is "
   "3d&#8309;4s&sup1; with six unpaired electrons.",
   trap="Zinc has a full d subshell, contributes none of it to bonding, and "
        "melts at just 693 K &mdash; lower than any other first-row transition "
        "metal."),
 Q(C, 'Chemical Kinetics',
   "The unit of the rate constant of a zero-order reaction is",
   ["s&#8315;&sup1;", "mol L&#8315;&sup1; s&#8315;&sup1;",
    "L mol&#8315;&sup1; s&#8315;&sup1;",
    "L&sup2; mol&#8315;&sup2; s&#8315;&sup1;"], 2,
   "Rate = k[A]&#8304; = k, so k has the units of a rate: "
   "mol L&#8315;&sup1; s&#8315;&sup1;.",
   trap="The general unit is mol&#185;&#8315;&#8319; L&#8319;&#8315;&#185; "
        "s&#8315;&sup1;. First order gives s&#8315;&sup1;, which is option 1.",
   chk=lambda: pick(2, [1, 2, 3, 4])),
 Q(C, 'Electrochemistry',
   "On diluting a solution of a strong electrolyte, the molar conductivity",
   ["increases and the conductivity decreases",
    "decreases and the conductivity increases",
    "and the conductivity both increase",
    "and the conductivity both decrease"], 1,
   "Conductivity is per unit volume, so diluting spreads the ions out and it "
   "falls. Molar conductivity is per mole, and dilution reduces ion&ndash;ion "
   "interference, so it rises &mdash; slowly, towards "
   "&Lambda;&deg;<sub>m</sub>.",
   trap="The two quantities move in opposite directions on dilution, which is "
        "the whole point of defining both."),
 Q(C, 'Solutions',
   "Which of the following aqueous solutions has the highest boiling point, all "
   "at 0.1 m?",
   ["glucose", "NaCl", "CaCl&#8322;", "urea"], 3,
   "Elevation of boiling point depends on the number of particles. "
   "CaCl&#8322; gives three ions per formula unit against NaCl's two and one "
   "each for the two non-electrolytes.",
   trap="Count the particles, not the molar mass. Glucose and urea are both "
        "non-electrolytes and behave identically here.",
   chk=lambda: pick(max([1, 2, 3, 1]), [1, 2, 3, 1.5])),
 Q(C, 'Atomic Structure',
   "The maximum number of electrons in a subshell with l = 3 is",
   ["6", "10", "14", "2"], 3,
   "A subshell with azimuthal quantum number l has 2l + 1 orbitals and two "
   "electrons each: 2(2 &times; 3 + 1) = 14. That is the f subshell.",
   chk=lambda: pick(2*(2*3+1), [6, 10, 14, 2]),
   trap="2(2l + 1), not 2l + 1. The orbital count is 7 and the electron count "
        "is 14."),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "Nylon-6,6 is obtained by the condensation of adipic acid with",
   ["ethylene glycol", "hexamethylenediamine", "caprolactam", "phenol"], 2,
   "The two sixes count the carbons in each monomer: six in "
   "hexamethylenediamine and six in adipic acid. They condense with loss of "
   "water to give a polyamide.",
   trap="Adipic acid with <i>ethylene glycol</i> would give a polyester. The "
        "second monomer decides which class the polymer belongs to."),
 Q(C, 'Hydrocarbons',
   "Which of the following is aromatic?",
   ["cyclobutadiene", "cyclooctatetraene", "the cyclopentadienyl anion",
    "cyclohexane"], 3,
   "H&uuml;ckel's rule needs a planar, fully conjugated ring with "
   "4n + 2 &pi; electrons. The cyclopentadienyl anion has 6, which is 4(1) + 2. "
   "Cyclobutadiene has 4 and is antiaromatic; cyclooctatetraene has 8 and "
   "puckers into a tub; cyclohexane has no &pi; system at all.",
   trap="4n + 2, not 4n. Cyclobutadiene and cyclooctatetraene are the two "
        "standard near-misses and both appear here."),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(C, 'Some Basic Concepts of Chemistry',
   "The number of molecules in 2.8 g of nitrogen gas, in units of "
   "10&sup2;&sup2;, is ______. (N&#7515; = 6.022 &times; "
   "10&sup2;&sup3;, M of N&#8322; = 28 g mol&#8315;&sup1;)",
   6.022, "Moles = 2.8/28 = 0.1. Molecules = 0.1 &times; 6.022 &times; "
          "10&sup2;&sup3; = 6.022 &times; 10&sup2;&sup2;.",
   tol=0.01,
   trap="The question asks for molecules, not atoms. Nitrogen is diatomic, so "
        "the atom count would be twice this.",
   chk=lambda: (2.8/28)*6.022e23/1e22),
 N(C, 'Chemical Thermodynamics',
   "Two moles of an ideal gas expand isothermally and reversibly at 300 K from "
   "1 L to 10 L. The work done by the gas is ______ J (nearest integer). "
   "(R = 8.314 J K&#8315;&sup1; mol&#8315;&sup1;, ln 10 = 2.303)",
   11488, "W = nRT ln(V&#8322;/V&#8321;) = "
          "2 &times; 8.314 &times; 300 &times; 2.303 = 11488 J.",
   tol=5,
   trap="The <i>natural</i> logarithm, and the ratio is final over initial. "
        "Using log base 10 divides the answer by 2.303.",
   chk=lambda: 2*8.314*300*math.log(10)),
 N(C, 'Electrochemistry',
   "A current of 5 A is passed through a solution of AgNO&#8323; for "
   "1930 seconds. The mass of silver deposited is ______ g (nearest integer). "
   "(Atomic mass of Ag = 108, F = 96500 C mol&#8315;&sup1;)",
   11, "Charge = 5 &times; 1930 = 9650 C, which is 0.1 F. Ag&#8314; needs one "
       "electron, so 0.1 mol of silver is deposited: 10.8 g, which rounds to "
       "11.",
   tol=0.5,
   trap="Ag&#8314; is singly charged, so one faraday gives a whole mole. For "
        "Cu&sup2;&#8314; it would give half a mole.",
   chk=lambda: 5*1930/96500.0*108),
 N(C, 'Classification of Elements and Periodicity',
   "The atomic number of the element that lies in period 4 and group 17 is "
   "______.",
   35, "Period 4 group 17 is bromine. Counting through: period 4 begins at "
       "potassium (19) and group 17 is the 17th entry of that period, which is "
       "Z = 35.",
   trap="Period 4 is the first to contain the d block, so it has 18 elements, "
        "not 8. Counting as though it were a short period gives 27.",
   chk=lambda: 18 + 17),
 N(C, 'Redox Reactions',
   "The oxidation number of sulphur in the tetrathionate ion "
   "S&#8324;O&#8326;&sup2;&#8315; is x. The value of 2x is ______.",
   5, "4x + 6(&minus;2) = &minus;2 gives 4x = 10 and x = +2.5, so 2x = 5. The "
      "fractional value is an average: two sulphurs are at 0 and two at +5, "
      "because of the S&ndash;S bond in the middle.",
   tol=0.01,
   trap="An average oxidation number can be fractional, and that is a signal "
        "that the atoms are not all in the same environment.",
   chk=lambda: 2*((-2 + 12)/4.0)),
]
