# -*- coding: utf-8 -*-
"""Past-paper questions quoted on the Chemistry deck.  See pyq_physics for the shape."""

from pyq_physics import Q

_ALL = [
 Q('Equilibrium', 2, '2023-04-08', 2, 76,
   "Given below are two statement: "
   "<b>Statement I:</b> In redox titration, the indicators used are sensitive to "
   "change in pH of the solution. "
   "<b>Statement II:</b> In acid-base titration, the indicators used are sensitive "
   "to change in oxidation potential. "
   "In the light of the above statement, choose the most appropriate answer from "
   "the options given below",
   ["Both statement I and Statement II are incorrect",
    "Statement I is incorrect but Statement II is correct",
    "Statement I is correct but Statement II is incorrect",
    "Both Statement I and Statement II are correct"],
   "The two statements have been swapped. An acid&ndash;base indicator is a weak "
   "acid whose two forms differ in colour, so it responds to pH; a redox indicator "
   "changes colour with the electrode potential of the solution.",
   "(1)", "1",
   ["redox titration", "acid-base titration", "oxidation potential"],
   why="Read the pairing, not the words. Both sentences are individually "
       "sensible-sounding, which is the whole design of the question."),

 Q('Coordination Compounds', 1, '2026-04-05', 1, 62,
   "Given below are two statements: "
   "<b>Statement I:</b> Each electron in e<sub>g</sub> orbitals destabilizes the "
   "orbitals by +0.6&Delta;&#8320; and each electron in the t<sub>2g</sub> "
   "orbitals stabilizes the orbitals by &minus;0.4&Delta;&#8320; in an octahedral "
   "field on the basis of crystal field theory. "
   "<b>Statement II:</b> All the d-orbitals of the transition metals have the same "
   "energy in their free atomic state but when a complex is formed the ligands "
   "destroy the degeneracy of these orbitals on the basis of crystal field theory. "
   "In the light of the above statements, choose the correct answer from the "
   "options given below.",
   ["Both Statement I and Statement II are correct",
    "Both Statement I and Statement II are incorrect",
    "Statement I is correct but Statement II is incorrect",
    "Statement I is incorrect but Statement II is correct"],
   "Both are the standard statements of crystal field theory. The 0.6 and 0.4 "
   "split &Delta;&#8320; so that the barycentre is preserved: two e<sub>g</sub> "
   "orbitals up by 0.6 balance three t<sub>2g</sub> orbitals down by 0.4.",
   "(1)", "(1)",
   ["eg orbitals destabilizes", "crystal field theory", "degeneracy"],
   why="That barycentre rule is why the coefficients are 0.6 and 0.4 and not "
       "something rounder &mdash; 2(0.6) = 3(0.4)."),

 Q('Aldehydes, Ketones and Carboxylic Acids', 3, '2022-06-24', 1, 14,
   "Two statements are given below: "
   "<b>Statement I:</b> The melting point of monocarboxylic acid with even number "
   "of carbon atoms is higher than that of with odd number of carbon atoms acid "
   "immediately below and above it in the series. "
   "<b>Statement II:</b> The solubility of monocarboxylic acids in water decreases "
   "with increase in molar mass. "
   "Choose the most appropriate option:",
   ["Both Statement I and Statement II are correct.",
    "Both Statement I and Statement II are incorrect.",
    "Statement I is correct but Statement II is incorrect.",
    "Statement I is incorrect but Statement II is correct."],
   "Both hold. Even-numbered chains pack more efficiently in the solid, so the "
   "melting points zig-zag rather than rise smoothly. And as the hydrocarbon tail "
   "grows it swamps the polar &ndash;COOH group, so water solubility drops away.",
   "(A)", "(a)",
   ["monocarboxylic acid with even number", "solubility"],
   why="The alternating melting point is a packing effect, not an electronic one "
       "&mdash; the same reason alkanes show it."),

 Q('Chemical Bonding and Molecular Structure', 3, '2023-04-08', 1, 88,
   "The number of following factors which affect the percent covalent character of "
   "the ionic bond is _____ "
   "(1) Polarising power of cation "
   "(2) Extent of distortion of anion "
   "(3) Polarisability of the anion "
   "(4) Polarising power of anion",
   [],
   "Fajans' rules: a small, highly charged <i>cation</i> polarises a large, soft "
   "<i>anion</i>, distorting its electron cloud into the bond. The first three are "
   "the same idea from three sides. The fourth is meaningless &mdash; it is the "
   "cation that polarises, not the anion.",
   "3", "3",
   ["percent covalent character", "Polarising power of cation"],
   why="The numbered lines here are the four <i>factors</i>, not four options "
       "&mdash; the answer is how many of them count. Learn Fajans' rules as a "
       "direction: cation polarises, anion is polarised."),

 Q('Biomolecules, Polymers and Everyday Chemistry', 3, '2025-04-03', 2, 63,
   "Given below are two statements: "
   "<b>Statement I:</b> Wet cotton clothes made of cellulose based carbohydrate "
   "takes comparatively longer time to get dried than wet nylon polymer based "
   "clothes. "
   "<b>Statement II:</b> Intermolecular hydrogen bonding with water molecule is "
   "more in nylon-based clothes than in the case of cotton clothes. "
   "In the light of above statements, choose the Correct answer from the options "
   "given below",
   ["Statement I is false but Statement II is true",
    "Statement I is true but Statement II is false",
    "Both Statement I and Statement II are true",
    "Both Statement I and Statement II are false"],
   "Statement I is true from experience and from chemistry: cellulose carries many "
   "&ndash;OH groups and holds water tightly. That is exactly why statement II is "
   "false &mdash; the stronger hydrogen bonding is in the cotton, not the nylon.",
   "(2)", "(2)",
   ["Wet cotton clothes", "nylon", "hydrogen bonding"],
   why="The second statement is the <i>reason</i> for the first, stated backwards "
       "&mdash; a very common construction."),

 Q('Biomolecules, Polymers and Everyday Chemistry', 4, '2023-01-25', 1, 46,
   "Which of the following statements is incorrect for antibiotics?",
   ["An antibiotic must be a product of metabolism.",
    "An antibiotic is a synthetic substance produced as a structural analogue of "
    "naturally occurring antibiotic.",
    "An antibiotic should promote the growth or survival of microorganisms.",
    "An antibiotic should be effective in low concentrations."],
   "An antibiotic kills microorganisms or stops them multiplying &mdash; "
   "bactericidal or bacteriostatic. Promoting their growth is the opposite of what "
   "it is for.",
   "(3)", "(3)",
   ["incorrect for antibiotics", "low concentrations"]),

 Q('Some Basic Concepts of Chemistry', 2, '2023-01-24', 2, 55,
   "The number of units, which are used to express concentration of solutions from "
   "the following is _________. "
   "Mass percent, Mole, Mole fraction, Molarity, ppm, Molality.",
   [],
   "All of them express concentration except the mole, which is a quantity of "
   "substance, not a concentration &mdash; it says how much there is, not how much "
   "there is per unit of something else.",
   "5", "(5)",
   ["express concentration of solutions", "Mole fraction"],
   why="A concentration is always a ratio. That test settles the list in one pass."),

 Q('Chemical Thermodynamics', 0, '2025-01-22', 2, 12,
   "Identify the extensive and intensive property?",
   ["Mass, volume, conductivity &ndash; Intensive property",
    "Mass, temperature, heat, volume &ndash; Extensive property",
    "Mass, volume, internal energy &ndash; Extensive property",
    "Density, temperature, moles, internal energy &ndash; Intensive property"],
   "An extensive property scales with how much substance there is; an intensive "
   "one does not. Mass, volume and internal energy all double if you double the "
   "sample; density, temperature and conductivity do not, and moles is extensive.",
   "(3)", "(3)",
   ["extensive and intensive property", "internal energy"],
   why="A quick test: divide the sample in two. Whatever halves is extensive."),

 Q('Organic Compounds containing Nitrogen', 1, '2023-01-24', 2, 45,
   "Given below are two statements: "
   "<b>Statement I:</b> Pure Aniline and other arylamines are usually colourless. "
   "<b>Statement II:</b> Arylamines get coloured on storage due to atmospheric "
   "reduction. "
   "In the light of the above statements, choose the most appropriate answer from "
   "the options given below:",
   ["Both Statement I and Statement II are incorrect",
    "Both Statement I and Statement II are correct",
    "Statement I is correct but Statement II is incorrect",
    "Statement I is incorrect but Statement II is correct"],
   "Statement I is right &mdash; freshly distilled aniline is a colourless liquid. "
   "Statement II has the wrong process: the darkening to brown is <i>oxidation</i> "
   "by air and light, not reduction.",
   "(3)", "(3)",
   ["Pure Aniline", "arylamines", "colourless"]),

 Q('Redox Reactions', 0, '2023-01-25', 2, 40,
   "Which one among the following metals is the weakest reducing agent?",
   ["K", "Rb", "Na", "Li"],
   "A reducing agent gives electrons away, so the best one has the most negative "
   "reduction potential. Among the alkali metals sodium has the least negative "
   "value, which makes it the weakest reducer of the four.",
   "(3) Na", "(3)",
   ["weakest reducing agent"],
   why="Lithium is the <i>strongest</i> in water despite the highest ionisation "
       "enthalpy &mdash; its very large hydration energy more than compensates."),

 Q('Chemical Kinetics', 1, '2023-02-01', 2, 58,
   "The above reaction is of zero order. Half life of this reaction is 50 min. The "
   "time taken for the concentration of A to reduce to one-fourth of its initial "
   "value is ________ min. (Nearest integer)",
   [],
   "For zero order the rate is constant, so equal <i>amounts</i> disappear in equal "
   "times. Half goes in 50 min; the next quarter is half as much material, so it "
   "takes half as long &mdash; 25 min more.",
   "75", "(75)",
   ["zero order", "Half life", "one-fourth"],
   why="For a first-order reaction the same question would give 100 min, because "
       "there each half-life is the same length. The contrast is the point."),

 Q('Atomic Structure', 0, '2025-01-28', 1, 11,
   "Which of the following has same energy in absence of electric and magnetic "
   "field for hydrogen atom?",
   ["2s, 3p", "3s, 2p", "2s, 2p", "3s, 4f"],
   "In a one-electron species the energy depends only on n, because there is no "
   "electron&ndash;electron repulsion to separate the subshells. So 2s and 2p are "
   "degenerate.",
   "(3) 2s, 2p", "(3)",
   ["same energy in absence of electric and magnetic field", "hydrogen atom"],
   why="In any multi-electron atom this is false: there 2s lies below 2p, and the "
       "filling order follows n + l."),

 Q('Classification of Elements and Periodicity', 0, '2025-01-24', 1, 2,
   "The difference in melting point and boiling point of oxygen and sulphur can be "
   "explained by",
   ["Electronegativity", "Electron gain enthalpy", "Atomicity", "Ionisation energy"],
   "Oxygen exists as small O&#8322; molecules held together only by weak "
   "dispersion forces; sulphur exists as S&#8328; rings, which are far larger and "
   "so attract one another much more strongly.",
   "(3) Atomicity", "(3)",
   ["melting point and boiling point of oxygen and sulphur"],
   why="A reminder that physical properties often turn on the molecule, not the "
       "atom &mdash; the periodic trend in electronegativity is a red herring here."),

 Q('Alcohols, Phenols and Ethers', 0, '2025-01-29', 1, 4,
   "Which of the following is steam volatile",
   ["Ortho nitrophenol", "Para nitrophenol", "Para aminophenol", "Para nitroaniline"],
   "In o-nitrophenol the &ndash;OH and &ndash;NO&#8322; are close enough to bond "
   "to each other <i>within</i> the molecule, so there is little intermolecular "
   "bonding left and the boiling point is low. The para compounds bond to their "
   "neighbours instead and are much less volatile.",
   "(1) Ortho nitrophenol", "(1)",
   ["steam volatile", "Ortho nitrophenol"],
   why="Intramolecular hydrogen bonding lowers the boiling point; intermolecular "
       "raises it. This pair is the standard illustration."),

 Q('d- and f-Block Elements', 0, '2023-01-24', 2, 33,
   "Which of the following cannot be explained by crystal field theory?",
   ["The order of spectrochemical series",
    "Magnetic properties of transition metal complexes",
    "Colour of metal complexes", "Stability of metal complexes"],
   "Crystal field theory treats the ligands as point charges, so it predicts the "
   "splitting and everything that follows from its size &mdash; colour, magnetism, "
   "CFSE and stability. What it cannot do is explain why CO and CN&minus;, which "
   "are neutral or negative and not especially small, sit at the strong end: that "
   "needs &pi; bonding, which CFT ignores.",
   "(1) The order of spectrochemical series", "(1)",
   ["cannot be explained by crystal field theory", "spectrochemical series"],
   why="The series is <i>experimental</i>. CFT accommodates it but does not "
       "predict it."),

 Q('Hydrogen and s-Block Elements', 0, '2023-01-29', 2, 49,
   "Given below are two statements: "
   "<b>Statement I:</b> Nickel is being used as the catalyst for producing syn gas "
   "and edible fats. "
   "<b>Statement II:</b> Silicon forms both electron rich and electron deficient "
   "hydrides. "
   "In the light of the above statements, choose the most appropriate answer from "
   "the options given below:",
   ["Both the statements I and II are correct",
    "Statement I is incorrect but statement II is correct",
    "Both the statements I and II are incorrect",
    "Statement I is correct but statement II is incorrect"],
   "Statement I is right &mdash; nickel catalyses steam reforming and the "
   "hydrogenation of oils. Statement II is wrong: silicon has four valence "
   "electrons and four bonds in SiH&#8324;, exactly enough, so its hydrides are "
   "electron <i>precise</i>.",
   "(4)", "(4)",
   ["syn gas and edible fats", "electron deficient hydrides"],
   why="Electron deficient means group 13 (B&#8322;H&#8326;), precise means group "
       "14, rich means groups 15&ndash;17 with lone pairs."),

 Q('Classification of Elements and Periodicity', 1, '2025-01-24', 1, 19,
   "Select the incorrect statements about the modern periodic table.",
   ["The Physical and chemical properties of elements are periodic function of "
    "their atomic weight",
    "The Physical and chemical properties of elements are periodic function of "
    "their atomic numbers",
    "Non-metallic elements are lesser in number than metallic elements",
    "In periodic table, 18 groups are present"],
   "Mendeleev ordered by atomic weight and had to break his own rule to keep "
   "chemically similar elements together. Moseley showed that atomic number is the "
   "real ordering principle, and the modern law is stated that way.",
   "(1)", "(1)",
   ["incorrect statements about the modern periodic table", "atomic weight"],
   why="The anomalous pairs &mdash; Ar before K, Te before I &mdash; are exactly "
       "the evidence that weight was the wrong variable."),
 # ---- Basic Principles of Organic Chemistry: 6.1% of the paper, and the
 # ---- machinery every organic chapter after it depends on ---------------------

 Q('Basic Principles of Organic Chemistry', 1, '2026-04-02', 1, 64,
   "Given below are two statements: "
   "<b>Statement (I):</b> Benzyl chloride reacts faster in S<sub>N</sub>1 "
   "mechanism than ethyl chloride. "
   "<b>Statement (II):</b> Ethyl carbocation intermediate is less stabilized by "
   "hyperconjugation than benzyl carbocation by resonance. "
   "In the light of the above statements, choose the correct answer from the "
   "options given below:",
   ["Both Statement I and Statement II are true",
    "Both Statement I and Statement II are false",
    "Statement I is true but Statement II is false",
    "Statement I is false but Statement II is true"],
   "S<sub>N</sub>1 goes at the speed the carbocation forms, so the more stable "
   "cation wins. The benzyl cation delocalises its positive charge into the ring "
   "by resonance; the ethyl cation has only three C&ndash;H bonds to hyperconjugate "
   "with. Resonance is much the stronger stabilisation, so both statements hold "
   "and the second explains the first.",
   "(1)", "(1)",
   ["benzyl chloride reacts faster", "hyperconjugation than benzyl carbocation"],
   why="Resonance beats hyperconjugation beats induction. That single ordering "
       "settles most carbocation-stability questions on the paper."),
 Q('Basic Principles of Organic Chemistry', 0, '2025-04-03', 2, 65,
   "Given below are two statements: "
   "<b>Statement I:</b> Hyperconjugation is not a permanent effect. "
   "<b>Statement II:</b> In general, greater the number of alkyl groups attached "
   "to a positively charged C-atom, greater is the hyperconjugation interaction "
   "and stabilization of the cation. "
   "In the light of the above statements, choose the correct answer from the "
   "options given below",
   ["Statement I is true but Statement II is false",
    "Both Statement I and Statement II are false",
    "Statement I is false but Statement II is true",
    "Both Statement I and Statement II are true"],
   "Hyperconjugation needs no attacking reagent &mdash; it is there in the "
   "molecule all the time &mdash; so it is a permanent effect and statement I is "
   "false. Statement II is the standard count: more alkyl groups means more "
   "&alpha; C&ndash;H bonds to overlap with the empty p orbital.",
   "(3)", "(3)",
   ["hyperconjugation is not a permanent effect", "greater the number of alkyl"],
   why="Permanent effects are inductive, resonance and hyperconjugation; the "
       "electromeric effect is the only temporary one, because it needs the "
       "reagent to be present."),
 Q('Basic Principles of Organic Chemistry', 3, '2024-02-01', 2, 70,
   "Lassaigne's test is used for detection of:",
   ["Nitrogen and Sulphur only",
    "Nitrogen, Sulphur and Phosphorous Only",
    "Phosphorous and halogens only",
    "Nitrogen, Sulphur, phosphorous and halogens"],
   "Fusing the compound with sodium turns every one of those elements into a "
   "simple soluble ion &mdash; CN&#8315;, S&sup2;&#8315;, PO&#8323;&sup3;&#8315; "
   "and X&#8315; &mdash; which are then detected one by one in the aqueous "
   "extract. Nothing in the method excludes phosphorus or the halogens.",
   "(4)", "(4)",
   ["lassaigne", "detection of"],
   why="Oxygen is the element the test cannot find, and it is not among the "
       "options here &mdash; but it is the usual follow-up."),
 # ---- second harvest -------------------------------------------------------

 Q('Coordination Compounds', 3, '2025-04-07', 1, 69,
   "An octahedral complex having molecular composition "
   "Co&middot;5NH&#8323;&middot;Cl&middot;SO&#8324; has two isomers A and B. The "
   "solution of A gives a white precipitate with AgNO&#8323; solution and the "
   "solution of B gives white precipitate with BaCl&#8322; solution. The type of "
   "isomerism exhibited by the complex is,",
   ["Co-ordinate isomerism", "Linkage isomerism", "Ionisation isomerism",
    "Geometrical isomerism"],
   "Whichever ion is <i>outside</i> the square brackets is the one free in "
   "solution. A gives AgCl, so its chloride is the counter-ion: "
   "[Co(NH&#8323;)&#8325;SO&#8324;]Cl. B gives BaSO&#8324;, so it is "
   "[Co(NH&#8323;)&#8325;Cl]SO&#8324;. Swapping which ion is inside the "
   "coordination sphere is ionisation isomerism.",
   "(3)", "(3)",
   ["octahedral complex having molecular composition", "white precipitate"],
   why="The test tells you what is ionisable, and ionisable means outside the "
       "brackets. That one idea answers the whole family of these questions."),
 Q('Coordination Compounds', 3, '2023-01-29', 1, 42,
   "Chiral complex from the following is: Here en = ethylene diamine",
   ["cis &ndash; [PtCl&#8322;(en)&#8322;]&sup2;&#8314;",
    "trans &ndash; [PtCl&#8322;(en)&#8322;]&sup2;&#8314;",
    "cis &ndash; [PtCl&#8322;(NH&#8323;)&#8322;]",
    "trans &ndash; [Co(NH&#8323;)&#8324;Cl&#8322;]&#8314;"],
   "A complex is chiral when it has no plane of symmetry. Every <i>trans</i> "
   "octahedral isomer here has one, and square-planar "
   "cis-[PtCl&#8322;(NH&#8323;)&#8322;] is planar and so achiral. Only the cis "
   "bis-chelate, cis-[PtCl&#8322;(en)&#8322;]&sup2;&#8314;, is non-superimposable "
   "on its mirror image.",
   "(1)", "(1)",
   ["Chiral complex", "ethylene diamine"],
   why="cis-[M(AA)&#8322;X&#8322;] and [M(AA)&#8323;] are the two octahedral "
       "shapes that are reliably chiral. Trans almost never is."),
 Q('Coordination Compounds', 1, '2025-01-24', 2, 2,
   "The conditions and consequences that favour the "
   "t<sub>2g</sub>&sup3;e<sub>g</sub>&sup1; configuration in a metal complex are",
   ["Strong field ligand; High spin complex",
    "Weak field ligand; High spin complex",
    "Strong field ligand; Low spin complex",
    "Weak field ligand; Low spin complex"],
   "The fourth electron has gone into the upper e<sub>g</sub> set rather than "
   "pairing in t<sub>2g</sub>, which means &Delta;&#8320; is smaller than the "
   "pairing energy P. A small &Delta;&#8320; is a weak-field ligand, and not "
   "pairing is the high-spin case.",
   "(2)", "(2)",
   ["configuration in a metal complex"],
   why="&Delta;&#8320; &lt; P gives high spin, &Delta;&#8320; &gt; P gives low "
       "spin. Read the configuration to find which happened, then name it."),
 Q('Coordination Compounds', 2, '2025-01-29', 1, 5,
   "Consider the following complexes "
   "(1) [Mn(CN)&#8326;]&#8308;&#8315; (2) [Fe(CN)&#8326;]&#8308;&#8315; "
   "(3) [Fe(CN)&#8326;]&sup3;&#8315; (4) [Co(CN)&#8326;]&sup3;&#8315;. "
   "Correct order of CFSE (&Delta;) will be",
   ["3 &gt; 4 &gt; 2 &gt; 1", "4 &gt; 3 &gt; 2 &gt; 1",
    "4 &gt; 3 &gt; 1 &gt; 2", "3 &gt; 4 &gt; 1 &gt; 2"],
   "The ligand is CN&#8315; throughout, so only the metal ion matters. "
   "&Delta;&#8320; rises with charge and, at equal charge, across the period: "
   "Co&sup3;&#8314; &gt; Fe&sup3;&#8314; &gt; Fe&sup2;&#8314; &gt; "
   "Mn&sup2;&#8314;.",
   "(2)", "(2)",
   ["Consider the following complexes", "Correct order of CFSE"],
   why="Hold the ligand fixed and the question is only about the metal; hold the "
       "metal fixed and it is only about the spectrochemical series."),
 Q('Coordination Compounds', 1, '2022-06-24', 2, 11,
   "Transition metal complex with highest value of crystal field splitting "
   "(&Delta;&#8320;) will be",
   ["[Cr(H&#8322;O)&#8326;]&sup3;&#8314;", "[Mo(H&#8322;O)&#8326;]&sup3;&#8314;",
    "[Fe(H&#8322;O)&#8326;]&sup3;&#8314;", "[Os(H&#8322;O)&#8326;]&sup3;&#8314;"],
   "Same ligand, same +3 charge, so the only variable is which series the metal "
   "is from. &Delta;&#8320; increases sharply down a group &mdash; 3d &rarr; 4d "
   "&rarr; 5d &mdash; because the larger orbitals overlap the ligands better. Os "
   "is the only 5d metal on the list.",
   "(4)", "(D)",
   ["highest value of crystal field splitting"],
   why="Which is why almost all 4d and 5d octahedral complexes are low spin, "
       "whatever the ligand."),
 Q('Coordination Compounds', 5, '2026-04-08', 2, 71,
   "Number of paramagnetic complexes among the following is ________. "
   "[MnBr&#8324;]&sup2;&#8315;, [NiCl&#8324;]&sup2;&#8315;, "
   "[Ni(CN)&#8324;]&sup2;&#8315;, [Ni(CO)&#8324;], [CoF&#8326;]&sup3;&#8315;, "
   "[Fe(CN)&#8326;]&#8308;&#8315;, [Mn(CN)&#8326;]&sup3;&#8315;, "
   "[Ti(CN)&#8326;]&sup3;&#8315;, [Cu(H&#8322;O)&#8326;]&sup2;&#8314;, "
   "[Co(C&#8322;O&#8324;)&#8323;]&sup3;&#8315;",
   [],
   "Paramagnetic means at least one unpaired electron. The six that qualify are "
   "[MnBr&#8324;]&sup2;&#8315; (d&#8309;, tetrahedral), "
   "[NiCl&#8324;]&sup2;&#8315; (d&#8312;, tetrahedral), "
   "[CoF&#8326;]&sup3;&#8315; (d&#8310; high spin, F&#8315; is weak field), "
   "[Mn(CN)&#8326;]&sup3;&#8315; (d&#8308; low spin, two unpaired), "
   "[Ti(CN)&#8326;]&sup3;&#8315; (d&sup1;) and "
   "[Cu(H&#8322;O)&#8326;]&sup2;&#8314; (d&#8313;). The rest are all paired: "
   "[Ni(CN)&#8324;]&sup2;&#8315; and [Ni(CO)&#8324;] by their geometry, and the "
   "two low-spin d&#8310; cyanide and oxalate complexes.",
   "6", "(6)",
   ["Number of paramagnetic complexes"],
   why="A d&#8313; ion can never pair everything, and a d&#8309; tetrahedral one "
       "never pairs at all &mdash; two cases you can mark off without drawing a "
       "single box."),
 Q('Coordination Compounds', 3, '2025-04-03', 1, 73,
   "The number of optical isomers exhibited by the iron complex (A) obtained from "
   "the following reaction is __________. "
   "FeCl&#8323; + KOH + H&#8322;C&#8322;O&#8324; &rarr; A",
   [],
   "The product is K&#8323;[Fe(C&#8322;O&#8324;)&#8323;], a tris-chelate "
   "[M(AA)&#8323;] octahedral complex. Those exist as a non-superimposable pair "
   "of mirror images, &Delta; and &Lambda;.",
   "2", "(2)",
   ["optical isomers exhibited by the iron complex"],
   why="[M(AA)&#8323;] is always chiral and always gives exactly two optical "
       "isomers. Recognising the pattern is faster than drawing it."),
 Q('Coordination Compounds', 0, '2024-04-09', 2, 68,
   "The coordination environment of Ca&sup2;&#8314; ion in its complex with "
   "EDTA&#8308;&#8315; is:",
   ["tetrahedral", "octahedral", "square planar", "trigonal prismatic"],
   "EDTA&#8308;&#8315; is hexadentate &mdash; two nitrogens and four carboxylate "
   "oxygens &mdash; so it wraps a single metal ion with six donor atoms. Six "
   "donors round one centre is octahedral.",
   "(2) octahedral", "(2)",
   ["EDTA", "coordination environment"],
   why="Count the donor atoms, not the ligands. One EDTA gives a coordination "
       "number of six all by itself."),

 Q('Equilibrium', 1, '2025-04-03', 1, 65,
   "In the following system, PCl&#8325;(g) &#8652; PCl&#8323;(g) + "
   "Cl&#8322;(g) at equilibrium, upon addition of xenon gas at constant T &amp; p, "
   "the concentration of",
   ["PCl&#8325; will increase", "Cl&#8322; will decrease",
    "PCl&#8325;, PCl&#8323; &amp; Cl&#8322; remain constant",
    "PCl&#8323; will increase"],
   "At constant pressure an inert gas forces the total volume up, which lowers "
   "every partial pressure. The system answers by shifting towards the side with "
   "<i>more</i> moles of gas &mdash; here the products.",
   "(4)", "(4)",
   ["addition of xenon gas", "at equilibrium"],
   why="Inert gas at constant <i>volume</i> does nothing at all; at constant "
       "<i>pressure</i> it acts like a dilution. Read which is held fixed before "
       "anything else."),
 Q('Equilibrium', 2, '2025-01-23', 2, 3,
   "What will be effect on pH of water when it is heated?",
   ["Increase", "Decrease", "Remains same", "pH first increases then decreases"],
   "Ionisation of water is endothermic, so heating pushes it forward and "
   "K<sub>w</sub> rises. [H&#8314;] goes up and the pH falls &mdash; but the "
   "water stays neutral, because [OH&#8315;] rises by exactly as much.",
   "(2) Decrease", "(2)",
   ["effect on pH of water when it is heated"],
   why="Neutral means [H&#8314;] = [OH&#8315;], not pH = 7. At 100 &deg;C neutral "
       "water has a pH of about 6.1."),
 Q('Equilibrium', 2, '2023-04-12', 1, 2084,
   "An analyst wants to convert 1 L HCl of pH = 1 to a solution of HCl of pH 2. "
   "The volume of water needed to do this dilution is ________ mL. "
   "(Nearest Integer)",
   [],
   "pH 1 is 0.1 M and pH 2 is 0.01 M, so the concentration must fall tenfold and "
   "the volume must rise tenfold &mdash; from 1 L to 10 L. The water <i>added</i> "
   "is the difference, 9 L.",
   "9000", "(9000)",
   ["pH = 1", "volume of water"],
   why="The question asks for the water added, not the final volume. One pH unit "
       "is a factor of ten in concentration, so the arithmetic is trivial once "
       "that is seen."),

 Q('Chemical Kinetics', 2, '2025-04-03', 2, 70,
   "Consider the following statements related to temperature dependence of rate "
   "constants. Identify the correct statements, "
   "<b>A.</b> The Arrhenius equation holds true only for an elementary homogenous "
   "reaction. <b>B.</b> The unit of A is same as that of k in Arrhenius equation. "
   "<b>C.</b> At a given temperature, a low activation energy means a fast "
   "reaction. <b>D.</b> A and E<sub>a</sub> as used in Arrhenius equation depend "
   "on temperature. <b>E.</b> When E<sub>a</sub> &gt;&gt; RT, A and E<sub>a</sub> "
   "become interdependent. Choose the correct answer from the options given below:",
   ["A, C and D Only", "B, D and E Only", "B and C Only", "A and B Only"],
   "B is right because k = Ae<sup>&minus;Ea/RT</sup> and the exponential is "
   "dimensionless. C is right because a smaller E<sub>a</sub> makes that "
   "exponential larger. A is wrong &mdash; the equation is used for complex "
   "reactions too &mdash; and D is wrong, which is exactly why a plot of ln k "
   "against 1/T is a straight line.",
   "(3)", "(3)",
   ["temperature dependence of rate constants", "Arrhenius equation"],
   why="If A and E<sub>a</sub> varied with temperature the Arrhenius plot would "
       "not be linear, and the whole method of measuring E<sub>a</sub> from a "
       "slope would collapse."),
 Q('Chemical Kinetics', 1, '2023-01-25', 1, 56,
   "For the first order reaction A &rarr; B the half life is 30 min. The time "
   "taken for 75% completion of the reaction is _____ min. (Nearest integer) "
   "Given: log 2 = 0.3010, log 3 = 0.4771, log 5 = 0.6989",
   [],
   "75% gone means a quarter is left, which is two successive halvings. For a "
   "first-order reaction every half-life is the same length, so the time is "
   "2 &times; 30.",
   "60", "(60)",
   ["first order reaction", "75% completion"],
   why="No logarithms are needed at all when the fraction left is a power of a "
       "half &mdash; and the paper supplies them to see whether you notice."),
 Q('Chemical Kinetics', 1, '2022-06-24', 2, 5,
   "For a first order reaction, the time required for completion of 90% reaction "
   "is 'x' times the half life of the reaction. The value of 'x' is "
   "(Given: ln 10 = 2.303 and log 2 = 0.3010)",
   ["1.12", "2.43", "3.32", "33.31"],
   "t = (2.303/k)log(a&#8320;/a). For 90%, log 10 = 1 so t = 2.303/k; the "
   "half-life is 0.693/k. The ratio is 2.303/0.693 = 3.32, and the k cancels.",
   "(3) 3.32", "(C)",
   ["completion of 90% reaction", "half life"],
   why="3.32 is 1/log 2, which is why it also equals the number of half-lives in "
       "one factor of ten &mdash; worth memorising."),
 Q('Chemical Kinetics', 0, '2025-04-04', 2, 70,
   "Half life of zero order reaction A &rarr; product is 1 hour, when initial "
   "concentration of reaction is 2.0 mol L&#8315;&sup1;. The time required to "
   "decrease concentration of A from 0.50 to 0.25 mol L&#8315;&sup1; is:",
   ["0.5 hour", "4 hour", "15 min", "60 min"],
   "For zero order t&#189; = [A]&#8320;/2k, so k = 2.0/(2 &times; 60 min) = "
   "1/60 mol L&#8315;&sup1; min&#8315;&sup1;. The rate is constant, so the time "
   "to lose 0.25 mol L&#8315;&sup1; is 0.25/(1/60) = 15 min.",
   "(3) 15 min", "(3)",
   ["Half life of zero order reaction", "0.50 to 0.25"],
   why="A zero-order half-life is not a constant &mdash; it halves every time the "
       "concentration halves. That is the whole contrast with first order."),
 Q('Chemical Kinetics', 0, '2026-01-22', 1, 62,
   "A &rarr; products (First order reaction). Three sets of experiment were "
   "performed for a reaction under similar experimental conditions. "
   "Run 1 &rarr; 100 mL of 10 M solution of reactant A. "
   "Run 2 &rarr; 200 mL of 10 M solution of reactant A. "
   "Run 3 &rarr; 100 mL of 10 M solution of reactant A + 100 mL of "
   "H&#8322;O added. The correct variation of rate of reaction is",
   ["Run 1 = Run 2 = Run 3", "Run 3 &lt; Run 1 = Run 2",
    "Run 3 &lt; Run 1 &lt; Run 2", "Run 1 &lt; Run 2 &lt; Run 3"],
   "Rate = k[A] depends on the <i>concentration</i>, not on how much there is. "
   "Runs 1 and 2 are both 10 M, so their rates are equal; run 3 has been diluted "
   "to 5 M, so its rate is half.",
   "(2)", "(2)",
   ["Three sets of experiment", "correct variation of rate"],
   why="Doubling the volume doubles how fast the product <i>appears in moles</i> "
       "but not the rate, which is per unit volume. Read what the quantity is "
       "defined per."),
 Q('Chemical Kinetics', 1, '2023-02-01', 1, 58,
   "A and B are two substances undergoing radioactive decay in a container. The "
   "half life of A is 15 min and that of B is 5 min. If the initial concentration "
   "of B is 4 times that of A and they both start decaying at the same time, how "
   "much time will it take for the concentration of both of them to be same? "
   "____________ min.",
   [],
   "After t minutes A is left with A&#8320;(&#189;)<sup>t/15</sup> and B with "
   "4A&#8320;(&#189;)<sup>t/5</sup>. Setting them equal gives "
   "4 = 2<sup>t/5 &minus; t/15</sup> = 2<sup>2t/15</sup>, so 2t/15 = 2.",
   "15", "(15)",
   ["decay in a container", "half life of A is 15"],
   why="Work in powers of two rather than logarithms. The head start of 4 is two "
       "doublings, and B loses two extra half-lives in exactly 15 minutes."),

 Q('Atomic Structure', 1, '2025-04-07', 2, 67,
   "The extra stability of half-filled subshell is due to "
   "<b>A.</b> Symmetrical distribution of electrons "
   "<b>B.</b> Smaller coulombic repulsion energy "
   "<b>C.</b> The presence of electrons with the same spin in non-degenerate "
   "orbitals <b>D.</b> Larger exchange energy "
   "<b>E.</b> Relatively smaller shielding of electrons by one another. "
   "Identify the correct statements",
   ["(B), (D) and (E) only", "(A), (B), (D) and (E) only",
    "(B), (C) and (D) only", "(A), (B) and (D) only"],
   "All of A, B, D and E are standard reasons. C is the one that is wrong: the "
   "parallel-spin electrons of a half-filled subshell sit in <i>degenerate</i> "
   "orbitals, which is what Hund's rule is about.",
   "(2)", "(2)",
   ["extra stability of half-filled subshell", "exchange energy"],
   why="Exchange energy is the dominant term and the one usually left out of a "
       "first answer. It is why Cr is 3d&#8309;4s&sup1; and not 3d&#8308;4s&sup2;."),
 Q('Atomic Structure', 0, '2023-01-24', 2, 35,
   "The number of s-electrons present in an ion with 55 protons in its unipositive "
   "state is",
   ["8", "9", "12", "10"],
   "Z = 55 is caesium, [Xe]6s&sup1;. Removing one electron gives the xenon core, "
   "whose s electrons are 1s&sup2; 2s&sup2; 3s&sup2; 4s&sup2; 5s&sup2;.",
   "(4) 10", "(4)",
   ["55 protons", "unipositive"],
   why="The electron removed is the 6s one, which is exactly the one you would "
       "otherwise count. Write the configuration of the <i>ion</i>, not the "
       "atom."),
 Q('Atomic Structure', 2, '2023-01-25', 2, 51,
   "The number of given orbitals which have electron density along the axis is "
   "_______ "
   "p<sub>x</sub>, p<sub>y</sub>, p<sub>z</sub>, d<sub>xy</sub>, "
   "d<sub>yz</sub>, d<sub>xz</sub>, d<sub>z&sup2;</sub>, "
   "d<sub>x&sup2;&minus;y&sup2;</sub>",
   [],
   "All three p orbitals point along their own axis. Of the d orbitals only "
   "d<sub>z&sup2;</sub> and d<sub>x&sup2;&minus;y&sup2;</sub> have their lobes on "
   "the axes; the other three lie <i>between</i> them. That is 3 + 2 = 5.",
   "5", "(5.00)",
   ["electron density along the axis"],
   why="This is exactly the e<sub>g</sub> / t<sub>2g</sub> split of crystal field "
       "theory in disguise &mdash; the two axial d orbitals are the ones the "
       "ligands point at."),

 Q('Classification of Elements and Periodicity', 0, '2025-01-24', 2, 11,
   "The successive ionisation energy (I.E.) of an element 'X' is given as "
   "I.E&#8321; = 500, I.E&#8322; = 600, I.E&#8323; = 2000, I.E&#8324; = 2200, "
   "I.E&#8325; = 2600, data given in kJ/mol. Find out the group number of element "
   "X.",
   ["Group &rarr; 3", "Group &rarr; 14", "Group &rarr; 2", "Group &rarr; 13"],
   "Look for the big jump. It comes between the second and the third, so the atom "
   "gives up two electrons easily and then hits a noble-gas core. Two valence "
   "electrons means group 2.",
   "(3)", "(3)",
   ["successive ionisation energy", "group number"],
   why="Count how many ionisations happen <i>before</i> the jump &mdash; that is "
       "the number of valence electrons, and it names the group."),

 Q('d- and f-Block Elements', 2, '2023-01-31', 2, 49,
   "Which of the following elements have half-filled f-orbitals in their ground "
   "state? (Given: atomic number Sm = 62; Eu = 63; Tb = 65; Gd = 64; Pm = 61) "
   "<b>A.</b> Sm <b>B.</b> Eu <b>C.</b> Tb <b>D.</b> Gd <b>E.</b> Pm. "
   "Choose the correct answer from the options given below:",
   ["B and D only", "A and E only", "A and B only", "C and D only"],
   "Half-filled means f&#8311;. Europium is [Xe]4f&#8311;6s&sup2; and gadolinium "
   "is [Xe]4f&#8311;5d&sup1;6s&sup2; &mdash; Gd puts its extra electron in 5d "
   "rather than break the half-filled shell, which is the whole point of the "
   "question.",
   "(1)", "(1)",
   ["half-filled f-orbitals", "ground state"],
   why="Gd is the lanthanoid equivalent of Cr and Cu: a half-filled shell is "
       "worth protecting, so the next electron goes elsewhere."),
 Q('d- and f-Block Elements', 1, '2024-04-04', 1, 75,
   "The element which shows only one oxidation state other than its elemental form "
   "is:",
   ["Cobalt", "Scandium", "Titanium", "Nickel"],
   "Scandium has just three electrons outside argon (3d&sup1;4s&sup2;) and loses "
   "all three, giving only Sc&sup3;&#8314;. The others have enough d electrons to "
   "reach several stable states.",
   "(2) Scandium", "(2)",
   ["shows only one oxidation state"],
   why="Variable oxidation state needs d electrons to spare. Sc at one end and Zn "
       "at the other are the two that do not have them &mdash; which is also why "
       "some do not count them as true transition metals."),
 Q('d- and f-Block Elements', 2, '2024-04-09', 2, 80,
   "The electronic configuration of Einsteinium is: (Given atomic number of "
   "Einsteinium = 99)",
   ["[Rn] 5f&sup1;&sup2; 6d&#8304; 7s&sup2;", "[Rn] 5f&sup1;&sup1; 6d&#8304; 7s&sup2;",
    "[Rn] 5f&sup1;&sup3; 6d&#8304; 7s&sup2;", "[Rn] 5f&sup1;&#8304; 6d&#8304; 7s&sup2;"],
   "Radon is 86, so 13 electrons remain. Two go to 7s and the actinoid series "
   "fills 5f, leaving 5f&sup1;&sup1;.",
   "(2)", "(2)",
   ["electronic configuration of Einsteinium"],
   why="Subtract the noble-gas core first, then place 7s&sup2;, then put "
       "everything else in 5f. The arithmetic is the question."),
 Q('d- and f-Block Elements', 0, '2025-04-03', 2, 74,
   "Among Sc, Mn, Co and Cu, identify the element with highest enthalpy of "
   "atomisation. The spin only magnetic moment value of that element in its +2 "
   "oxidation state is _____ BM (in nearest integer).",
   [],
   "Enthalpy of atomisation tracks the number of unpaired d electrons available "
   "for metallic bonding; among these four cobalt is highest at 425 kJ/mol. "
   "Co&sup2;&#8314; is 3d&#8311;, so n = 3 and "
   "&mu; = &radic;(3 &times; 5) = 3.87 BM.",
   "4", "(4)",
   ["highest enthalpy of atomisation", "spin only magnetic moment"],
   why="Two steps, and the second is the easy one &mdash; but only if you get the "
       "d-electron count of the <b>ion</b> right. Co&sup2;&#8314; is d&#8311;, "
       "not d&#8311;4s&sup2;."),

 Q('Some Basic Concepts of Chemistry', 0, '2026-04-06', 1, 53,
   "An oxide of iron contains 69.9% iron, its empirical formula, is: "
   "(Given: Molar mass of Fe and O are 56 and 16 g mol&#8315;&sup1; respectively.)",
   ["FeO", "Fe&#8322;O&#8323;", "Fe&#8323;O&#8324;", "FeO&#8323;"],
   "Per 100 g: Fe 69.9/56 = 1.248 mol, O 30.1/16 = 1.881 mol. The ratio is "
   "1 : 1.507, and multiplying by 2 gives 2 : 3.",
   "(2) Fe&#8322;O&#8323;", "(2)",
   ["oxide of iron contains 69.9", "Molar mass of Fe"],
   why="Divide by the smaller, then clear the fraction. Stopping at 1 : 1.5 and "
       "rounding to FeO is the mistake option 1 is waiting for."),

 Q('Basic Principles of Organic Chemistry', 3, '2023-01-29', 1, 50,
   "Compound that will give positive Lassaigne's test for both nitrogen and "
   "halogen is",
   ["N&#8322;H&#8324;&middot;HCl", "CH&#8323;NH&#8322;&middot;HCl",
    "NH&#8324;Cl", "NH&#8322;OH&middot;HCl"],
   "The test needs the elements bound to <i>carbon</i>, because sodium fusion has "
   "to make NaCN. Only CH&#8323;NH&#8322;&middot;HCl has carbon in it; the other "
   "three have no carbon at all, so their nitrogen cannot become cyanide.",
   "(2)", "(2)",
   ["positive Lassaigne", "nitrogen and halogen"],
   why="The one-line rule: no carbon, no Lassaigne test for nitrogen. It is why "
       "hydrazine and ammonium salts fail it."),
 Q('Basic Principles of Organic Chemistry', 3, '2026-01-22', 2, 56,
   "When 1 g of compound (X) is subjected to Kjeldahl's method for estimation of "
   "nitrogen, 15 mL, 1M H&#8322;SO&#8324; was neutralized by ammonia evolved. The "
   "percentage of nitrogen in compound (X) is:",
   ["21", "0.42", "42", "0.21"],
   "H&#8322;SO&#8324; is dibasic, so 15 mL of 1 M is 30 millimoles of acid "
   "equivalents and therefore 30 millimoles of NH&#8323;, i.e. 30 mmol of "
   "nitrogen. Mass of N = 0.030 &times; 14 = 0.42 g, which in 1 g of sample is "
   "42%.",
   "(3) 42", "(3)",
   ["Kjeldahl", "percentage of nitrogen"],
   why="The factor of two for the dibasic acid is the whole question &mdash; drop "
       "it and you get 21, which is option 1."),
 Q('Basic Principles of Organic Chemistry', 3, '2025-01-22', 1, 24,
   "In Carius method 180 mg of organic compound gives 143.5 mg of AgCl. Find the "
   "percentage of Cl in the organic compound. (Nearest integer)",
   [],
   "Every mole of AgCl (143.5 g) carries one mole of Cl (35.5 g). So the chlorine "
   "is 143.5 &times; 35.5/143.5 = 35.5 mg, and 35.5/180 = 19.7%.",
   "20", "(20)",
   ["Carius method", "percentage of Cl"],
   why="143.5 mg of AgCl is exactly one millimole, which the paper has chosen "
       "deliberately &mdash; spotting it removes all the arithmetic."),
 Q('Basic Principles of Organic Chemistry', 2, '2023-01-25', 2, 49,
   "The isomeric deuterated bromide with molecular formula C&#8324;H&#8328;DBr "
   "having two chiral carbon atoms is",
   ["2&ndash;Bromo&ndash;1&ndash;deuterobutane",
    "2&ndash;Bromo&ndash;2&ndash;deuterobutane",
    "2&ndash;Bromo&ndash;3&ndash;deuterobutane",
    "2&ndash;Bromo&ndash;1&ndash;deutero&ndash;2&ndash;methylpropane"],
   "In 2-bromo-3-deuterobutane, C2 carries H, Br, CH&#8323; and "
   "CHD&ndash;CH&#8323;, and C3 carries H, D, CH&#8323; and CHBr&ndash;CH&#8323;. "
   "Both have four different groups. Deuterium counts as different from hydrogen "
   "for this purpose, which is what makes C3 a stereocentre at all.",
   "(3)", "(3)",
   ["deuterated bromide", "two chiral carbon atoms"],
   why="A carbon bearing H and D plus two different groups <i>is</i> a "
       "stereocentre. It is the standard way papers hide one in plain sight."),
 Q('Basic Principles of Organic Chemistry', 2, '2026-01-21', 1, 66,
   "Identify correct statement from the following: "
   "<b>A.</b> Propanal and propanone are functional isomers. "
   "<b>B.</b> Ethoxyethane and methoxypropane are metamers. "
   "<b>C.</b> But-2-ene shows optical isomerism. "
   "<b>D.</b> But-1-ene and but-2-ene are functional isomers. "
   "<b>E.</b> Pentane and 2, 2-dimethyl propane are chain isomers. "
   "Choose the correct answer from the options given below:",
   ["B, C and D only", "A, B and C only", "A, B and E only", "C, D and E only"],
   "A, B and E are right. C fails because but-2-ene has no stereocentre &mdash; "
   "it shows <i>geometrical</i>, not optical, isomerism. D fails because both are "
   "alkenes: moving the double bond along the chain is positional isomerism.",
   "(3)", "(3)",
   ["functional isomers", "metamers"],
   why="Functional isomers have different functional groups; positional isomers "
       "have the same group somewhere else. D confuses exactly those two."),
 Q('Basic Principles of Organic Chemistry', 3, '2024-04-04', 1, 73,
   "Which of the following nitrogen containing compound does not give Lassaigne's "
   "test?",
   ["Phenyl hydrazine", "Glycene", "Urea", "Hydrazine"],
   "Hydrazine is N&#8322;H&#8324; &mdash; there is no carbon in it, so sodium "
   "fusion cannot form NaCN and the nitrogen cannot be detected as Prussian blue.",
   "(4) Hydrazine", "(4)",
   ["does not give Lassaigne"],
   why="The same rule as the previous question, asked from the other end. Scan "
       "the four formulae for carbon before anything else."),

 Q('Biomolecules, Polymers and Everyday Chemistry', 2, '2024-01-27', 1, 27,
   "When nucleotide forms dimer the linkage present between is",
   ["Disulphide linkage", "Glycosidic linkage", "Phosphodiester linkage",
    "Peptide linkage"],
   "A nucleotide is base + sugar + phosphate. Two of them join when the phosphate "
   "on one sugar's 5&prime; carbon esterifies the 3&prime; &ndash;OH of the next "
   "&mdash; two ester bonds through one phosphate, hence <i>phospho&shy;diester</i>.",
   "(3)", "(3)",
   ["nucleotide forms dimer", "linkage"],
   why="Three linkages, three places: glycosidic joins base to sugar, "
       "phosphodiester joins nucleotide to nucleotide, peptide joins amino acids."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 0, '2025-01-29', 1, 1,
   "Which of the following is animal starch?",
   ["Glycogen", "Lactose", "Amylopectin", "Amylose"],
   "Glycogen is the animal storage polysaccharide, stored in liver and muscle. "
   "Amylose and amylopectin are the two components of plant starch, and lactose "
   "is a disaccharide, not a store.",
   "(1) Glycogen", "(1)",
   ["animal starch"],
   why="Glycogen is structurally like amylopectin but much more branched, which "
       "is what lets it be mobilised quickly."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 2, '2026-01-24', 2, 53,
   "The number of possible tripeptides formed involving alanine (ala), glycine "
   "(gly) and valine (val), where no amino acid has been used more than once is:",
   ["6", "3", "4", "8"],
   "A peptide has a direction, so the order matters: the three residues can be "
   "arranged in 3! = 6 ways.",
   "(1) 6", "(1)",
   ["tripeptides", "no amino acid has been used more than once"],
   why="Gly-Ala-Val and Val-Ala-Gly are different molecules, because one end "
       "carries the free &ndash;NH&#8322; and the other the free &ndash;COOH."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 2, '2025-01-23', 2, 5,
   "&alpha;-helix protein and &beta;-pleated sheets protein belong to which one of "
   "the following types of protein?",
   ["Primary", "Secondary", "Tertiary", "Quarternary"],
   "Secondary structure is the regular local shape the backbone takes up through "
   "hydrogen bonding &mdash; and the &alpha;-helix and the &beta;-pleated sheet "
   "are its two forms.",
   "(2) Secondary", "(2)",
   ["pleated sheets protein"],
   why="Primary is the sequence, secondary the local folding, tertiary the "
       "overall three-dimensional shape, quaternary the assembly of several "
       "chains."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 2, '2024-02-01', 1, 8,
   "Complementary strand of DNA in ATGCTTCA is:",
   ["TACGAAGA", "TACGAAGT", "TAGCAACA", "TAGCTACT"],
   "A pairs with T and G with C, base by base: A&rarr;T, T&rarr;A, G&rarr;C, "
   "C&rarr;G, T&rarr;A, T&rarr;A, C&rarr;G, A&rarr;T gives TACGAAGT.",
   "(2) TACGAAGT", "(2)",
   ["Complementary strand"],
   why="The last base is the one the distractors change. Work right through to "
       "the end rather than matching the first few."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 3, '2022-06-24', 2, 18,
   "Which of the following is not an example of a condensation polymer?",
   ["Nylon 6,6", "Dacron", "Buna-N", "Silicone"],
   "Buna-N is made by adding 1,3-butadiene to acrylonitrile &mdash; nothing is "
   "eliminated. The other three all lose a small molecule as they form.",
   "(3) Buna-N", "(C)",
   ["not an example of a condensation polymer"],
   why="The &lsquo;Buna&rsquo; family is always addition. Condensation polymers "
       "come from monomers with two functional groups each."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 3, '2023-01-30', 1, 1040,
   "Caprolactam when heated at high temperature in presence of water, gives",
   ["Teflon", "Dacron", "Nylon 6, 6", "Nylon 6"],
   "Caprolactam is a seven-membered cyclic amide. Water opens the ring and the "
   "resulting amino acid self-condenses &mdash; one monomer, six carbons, hence "
   "Nylon 6.",
   "(4) Nylon 6", "(4)",
   ["Caprolactam"],
   why="Nylon 6 comes from one monomer, Nylon 6,6 from two (hexamethylenediamine "
       "and adipic acid). The number of names tells you the number of monomers."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 4, '2023-01-31', 1, 45,
   "Which of the following artificial sweeteners has the highest sweetness value "
   "in comparison to cane sugar?",
   ["Aspartame", "Sucralose", "Alitame", "Saccharin"],
   "The order is alitame &gt; sucralose &gt; saccharin &gt; aspartame, with "
   "alitame about 2000 times as sweet as sucrose.",
   "(3) Alitame", "(3)",
   ["artificial sweeteners", "highest sweetness value"],
   why="Alitame is a dipeptide like aspartame but far sweeter and heat-stable, "
       "which is why aspartame cannot be used in cooking and it can."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 4, '2022-06-24', 1, 19,
   "Which of the following is not a broad-spectrum antibiotic?",
   ["Vancomycin", "Ampicillin", "Ofloxacin", "Penicillin G"],
   "Penicillin G acts on a narrow range of mostly Gram-positive organisms. The "
   "other three are effective across both Gram-positive and Gram-negative "
   "bacteria.",
   "(4) Penicillin G", "(D)",
   ["not a broad-spectrum antibiotic"],
   why="Ampicillin is the semi-synthetic broad-spectrum relative of penicillin "
       "G &mdash; the pair is set precisely because they look similar."),
 Q('Biomolecules, Polymers and Everyday Chemistry', 0, '2025-01-22', 1, 9,
   "Which of the following acids is also known as vitamin C?",
   ["Adipic acid", "Ascorbic acid", "Saccharic acid", "Aspartic acid"],
   "Ascorbic acid <i>is</i> vitamin C &mdash; the name means "
   "&lsquo;anti-scorbutic&rsquo;, i.e. the thing that prevents scurvy.",
   "(2) Ascorbic acid", "(2)",
   ["also known as", "vitamin C"],
   why="It is water-soluble, which is why it is not stored and has to be eaten "
       "regularly."),

 Q('Aldehydes, Ketones and Carboxylic Acids', 0, '2025-01-24', 1, 6,
   "Which of the following is most reactive towards nucleophilic addition reaction.",
   ["Para-nitro benzaldehyde", "Para-methyl benzaldehyde", "Benzaldehyde",
    "Acetophenone"],
   "Nucleophilic addition wants the carbonyl carbon as electron-poor and as "
   "unhindered as possible. The &minus;NO&#8322; group withdraws strongly, so "
   "p-nitrobenzaldehyde is the most electrophilic; &minus;CH&#8323; donates, and "
   "acetophenone's extra methyl both donates and gets in the way.",
   "(1) Para-nitro benzaldehyde", "(1)",
   ["most reactive towards nucleophilic addition"],
   why="Two effects, both pointing the same way: electronic and steric. "
       "Aldehydes always beat the corresponding ketones on each."),
 Q('Aldehydes, Ketones and Carboxylic Acids', 1, '2025-01-28', 1, 12,
   "Which of the following reaction(s)/test(s) can be used to distinguish "
   "acetaldehyde and acetone? "
   "<b>(A)</b> Iodoform Test <b>(B)</b> Cannizzaro "
   "<b>(C)</b> Aldol Condensation <b>(D)</b> Fehling's Test "
   "<b>(E)</b> Tollen's Test <b>(F)</b> Clemmensen's Reduction",
   ["(D), (E) Only", "(A), (B), (C), (F) only", "(B), (C), (F) only",
    "(B), (C), (D), (E) only"],
   "A test only distinguishes them if one responds and the other does not. "
   "Fehling's and Tollens' oxidise the aldehyde and leave the ketone alone. Both "
   "compounds have a CH&#8323;CO&ndash; group, so both give iodoform; both have "
   "&alpha;-hydrogens, so both give aldol; both are reduced by Clemmensen; and "
   "<i>neither</i> gives Cannizzaro, since that needs no &alpha;-hydrogen.",
   "(1)", "(1)",
   ["distinguish acetaldehyde and acetone", "Fehling"],
   why="A test both compounds pass is as useless as one both fail. Cannizzaro is "
       "on the list for exactly that reason."),
 Q('Aldehydes, Ketones and Carboxylic Acids', 1, '2025-04-03', 1, 61,
   "Number of molecules from below which cannot give iodoform reaction is: "
   "Ethanol, Isopropyl alcohol, Bromoacetone, 2-Butanol, 2-Butanone, Butanal, "
   "2-Pentanone, 3-Pentanone, Pentanal and 3-Pentanol",
   ["5", "4", "3", "2"],
   "Iodoform needs a CH&#8323;CO&ndash; group or a CH&#8323;CH(OH)&ndash; group "
   "that can be oxidised to one. Butanal, pentanal, 3-pentanone and 3-pentanol "
   "have neither &mdash; four in all. Note that 2-pentanone does give it, since "
   "it is a methyl ketone.",
   "(2) 4", "(2)",
   ["cannot give ioddoform reaction"],
   why="The paper's own solution lists 2-pentanone among the failures, which is "
       "wrong &mdash; but its count of 4 is right because butanal, pentanal, "
       "3-pentanone and 3-pentanol are the four. Check the rule yourself rather "
       "than the list."),
 Q('Aldehydes, Ketones and Carboxylic Acids', 2, '2026-01-22', 2, 68,
   "The compound A, C&#8328;H&#8328;O&#8322; reacts with acetophenone to form a "
   "single product via cross-Aldol condensation. The compound A on reaction with "
   "conc. NaOH forms a substituted benzyl alcohol as",
   ["2-hydroxy acetophenone", "4-methyoxy benzaldehyde",
    "4-hydroxy benzylaldehyde", "4-methyl benzoic acid"],
   "Two clues. A gives Cannizzaro with concentrated NaOH, so it is an aldehyde "
   "with <i>no</i> &alpha;-hydrogen &mdash; an aromatic aldehyde. And a "
   "cross-aldol giving a single product needs A to have no &alpha;-hydrogen "
   "either, so only the acetophenone can enolise. "
   "C&#8328;H&#8328;O&#8322; fits 4-methoxybenzaldehyde.",
   "(2) 4-methyoxy benzaldehyde", "(2)",
   ["cross", "Aldol condensation", "substituted benzyl alcohol"],
   why="A clean cross-aldol always pairs a partner with &alpha;-hydrogens against "
       "one without. That is the same condition that makes Cannizzaro possible."),

 Q('Haloalkanes and Haloarenes', 0, '2026-04-04', 1, 65,
   "Match the List-I with List-II. "
   "<b>A.</b> Finkelstein reaction <b>B.</b> Swarts reaction "
   "<b>C.</b> Sandmeyer's reaction <b>D.</b> Fittig reaction; against "
   "<b>I.</b> SbF&#8323; <b>II.</b> Na, dry ether <b>III.</b> NaI "
   "<b>IV.</b> Cu&#8322;Cl&#8322;. "
   "Choose the correct answer from the options given below:",
   ["A-I, B-IV, C-III, D-III", "A-III, B-I, C-IV, D-II",
    "A-IV, B-II, C-I, D-III", "A-I, B-III, C-II D-IV"],
   "Finkelstein swaps a chloride or bromide for iodide with NaI in dry acetone; "
   "Swarts puts fluorine in with a metal fluoride such as SbF&#8323;; Sandmeyer "
   "replaces a diazonium group using a copper(I) halide; Fittig couples two aryl "
   "halides with sodium in dry ether.",
   "(2)", "(2)",
   ["Finkelstein reaction", "Swarts reaction"],
   why="Option 1 uses III twice, so it can be struck out before any chemistry is "
       "done. Scan a match-list's options for repeats first."),

 Q('Hydrocarbons', 2, '2025-01-29', 2, 58,
   "Given below are two statements: "
   "<b>Statement (I):</b> On nitration of m-xylene with HNO&#8323;, "
   "H&#8322;SO&#8324; followed by oxidation, 4-nitrobenzene-1,3-dicarboxylic acid "
   "is obtained as the major product. "
   "<b>Statement (II):</b> CH&#8323; group is o/p-directing while NO&#8322; group "
   "is m-directing group. "
   "In the light of the above statements, choose the correct answer from the "
   "options given below:",
   ["Both Statement I and Statement II are false",
    "Statement I is false but Statement II is true",
    "Both Statement I and Statement II are true",
    "Statement I is true but Statement II is false"],
   "Both hold. In m-xylene the two methyls direct the incoming nitro group to the "
   "position ortho to one and para to the other &mdash; carbon 4 &mdash; and "
   "oxidising both methyls to &ndash;COOH afterwards gives the named acid.",
   "(3)", "(3)",
   ["nitration of m-xylene", "directing group"],
   why="Nitrate first, oxidise second. Doing it the other way round puts a "
       "m-directing &ndash;COOH on the ring and sends the nitro group somewhere "
       "else entirely."),
 Q('Hydrocarbons', 0, '2026-04-02', 1, 72,
   "Consider the isomers of hydrocarbon with molecular formula "
   "C&#8325;H&#8321;&#8320;. These isomers do not decolourise KMnO&#8324; "
   "solution. These isomers are subjected to chlorination with chlorine in "
   "presence of light to give monochloro compounds. The total number of "
   "monochloro compounds (structural isomers only) formed is _____.",
   [],
   "Not decolourising KMnO&#8324; rules out the alkenes, so the isomers are the "
   "five cycloalkanes of C&#8325;H&#8321;&#8320;: cyclopentane, "
   "methylcyclobutane, 1,1-dimethylcyclopropane, 1,2-dimethylcyclopropane and "
   "ethylcyclopropane. Counting the distinct hydrogen environments in each gives "
   "1 + 4 + 2 + 4 + 3 = 14.",
   "14", "(14)",
   ["do not decolourise", "monochloro compounds"],
   why="The negative Baeyer test is the filter: it converts &lsquo;isomers of "
       "C&#8325;H&#8321;&#8320;&rsquo; into &lsquo;the cycloalkanes&rsquo;, which "
       "is a list of five instead of a list of twelve."),

 Q('Organic Compounds containing Nitrogen', 2, '2024-04-08', 1, 87,
   "If 279 g of aniline is reacted with one equivalent of benzenediazonium "
   "chloride, the maximum amount of aniline yellow formed will be _____ g. "
   "(nearest integer) (consider complete conversion)",
   [],
   "Aniline is 93 g/mol, so 279 g is 3 mol. Coupling with the diazonium salt "
   "gives p-aminoazobenzene, C&#8321;&#8322;H&#8321;&#8321;N&#8323;, of molar "
   "mass 197. Three moles gives 591 g.",
   "591", "(591)",
   ["aniline is reacted", "aniline yellow"],
   why="Coupling joins the two rings and loses only HCl, so the product's mass is "
       "the two halves added &mdash; there is no fragment to subtract from the "
       "aniline."),

 Q('Chemical Bonding and Molecular Structure', 4, '2024-04-04', 2, 64,
   "The correct statement/s about Hydrogen bonding is/are: "
   "<b>A.</b> Hydrogen bonding exists when H is covalently bonded to the highly "
   "electro negative atom. <b>B.</b> Intermolecular H bonding is present in "
   "o-nitro phenol. <b>C.</b> Intramolecular H bonding is present in HF. "
   "<b>D.</b> The magnitude of H bonding depends on the physical state of the "
   "compound. <b>E.</b> H-bonding has powerful effect on the structure and "
   "properties of compounds. "
   "Choose the correct answer from the options given below:",
   ["A only", "A, D, E only", "A, B, D only", "A, B, C only"],
   "A, D and E are the standard statements. B is false &mdash; o-nitrophenol's "
   "bonding is <i>intra</i>molecular, which is exactly why it is the volatile "
   "isomer. C reverses the same word: HF's bonding is between molecules, and it "
   "cannot be within one, since a diatomic has nothing to reach round to.",
   "(2)", "(2)",
   ["Hydrogen bonding is/are", "Intermolecular H bonding"],
   why="Two of the five statements are the words <i>inter</i> and <i>intra</i> "
       "swapped. Read that prefix first in any hydrogen-bonding question."),

 Q('Practical and Analytical Chemistry', 1, '2022-07-26', 1, 11,
   "Which technique among the following, is most appropriate in separation of a "
   "mixture of 100 mg of p-nitrophenol and picric acid?",
   ["Steam distillation", "2-5 ft long column of silica gel", "Sublimation",
    "Preparative TLC (Thin Layer Chromatography)"],
   "100 mg is a small quantity, and the two compounds are close relatives that "
   "differ only in R<sub>f</sub> on silica. A column is built for gram "
   "quantities; neither compound sublimes or is steam-volatile enough to "
   "separate. Preparative TLC is the technique made for milligram amounts.",
   "(4)", "(D)",
   ["separation of a mixture of 100 mg", "picric acid"],
   why="Match the technique to the <i>scale</i> as well as to the property. The "
       "quantity in the question is there to be used."),
 Q('Practical and Analytical Chemistry', 1, '2023-01-29', 2, 43,
   "A solution of CrO&#8325; in amyl alcohol has a &hellip; colour",
   ["Green", "Orange&ndash;Red", "Yellow", "Blue"],
   "CrO&#8325; is chromium peroxide, made when acidified dichromate meets "
   "hydrogen peroxide. It is unstable in water but is stabilised by extraction "
   "into ether or amyl alcohol, where its blue colour is the confirmatory test "
   "for chromium.",
   "(4) Blue", "(4)",
   ["amyl alcohol", "colour"],
   why="The colour is the test. The organic layer is there to keep "
       "CrO&#8325; alive long enough to be seen."),
 # ---- closing the chapters that had no question at all -----------------------

 Q('Electrochemistry', 3, '2022-06-24', 2, 8,
   "In the industrial production of which of the following, molecular hydrogen is "
   "obtained as a byproduct?",
   ["NaOH", "NaCl", "Na metal", "Na&#8322;CO&#8323;"],
   "The chlor-alkali process electrolyses brine. At the anode chloride is oxidised "
   "to Cl&#8322;; at the cathode it is <i>water</i> that is reduced, not "
   "Na&#8314;, giving H&#8322; and leaving OH&#8315; behind &mdash; so the three "
   "products are NaOH, Cl&#8322; and H&#8322;.",
   "(1) NaOH", "(A)",
   ["molecular hydrogen is obtained as a byproduct"],
   why="Sodium metal is <i>not</i> made this way: it needs molten NaCl, because "
       "in water the reduction of water always wins over the reduction of "
       "Na&#8314;."),

 Q('Solutions', 0, '2023-01-24', 1, 49,
   "In the depression of freezing point experiment "
   "<b>A.</b> Vapour pressure of the solution is less than that of pure solvent "
   "<b>B.</b> Vapour pressure of the solution is more than that of pure solvent "
   "<b>C.</b> Only solute molecules solidify at the freezing point "
   "<b>D.</b> Only solvent molecules solidify at the freezing point",
   ["A and D only", "B and C only", "A and C only", "A only"],
   "A non-volatile solute lowers the vapour pressure, so A is right and B wrong. "
   "And it is the pure solvent that crystallises out &mdash; which is <i>why</i> "
   "the freezing point falls, since the solid must reach the same lowered vapour "
   "pressure as the solution.",
   "(1)", "(1)",
   ["depression of freezing point experiment", "Vapour pressure of the solution"],
   why="The whole of &Delta;T&#7584; follows from the vapour-pressure curves "
       "meeting at a lower temperature. Statement D is the physical reason, not a "
       "separate fact."),
 Q('Solutions', 2, '2022-06-24', 2, 1002,
   "A company dissolves 'x' amount of CO&#8322; at 298 K in 1 litre of water to "
   "prepare soda water. X = _____ &times; 10&#8315;&sup3; g. (nearest integer) "
   "(Given: partial pressure of CO&#8322; at 298 K = 0.835 bar. Henry's law "
   "constant for CO&#8322; at 298 K = 1.67 kbar. Atomic mass of H, C and O is 1, "
   "12, and 16 g mol&#8315;&sup1;, respectively)",
   [],
   "Henry's law: p = K<sub>H</sub>x, so "
   "x<sub>CO&#8322;</sub> = 0.835/1670 = 5 &times; 10&#8315;&#8308;. One litre of "
   "water is 55.5 mol, so n(CO&#8322;) &asymp; 55.5 &times; 5 &times; "
   "10&#8315;&#8308; = 0.02775 mol, and the mass is 44 &times; 0.02775 = 1.221 g.",
   "1221", "(1221)",
   ["soda water", "Henry"],
   why="K<sub>H</sub> is in kbar and the pressure in bar &mdash; converting "
       "before dividing is where this one is lost. And the mole fraction is so "
       "small that n/(n + 55.5) can be taken as n/55.5."),

 Q('p-Block Elements', 1, '2022-06-24', 1, 11,
   "The most stable trihalide of nitrogen is:",
   ["NF&#8323;", "NCl&#8323;", "NBr&#8323;", "NI&#8323;"],
   "Stability falls down the group: the N&ndash;X bond weakens as the halogen "
   "grows, and nitrogen is too small to carry three big halogens comfortably. "
   "NCl&#8323; is explosive, and NBr&#8323; and NI&#8323; are known only as "
   "ammoniates.",
   "(1) NF&#8323;", "(A)",
   ["most stable trihalide of nitrogen"],
   why="Nitrogen's small size is the common thread of this chapter &mdash; it is "
       "also why it cannot expand its octet and why N&#8322; is so inert."),
 Q('p-Block Elements', 2, '2024-04-09', 2, 81,
   "Number of oxygen atoms present in chemical formula of fuming sulphuric acid "
   "is _______.",
   [],
   "Fuming sulphuric acid, or oleum, is H&#8322;SO&#8324; saturated with "
   "SO&#8323;, and its formula is written as pyrosulphuric acid "
   "H&#8322;S&#8322;O&#8327;. Counting the oxygens gives 7.",
   "7", "(7)",
   ["oxygen atoms present in chemical formula"],
   why="Oleum is the anhydride-rich form: H&#8322;SO&#8324; + SO&#8323; "
       "&rarr; H&#8322;S&#8322;O&#8327;, so the oxygens are 4 + 3."),

 Q('Solid State and Surface Chemistry', 3, '2023-01-29', 1, 33,
   "Which of the following salt solutions would coagulate the colloid solution "
   "formed when FeCl&#8323; is added to NaOH solution, at the fastest rate?",
   ["10 mL of 0.2 mol dm&#8315;&sup3; AlCl&#8323;",
    "10 mL of 0.1 mol dm&#8315;&sup3; Na&#8322;SO&#8324;",
    "10 mL of 0.1 mol dm&#8315;&sup3; Ca&#8323;(PO&#8324;)&#8322;",
    "10 mL of 0.15 mol dm&#8315;&sup3; CaCl&#8322;"],
   "FeCl&#8323; added to excess NaOH gives a <i>negatively</i> charged sol, so it "
   "is coagulated by cations, and by the Hardy&ndash;Schulze rule the power rises "
   "steeply with the charge. Al&sup3;&#8314; beats Ca&sup2;&#8314; and Na&#8314;, "
   "and here it is also the most concentrated.",
   "(1)", "(1)",
   ["coagulate the colloid", "fastest rate"],
   why="Which ion does the coagulating depends on the sign of the sol. "
       "FeCl&#8323; in <i>hot water</i> gives a positive sol and the answer would "
       "flip to the anion."),
 Q('Solid State and Surface Chemistry', 2, '2022-06-24', 2, 1005,
   "When 200 mL of 0.2 M acetic acid is shaken with 0.6 g of wood charcoal, the "
   "final concentration of acetic acid after adsorption is 0.1 M. The mass of "
   "acetic acid adsorbed per gram of carbon is ________ g.",
   [],
   "Moles before = 0.2 &times; 0.2 = 0.04; after = 0.1 &times; 0.2 = 0.02. So "
   "0.02 mol is adsorbed, which is 0.02 &times; 60 = 1.2 g, and per gram of "
   "charcoal that is 1.2/0.6.",
   "2", "(2)",
   ["wood charcoal", "adsorbed per gram of carbon"],
   why="Three conversions in a row &mdash; concentration to moles, moles to "
       "grams, grams to per-gram-of-adsorbent. The question is testing whether "
       "you carry out all three."),

 Q('Isolation of Metals and Environmental Chemistry', 0, '2022-07-26', 2, 7,
   "The metal that is not extracted from its sulphide ore is:",
   ["Aluminium", "Iron", "Lead", "Zinc"],
   "Aluminium comes from bauxite, a hydrated oxide, by the Bayer process and then "
   "Hall&ndash;H&eacute;roult electrolysis. Zinc comes from zinc blende and lead "
   "from galena, both sulphides; iron's chief ores are oxides, but iron pyrites "
   "FeS&#8322; is a sulphide ore of iron too.",
   "(1) Aluminium", "(A)",
   ["metal that is not extracted from its sulphide"],
   why="Sulphide ores are roasted to the oxide first, then reduced. Aluminium "
       "skips that route entirely because its oxide is far too stable to reduce "
       "with carbon."),
 Q('Isolation of Metals and Environmental Chemistry', 2, '2022-06-24', 2, 12,
   "Some gases are responsible for heating of atmosphere (green house effect). "
   "Identify from the following the gaseous species which does not cause it.",
   ["CH&#8324;", "O&#8323;", "H&#8322;O", "N&#8322;"],
   "A greenhouse gas must absorb infra-red, which needs a vibration that changes "
   "the dipole moment. N&#8322; is homonuclear and diatomic, so it has no such "
   "vibration at all. Methane, ozone and water vapour all do.",
   "(4) N&#8322;", "(D)",
   ["green house effect", "does not cause it"],
   why="O&#8322; is excluded for the same reason as N&#8322;, which is why the "
       "option list gives you ozone rather than oxygen."),
]

ALL = _ALL                      # the flat bank, referenced by formula cards
for _e in ALL:
    _e['id'] = f"{_e['date']}/{_e['shift']}/{_e['qno']}"

PYQ = {}                        # grouped by chapter, for the concept slides
for _e in _ALL:
    PYQ.setdefault(_e['ch'], []).append(_e)
