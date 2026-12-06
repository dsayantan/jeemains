# -*- coding: utf-8 -*-
"""Chemistry explanations for the revision booklet.  See explain_physics for the shape."""


def C(title, text, fig=None, ex=None):
    return dict(title=title, text=text, fig=fig, ex=ex)


CH = {}

CH['Equilibrium'] = [
 C("Equilibrium is dynamic, and K depends only on temperature",
   "At equilibrium both reactions are still running, just at equal rates. The "
   "constant K is fixed by temperature alone: changing a concentration or the "
   "pressure shifts the <i>position</i> but not the constant, and a catalyst changes "
   "neither — it only shortens the wait.",
   ex=("For N₂ + 3H₂ ⇌ 2NH₃, what happens to K if the pressure is raised?",
       "Pressure shifts the position towards fewer gas moles, i.e. to the right, "
       "but K is a function of T only.",
       "K is unchanged; the yield of NH₃ rises.")),
 C("Le Chatelier, in three moves",
   "Raise a concentration and the system consumes it. Raise the pressure and it "
   "moves to the side with fewer gas molecules. Raise the temperature and it "
   "moves in the endothermic direction. Adding an inert gas at constant <i>volume</i> "
   "does nothing at all, which is a favourite trap.",
   ex=("2SO₂ + O₂ ⇌ 2SO₃ is exothermic. How do high pressure and high temperature "
       "each affect the yield?",
       "Fewer moles on the right, so pressure helps; heat is a product, so "
       "temperature hurts.",
       "High pressure raises the yield, high temperature lowers it.")),
 C("pH, and the weak acid shortcut",
   "pH = −log[H⁺], and for water pH + pOH = 14 at 298 K. A strong acid dissociates "
   "completely so [H⁺] is just its concentration; a weak one needs "
   "[H⁺] = √(K_aC). Below about 10⁻⁶ M even a strong acid needs water's own H⁺ "
   "included, so the pH of 10⁻⁸ M HCl is just under 7, never 8.",
   ex=("Find the pH of 0.01 M acetic acid, K_a = 1.8×10⁻⁵.",
       "[H⁺] = √(1.8×10⁻⁵ × 10⁻²) = √(1.8×10⁻⁷) ≈ 4.24×10⁻⁴.",
       "pH ≈ 3.37.")),
 C("Buffers",
   "A weak acid with its salt resists pH change, because either added acid or "
   "added base is mopped up by one of the two components. "
   "pH = pK_a + log([salt]/[acid]), so the buffer works best when the two are "
   "equal — and diluting it leaves the pH almost untouched, since only the ratio "
   "appears.",
   ex=("An acid of pK_a 4.76 is mixed with an equal concentration of its sodium "
       "salt. Find the pH.",
       "log(1) = 0, so pH = pK_a.",
       "4.76.")),
 C("Solubility product and the common ion effect",
   "For a sparingly soluble salt, K_sp is the product of the ion concentrations "
   "at saturation. Adding a common ion pushes the equilibrium back and the "
   "solubility falls; precipitation begins as soon as the ionic product exceeds "
   "K_sp.",
   ex=("K_sp of AgCl is 1.8×10⁻¹⁰. Find its solubility in pure water.",
       "S² = K_sp, so S = √(1.8×10⁻¹⁰).",
       "≈ 1.34×10⁻⁵ M.")),
 C("Salt hydrolysis",
   "A salt of a strong acid and strong base gives a neutral solution; weak acid "
   "with strong base gives basic; strong acid with weak base gives acidic. With "
   "both weak, whichever is the weaker partner decides, through "
   "pH = 7 + ½(pK_a − pK_b).",
   ex=("Is a solution of sodium acetate acidic, basic or neutral?",
       "It is the salt of a weak acid and a strong base, so the acetate "
       "hydrolyses.",
       "Basic.")),
]

CH['Coordination Compounds'] = [
 C("Werner's two valencies",
   "The primary valency is the oxidation state and is satisfied by anions; the "
   "secondary valency is the coordination number and is satisfied by ligands held "
   "in fixed positions in space. That geometric fixing is what makes isomerism "
   "possible — and it is why only the ions outside the square brackets are "
   "precipitated by AgNO₃.",
   ex=("How many moles of AgCl does one mole of [Co(NH₃)₅Cl]Cl₂ give with excess "
       "AgNO₃?",
       "Only the two chlorides outside the coordination sphere are free.",
       "2 moles.")),
 C("Crystal field splitting, and high versus low spin",
   "Ligands approaching a metal ion split the five d orbitals. If the splitting "
   "Δ₀ is bigger than the energy cost of pairing, the electrons pair up — low "
   "spin, fewer unpaired electrons, smaller magnetic moment. A weak-field ligand "
   "leaves Δ₀ small and the electrons spread out — high spin. Tetrahedral "
   "complexes have Δ_t = (4/9)Δ₀ and so are always high spin.",
   fig='cft_splitting',
   ex=("[Fe(CN)₆]³⁻ has one unpaired electron. What does that tell you about "
       "CN⁻?",
       "Fe³⁺ is d⁵; one unpaired electron means the other four are paired, so Δ₀ "
       "beat the pairing energy.",
       "CN⁻ is a strong-field ligand, and the complex is low spin.")),
 C("The spectrochemical series, and colour",
   "Ligand field strength runs I⁻ < Br⁻ < Cl⁻ < F⁻ < OH⁻ < H₂O < NH₃ < en < NO₂⁻ "
   "< CN⁻ < CO. The size of Δ₀ sets which wavelength is absorbed, so it sets the "
   "colour — and a d⁰ or d¹⁰ ion, having no d–d transition available, is "
   "colourless.",
   ex=("Why is [Zn(NH₃)₄]²⁺ colourless?",
       "Zn²⁺ is d¹⁰, so there is no empty d orbital to promote an electron into.",
       "No d–d transition is possible.")),
 C("Isomerism",
   "Structural: ionisation, hydrate, linkage (NO₂⁻/ONO⁻) and coordination. "
   "Stereo: cis/trans in square planar and octahedral, fac/mer for MA₃B₃, and "
   "optical for octahedral chelates. A tetrahedral MA₂B₂ has no cis/trans, and a "
   "square planar complex cannot be optically active.",
   ex=("How many geometrical isomers does [Pt(NH₃)₂Cl₂] have, and what shape is "
       "it?",
       "Square planar allows cis and trans; tetrahedral would allow neither.",
       "Two — so the complex must be square planar.")),
 C("The chelate effect",
   "A bidentate or polydentate ligand grips the metal in a ring and gives a far "
   "more stable complex than the same number of separate ligands would. The "
   "reason is largely entropy: one chelating molecule displaces several "
   "monodentate ones, so the number of free particles rises.",
   ex=("Why is [Ni(en)₃]²⁺ more stable than [Ni(NH₃)₆]²⁺?",
       "Three en molecules replace six NH₃, so the number of free particles "
       "increases and ΔS is positive.",
       "The chelate effect — an entropy advantage.")),
 C("Magnetic moment tells you the geometry",
   "μ = √(n(n+2)) BM, where n is the number of unpaired electrons, so a measured "
   "moment identifies n and therefore the spin state and often the hybridisation. "
   "Nickel makes the point: [NiCl₄]²⁻ is tetrahedral and paramagnetic, "
   "[Ni(CN)₄]²⁻ is square planar and diamagnetic.",
   ex=("A complex has μ = 5.9 BM. How many unpaired electrons?",
       "√(n(n+2)) = 5.9 → n(n+2) = 34.8.",
       "n = 5.")),
]

