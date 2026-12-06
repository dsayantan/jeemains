# -*- coding: utf-8 -*-
"""Mock Paper 2 -- Chemistry.  Heavier on the calculation."""
import math
from paper_lib import Q, N, pick

C = 'Chemistry'

ITEMS = [
 # ---------------------------------------------------- Section A (20 MCQ) ----
 Q(C, 'Equilibrium',
   "For the equilibrium PCl&#8325;(g) &#8652; PCl&#8323;(g) + Cl&#8322;(g), "
   "1 mole of PCl&#8325; is taken in a 1 L vessel and 0.4 mole dissociates at "
   "equilibrium. K<sub>c</sub> is",
   ["0.267", "0.4", "0.16", "0.6"], 1,
   "At equilibrium [PCl&#8325;] = 0.6, [PCl&#8323;] = [Cl&#8322;] = 0.4. "
   "K<sub>c</sub> = (0.4)(0.4)/0.6 = 0.16/0.6 = 0.267.",
   trap="The volume is 1 L, so moles and molarities happen to be equal here. "
        "If it were not, every term would need dividing by V.",
   chk=lambda: pick(0.4*0.4/0.6, [0.267, 0.4, 0.16, 0.6], tol=0.01)),
 Q(C, 'Equilibrium',
   "The solubility product of AgCl is 1.6 &times; 10&#8315;&sup1;&#8304;. Its "
   "solubility in 0.1 M NaCl is",
   ["1.6 &times; 10&#8315;&#8313; M", "1.3 &times; 10&#8315;&#8309; M",
    "1.6 &times; 10&#8315;&sup1;&#8304; M", "1.0 &times; 10&#8315;&#8311; M"], 1,
   "The common ion fixes [Cl&#8315;] at 0.1 M, so "
   "s = K<sub>sp</sub>/[Cl&#8315;] = 1.6 &times; 10&#8315;&sup1;&#8304;/0.1 = "
   "1.6 &times; 10&#8315;&#8313; M.",
   trap="In pure water it would be &radic;K<sub>sp</sub> = 1.3 &times; "
        "10&#8315;&#8309; M, which is option 2 &mdash; about ten thousand times "
        "larger. The common ion effect is enormous.",
   chk=lambda: pick(1.6e-10/0.1/1e-9, [1.6, 13000, 1.6e-1, 100], tol=0.01)),
 Q(C, 'Coordination Compounds',
   "The hybridisation and geometry of [Ni(CN)&#8324;]&sup2;&#8315; are "
   "(Ni: Z = 28)",
   ["sp&sup3;, tetrahedral", "dsp&sup2;, square planar",
    "sp&sup3;d&sup2;, octahedral", "d&sup2;sp&sup3;, octahedral"], 2,
   "Ni&sup2;&#8314; is 3d&#8312;. CN&#8315; is a strong-field ligand, so the "
   "eight d electrons pair into four orbitals, freeing one 3d orbital. "
   "dsp&sup2; hybridisation gives a square planar, diamagnetic complex.",
   trap="[NiCl&#8324;]&sup2;&#8315; with the same metal ion is sp&sup3; and "
        "tetrahedral, because Cl&#8315; is weak field and cannot force the "
        "pairing. Same ion, different ligand, different shape."),
 Q(C, 'Coordination Compounds',
   "The number of geometrical isomers of [Co(NH&#8323;)&#8323;Cl&#8323;] is",
   ["1", "2", "3", "4"], 2,
   "An octahedral Ma&#8323;b&#8323; complex has exactly two geometrical "
   "isomers: <i>facial</i>, where the three identical ligands occupy one "
   "triangular face, and <i>meridional</i>, where they lie around a meridian.",
   trap="Neither isomer is optically active &mdash; both have a plane of "
        "symmetry &mdash; so there are two isomers in total, not four."),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "The number of &sigma; and &pi; bonds in a molecule of HC&#8801;C&ndash;CHO "
   "respectively are",
   ["5 and 3", "4 and 3", "5 and 2", "6 and 3"], 1,
   "Count every single bond and the first bond of every multiple bond as "
   "&sigma;: C&ndash;H, C&#8801;C (one &sigma;), C&ndash;C, C&ndash;H of CHO "
   "and C=O (one &sigma;) gives 5. The extra bonds of the triple (2) and the "
   "double (1) are &pi;: 3.",
   trap="A triple bond is 1&sigma; + 2&pi;, a double is 1&sigma; + 1&pi;. "
        "Counting the triple as 3&pi; is the usual slip.",
   chk=lambda: pick(5, [5, 4, 5.0001, 6], tol=1e-9)),
 Q(C, 'Chemical Bonding and Molecular Structure',
   "Which molecule has a zero dipole moment?",
   ["NH&#8323;", "H&#8322;O", "BF&#8323;", "SO&#8322;"], 3,
   "BF&#8323; is trigonal planar with no lone pair on boron, so the three equal "
   "bond dipoles at 120&deg; cancel exactly. The other three are all bent or "
   "pyramidal because of lone pairs, so their dipoles do not cancel.",
   trap="Polar bonds do not make a polar molecule. B&ndash;F is the most polar "
        "bond on the list, and the molecule still has no dipole moment."),
 Q(C, 'Some Basic Concepts of Chemistry',
   "The molarity of a solution made by dissolving 5.85 g of NaCl "
   "(M = 58.5 g mol&#8315;&sup1;) in enough water to make 500 mL of solution is",
   ["0.1 M", "0.2 M", "0.5 M", "1.0 M"], 2,
   "Moles = 5.85/58.5 = 0.1. Molarity = 0.1 mol / 0.500 L = 0.2 M.",
   trap="Molarity is per litre of <b>solution</b>, and 500 mL is half a litre, "
        "so the concentration is twice the mole count, not half.",
   chk=lambda: pick((5.85/58.5)/0.500, [0.1, 0.2, 0.5, 1.0])),
 Q(C, 'Some Basic Concepts of Chemistry',
   "When 6.4 g of methanol reacts with excess oxygen, the mass of "
   "CO&#8322; produced is (M: CH&#8323;OH = 32, CO&#8322; = 44)",
   ["4.4 g", "8.8 g", "17.6 g", "2.2 g"], 2,
   "2CH&#8323;OH + 3O&#8322; &rarr; 2CO&#8322; + 4H&#8322;O, so the mole ratio "
   "is 1 : 1. Moles of methanol = 6.4/32 = 0.2, so 0.2 mol of CO&#8322; is "
   "formed: 0.2 &times; 44 = 8.8 g.",
   trap="Balance before using any ratio. Here it happens to be 1 : 1, but "
        "assuming that without checking is how the next question of this kind "
        "is lost.",
   chk=lambda: pick((6.4/32)*44, [4.4, 8.8, 17.6, 2.2])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The number of structural isomers of C&#8324;H&#8321;&#8320;O that are "
   "alcohols is",
   ["2", "3", "4", "5"], 3,
   "Butan-1-ol, butan-2-ol, 2-methylpropan-1-ol and 2-methylpropan-2-ol "
   "&mdash; four in all.",
   trap="Ethers are the functional isomers and are excluded by the word "
        "<i>alcohols</i>. Counting them too gives 7.",
   chk=lambda: pick(4, [2, 3, 4, 5])),
 Q(C, 'Basic Principles of Organic Chemistry',
   "The correct order of rate of S<sub>N</sub>2 reaction is",
   ["CH&#8323;Br &gt; CH&#8323;CH&#8322;Br &gt; (CH&#8323;)&#8322;CHBr &gt; "
    "(CH&#8323;)&#8323;CBr",
    "(CH&#8323;)&#8323;CBr &gt; (CH&#8323;)&#8322;CHBr &gt; "
    "CH&#8323;CH&#8322;Br &gt; CH&#8323;Br",
    "(CH&#8323;)&#8322;CHBr &gt; CH&#8323;Br &gt; CH&#8323;CH&#8322;Br &gt; "
    "(CH&#8323;)&#8323;CBr",
    "CH&#8323;CH&#8322;Br &gt; CH&#8323;Br &gt; (CH&#8323;)&#8323;CBr &gt; "
    "(CH&#8323;)&#8322;CHBr"], 1,
   "S<sub>N</sub>2 is a one-step backside attack, so it is decided by how "
   "crowded the carbon is. Methyl is least hindered and tertiary most.",
   trap="S<sub>N</sub>1 runs in exactly the opposite order, because there the "
        "rate is set by carbocation stability. The mechanism named in the "
        "question is the whole question."),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "Which of the following will give the Cannizzaro reaction?",
   ["CH&#8323;CHO", "CH&#8323;COCH&#8323;", "HCHO", "CH&#8323;CH&#8322;CHO"], 3,
   "Cannizzaro needs an aldehyde with <b>no</b> &alpha;-hydrogen, so that no "
   "enolate can form and the hydride shift takes over instead. Formaldehyde "
   "has no carbon other than the carbonyl one.",
   trap="Having no &alpha;-hydrogen is a requirement, not a disadvantage. The "
        "other three all have &alpha;-hydrogens and give aldol instead."),
 Q(C, 'Aldehydes, Ketones and Carboxylic Acids',
   "The strongest acid among the following is",
   ["CH&#8323;COOH", "ClCH&#8322;COOH", "Cl&#8322;CHCOOH",
    "Cl&#8323;CCOOH"], 4,
   "Each chlorine withdraws electron density inductively and stabilises the "
   "carboxylate, so acidity rises with the number of chlorines. "
   "Trichloroacetic acid has pK<sub>a</sub> about 0.7 against acetic acid's "
   "4.76.",
   trap="The inductive effect falls off sharply with distance, so chlorines on "
        "the &alpha; carbon matter far more than ones further along."),
 Q(C, 'Organic Compounds containing Nitrogen',
   "Aniline on treatment with NaNO&#8322;/HCl at 273&ndash;278 K gives",
   ["nitrobenzene", "benzenediazonium chloride", "phenol", "chlorobenzene"], 2,
   "Diazotisation. Below about 278 K the diazonium salt is stable; above it, "
   "it hydrolyses to phenol with evolution of nitrogen.",
   trap="The temperature is part of the answer. Warm the same mixture and you "
        "get phenol, which is option 3."),
 Q(C, 'Classification of Elements and Periodicity',
   "The element with the highest electron gain enthalpy (most negative) is",
   ["F", "Cl", "Br", "I"], 2,
   "Chlorine, not fluorine. Fluorine's 2p orbital is so small that the "
   "incoming electron meets heavy repulsion from the electrons already there, "
   "which outweighs its greater nuclear attraction.",
   trap="This is the standard exception in the halogen group, and it is set "
        "constantly. The <i>electronegativity</i> order does put fluorine "
        "first."),
 Q(C, 'd- and f-Block Elements',
   "The lanthanoid contraction is responsible for",
   ["the colour of lanthanoid ions",
    "Zr and Hf having almost the same atomic radius",
    "the +3 oxidation state being common",
    "the paramagnetism of lanthanoid ions"], 2,
   "The poor shielding by 4f electrons lets the effective nuclear charge rise "
   "steadily across the lanthanoids, so the radius shrinks. By the time the 5d "
   "series resumes, hafnium has been pulled back to zirconium's size &mdash; "
   "which is why the two are so hard to separate.",
   trap="The contraction explains a <i>size</i> consequence. Colour and "
        "magnetism come from f&ndash;f transitions and unpaired electrons."),
 Q(C, 'Chemical Kinetics',
   "A reaction is 50% complete in 20 minutes and 75% complete in 40 minutes. "
   "The order of the reaction is",
   ["zero", "one", "two", "half"], 2,
   "75% complete leaves a quarter, which is two successive halvings. The "
   "second half-life equals the first, 20 minutes, and a constant half-life "
   "independent of concentration is the signature of first order.",
   trap="For zero order the second half-life would be half the first (10 min); "
        "for second order it would be double (40 min). The pattern of "
        "successive half-lives names the order."),
 Q(C, 'Electrochemistry',
   "Given E&deg; for Zn&sup2;&#8314;/Zn = &minus;0.76 V and Cu&sup2;&#8314;/Cu "
   "= +0.34 V, the standard emf of the Daniell cell is",
   ["0.42 V", "1.10 V", "&minus;1.10 V", "&minus;0.42 V"], 2,
   "E&deg;<sub>cell</sub> = E&deg;<sub>cathode</sub> &minus; "
   "E&deg;<sub>anode</sub> = 0.34 &minus; (&minus;0.76) = 1.10 V. The more "
   "negative electrode is the anode.",
   trap="Subtract, do not add &mdash; and watch the double negative. Adding "
        "gives &minus;0.42, which is option 4.",
   chk=lambda: pick(0.34 - (-0.76), [0.42, 1.10, -1.10, -0.42])),
 Q(C, 'Solutions',
   "A 0.1 m aqueous solution of K&#8322;SO&#8324; shows a van't Hoff factor of "
   "2.5. Its degree of dissociation is",
   ["0.5", "0.75", "0.9", "1.0"], 2,
   "K&#8322;SO&#8324; gives 3 particles, so i = 1 + (n &minus; 1)&alpha; = "
   "1 + 2&alpha;. Setting 1 + 2&alpha; = 2.5 gives &alpha; = 0.75.",
   trap="n is the number of particles produced, which is 3 here, so the "
        "coefficient of &alpha; is 2. Using n = 2 gives &alpha; = 1.5, which is "
        "impossible.",
   chk=lambda: pick((2.5 - 1)/(3 - 1), [0.5, 0.75, 0.9, 1.0])),
 Q(C, 'Atomic Structure',
   "The energy of an electron in the second orbit of a hydrogen atom is",
   ["&minus;13.6 eV", "&minus;3.4 eV", "&minus;1.51 eV", "&minus;0.85 eV"], 2,
   "E<sub>n</sub> = &minus;13.6/n&sup2; eV. For n = 2 that is "
   "&minus;13.6/4 = &minus;3.4 eV.",
   trap="n&sup2;, not n. Dividing by 2 gives &minus;6.8 eV, which is not "
        "offered &mdash; a sign that the exponent is wrong.",
   chk=lambda: pick(-13.6/2**2, [-13.6, -3.4, -1.51, -0.85], tol=0.01)),
 Q(C, 'Biomolecules, Polymers and Everyday Chemistry',
   "The linkage joining two amino acids in a protein is formed between",
   ["two carboxyl groups", "two amino groups",
    "the carboxyl group of one and the amino group of the other",
    "two hydroxyl groups"], 3,
   "The peptide bond is an amide: the &ndash;COOH of one residue condenses "
   "with the &ndash;NH&#8322; of the next, losing water.",
   trap="That directionality is why a peptide has an N-terminus and a "
        "C-terminus, and why the order of residues matters."),

 # ---------------------------------------------- Section B (5 numerical) ----
 N(C, 'Chemical Thermodynamics',
   "The enthalpy of combustion of carbon and of carbon monoxide are "
   "&minus;393.5 and &minus;283.0 kJ mol&#8315;&sup1; respectively. The "
   "enthalpy of formation of carbon monoxide is &minus;______ "
   "kJ mol&#8315;&sup1;. (Give the magnitude.)",
   110.5, "Hess's law: C &rarr; CO&#8322; is &minus;393.5, and "
          "CO &rarr; CO&#8322; is &minus;283.0. Subtracting, "
          "C &rarr; CO is &minus;393.5 &minus; (&minus;283.0) = "
          "&minus;110.5 kJ mol&#8315;&sup1;.",
   tol=0.1,
   trap="Arrange the two given reactions so that CO&#8322; cancels. Adding the "
        "two enthalpies gives &minus;676.5, which is the enthalpy of nothing "
        "in particular.",
   chk=lambda: abs(-393.5 - (-283.0))),
 N(C, 'Chemical Kinetics',
   "The rate constant of a first-order reaction is 2.303 &times; "
   "10&#8315;&sup3; s&#8315;&sup1;. The time taken for the reaction to go 90% "
   "to completion is ______ s.",
   1000, "t = (2.303/k) log([A]&#8320;/[A]) = "
         "(2.303/2.303 &times; 10&#8315;&sup3;) log 10 = "
         "10&sup3; &times; 1 = 1000 s.",
   tol=1,
   trap="log 10 = 1, which is why the paper chose 90% and put a 2.303 in the "
        "rate constant. Recognising that removes all the arithmetic.",
   chk=lambda: math.log(10)/(2.303e-3)),
 N(C, 'Redox Reactions',
   "In the balanced equation for the reaction of MnO&#8324;&#8315; with "
   "C&#8322;O&#8324;&sup2;&#8315; in acidic medium, the coefficient of "
   "C&#8322;O&#8324;&sup2;&#8315; is ______.",
   5, "MnO&#8324;&#8315; gains 5 electrons (Mn goes +7 &rarr; +2) and each "
      "C&#8322;O&#8324;&sup2;&#8315; loses 2 (C goes +3 &rarr; +4, twice). The "
      "lowest common multiple of 5 and 2 is 10, so 2 MnO&#8324;&#8315; meet "
      "5 C&#8322;O&#8324;&sup2;&#8315;.",
   trap="Each oxalate carries <i>two</i> carbons, so it loses two electrons, "
        "not one. Treating it as one gives the coefficient 10.",
   chk=lambda: 10//2),
 N(C, 'Alcohols, Phenols and Ethers',
   "The number of isomeric ethers with the molecular formula "
   "C&#8324;H&#8321;&#8320;O is ______.",
   3, "Diethyl ether, methyl n-propyl ether and methyl isopropyl ether.",
   trap="Ethers of this formula are the metamers of the four butanols. The two "
        "sets together are the seven isomers of C&#8324;H&#8321;&#8320;O.",
   chk=lambda: 3),
 N(C, 'p-Block Elements',
   "The number of lone pairs on the central atom in XeF&#8324; is ______.",
   2, "Xenon has 8 valence electrons; four go into bonds with fluorine, "
      "leaving 4 electrons, which is 2 lone pairs. Steric number 6 gives an "
      "octahedral electron geometry, and with the two lone pairs opposite one "
      "another the molecule is square planar.",
   trap="Count the electrons left over, then halve them. XeF&#8322; has 3 lone "
        "pairs and XeF&#8326; has 1 &mdash; worth knowing all three.",
   chk=lambda: (8 - 4)//2),
]