CH['Aldehydes, Ketones and Carboxylic Acids'] = [
 C("The carbonyl group is an electrophile",
   "Oxygen pulls electron density off the carbon, leaving it open to nucleophilic "
   "attack. Aldehydes react faster than ketones because they have only one "
   "electron-releasing alkyl group instead of two, and are less crowded. Hence "
   "HCHO > CH₃CHO > acetone > acetophenone > benzophenone.",
   ex=("Which reacts faster with HCN, propanal or propanone?",
       "Propanal is an aldehyde: less steric crowding and less +I donation to the "
       "carbonyl carbon.",
       "Propanal.")),
 C("Tests that tell aldehydes from ketones",
   "Tollens' reagent gives a silver mirror with any aldehyde; Fehling's gives a "
   "red precipitate with aliphatic aldehydes but not aromatic ones. The iodoform "
   "test is different: it responds to a CH₃CO— or CH₃CH(OH)— group, so ethanal "
   "and acetone answer it while methanal and benzaldehyde do not.",
   ex=("Which of ethanol, methanol and propan-2-ol give the iodoform test?",
       "A CH₃CH(OH)— group is needed.",
       "Ethanol and propan-2-ol; methanol does not.")),
 C("Aldol needs an α-hydrogen, Cannizzaro needs none",
   "With at least one α-hydrogen a carbonyl compound undergoes aldol condensation "
   "under dilute base. Without one — HCHO, benzaldehyde, "
   "2,2-dimethylpropanal — it disproportionates instead under concentrated "
   "alkali, one molecule oxidised and one reduced. That single test decides which "
   "product a question wants.",
   ex=("What does benzaldehyde give with concentrated NaOH?",
       "No α-hydrogen, so Cannizzaro rather than aldol.",
       "Benzyl alcohol and sodium benzoate.")),
 C("Why carboxylic acids are the strongest of the common organics",
   "Losing the proton leaves a carboxylate whose negative charge is shared "
   "equally over two oxygens, so the anion is far more stable than a phenoxide "
   "or an alkoxide. Order: carboxylic acid > phenol > water > alcohol. "
   "Electron-withdrawing groups near the acid group strengthen it further, and "
   "their effect falls off sharply with distance.",
   ex=("Arrange in increasing acidity: CH₃COOH, ClCH₂COOH, Cl₃CCOOH.",
       "More chlorines mean more −I stabilisation of the anion.",
       "CH₃COOH &lt; ClCH₂COOH &lt; Cl₃CCOOH.")),
 C("Telling acids from phenols",
   "Both dissolve in NaOH, but only a carboxylic acid is strong enough to "
   "displace carbon dioxide from sodium bicarbonate. Effervescence with NaHCO₃ is "
   "therefore the standard distinguishing test.",
   ex=("How would you distinguish benzoic acid from phenol?",
       "Add NaHCO₃ solution.",
       "Benzoic acid effervesces; phenol does not.")),
 C("Preparations worth knowing by name",
   "Rosenmund reduction (acid chloride, H₂ over poisoned Pd) and Stephen's "
   "reaction (nitrile, SnCl₂/HCl) give aldehydes; Etard's reaction oxidises "
   "toluene to benzaldehyde; Gattermann–Koch puts a CHO straight onto benzene. "
   "For the reverse direction, Clemmensen and Wolff–Kishner both take C=O all the "
   "way down to CH₂, one in acid and one in base.",
   ex=("Which reduction would you use to convert a ketone to an alkane if the "
       "molecule also contains an ester?",
       "Clemmensen uses Zn-Hg/HCl, which would hydrolyse the ester; "
       "Wolff–Kishner is basic.",
       "Wolff–Kishner.")),
]

CH['Chemical Bonding and Molecular Structure'] = [
 C("Hybridisation from the steric number",
   "Count sigma bonds plus lone pairs on the central atom. Two gives sp and "
   "linear, three sp² and trigonal planar, four sp³ and tetrahedral, five sp³d, "
   "six sp³d². The <i>shape</i> then comes from removing the lone pairs from the "
   "picture while keeping their effect on the angles.",
   fig='vsepr_shapes',
   ex=("What are the hybridisation and shape of SF₄?",
       "S has 4 bonds and 1 lone pair: steric number 5.",
       "sp³d, and see-saw shaped.")),
 C("Lone pairs squeeze bond angles",
   "A lone pair is held closer to the nucleus than a bonding pair, so it repels "
   "more. That is the whole explanation of the sequence CH₄ 109.5°, NH₃ 107°, "
   "H₂O 104.5° — same hybridisation, one more lone pair each time.",
   ex=("Why is the bond angle in H₂O smaller than in NH₃?",
       "Water has two lone pairs to ammonia's one, so the bonding pairs are "
       "squeezed harder.",
       "Greater lone pair–bond pair repulsion.")),
 C("Molecular orbital theory, and what it explains that VBT cannot",
   "Bond order is (N_b − N_a)/2, and it predicts both strength and length. Its "
   "triumph is O₂: the two electrons in the degenerate π* orbitals stay unpaired, "
   "so oxygen is paramagnetic — something the Lewis picture simply cannot "
   "account for.",
   ex=("Find the bond order of O₂⁺ and compare its bond length with O₂.",
       "O₂ has bond order 2; removing an antibonding electron gives 2.5.",
       "O₂⁺ has bond order 2.5 and so a shorter bond.")),
 C("Polarity: bonds versus molecules",
   "A molecule can be built entirely of polar bonds and still have no dipole "
   "moment, if the symmetry makes them cancel — CO₂, BF₃, CCl₄, SF₆. Conversely "
   "NH₃ has a larger moment than NF₃ because in ammonia the lone-pair dipole and "
   "the bond dipoles point the same way, and in NF₃ they oppose.",
   ex=("Which has the greater dipole moment, NH₃ or NF₃?",
       "In NH₃ the bond and lone-pair dipoles reinforce; in NF₃ they oppose.",
       "NH₃, by a wide margin.")),
 C("Hydrogen bonding",
   "Only H bonded to N, O or F does it. Between molecules it raises the melting "
   "and boiling points sharply — which is why water boils at 100 °C. Inside a "
   "molecule it does the opposite, tying the hydrogen up so it cannot bond to "
   "neighbours: o-nitrophenol is more volatile than p-nitrophenol for exactly "
   "this reason.",
   ex=("Why is HF a liquid at room temperature while HCl is a gas?",
       "F is small and very electronegative, so HF hydrogen bonds strongly.",
       "Intermolecular hydrogen bonding in HF.")),
]

CH['Biomolecules, Polymers and Everyday Chemistry'] = [
 C("Glucose is not quite an aldehyde",
   "It gives an oxime and a pentaacetate, so the CHO and five OH groups are "
   "there. But it does not answer the 2,4-DNP, Schiff or NaHSO₃ tests, and it "
   "shows mutarotation — evidence that in solution it is mostly a cyclic "
   "hemiacetal, with the two anomers interconverting through the open chain.",
   ex=("Why does glucose fail to give the Schiff test?",
       "In solution it exists almost entirely in the cyclic form, so there is "
       "very little free —CHO.",
       "Because it is cyclic, not open-chain.")),
 C("Reducing and non-reducing sugars",
   "A sugar reduces Tollens' or Fehling's if it has a free anomeric carbon that "
   "can open to an aldehyde. Maltose and lactose can; sucrose cannot, because "
   "both its anomeric carbons are locked into the glycosidic bond.",
   ex=("Is sucrose a reducing sugar?",
       "Both anomeric carbons are used in the linkage, so neither ring can open.",
       "No.")),
 C("Amino acids and proteins",
   "In solution an amino acid exists as a zwitterion, and at its isoelectric "
   "point it carries no net charge and is least soluble. Proteins have four "
   "levels of structure; denaturation destroys the secondary and tertiary but "
   "leaves the primary sequence intact, which is why a boiled egg cannot be "
   "unboiled but is still made of the same chains.",
   ex=("Which is the only naturally occurring amino acid that is not optically "
       "active?",
       "Optical activity needs four different groups on the α-carbon.",
       "Glycine, whose side chain is just H.")),
 C("Addition and condensation polymers",
   "Addition polymers come from unsaturated monomers with nothing lost — "
   "polythene, PVC, Teflon, the rubbers. Condensation polymers lose a small "
   "molecule at each step — nylons, terylene, bakelite. Nylon-6 comes from a "
   "single monomer, caprolactam; nylon-6,6 from two, and the numbers count carbon "
   "atoms.",
   ex=("What monomers make nylon-6,6?",
       "Two six-carbon units, one a diacid and one a diamine.",
       "Adipic acid and hexamethylenediamine.")),
 C("Drugs and detergents, in one pass",
   "The names are worth learning as pairs: antacid–ranitidine, "
   "antihistamine–cetirizine, tranquilliser–equanil, analgesic–aspirin, "
   "antibiotic–penicillin, antiseptic–dettol, disinfectant–phenol. Soaps are "
   "sodium salts of fatty acids and fail in hard water; detergents are "
   "sulphonates and do not.",
   ex=("Why do soaps fail in hard water while detergents work?",
       "Ca²⁺ and Mg²⁺ form insoluble scums with fatty-acid salts, but their "
       "sulphonate salts stay soluble.",
       "Because the calcium and magnesium salts of detergents are soluble.")),
]

CH['Basic Principles of Organic Chemistry'] = [
 C("The three electronic effects",
   "The inductive effect travels through sigma bonds, is permanent and dies away "
   "within about three bonds. Resonance travels through pi systems and does not "
   "weaken with distance. Hyperconjugation is the overlap of a C–H sigma bond "
   "with an adjacent empty or partly filled p orbital, and it scales with the "
   "number of α-hydrogens.",
   ex=("Why is a tertiary carbocation more stable than a primary one?",
       "More alkyl groups mean more +I donation and, more importantly, more "
       "α-hydrogens for hyperconjugation.",
       "Inductive donation plus hyperconjugation.")),
 C("Stability orders that decide products",
   "Carbocations: benzylic ≈ allylic > 3° > 2° > 1°. Free radicals follow the "
   "same order; carbanions run the opposite way. Knowing which intermediate a "
   "reaction goes through, and which version of it is most stable, predicts the "
   "major product more often than any other single idea in organic chemistry.",
   ex=("Which carbocation forms when 2-methylbut-2-ene is protonated?",
       "The proton adds so as to leave the more stable cation.",
       "The tertiary one.")),
 C("Chirality, and the words for it",
   "A carbon with four different groups is a stereocentre; n of them give up to "
   "2ⁿ stereoisomers. A meso compound has stereocentres but an internal mirror "
   "plane, so it is not optically active. R/S is assigned by "
   "Cahn–Ingold–Prelog priorities and has no fixed relationship to d/l, which is "
   "measured, or to D/L, which is configurational.",
   ex=("How many stereoisomers does a compound with two unlike chiral centres "
       "have?",
       "2ⁿ with n = 2.",
       "Four.")),
 C("Detecting the elements",
   "Sodium fusion turns any N, S or halogen into cyanide, sulphide or halide, "
   "which are then easy to test for: Prussian blue for nitrogen, black lead "
   "sulphide for sulphur, silver halide for the halogens. If N and S are both "
   "present the result is a blood-red thiocyanate colour rather than blue.",
   ex=("An organic compound gives a blood-red colour in Lassaigne's test. What "
       "does it contain?",
       "Thiocyanate forms when both elements are present.",
       "Both nitrogen and sulphur.")),
]

CH['Some Basic Concepts of Chemistry'] = [
 C("The mole is a counting unit",
   "One mole is 6.022×10²³ particles, and its mass in grams is the molar mass. "
   "Everything in stoichiometry is the same three steps: convert to moles, use "
   "the balanced equation's ratio, convert back.",
   ex=("How many molecules are in 4 g of oxygen gas?",
       "4/32 = 0.125 mol; × 6.022×10²³.",
       "≈ 7.5×10²² molecules.")),
 C("The limiting reagent runs the reaction",
   "Divide each reactant's moles by its coefficient; the smallest quotient is the "
   "limiting reagent, and every yield is computed from it. The other reactants "
   "are simply left over.",
   ex=("2 mol H₂ reacts with 2 mol O₂ to make water. Which limits?",
       "H₂: 2/2 = 1; O₂: 2/1 = 2.",
       "Hydrogen limits; 1 mol of O₂ is left unreacted.")),
 C("Concentration units, and which depend on temperature",
   "Molarity is per litre of <i>solution</i> and changes with temperature because "
   "volume does. Molality is per kilogram of <i>solvent</i> and mole fraction is a "
   "ratio of counts, so neither does. That is why the colligative-property "
   "formulae use molality.",
   ex=("Why is molality preferred for freezing-point depression work?",
       "The experiment spans a temperature range, and molarity would drift.",
       "Because molality does not depend on temperature.")),
]

CH['Chemical Thermodynamics'] = [
 C("State functions and the sign convention",
   "U, H, S and G depend only on the state, so their changes are path "
   "independent; q and w are not, although q_p = ΔH and q_v = ΔU are. The "
   "convention used here is that heat <i>into</i> the system and work done <i>on</i> it are "
   "positive.",
   ex=("A gas absorbs 100 J of heat and does 40 J of work. Find ΔU.",
       "ΔU = q + w with w = −40 J.",
       "60 J.")),
 C("ΔH and ΔU differ by the gas moles",
   "ΔH = ΔU + Δn_gRT, where Δn_g counts only gaseous species. They are equal "
   "whenever the number of gas molecules does not change, which is worth checking "
   "before doing any arithmetic.",
   ex=("For N₂(g) + 3H₂(g) → 2NH₃(g), is ΔH greater or less than ΔU?",
       "Δn_g = 2 − 4 = −2, so ΔH = ΔU − 2RT.",
       "ΔH is less than ΔU.")),
 C("Hess's law",
   "Because enthalpy is a state function you may add, reverse and scale equations "
   "freely, as long as ΔH is treated the same way — reversing flips its sign, "
   "doubling doubles it. Almost every enthalpy numerical is this one idea.",
   ex=("Given C + O₂ → CO₂ (−394) and CO + ½O₂ → CO₂ (−283), find ΔH for "
       "C + ½O₂ → CO.",
       "Subtract the second from the first: −394 − (−283).",
       "−111 kJ/mol.")),
 C("What makes a reaction spontaneous",
   "ΔG = ΔH − TΔS decides it. Negative ΔH with positive ΔS is spontaneous at "
   "every temperature; both negative only at low T; both positive only at high T. "
   "And ΔG° tells you about the equilibrium constant, never about the rate.",
   ex=("A reaction has ΔH = +30 kJ and ΔS = +100 J/K. Above what temperature is "
       "it spontaneous?",
       "T > ΔH/ΔS = 30000/100.",
       "Above 300 K.")),
]

CH['Organic Compounds containing Nitrogen'] = [
 C("Why amine basicity is not a simple order",
   "In water the order is 2° > 1° > 3° > NH₃: the alkyl groups push electrons in, "
   "which helps, but they also block the solvent from stabilising the protonated "
   "ion, which hurts. In the gas phase, with no solvent, the clean 3° > 2° > 1° "
   "order appears.",
   ex=("Arrange in water: methylamine, dimethylamine, trimethylamine.",
       "The 2° amine balances donation against solvation best.",
       "Dimethylamine > methylamine > trimethylamine.")),
 C("Aromatic amines are much weaker bases",
   "In aniline the nitrogen lone pair is delocalised into the ring, so it is less "
   "available to accept a proton. Electron-withdrawing substituents make this "
   "worse: p-nitroaniline is a very weak base indeed.",
   ex=("Which is the stronger base, aniline or cyclohexylamine?",
       "Aniline's lone pair is tied up in the ring's π system.",
       "Cyclohexylamine, by a long way.")),
 C("Diazonium salts open every door",
   "Diazotise a primary aromatic amine at 0–5 °C and the −N₂⁺ group can then be "
   "swapped for Cl, Br, CN (Sandmeyer, with copper salts), I, F, OH or H. It is "
   "the standard route to substituents that cannot be put on the ring directly.",
   ex=("How would you make bromobenzene from aniline?",
       "Diazotise with NaNO₂/HCl at 0–5 °C, then treat with CuBr/HBr.",
       "Diazotisation followed by the Sandmeyer reaction.")),
 C("Tests that separate the three classes",
   "The carbylamine reaction — chloroform and alcoholic KOH giving a foul "
   "isocyanide — is positive for primary amines only. The Hinsberg test separates "
   "all three: the primary product dissolves in KOH, the secondary does not, and "
   "a tertiary amine does not react at all.",
   ex=("An amine gives no reaction with Hinsberg's reagent. Which class is it?",
       "Only a tertiary amine has no N–H to sulphonate.",
       "Tertiary.")),
]

CH['Redox Reactions'] = [
 C("Oxidation number is bookkeeping, not real charge",
   "Assign it by the rules and it may well come out fractional — +8/3 in Fe₃O₄, "
   "+2.5 in S₄O₆²⁻ — because it is an average over inequivalent atoms. Oxidation "
   "is a rise in oxidation number and a loss of electrons.",
   ex=("Find the oxidation number of Mn in KMnO₄.",
       "K is +1, each O is −2: 1 + x − 8 = 0.",
       "+7.")),
 C("Balancing by half-reactions",
   "Split into oxidation and reduction, balance the atoms other than H and O, "
   "then O with water, then H with H⁺ — adding OH⁻ to both sides afterwards for "
   "alkaline media — and finally the charge with electrons. Multiply so the "
   "electrons cancel.",
   ex=("In acid medium, how many electrons does MnO₄⁻ gain per ion?",
       "Mn goes from +7 to +2.",
       "Five.")),
 C("The n-factor depends on the medium",
   "For KMnO₄ it is 5 in acid, 3 in neutral or faintly alkaline, and 1 in "
   "strongly alkaline solution; for K₂Cr₂O₇ it is 6 in acid. Equivalent mass is "
   "molar mass divided by the n-factor, so the medium changes the answer.",
   ex=("Find the equivalent mass of KMnO₄ in acidic medium (M = 158).",
       "n-factor is 5 there.",
       "31.6.")),
]

CH['Electrochemistry'] = [
 C("Reading a cell",
   "Oxidation happens at the anode, written on the left; reduction at the "
   "cathode. E°_cell = E°_cathode − E°_anode, both taken as reduction potentials. "
   "A positive E°_cell means the reaction as written is spontaneous, and "
   "ΔG° = −nFE°.",
   fig='galvanic_cell',
   ex=("Zn²⁺/Zn is −0.76 V and Cu²⁺/Cu is +0.34 V. Find E°_cell for the Daniell "
       "cell.",
       "E° = 0.34 − (−0.76).",
       "1.10 V.")),
 C("The Nernst equation",
   "Away from standard conditions, E = E° − (0.0591/n)log Q at 298 K. At "
   "equilibrium the cell is flat, E = 0, and that gives log K = nE°/0.0591 — the "
   "bridge between electrochemistry and equilibrium.",
   ex=("A cell has E° = 0.46 V with n = 2. Find log K.",
       "log K = nE°/0.0591 = 2(0.46)/0.0591.",
       "≈ 15.6.")),
 C("Conductivity against molar conductivity",
   "On dilution there are fewer ions per cubic centimetre, so κ falls; but each "
   "mole is spread through more solution and freer to move, so Λ_m rises. For a "
   "strong electrolyte Λ_m creeps up linearly in √C; for a weak one it shoots up "
   "near infinite dilution, because the degree of dissociation is climbing.",
   ex=("Λ_m of an acid is 48 and Λ°_m is 390 S cm² mol⁻¹. Find its degree of "
       "dissociation.",
       "α = Λ_m/Λ°_m = 48/390.",
       "≈ 0.123.")),
 C("Faraday's laws",
   "One faraday, 96500 C, deposits one gram-equivalent. So the mass deposited is "
   "(M/nF)It, and passing the same charge through cells in series deposits "
   "equivalent amounts — not equal masses.",
   ex=("What mass of copper is deposited by 2 A for 965 s? (Cu = 63.5, n = 2)",
       "w = (63.5/2×96500) × 2 × 965.",
       "≈ 0.635 g.")),
]

CH['Chemical Kinetics'] = [
 C("Order is measured, molecularity is theoretical",
   "Order comes from experiment and may be zero, fractional or negative. "
   "Molecularity counts the molecules colliding in an elementary step and must be "
   "a small whole number. For a multi-step reaction the rate law follows the "
   "slowest step, not the overall equation.",
   fig='order_plots',
   ex=("For A + B → products, doubling [A] doubles the rate and doubling [B] "
       "leaves it unchanged. What is the rate law?",
       "First order in A, zero in B.",
       "Rate = k[A].")),
 C("First-order reactions have a constant half-life",
   "That constancy is the fingerprint: if successive halvings take the same time, "
   "the reaction is first order. It also means the time for 99.9% completion is "
   "always ten half-lives, whatever the starting concentration.",
   ex=("A first-order reaction is 50% complete in 30 min. How long for 75%?",
       "75% complete is two half-lives.",
       "60 min.")),
 C("Temperature, activation energy and catalysts",
   "Arrhenius: k = Ae^(−Ea/RT). Warming up helps mainly by putting a larger "
   "fraction of molecules above the barrier, not by making collisions more "
   "frequent. A catalyst lowers Eₐ for the forward and reverse directions alike, "
   "so it changes the rate but never the equilibrium constant.",
   fig='activation_energy',
   ex=("Why does a catalyst not change the yield at equilibrium?",
       "It lowers the barrier equally in both directions, so both rates rise by "
       "the same factor.",
       "K is unchanged; only the time to reach it falls.")),
 C("Pseudo-first-order reactions",
   "If one reactant is in vast excess its concentration barely changes, so it "
   "folds into the rate constant and a second-order reaction behaves as first "
   "order. Ester hydrolysis in water and cane sugar inversion are the standard "
   "examples.",
   ex=("Why is ester hydrolysis in excess water called pseudo-first-order?",
       "[H₂O] is effectively constant, so rate = k′[ester].",
       "Because the water concentration does not change measurably.")),
]

CH['Atomic Structure'] = [
 C("Four quantum numbers describe an electron",
   "n fixes the shell and the size, l the subshell and the shape (0 to n−1), m "
   "the orientation (−l to +l) and s the spin. Pauli forbids two electrons in one "
   "atom from sharing all four, which is what limits each orbital to two "
   "electrons.",
   ex=("How many orbitals are there in the n = 3 shell?",
       "l = 0, 1, 2 giving 1 + 3 + 5.",
       "Nine orbitals, holding eighteen electrons.")),
 C("Filling order and its two famous exceptions",
   "Fill by increasing (n + l), and by increasing n when those tie. Half-filled "
   "and fully-filled subshells are extra stable, which is why chromium is "
   "3d⁵4s¹ and copper 3d¹⁰4s¹ rather than the naive 3d⁴4s² and 3d⁹4s².",
   ex=("Write the ground-state configuration of Cr (Z = 24).",
       "The half-filled d subshell is preferred.",
       "[Ar] 3d⁵ 4s¹.")),
 C("Nodes",
   "An orbital has n − 1 nodes in total: l angular ones and n − l − 1 radial "
   "ones. Questions ask for one or the other, and the two are easy to confuse.",
   ex=("How many radial nodes has a 3p orbital?",
       "n − l − 1 = 3 − 1 − 1.",
       "One.")),
]

CH['Classification of Elements and Periodicity'] = [
 C("The trends, and why they run as they do",
   "Across a period the nuclear charge grows while the shell stays the same, so "
   "atoms shrink and ionisation enthalpy and electronegativity rise. Down a group "
   "a new shell is added each time, so the reverse happens. Almost every "
   "periodicity question is one of these two sentences.",
   ex=("Which has the larger atomic radius, Na or Mg?",
       "Same shell, but Mg has the greater nuclear charge.",
       "Na.")),
 C("The exceptions that get examined",
   "Ionisation enthalpy dips at boron (after the stable filled 2s) and at oxygen "
   "(after the stable half-filled 2p), so Be > B and N > O. The same pattern "
   "repeats at Mg > Al and P > S. And electron gain enthalpy is most negative for "
   "chlorine, not fluorine, because fluorine's 2p shell is so compact.",
   ex=("Why is the first ionisation enthalpy of nitrogen greater than that of "
       "oxygen?",
       "Nitrogen's 2p³ is half-filled and so extra stable.",
       "Because of half-filled subshell stability.")),
 C("Isoelectronic species and the lanthanoid contraction",
   "Among species with the same electron count, the one with the most protons is "
   "smallest: so N³⁻ > O²⁻ > F⁻ > Na⁺ > Mg²⁺. The steady 4f contraction leaves "
   "the 5d elements almost the same size as the 4d ones, which is why zirconium "
   "and hafnium are so hard to separate.",
   ex=("Arrange by size: O²⁻, F⁻, Na⁺, Mg²⁺.",
       "All have 10 electrons; size falls as Z rises.",
       "O²⁻ > F⁻ > Na⁺ > Mg²⁺.")),
]

CH['Alcohols, Phenols and Ethers'] = [
 C("Why phenol is acidic and ethanol is not",
   "Losing the proton from phenol gives a phenoxide whose charge is spread into "
   "the ring by resonance; an alkoxide has nowhere to put it. Hence acidity runs "
   "carboxylic acid > phenol > water > alcohol, and nitro groups on the ring push "
   "phenol further up.",
   ex=("Which is more acidic, phenol or p-nitrophenol?",
       "The nitro group withdraws electrons and stabilises the anion further.",
       "p-Nitrophenol.")),
 C("Distinguishing the alcohols",
   "The Lucas test uses ZnCl₂ in concentrated HCl: tertiary alcohols cloud at "
   "once, secondary within about five minutes, primary only on heating. The order "
   "simply follows carbocation stability.",
   ex=("An alcohol turns cloudy immediately with Lucas reagent. What is it?",
       "Immediate turbidity means a very stable carbocation.",
       "A tertiary alcohol.")),
 C("Ether cleavage picks the smaller group",
   "With HI an ether breaks to an alcohol and an alkyl iodide, and in an SN2 "
   "cleavage the iodide attacks the <i>less</i> hindered carbon. If one group is "
   "tertiary the mechanism switches to SN1 and the tertiary iodide forms instead. "
   "Anisole gives phenol and methyl iodide, never iodobenzene, because the "
   "aryl–oxygen bond will not break.",
   ex=("What does ethyl methyl ether give with excess HI?",
       "SN2 attack at the less hindered methyl carbon.",
       "Methyl iodide and ethanol (which then goes on to ethyl iodide).")),
]

CH['Solutions'] = [
 C("Colligative properties count particles",
   "Lowering of vapour pressure, elevation of boiling point, depression of "
   "freezing point and osmotic pressure all depend on how many solute particles "
   "there are, not what they are. Osmotic pressure is the most sensitive, which "
   "is why it is used for polymers and proteins.",
   ex=("Which lowers the freezing point of water more: 1 mol of glucose or 1 mol "
       "of NaCl?",
       "NaCl gives about two particles per formula unit.",
       "NaCl, by roughly a factor of two.")),
 C("The van't Hoff factor",
   "i is the ratio of the observed effect to the one calculated for unchanged "
   "molecules. Greater than one means dissociation, less than one means "
   "association — benzoic acid dimerises in benzene and gives i ≈ 0.5. It also "
   "means an observed molar mass that is half or double the true one.",
   ex=("Benzoic acid in benzene shows a molar mass of about 244 instead of 122. "
       "What is i?",
       "i = normal/observed = 122/244.",
       "0.5 — it exists as a dimer.")),
 C("Raoult's law and deviations",
   "An ideal solution obeys Raoult's law throughout, with no heat or volume "
   "change on mixing. Positive deviation means the A–B attraction is weaker than "
   "A–A and B–B, giving a minimum-boiling azeotrope like ethanol and water; "
   "negative deviation is the opposite case.",
   fig='vapour_pressure',
   ex=("A mixture of acetone and chloroform shows negative deviation. What does "
       "that tell you?",
       "The new A–B interaction — here hydrogen bonding — is stronger than the "
       "original ones.",
       "They attract each other more strongly than they attract themselves.")),
]

CH['d- and f-Block Elements'] = [
 C("What makes a transition element",
   "A partly filled d subshell, in the element or in one of its common ions. That "
   "single feature gives variable oxidation states, colour, paramagnetism, "
   "catalytic activity and complex formation. Zinc, cadmium and mercury are d¹⁰ "
   "throughout and show none of it.",
   ex=("Why is Zn not regarded as a typical transition metal?",
       "Its 3d subshell is full in both the atom and the Zn²⁺ ion.",
       "It has no partly filled d subshell.")),
 C("Oxidation states peak in the middle",
   "The highest states appear around manganese and chromium, where the most d "
   "electrons are available — Mn +7, Cr +6 — and they occur in oxides and "
   "fluorides, the most electronegative partners. Towards either end of the "
   "series the range narrows.",
   ex=("What is the oxidation state of Cr in K₂Cr₂O₇, and what is it used for?",
       "2(+1) + 2x + 7(−2) = 0.",
       "+6 — a strong oxidising agent in acid solution.")),
 C("Lanthanoids and actinoids",
   "The lanthanoids are almost interchangeable chemically, because the 4f "
   "electrons are buried and shielded, and +3 dominates. Their steady contraction "
   "in size has consequences far up the table. Actinoids show many more oxidation "
   "states and are all radioactive.",
   ex=("Why are Ce⁴⁺ and Eu²⁺ unusually stable?",
       "They reach the empty 4f⁰ and half-filled 4f⁷ configurations.",
       "Because of empty and half-filled f-subshell stability.")),
]

CH['Hydrogen and s-Block Elements'] = [
 C("Hydrogen sits awkwardly",
   "It resembles the alkali metals in forming H⁺ and the halogens in forming H⁻ "
   "and diatomic molecules, which is why no position in the table quite fits. Its "
   "hydrides split three ways: ionic with the reactive metals, covalent with the "
   "p-block, metallic with the d- and f-block.",
   ex=("What kind of hydride is NaH, and how does it react with water?",
       "Ionic, containing H⁻, which is a powerful base.",
       "Ionic; it gives NaOH and hydrogen gas.")),
 C("Group trends, and the anomalous first members",
   "Down groups 1 and 2, size and metallic and basic character rise while "
   "ionisation enthalpy falls. Lithium and beryllium are the odd ones out: small "
   "and highly polarising, so their compounds are noticeably covalent, and they "
   "resemble magnesium and aluminium respectively.",
   ex=("Why does LiNO₃ decompose to Li₂O while NaNO₃ gives NaNO₂?",
       "Li⁺ is small and strongly polarising, like Mg²⁺ — the diagonal "
       "relationship.",
       "Because of lithium's anomalous, more covalent behaviour.")),
 C("Hard water and the compounds worth knowing",
   "Temporary hardness is bicarbonate and boils away; permanent hardness is "
   "sulphate and chloride, and needs washing soda or ion exchange. Plaster of "
   "Paris, gypsum, quicklime and the Solvay process for sodium carbonate come up "
   "regularly.",
   ex=("What is plaster of Paris, and how is it made?",
       "Gypsum CaSO₄·2H₂O heated to about 393 K loses most of its water.",
       "CaSO₄·½H₂O.")),
]

CH['p-Block Elements'] = [
 C("The inert pair effect",
   "Down groups 13 to 15 the ns² pair becomes increasingly reluctant to take part "
   "in bonding, so the lower oxidation state becomes the stable one: Tl⁺ over "
   "Tl³⁺, Pb²⁺ over Pb⁴⁺, Bi³⁺ over Bi⁵⁺. The higher states are then strong "
   "oxidising agents.",
   ex=("Which is the stronger oxidising agent, Pb⁴⁺ or Sn⁴⁺?",
       "The inert pair effect makes the +4 state less stable further down.",
       "Pb⁴⁺.")),
 C("Why nitrogen is different from the rest of its group",
   "It is small, highly electronegative and has no d orbitals, so it cannot "
   "expand its octet. That is why NCl₅ does not exist though PCl₅ does, why N₂ "
   "has a triple bond while phosphorus catenates into P₄, and why ammonia "
   "hydrogen bonds and phosphine does not.",
   ex=("Why does NF₅ not exist while PF₅ does?",
       "Nitrogen has no available d orbitals to accommodate more than eight "
       "electrons.",
       "Nitrogen cannot expand its octet.")),
 C("Oxoacids get stronger with oxidation state",
   "More oxygens on the central atom spread the negative charge of the anion "
   "further, so HClO < HClO₂ < HClO₃ < HClO₄. The same logic orders the sulphur "
   "and nitrogen oxoacids.",
   ex=("Arrange HClO, HClO₃ and HClO₄ by acid strength.",
       "Acidity rises with the oxidation state of chlorine.",
       "HClO &lt; HClO₃ &lt; HClO₄.")),
]

CH['Solid State and Surface Chemistry'] = [
 C("Counting atoms in a unit cell",
   "A corner atom is shared by eight cells and counts ⅛, a face atom by two and "
   "counts ½, an edge atom counts ¼, and a body centre counts 1. That gives Z = 1 "
   "for simple cubic, 2 for body-centred and 4 for face-centred, and from Z the "
   "density follows.",
   fig='unit_cells',
   ex=("How many atoms per unit cell in a face-centred cubic lattice?",
       "8 corners × ⅛ + 6 faces × ½.",
       "4.")),
 C("Defects",
   "A Schottky defect is a matched pair of cation and anion vacancies, so the "
   "density falls; it appears when the ions are of similar size, as in NaCl. A "
   "Frenkel defect moves an ion into an interstice, so the density is unchanged; "
   "it appears when the sizes differ, as in AgCl.",
   ex=("Which defect lowers the density of a crystal?",
       "Only the one that removes ions altogether.",
       "The Schottky defect.")),
 C("Physisorption and chemisorption",
   "Physisorption is weak van der Waals attraction — reversible, multilayer, and "
   "it falls off as temperature rises. Chemisorption forms real bonds: strong, "
   "specific, monolayer, and it first <i>rises</i> with temperature because it needs "
   "activation energy.",
   fig='adsorption_isotherm',
   ex=("Adsorption of a gas on charcoal decreases as the temperature rises. "
       "Which kind is it?",
       "Only physisorption behaves that way throughout.",
       "Physisorption.")),
 C("Colloids",
   "A colloid scatters light (the Tyndall effect) where a true solution does not. "
   "Lyophobic sols need a stabiliser and coagulate easily; the Hardy–Schulze rule "
   "says the higher the charge on the added ion, the more effective it is at "
   "bringing them down.",
   ex=("Which coagulates a negatively charged sol best: NaCl, BaCl₂ or AlCl₃?",
       "Hardy–Schulze: the highest positive charge wins.",
       "AlCl₃.")),
]

CH['Isolation of Metals and Environmental Chemistry'] = [
 C("Concentration, then reduction, then refining",
   "Every extraction follows the same three stages. Concentration is physical — "
   "froth flotation for sulphides, magnetic separation, leaching. Reduction may "
   "be by carbon, by a more reactive metal or electrolytic. Refining is "
   "electrolytic, or by zone refining, Mond's process or the van Arkel method for "
   "very pure samples.",
   ex=("Which method would you use to purify germanium for semiconductors?",
       "It needs extreme purity and relies on impurities preferring the melt.",
       "Zone refining.")),
 C("Reading an Ellingham diagram",
   "Each line shows how the free energy of formation of an oxide varies with "
   "temperature. A metal whose line lies <i>below</i> another's will reduce that "
   "other's oxide. Carbon's line slopes downward, so above a certain temperature "
   "it can reduce almost anything — but not aluminium or magnesium, which is why "
   "those are won electrolytically.",
   ex=("Why is aluminium not extracted by carbon reduction?",
       "The Al₂O₃ line lies below carbon's at every practical temperature.",
       "Because carbon cannot reduce alumina; electrolysis is used instead.")),
 C("Pollution, in the terms the paper uses",
   "BOD measures the oxygen demand of organic waste; clean water is under 5 ppm. "
   "Classical smog is reducing, cold and damp; photochemical smog is oxidising, "
   "warm and sunny, and contains ozone and PAN. CFCs destroy stratospheric ozone "
   "through chlorine radicals.",
   ex=("A water sample has BOD 20 ppm. Is it clean?",
       "Clean water is below about 5 ppm.",
       "No — it is heavily polluted.")),
]

CH['Hydrocarbons'] = [
 C("Markovnikov, and when it reverses",
   "Adding HX to an alkene puts the hydrogen on the carbon that already has more "
   "hydrogens, because that route goes through the more stable carbocation. In "
   "the presence of peroxides the mechanism switches to free radicals and the "
   "addition reverses — but only for HBr.",
   ex=("What is the major product of HBr adding to propene with peroxide "
       "present?",
       "Peroxide effect: anti-Markovnikov, radical mechanism.",
       "1-Bromopropane.")),
 C("Aromaticity",
   "A ring is aromatic if it is planar, cyclic, fully conjugated and holds "
   "(4n + 2) π electrons. That extra stability is why benzene substitutes rather "
   "than adds, and why it will not decolourise bromine water or Baeyer's reagent "
   "despite its three formal double bonds.",
   ex=("Is cyclobutadiene aromatic?",
       "It has 4 π electrons, which is 4n, not 4n + 2.",
       "No — it is antiaromatic and very unstable.")),
 C("Directing effects",
   "A substituent already on the ring decides where the next one goes. "
   "Electron-donating groups activate and direct ortho/para; "
   "electron-withdrawing groups deactivate and direct meta. Halogens are the "
   "exception: they deactivate but still direct ortho/para.",
   fig='benzene_directing',
   ex=("Where does nitration of chlorobenzene occur?",
       "Halogens are −I but +M, so they deactivate yet direct o/p.",
       "Mainly at the ortho and para positions.")),
]

CH['States of Matter'] = [
 C("Real gases deviate, and the van der Waals equation says how",
   "The constant 'a' corrects for intermolecular attraction and 'b' for the "
   "volume the molecules themselves occupy. A gas behaves most nearly ideally at "
   "low pressure and high temperature, where both corrections are small.",
   ex=("Which gas is easier to liquefy, one with a large 'a' or a small one?",
       "'a' measures attraction, and liquefaction needs the molecules to stick.",
       "The one with the larger 'a'.")),
 C("The compressibility factor",
   "Z = pV/nRT is 1 for an ideal gas. Below 1 the attractive forces dominate and "
   "the gas is more compressible than ideal; above 1 the molecular volume "
   "dominates. At very high pressure every gas has Z > 1.",
   ex=("At very high pressure, is Z greater or less than 1?",
       "The repulsive, finite-volume term takes over.",
       "Greater than 1.")),
]

CH['Haloalkanes and Haloarenes'] = [
 C("SN1 and SN2 differ in everything that matters",
   "SN2 is one step: the nucleophile pushes in as the halide leaves, the centre "
   "inverts, and the rate depends on both concentrations. It prefers methyl and "
   "primary halides. SN1 is two steps through a carbocation, so it racemises, "
   "depends only on the halide's concentration, and prefers tertiary.",
   fig='sn1_sn2',
   ex=("Which reacts faster with OH⁻ by SN2, 1-bromobutane or "
       "2-bromo-2-methylpropane?",
       "SN2 is blocked by steric crowding at the reaction centre.",
       "1-Bromobutane.")),
 C("Why aryl halides are so unreactive",
   "The C–X bond has partial double-bond character from resonance with the ring, "
   "the carbon is sp² and holds its electrons more tightly, and the ring's π "
   "cloud repels the incoming nucleophile. Substitution needs forcing conditions, "
   "or strong electron-withdrawing groups ortho and para to the halogen.",
   ex=("Why does chlorobenzene not react with aqueous NaOH at room temperature?",
       "Resonance gives the C–Cl bond partial double-bond character.",
       "The bond is too strong; the Dow process needs 623 K and 300 atm.")),
 C("Grignard reagents are destroyed by anything acidic",
   "R–MgX is a powerful carbanion source and reacts instantly with water, "
   "alcohols, amines or even a terminal alkyne, simply taking the proton. That is "
   "why the ether must be scrupulously dry — and it is also a useful way to "
   "count active hydrogens.",
   ex=("What happens when ethylmagnesium bromide meets water?",
       "The carbanion takes a proton.",
       "Ethane is formed, and the reagent is wasted.")),
]

CH['Practical and Analytical Chemistry'] = [
 C("Group separation in qualitative analysis",
   "The scheme works by controlling the sulphide ion concentration. Group II "
   "precipitates with H₂S in acid, where the common ion effect keeps [S²⁻] very "
   "low, so only the least soluble sulphides come down; group IV uses H₂S in "
   "ammoniacal solution, where [S²⁻] is far higher.",
   ex=("Why is H₂S passed in acidic medium for group II but alkaline for group "
       "IV?",
       "The acid suppresses the ionisation of H₂S, lowering [S²⁻].",
       "To control [S²⁻] so that only the right sulphides precipitate.")),
 C("Confirmatory tests worth remembering",
   "The brown ring test identifies nitrate; Prussian blue confirms nitrogen after "
   "sodium fusion; a canary-yellow precipitate with sodium cobaltinitrite means "
   "potassium; Nessler's reagent gives a brown precipitate with ammonium. Flame "
   "colours: Na golden yellow, K lilac, Ca brick red, Ba apple green.",
   ex=("A solution gives a brown ring with FeSO₄ and concentrated H₂SO₄. What "
       "does it contain?",
       "The ring is the [Fe(H₂O)₅NO]²⁺ complex.",
       "Nitrate.")),
]
