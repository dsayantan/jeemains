# -*- coding: utf-8 -*-
"""Chemistry content for the JEE Main PYQ revision document.

One entry per chapter in chapters.CHEMISTRY, same shape as content_physics.
Organic chapters lean on named reactions and reagents rather than formulae,
because that is what the papers actually test -- roughly a third of the
Chemistry paper is a reagent, a product or a mechanism.
"""

CH = {}

CH['Equilibrium'] = dict(formulae=[
 ("Law of mass action", "K_c = [C]&#8309;[D]&#7496; / [A]&#7491;[B]&#7495;"),
 ("K_p and K_c", "K_p = K_c(RT)^Δn,  Δn = moles gas products − reactants"),
 ("Reaction quotient", "Q &lt; K forward, Q = K equilibrium, Q &gt; K backward"),
 ("Gibbs energy", "ΔG° = −2.303 RT log K;  ΔG = ΔG° + RT ln Q"),
 ("Degree of dissociation", "K = α²C/(1 − α);  α = √(K/C) for weak electrolytes"),
 ("Ionic product of water", "K_w = [H⁺][OH⁻] = 10⁻¹⁴ at 298 K"),
 ("pH", "pH = −log[H⁺];  pH + pOH = 14"),
 ("Weak acid / weak base", "[H⁺] = √(K_a C);  pH = ½(pK_a − log C)"),
 ("Buffer (acidic)", "pH = pK_a + log([salt]/[acid])   Henderson&#8211;Hasselbalch"),
 ("Buffer (basic)", "pOH = pK_b + log([salt]/[base])"),
 ("Salt of weak acid + strong base", "pH = 7 + ½(pK_a + log C)"),
 ("Salt of weak base + strong acid", "pH = 7 − ½(pK_b + log C)"),
 ("Salt of weak acid + weak base", "pH = 7 + ½(pK_a − pK_b)"),
 ("Solubility product", "A&#8339;B&#8342;: K_sp = x&#8339;y&#8342; S^(x+y)"),
 ("Common ion effect", "solubility falls; use K_sp with the added ion's concentration"),
], must=[
 "Le Chatelier: raise the pressure and the equilibrium moves to fewer gas moles; "
 "raise the temperature and it moves in the endothermic direction; a catalyst changes "
 "neither K nor the position, only the time taken.",
 "K depends only on temperature. Changing concentration or pressure moves the "
 "position, not the constant.",
 "K_p = K_c when Δn = 0. Watch that only <b>gaseous</b> species count in Δn.",
 "Adding an inert gas at constant <b>volume</b> does nothing; at constant "
 "<b>pressure</b> it behaves like a dilution and shifts towards more moles.",
 "Buffer capacity is greatest when [salt] = [acid], i.e. pH = pK_a.",
 "For a sparingly soluble salt, precipitation starts when the ionic product exceeds "
 "K_sp.",
], traps=[
 "The unit of K depends on Δn, so a numerical K without units is ambiguous unless "
 "Δn = 0 &#8212; examiners exploit this.",
 "pH of a 10⁻⁸ M strong acid is <b>not</b> 8. Below 10⁻⁶ M you must include water's "
 "own H⁺; the answer is just below 7.",
 "Diluting a buffer leaves the pH essentially unchanged, because only the ratio "
 "appears in the Henderson equation.",
])

CH['Coordination Compounds'] = dict(formulae=[
 ("Effective atomic number", "EAN = Z − oxidation state + 2 × coordination number"),
 ("CFSE, octahedral", "= (−0.4 n_t2g + 0.6 n_eg)Δ&#8320; + pairing terms"),
 ("Δ_t and Δ&#8320;", "Δ_t = (4/9)Δ&#8320;, so tetrahedral complexes are always high spin"),
 ("Magnetic moment", "μ = √(n(n + 2)) BM,  n = unpaired electrons"),
 ("Isomer counts", "MA&#8324;B&#8322; octahedral: 2 (cis, trans);  MA&#8323;B&#8323;: 2 (fac, mer)"),
], must=[
 "Spectrochemical series (weak → strong): I⁻ &lt; Br⁻ &lt; S²⁻ &lt; SCN⁻ &lt; Cl⁻ &lt; "
 "F⁻ &lt; OH⁻ &lt; H&#8322;O &lt; NCS⁻ &lt; EDTA &lt; NH&#8323; &lt; en &lt; bipy &lt; "
 "phen &lt; NO&#8322;⁻ &lt; CN⁻ &lt; CO.",
 "Strong field ligand → large Δ&#8320; → pairing → low spin, fewer unpaired electrons, "
 "smaller μ, usually inner-orbital (d²sp³).",
 "Werner: primary valence = oxidation state, satisfied by anions; secondary valence = "
 "coordination number, satisfied by ligands and fixed in space.",
 "Isomerism to know: ionisation, hydrate, linkage (NO&#8322;⁻/ONO⁻, SCN⁻/NCS⁻), "
 "coordination, geometrical (cis/trans, fac/mer), optical.",
 "A chelate is more stable than an equivalent number of monodentate ligands &#8212; the "
 "chelate effect, driven by entropy. EDTA is hexadentate.",
 "Colour comes from d&#8211;d transitions, so d&#8304; and d¹&#8304; complexes "
 "(Sc³⁺, Zn²⁺, Cu⁺) are colourless.",
], traps=[
 "[Ni(CO)&#8324;] is tetrahedral and diamagnetic (sp³, Ni is zero-valent); "
 "[NiCl&#8324;]²⁻ is tetrahedral and paramagnetic; [Ni(CN)&#8324;]²⁻ is square planar "
 "and diamagnetic (dsp²).",
 "cis/trans isomerism is impossible for tetrahedral MA&#8322;B&#8322;; optical isomerism "
 "is impossible for square planar.",
 "CO is a strong field ligand despite being neutral &#8212; synergic π back-bonding, "
 "which also explains why the C&#8211;O bond order falls on coordination.",
])

CH['Aldehydes, Ketones and Carboxylic Acids'] = dict(formulae=[
 ("Preparation of aldehydes", "Rosenmund (RCOCl + H&#8322;/Pd-BaSO&#8324;), Stephen "
  "(RCN + SnCl&#8322;/HCl), Etard (toluene + CrO&#8322;Cl&#8322;), Gattermann&#8211;Koch"),
 ("Nucleophilic addition", "HCN → cyanohydrin;  NaHSO&#8323; → bisulphite adduct;  "
  "RMgX → alcohol"),
 ("With ammonia derivatives", "NH&#8322;OH → oxime;  NH&#8322;NH&#8322; → hydrazone;  "
  "2,4-DNP → 2,4-dinitrophenylhydrazone (orange ppt)"),
 ("Oxidation tests", "Tollens → silver mirror;  Fehling → red Cu&#8322;O;  both only "
  "for aldehydes (not aromatic ones for Fehling)"),
 ("Reduction", "NaBH&#8324;/LiAlH&#8324; → alcohol;  Clemmensen (Zn-Hg/HCl) and "
  "Wolff&#8211;Kishner (NH&#8322;NH&#8322;/KOH) → alkane"),
 ("Cannizzaro", "2 PhCHO + conc. NaOH → PhCH&#8322;OH + PhCOO⁻  (no α-H)"),
 ("Aldol", "2 CH&#8323;CHO + dil. NaOH → β-hydroxy aldehyde → α,β-unsaturated (needs α-H)"),
 ("Iodoform", "CH&#8323;CO- or CH&#8323;CH(OH)- + I&#8322;/NaOH → yellow CHI&#8323;"),
 ("HVZ", "RCH&#8322;COOH + X&#8322;/red P → α-halo acid"),
 ("Acidity order", "HCOOH &gt; CH&#8323;COOH;  Cl&#8323;CCOOH &gt; Cl&#8322;CHCOOH &gt; "
  "ClCH&#8322;COOH &gt; CH&#8323;COOH"),
], must=[
 "The carbonyl carbon is electrophilic; aldehydes are more reactive than ketones "
 "towards nucleophilic addition, on both electronic (+I of alkyl) and steric grounds.",
 "Reactivity: HCHO &gt; CH&#8323;CHO &gt; CH&#8323;COCH&#8323; &gt; PhCOCH&#8323; &gt; "
 "PhCOPh.",
 "Carboxylic acids are stronger than phenols, which are stronger than alcohols &#8212; "
 "carboxylate resonance spreads the charge over two equivalent oxygens.",
 "Electron-withdrawing groups raise acidity and their effect falls off sharply with "
 "distance; α-substitution matters most.",
 "Only carboxylic acids dissolve in NaHCO&#8323; with effervescence &#8212; the "
 "standard way to tell them from phenols.",
 "Aromatic acids are weaker than formic acid; o-substituted benzoic acids are all "
 "stronger than benzoic acid itself (the ortho effect), whatever the substituent.",
], traps=[
 "Cannizzaro needs <b>no</b> α-hydrogen; aldol needs <b>at least one</b>. HCHO, PhCHO "
 "and (CH&#8323;)&#8323;CCHO give Cannizzaro.",
 "Fehling's solution does not work with aromatic aldehydes; Tollens' does.",
 "The iodoform test is positive for ethanol and acetaldehyde but negative for methanol "
 "and formaldehyde &#8212; it needs a CH&#8323;CO or CH&#8323;CH(OH) group.",
])

CH['Chemical Bonding and Molecular Structure'] = dict(formulae=[
 ("Bond order (MOT)", "BO = (N_b − N_a)/2"),
 ("Formal charge", "FC = V − N − B/2"),
 ("MO filling order (up to N&#8322;)", "σ1s σ*1s σ2s σ*2s π2p_x = π2p_y σ2p_z π* π* σ*"),
 ("From O&#8322; onwards", "σ2p_z drops below the π levels"),
 ("Hybridisation from steric number", "SN = σ bonds + lone pairs → 2 sp, 3 sp², "
  "4 sp³, 5 sp³d, 6 sp³d²"),
 ("Dipole moment", "μ = q × d,  1 D = 3.33×10⁻³⁰ C m"),
 ("Fajans' rules", "covalent character ↑ with small cation, large anion, high charge, "
  "pseudo-noble-gas configuration"),
], must=[
 "VSEPR: lone pair&#8211;lone pair &gt; lone pair&#8211;bond pair &gt; bond "
 "pair&#8211;bond pair repulsion. Lone pairs compress the bond angles.",
 "Shapes to know cold: sp³d see-saw (SF&#8324;), T-shaped (ClF&#8323;), linear "
 "(XeF&#8322;); sp³d² square pyramidal (BrF&#8325;), square planar (XeF&#8324;).",
 "Bond order ∝ bond strength ∝ 1/bond length. O&#8322; is paramagnetic with two "
 "unpaired electrons &#8212; the classic success of MO theory over valence bond.",
 "Hydrogen bonding needs H bonded to N, O or F. Intramolecular H-bonding "
 "(o-nitrophenol) lowers the boiling point; intermolecular (p-nitrophenol) raises it.",
 "A symmetric molecule has zero dipole moment however polar its bonds &#8212; "
 "CO&#8322;, BF&#8323;, CCl&#8324;, SF&#8326;.",
 "Back bonding explains why BF&#8323; is a weaker Lewis acid than BCl&#8323;, and why "
 "silicones and (SiH&#8323;)&#8323;N are planar.",
], traps=[
 "NH&#8323; has a larger dipole moment than NF&#8323;: in NF&#8323; the bond dipoles "
 "oppose the lone-pair dipole, in NH&#8323; they reinforce it.",
 "Bond angle order NH&#8323; &gt; PH&#8323; &gt; AsH&#8323; &gt; SbH&#8323; follows "
 "electronegativity, not size alone.",
 "Water's bond angle is 104.5°, less than the tetrahedral 109.5°, because it has "
 "<i>two</i> lone pairs &#8212; ammonia, with one, is 107°.",
])

CH['Biomolecules, Polymers and Everyday Chemistry'] = dict(formulae=[
 ("Glucose", "C&#8326;H&#8321;&#8322;O&#8326;, an aldohexose; pentaacetate with "
  "(CH&#8323;CO)&#8322;O; oxime with NH&#8322;OH"),
 ("Glucose with Br&#8322;/H&#8322;O → gluconic acid", "with HNO&#8323; → saccharic acid; "
  "with HI → n-hexane"),
 ("Disaccharides", "sucrose (glucose + fructose, non-reducing), maltose and lactose "
  "(reducing)"),
 ("Invert sugar", "sucrose hydrolysis: rotation +66.5° → −20°"),
 ("Amino acid", "zwitterion at the isoelectric point; peptide bond −CO&#8211;NH−"),
 ("Nucleic acids", "DNA: A&#8211;T (2 H-bonds), G&#8211;C (3); sugar deoxyribose. "
  "RNA has uracil and ribose"),
 ("Addition polymers", "polythene, PVC, Teflon, polystyrene, Buna-S, Buna-N"),
 ("Condensation polymers", "nylon-6 (caprolactam), nylon-6,6 (adipic acid + "
  "hexamethylenediamine), terylene, bakelite, melamine"),
 ("Ziegler&#8211;Natta", "TiCl&#8324; + Al(C&#8322;H&#8325;)&#8323; → HDPE, linear "
  "and closely packed"),
], must=[
 "Glucose does not give the 2,4-DNP, Schiff or NaHSO&#8323; tests of a free aldehyde "
 "&#8212; evidence for the cyclic hemiacetal form.",
 "Mutarotation is the interconversion of α and β anomers through the open chain; "
 "specific rotation settles at +52.7°.",
 "All naturally occurring amino acids are L; all natural sugars are D. Glycine is the "
 "only one that is not optically active.",
 "Protein structure: primary = sequence; secondary = α-helix or β-sheet (H bonds); "
 "tertiary = 3-D folding; quaternary = subunit assembly. Denaturation destroys "
 "secondary and tertiary, not primary.",
 "Vitamins A, D, E, K are fat soluble and stored; B and C are water soluble and must "
 "be supplied regularly.",
 "Drug classes: antacid (ranitidine), antihistamine (cetirizine), tranquilliser "
 "(equanil), analgesic (aspirin), antibiotic (penicillin), antiseptic (dettol), "
 "disinfectant (1% phenol).",
], traps=[
 "Sucrose is <b>non-reducing</b> &#8212; both anomeric carbons are tied up in the "
 "glycosidic bond &#8212; so it does not answer Tollens or Fehling.",
 "Nylon-6 comes from one monomer (caprolactam) and nylon-6,6 from two; the numbers "
 "count carbon atoms, not monomers.",
 "Soaps are sodium salts of fatty acids and fail in hard water; detergents are "
 "sulphonates and do not.",
])

CH['Basic Principles of Organic Chemistry'] = dict(formulae=[
 ("Degree of unsaturation", "DoU = (2C + 2 + N − H − X)/2"),
 ("Carbocation stability", "benzylic ≈ allylic &gt; 3° &gt; 2° &gt; 1° &gt; CH&#8323;⁺ "
  "&gt; vinyl"),
 ("Carbanion stability", "the reverse: CH&#8323;⁻ &gt; 1° &gt; 2° &gt; 3°"),
 ("Free radical stability", "same order as carbocations"),
 ("Duma's method (N)", "%N = 28V/22400 × 100/w"),
 ("Kjeldahl (N)", "%N = 1.4 × M × V / w"),
 ("Carius (halogen)", "%X = (at. mass X / mol. mass AgX) × mass AgX × 100/w"),
 ("Sulphur", "%S = 32/233 × mass BaSO&#8324; × 100/w"),
], must=[
 "Inductive effect is permanent and dies out beyond about three bonds; resonance and "
 "hyperconjugation act through π systems and do not.",
 "Hyperconjugation stabilises in proportion to the number of α-hydrogens, which is why "
 "3° carbocations and more-substituted alkenes are the stable ones.",
 "+M/+R groups: −OH, −OR, −NH&#8322;, −NHR, halogens. −M/−R groups: −NO&#8322;, −CN, "
 "−CHO, −COOH, −COOR, −SO&#8323;H.",
 "A molecule with n dissimilar chiral centres has 2&#8319; stereoisomers; a meso "
 "compound has chiral centres but an internal mirror plane and no optical activity.",
 "Racemisation gives a 50:50 mixture with zero net rotation. SN1 racemises, SN2 "
 "inverts (Walden).",
 "Lassaigne's test: sodium fusion converts N, S and X into cyanide, sulphide and "
 "halide. Prussian blue for N, black PbS for S, white/yellow AgX for halogens.",
], traps=[
 "R/S is assigned by Cahn&#8211;Ingold&#8211;Prelog priorities, and has no fixed "
 "relation to d/l (which is measured) or to D/L (which is configurational).",
 "Halogens are −I but +M: they deactivate the ring yet direct ortho/para.",
 "In Lassaigne's test, N <i>and</i> S together give a blood-red colour from "
 "thiocyanate, not Prussian blue.",
])

CH['Some Basic Concepts of Chemistry'] = dict(formulae=[
 ("Mole", "n = mass/molar mass = N/N_A = V/22.4 L at STP"),
 ("Avogadro's number", "N_A = 6.022×10²³"),
 ("Molarity / molality", "M = mol solute / L solution;  m = mol solute / kg solvent"),
 ("Mole fraction", "x_A = n_A/(n_A + n_B)"),
 ("Relation", "M = 1000 d m /(1000 + m M_B);  M = 1000 w /(M_w V_mL)"),
 ("Normality", "N = M × n-factor;  N&#8321;V&#8321; = N&#8322;V&#8322;"),
 ("Percentage yield", "actual / theoretical × 100"),
 ("Empirical to molecular", "n = molecular mass / empirical formula mass"),
 ("Dilution", "M&#8321;V&#8321; = M&#8322;V&#8322;"),
], must=[
 "The limiting reagent is the one with the smallest (moles ÷ stoichiometric "
 "coefficient); everything is calculated from it.",
 "Molarity depends on temperature (volume does); molality and mole fraction do not.",
 "At STP (273 K, 1 bar) one mole of a gas occupies 22.7 L; at 1 atm the older 22.4 L. "
 "Read which the question intends.",
 "In a combustion analysis, all the C ends up in CO&#8322; and all the H in "
 "H&#8322;O &#8212; the mass increase of the absorbents gives them.",
 "Significant figures carry through: the answer cannot be more precise than the least "
 "precise datum.",
], traps=[
 "Equal <i>volumes</i> of gases contain equal numbers of molecules; equal "
 "<i>masses</i> do not.",
 "n-factor for an acid is its basicity, for a base its acidity, for a redox species "
 "the electrons exchanged &#8212; not always an obvious number.",
 "Percentage by mass, by volume and by mole are three different things; the phrase "
 "'concentration' in a question always needs pinning down.",
])

CH['Chemical Thermodynamics'] = dict(formulae=[
 ("First law", "ΔU = q + w;  w = −p_ext ΔV"),
 ("Enthalpy", "H = U + pV;  ΔH = ΔU + Δn_g RT"),
 ("Heat capacities", "q_v = ΔU = nC_V ΔT;  q_p = ΔH = nC_p ΔT"),
 ("Isothermal reversible work", "w = −2.303 nRT log(V&#8322;/V&#8321;)"),
 ("Hess's law", "ΔH is the sum along any path"),
 ("From bond enthalpies", "ΔH = Σ(bonds broken) − Σ(bonds formed)"),
 ("Entropy", "ΔS = q_rev/T;  ΔS_fusion = ΔH_fus/T_f"),
 ("Gibbs energy", "ΔG = ΔH − TΔS;  spontaneous if ΔG &lt; 0"),
 ("At equilibrium", "ΔG = 0, so T = ΔH/ΔS"),
 ("With K", "ΔG° = −2.303 RT log K = −nFE°_cell"),
], must=[
 "Sign convention used by NCERT and JEE: q and w are positive when <b>added to</b> the "
 "system. Work done <i>by</i> the system is negative.",
 "ΔH = ΔU when Δn_g = 0. For a reaction with more gas moles on the right, ΔH &gt; ΔU.",
 "ΔH &lt; 0 and ΔS &gt; 0 → spontaneous at every temperature. Both negative → "
 "spontaneous only at low T; both positive → only at high T.",
 "Standard enthalpy of formation of an element in its standard state is zero by "
 "definition.",
 "U, H, S, G, p, V, T are state functions; q and w are not &#8212; but q_p and q_v are, "
 "because they equal ΔH and ΔU.",
 "Enthalpy of combustion is always negative; enthalpy of atomisation and of "
 "sublimation always positive.",
], traps=[
 "Bond enthalpy calculations need <b>gaseous</b> species throughout; add sublimation "
 "or vaporisation enthalpies if the question does not.",
 "Reversing a reaction reverses the sign of ΔH; multiplying it through multiplies ΔH. "
 "Both are needed in almost every Hess's law question.",
 "ΔG° tells you about the <i>equilibrium constant</i>, not the rate. A large negative "
 "ΔG° says nothing about how fast.",
])

CH['Organic Compounds containing Nitrogen'] = dict(formulae=[
 ("Preparations of amines", "Gabriel phthalimide (1° only, not aromatic); Hofmann "
  "bromamide (RCONH&#8322; + Br&#8322;/KOH, loses one C); reduction of nitriles, "
  "nitro compounds, amides"),
 ("Hinsberg test", "1° → soluble in KOH;  2° → insoluble solid;  3° → no reaction"),
 ("Carbylamine", "1° amine + CHCl&#8323; + alc. KOH → foul-smelling isocyanide "
  "(1° only)"),
 ("Diazotisation", "ArNH&#8322; + NaNO&#8322;/HCl at 0&#8211;5 °C → ArN&#8322;⁺Cl⁻"),
 ("Sandmeyer", "ArN&#8322;⁺ + CuCl/CuBr/CuCN → ArCl/ArBr/ArCN"),
 ("Gattermann", "Cu/HCl or Cu/HBr, same products, lower yield"),
 ("Balz&#8211;Schiemann", "ArN&#8322;⁺BF&#8324;⁻, heat → ArF"),
 ("Coupling", "ArN&#8322;⁺ + phenol (mild alkali) or aniline (mild acid) → azo dye"),
], must=[
 "Basicity in water: 2° &gt; 1° &gt; 3° &gt; NH&#8323; for aliphatic amines &#8212; a "
 "compromise between the +I effect and steric hindrance to solvation. In the gas phase "
 "it is the clean 3° &gt; 2° &gt; 1°.",
 "Aromatic amines are far weaker bases than aliphatic ones: the lone pair is delocalised "
 "into the ring.",
 "Electron-withdrawing substituents on aniline reduce basicity further; "
 "p-nitroaniline is a very weak base.",
 "Aniline cannot be Friedel&#8211;Crafts alkylated or acylated directly &#8212; it "
 "complexes with AlCl&#8323;. Acetylate first, react, then hydrolyse.",
 "Diazonium salts are the gateway to almost every benzene substituent; they must be "
 "kept below 5 °C or they hydrolyse to phenol.",
], traps=[
 "Hofmann bromamide degradation <b>shortens</b> the chain by one carbon; Gabriel "
 "synthesis does not and fails for aryl amines.",
 "The carbylamine test and Hinsberg test both distinguish 1°, but only the Hinsberg "
 "separates all three classes.",
 "Coupling happens at the <i>para</i> position, and needs a phenol or an amine "
 "&#8212; benzene itself will not couple.",
])

CH['Redox Reactions'] = dict(formulae=[
 ("Oxidation number rules", "free element 0; O usually −2 (−1 in peroxide, +2 in "
  "OF&#8322;); H +1 (−1 in metal hydrides); sum = charge"),
 ("n-factor", "electrons gained or lost per formula unit"),
 ("Equivalent mass", "molar mass / n-factor"),
 ("KMnO&#8324; n-factor", "5 in acid (Mn²⁺), 3 in neutral/alkaline (MnO&#8322;), 1 in "
  "strongly alkaline (MnO&#8324;²⁻)"),
 ("K&#8322;Cr&#8322;O&#8327; n-factor", "6 in acid → 2 Cr³⁺"),
 ("Volume strength of H&#8322;O&#8322;", "= 5.6 × normality = 11.2 × molarity"),
], must=[
 "Oxidation is loss of electrons and an increase in oxidation number; the species "
 "oxidised is the reducing agent.",
 "Balance by the ion-electron method: balance atoms other than H and O, then O with "
 "H&#8322;O, then H with H⁺ (add OH⁻ to both sides for alkaline medium), then charge "
 "with electrons.",
 "Disproportionation needs an element in an intermediate oxidation state &#8212; "
 "Cl&#8322; in alkali, H&#8322;O&#8322;, Cu⁺, P&#8324;.",
 "Fluorine never disproportionates: it has no positive oxidation state.",
], traps=[
 "Oxidation number can be fractional (Fe&#8323;O&#8324; is +8/3, S&#8324;O&#8326;²⁻ is "
 "+2.5) &#8212; it is an average, not a real charge.",
 "The n-factor of KMnO&#8324; depends on the medium. Nearly every equivalent-mass "
 "question in this chapter turns on that.",
])

CH['Electrochemistry'] = dict(formulae=[
 ("Cell emf", "E°_cell = E°_cathode − E°_anode  (both as reduction potentials)"),
 ("Nernst, 298 K", "E = E° − (0.0591/n) log Q"),
 ("At equilibrium", "E = 0, log K = nE°/0.0591"),
 ("Gibbs energy", "ΔG° = −nFE°;  F = 96500 C mol⁻¹"),
 ("Conductance", "G = 1/R;  κ = G × (l/A),  l/A = cell constant"),
 ("Molar conductivity", "Λ_m = κ × 1000 / M   (S cm² mol⁻¹)"),
 ("Kohlrausch", "Λ°_m = ν&#8330;λ°&#8330; + ν&#8331;λ°&#8331;"),
 ("Degree of dissociation", "α = Λ_m/Λ°_m;  K_a = Cα²/(1 − α)"),
 ("Faraday's laws", "w = ZIt = (M/nF) × It;  same charge → equivalents in proportion"),
], must=[
 "Anode is oxidation and is written on the left; in a galvanic cell it is negative, in "
 "electrolysis positive.",
 "κ falls on dilution (fewer ions per cm³) while Λ_m rises. For strong electrolytes "
 "Λ_m = Λ°_m − A√C; for weak ones it shoots up near infinite dilution.",
 "A higher (more positive) standard reduction potential means a stronger oxidising "
 "agent. F&#8322; is the strongest; Li has the most negative E° yet lithium is the "
 "strongest reducing agent in water because of its huge hydration energy.",
 "The salt bridge completes the circuit and keeps both half-cells electrically neutral.",
 "Rusting is electrochemical: Fe is the anode, the oxygen-rich region the cathode; "
 "galvanising protects by making zinc the sacrificial anode.",
], traps=[
 "Λ_m needs κ in S cm⁻¹ and concentration in mol L⁻¹ to give S cm² mol⁻¹. Unit slips "
 "here cost a factor of 1000.",
 "In the Nernst equation Q is products over reactants for the <b>cell reaction as "
 "written</b>, and n is the electrons in that balanced equation.",
 "E° is an intensive property: multiplying the cell reaction through does not change "
 "it, though it does change ΔG°.",
])

CH['Chemical Kinetics'] = dict(formulae=[
 ("Rate", "r = −(1/a)d[A]/dt = +(1/c)d[C]/dt"),
 ("Rate law", "r = k[A]&#8319;[B]&#7504;;  order = m + n, from experiment only"),
 ("Zero order", "[A] = [A]&#8320; − kt;  t½ = [A]&#8320;/2k;  k in mol L⁻¹s⁻¹"),
 ("First order", "k = (2.303/t)log([A]&#8320;/[A]);  t½ = 0.693/k, independent of "
  "concentration"),
 ("Second order", "1/[A] − 1/[A]&#8320; = kt;  t½ ∝ 1/[A]&#8320;"),
 ("Time for 99.9%", "t = 10 × t½  (first order)"),
 ("Arrhenius", "k = Ae^(−Ea/RT);  log(k&#8322;/k&#8321;) = (Ea/2.303R)(1/T&#8321; − 1/T&#8322;)"),
 ("Temperature coefficient", "k at (T + 10)/k at T ≈ 2 to 3"),
], must=[
 "Order is experimental and can be zero, fractional or negative; molecularity is "
 "theoretical, a whole number, and applies only to an elementary step.",
 "The slowest step is rate determining, and the rate law follows <i>its</i> "
 "stoichiometry &#8212; not the overall equation.",
 "A catalyst lowers Ea for both the forward and the backward reaction equally, so K is "
 "unchanged.",
 "For a first-order reaction the half-life is constant; that constancy is the standard "
 "way a question tells you the order without saying so.",
 "Units of k are mol^(1−n) L^(n−1) s⁻¹; the units alone identify the order.",
], traps=[
 "'Rate of reaction' and 'rate of change of a particular species' differ by the "
 "stoichiometric coefficient.",
 "In a pseudo-first-order reaction one reagent is in large excess, so its concentration "
 "is folded into k. Hydrolysis of an ester in excess water is the standard example.",
 "Raising the temperature raises the rate mainly by putting more molecules above Ea, "
 "not by making them collide more often.",
])

CH['Atomic Structure'] = dict(formulae=[
 ("Planck / photoelectric", "E = hν;  hν = hν&#8320; + ½mv²"),
 ("Bohr", "r = 0.529 n²/Z Å;  E = −13.6 Z²/n² eV;  v = 2.18×10⁶ Z/n m s⁻¹"),
 ("Rydberg", "1/λ = R Z²(1/n&#8321;² − 1/n&#8322;²)"),
 ("de Broglie", "λ = h/mv;  2πr = nλ"),
 ("Heisenberg", "Δx·Δp ≥ h/4π"),
 ("Nodes", "radial = n − l − 1;  angular = l;  total = n − 1"),
 ("Orbital angular momentum", "√(l(l + 1)) h/2π"),
 ("Spin-only magnetic moment", "μ = √(n(n + 2)) BM"),
], must=[
 "Quantum numbers: n (shell, size), l (subshell, shape, 0 to n−1), m (orientation, "
 "−l to +l), s (±½). No two electrons in an atom share all four (Pauli).",
 "Aufbau order by increasing (n + l), and by increasing n when (n + l) ties.",
 "Half-filled and fully-filled subshells are extra stable &#8212; hence Cr is "
 "[Ar]3d&#8309;4s¹ and Cu is [Ar]3d¹&#8304;4s¹.",
 "Electrons fill 4s before 3d, but are <b>removed</b> from 4s first when ionising a "
 "transition metal.",
 "The Bohr model fails for multi-electron atoms and cannot explain fine structure or "
 "the Zeeman effect.",
], traps=[
 "The number of <i>radial</i> nodes is n − l − 1, and the total is n − 1. Questions "
 "ask for one or the other and the two are routinely confused.",
 "Energy in a hydrogen-like species depends only on n; in a multi-electron atom it "
 "depends on n and l together.",
 "The 3d orbitals of Sc onwards lie <i>below</i> 4s once the shell is occupied &#8212; "
 "the ordering is not fixed.",
])

CH['Classification of Elements and Periodicity'] = dict(formulae=[
 ("Effective nuclear charge", "Z_eff = Z − σ  (Slater screening)"),
 ("Ionisation enthalpy", "IE&#8321; &lt; IE&#8322; &lt; IE&#8323; always"),
 ("Electronegativity (Pauling)", "F 4.0 &gt; O 3.5 &gt; N = Cl 3.0 &gt; Br 2.8"),
], must=[
 "Across a period: atomic radius falls, IE and electronegativity rise, metallic "
 "character falls. Down a group the reverse.",
 "Exceptions to the IE trend: Be &gt; B and N &gt; O, from filled and half-filled "
 "stability. Same pattern repeats at Mg &gt; Al and P &gt; S.",
 "Electron gain enthalpy is most negative for Cl, not F &#8212; fluorine's small size "
 "makes its 2p shell crowded.",
 "Cation &lt; parent atom &lt; anion in size. For isoelectronic species, radius falls "
 "as nuclear charge rises.",
 "Lanthanoid contraction makes the 4d and 5d elements almost the same size, so Zr/Hf "
 "and Nb/Ta are very hard to separate.",
 "Diagonal relationships: Li&#8211;Mg, Be&#8211;Al, B&#8211;Si.",
], traps=[
 "Electron gain enthalpy is negative for an exothermic process, so 'more negative' "
 "means a greater tendency to accept. A question asking for the 'highest' may mean "
 "either the largest magnitude or the least negative &#8212; read it twice.",
 "Noble gases have the largest atomic radii in their periods when van der Waals radii "
 "are quoted, which looks like it breaks the trend but does not.",
])

CH['Alcohols, Phenols and Ethers'] = dict(formulae=[
 ("Lucas test", "ZnCl&#8322;/conc. HCl: 3° immediate turbidity, 2° in ~5 min, 1° on "
  "heating"),
 ("Victor Meyer", "red (1°), blue (2°), colourless (3°)"),
 ("Williamson synthesis", "R−X + R′O⁻Na⁺ → ether (SN2, so use the 1° halide)"),
 ("Kolbe's reaction", "phenoxide + CO&#8322;/NaOH, 400 K, pressure → salicylic acid"),
 ("Reimer&#8211;Tiemann", "phenol + CHCl&#8323;/NaOH → salicylaldehyde"),
 ("Cumene process", "cumene + O&#8322;, then H⁺ → phenol + acetone"),
 ("Ether cleavage", "R−O−R′ + HI → the smaller alkyl gives the iodide (SN2); with a "
  "3° group, SN1 gives the 3° iodide"),
 ("Dehydration order", "3° &gt; 2° &gt; 1°;  ethanol at 443 K → ethene, at 413 K → ether"),
], must=[
 "Acidity: carboxylic acid &gt; phenol &gt; water &gt; alcohol. Phenol is acidic "
 "because the phenoxide is resonance stabilised.",
 "Electron-withdrawing groups (−NO&#8322;) at o/p raise phenol's acidity; "
 "electron-releasing (−CH&#8323;, −OCH&#8323;) lower it. Picric acid is "
 "2,4,6-trinitrophenol.",
 "Phenol dissolves in NaOH but not in NaHCO&#8323;; a carboxylic acid dissolves in "
 "both, with effervescence in the second.",
 "Alcohols have much higher boiling points than ethers of the same molecular mass "
 "&#8212; intermolecular hydrogen bonding.",
 "Phenol is ortho/para directing and so strongly activating that it brominates three "
 "times in water, giving 2,4,6-tribromophenol as a white precipitate.",
], traps=[
 "In Williamson's synthesis a 3° halide gives elimination, not the ether. Choose the "
 "combination that puts the halide on the less hindered carbon.",
 "Anisole + HI gives phenol and methyl iodide, not methanol and iodobenzene &#8212; "
 "the aryl&#8211;oxygen bond has partial double-bond character and does not break.",
 "Dehydration of an alcohol can rearrange: a 1° carbocation shifts to a more stable "
 "one before the alkene forms, so the major product may not be the obvious one.",
])

CH['Solutions'] = dict(formulae=[
 ("Raoult's law", "p = p°_A x_A + p°_B x_B;  in the vapour y_A = p_A/p_total"),
 ("Relative lowering", "(p° − p)/p° = x_solute"),
 ("Elevation of boiling point", "ΔT_b = K_b m"),
 ("Depression of freezing point", "ΔT_f = K_f m"),
 ("Osmotic pressure", "π = CRT = (w/MV)RT"),
 ("van't Hoff factor", "i = observed colligative / calculated;  M_observed = M/i"),
 ("With association / dissociation", "i = 1 + (n − 1)α  /  i = 1 − α + α/n"),
 ("Henry's law", "p = K_H x;  solubility of a gas falls as T rises"),
], must=[
 "Colligative properties depend on the <b>number</b> of particles, not their nature. "
 "Osmotic pressure is the most sensitive and is used for macromolecules.",
 "Positive deviation from Raoult's law: weaker A&#8211;B forces, ΔH &gt; 0, "
 "ΔV &gt; 0, minimum-boiling azeotrope (ethanol + water). Negative deviation: the "
 "reverse (HNO&#8323; + water).",
 "An ideal solution obeys Raoult's law at all concentrations, with ΔH_mix = 0 and "
 "ΔV_mix = 0 &#8212; benzene and toluene.",
 "i &gt; 1 means dissociation (NaCl, i → 2), i &lt; 1 means association (benzoic acid "
 "in benzene, i → 0.5).",
 "K_b and K_f are properties of the <b>solvent</b> alone.",
], traps=[
 "Molality, not molarity, appears in ΔT_b and ΔT_f. Converting is where the marks go.",
 "Freezing point is <i>depressed</i>, so the new freezing point is T_f° − ΔT_f &#8212; "
 "watch the sign when the answer is asked in °C.",
 "For a gas, K_H rises with temperature, which means solubility <i>falls</i>.",
])

CH['d- and f-Block Elements'] = dict(formulae=[
 ("Spin-only moment", "μ = √(n(n + 2)) BM"),
 ("KMnO&#8324; preparation", "MnO&#8322; → MnO&#8324;²⁻ (fuse with KOH/air) → "
  "MnO&#8324;⁻ (electrolytic oxidation)"),
 ("K&#8322;Cr&#8322;O&#8327; in acid", "Cr&#8322;O&#8327;²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H&#8322;O"),
 ("Chromate&#8211;dichromate", "2CrO&#8324;²⁻ + 2H⁺ ⇌ Cr&#8322;O&#8327;²⁻ + H&#8322;O "
  "(yellow ⇌ orange)"),
], must=[
 "Transition elements show variable oxidation states, form coloured and paramagnetic "
 "ions, act as catalysts and form complexes &#8212; all because of partly filled d "
 "orbitals.",
 "Zn, Cd and Hg are not typical transition metals: d¹&#8304; in all their common "
 "states, so colourless and diamagnetic.",
 "Highest oxidation states occur in the middle of the series (Mn +7, Cr +6) and are "
 "found in oxides and fluorides.",
 "Lanthanoids: +3 is the common state, sizes contract steadily, and the 4f electrons "
 "are shielded so their chemistry is very similar. Actinoids show more oxidation "
 "states and are radioactive.",
 "Ce⁴⁺ and Eu²⁺ are stable because of the empty and half-filled 4f configurations.",
], traps=[
 "The spin-only formula ignores orbital contribution, so it agrees with experiment for "
 "the first transition series but not for the lanthanoids.",
 "Melting points peak in the middle of a series but Mn and Tc dip, because the "
 "half-filled d&#8309; configuration gives weak metallic bonding.",
])

CH['Hydrogen and s-Block Elements'] = dict(formulae=[
 ("Water gas", "C + H&#8322;O →(1270 K) CO + H&#8322;"),
 ("Water gas shift", "CO + H&#8322;O →(Fe/Cu, 673 K) CO&#8322; + H&#8322;"),
 ("Volume strength of H&#8322;O&#8322;", "= 11.2 × molarity"),
 ("Solvay process", "NH&#8323; + CO&#8322; + NaCl + H&#8322;O → NaHCO&#8323; → "
  "Na&#8322;CO&#8323;"),
 ("Plaster of Paris", "CaSO&#8324;·½H&#8322;O, from gypsum at 393 K"),
], must=[
 "Hydrides: ionic (s-block, except Be and Mg), covalent (p-block), metallic/interstitial "
 "(d- and f-block, with a gap at groups 7&#8211;9).",
 "Temporary hardness is bicarbonate and is removed by boiling or Clark's process; "
 "permanent hardness is sulphate/chloride and needs washing soda or ion exchange.",
 "H&#8322;O&#8322; acts as both oxidising and reducing agent, in acidic and basic "
 "media; it has an open-book structure and is stored in wax-lined dark bottles.",
 "Down group 1 and 2: size, metallic and basic character rise; IE, electronegativity "
 "and melting point fall. Solubility of hydroxides rises, of sulphates and carbonates "
 "falls (group 2).",
 "Li and Be are anomalous: small size and high polarising power give covalent character.",
 "Alkali metals in liquid ammonia give a blue, paramagnetic, conducting solution of "
 "ammoniated electrons; concentrated it turns bronze and diamagnetic.",
], traps=[
 "LiNO&#8323; decomposes to Li&#8322;O, NO&#8322; and O&#8322;, unlike the other "
 "nitrates which give nitrite and O&#8322; &#8212; the diagonal relationship with Mg.",
 "Lithium is the strongest reducing agent in aqueous solution despite the highest "
 "ionisation enthalpy in the group, because of hydration energy.",
])

CH['p-Block Elements'] = dict(formulae=[
 ("Contact process", "S → SO&#8322; → SO&#8323; (V&#8322;O&#8325;, 720 K) → oleum "
  "H&#8322;S&#8322;O&#8327; → H&#8322;SO&#8324;"),
 ("Ostwald process", "NH&#8323; → NO (Pt/Rh, 500 K) → NO&#8322; → HNO&#8323;"),
 ("Haber process", "N&#8322; + 3H&#8322; ⇌ 2NH&#8323;, Fe catalyst, 200 atm, 700 K"),
 ("Borax bead", "Na&#8322;B&#8324;O&#8327;·10H&#8322;O → NaBO&#8322; + B&#8322;O&#8323;"),
 ("Xenon fluorides", "XeF&#8322; linear, XeF&#8324; square planar, XeF&#8326; distorted "
  "octahedral"),
], must=[
 "Inert pair effect: down groups 13&#8211;15 the lower oxidation state becomes more "
 "stable, so Tl⁺, Pb²⁺ and Bi³⁺ dominate and their higher states are oxidising.",
 "B and Si are the only non-metals with strong tendencies to catenate after carbon; "
 "B is electron deficient, so BF&#8323; and BCl&#8323; are Lewis acids.",
 "Diborane has two three-centre two-electron banana bonds; the bridging hydrogens are "
 "not in the plane of the terminal ones.",
 "Acidic strength of oxoacids rises with the oxidation state of the central atom: "
 "HClO &lt; HClO&#8322; &lt; HClO&#8323; &lt; HClO&#8324;.",
 "Oxidising power of the halogens falls down the group (F&#8322; strongest); bond "
 "dissociation enthalpy is anomalous, Cl&#8211;Cl &gt; Br&#8211;Br &gt; F&#8211;F.",
 "Ozone is a bent molecule with equal bond lengths (resonance) and is a powerful "
 "oxidiser; it turns starch&#8211;iodide paper blue.",
], traps=[
 "NH&#8323; has hydrogen bonding and a high boiling point; PH&#8323; does not, so "
 "PH&#8323; boils lower &#8212; the same anomaly as H&#8322;O and HF.",
 "Nitrogen cannot expand its octet (no d orbitals), which is why NCl&#8325; and "
 "NF&#8325; do not exist but PCl&#8325; does.",
 "Concentrated HNO&#8323; passivates Al, Fe and Cr by forming an oxide layer &#8212; "
 "so it is transported in aluminium containers.",
])

CH['Solid State and Surface Chemistry'] = dict(formulae=[
 ("Packing", "simple cubic Z = 1, 52%;  bcc Z = 2, 68%;  fcc/ccp Z = 4, 74%;  hcp 74%"),
 ("Radius relations", "sc a = 2r;  bcc √3a = 4r;  fcc √2a = 4r"),
 ("Density", "ρ = ZM/(a³N_A)"),
 ("Voids", "octahedral = N, tetrahedral = 2N in a close packing of N spheres"),
 ("Radius ratio", "&lt;0.155 linear, 0.155&#8211;0.225 trigonal, 0.225&#8211;0.414 "
  "tetrahedral, 0.414&#8211;0.732 octahedral, &gt;0.732 cubic"),
 ("Freundlich isotherm", "x/m = k p^(1/n),  0 &lt; 1/n &lt; 1"),
 ("Langmuir", "x/m = ap/(1 + bp)"),
], must=[
 "Schottky defect: equal numbers of cation and anion vacancies, density falls; seen "
 "when the ions are of similar size (NaCl, KCl, CsCl). Frenkel: an ion moves to an "
 "interstitial site, density unchanged; seen when sizes differ (AgCl, ZnS).",
 "F-centres are anion vacancies occupied by electrons, and they colour the crystal.",
 "Physisorption is weak, reversible, multilayer and falls with temperature; "
 "chemisorption is strong, specific, monolayer and first rises with temperature.",
 "Lyophobic sols need a stabiliser and are coagulated easily; lyophilic sols are "
 "reversible and self-stabilising. Hardy&#8211;Schulze: the greater the charge on the "
 "coagulating ion, the more effective it is.",
 "Tyndall scattering distinguishes a colloid from a true solution; Brownian motion "
 "keeps the particles suspended.",
 "Emulsions: oil in water (milk) and water in oil (butter); soaps and detergents act "
 "as emulsifiers through micelle formation above the CMC.",
], traps=[
 "In ρ = ZM/(a³N_A), a must be in centimetres if ρ is wanted in g cm⁻³ &#8212; a in "
 "picometres is the standard given, and the conversion is where marks go.",
 "The number of atoms per unit cell counts corners as 1/8, faces as 1/2, edges as 1/4 "
 "and body centres as 1.",
])

CH['Isolation of Metals and Environmental Chemistry'] = dict(formulae=[
 ("Ellingham", "the metal whose ΔG°&#8211;T line lies lower reduces the one above it"),
 ("Concentration", "froth flotation (sulphides), magnetic separation, leaching "
  "(bauxite with NaOH, gold with NaCN)"),
 ("Roasting / calcination", "sulphide + O&#8322; → oxide + SO&#8322;  /  carbonate or "
  "hydroxide → oxide, in limited air"),
 ("Refining", "zone refining (Si, Ge), Mond process (Ni via Ni(CO)&#8324;), "
  "van Arkel (Ti, Zr via the iodide), electrolytic (Cu)"),
], must=[
 "Carbon reduces an oxide only above the temperature at which its Ellingham line drops "
 "below the metal's &#8212; which is why Al and Mg are won electrolytically.",
 "Aluminium is extracted by the Hall&#8211;Héroult process: Al&#8322;O&#8323; in molten "
 "cryolite with fluorspar, carbon anodes that burn away.",
 "Copper's self-reduction: Cu&#8322;S + 2Cu&#8322;O → 6Cu + SO&#8322;, no external "
 "reducing agent.",
 "BOD is the oxygen needed by bacteria to break down organic matter; clean water is "
 "under 5 ppm. Dissolved oxygen below 6 ppm stresses fish.",
 "Classical smog is reducing (smoke, SO&#8322;, cold and damp); photochemical smog is "
 "oxidising (NO&#8322;, ozone, PAN, warm and sunny).",
 "Greenhouse gases in order of contribution: CO&#8322;, CH&#8324;, "
 "CFCs, N&#8322;O. CFCs also destroy stratospheric ozone through chlorine radicals.",
], traps=[
 "Roasting is for sulphides in excess air, calcination for carbonates in limited air. "
 "Swapping them is the standard error.",
 "Cryolite lowers the melting point and raises the conductivity; it is not the ore.",
])

CH['Hydrocarbons'] = dict(formulae=[
 ("Wurtz", "2R−X + 2Na (dry ether) → R−R  (symmetrical only)"),
 ("Kolbe electrolysis", "2RCOONa + 2H&#8322;O → R−R at the anode"),
 ("Markovnikov / peroxide", "HBr adds so H goes to the carbon with more H; with "
  "peroxide the reverse (anti-Markovnikov, HBr only)"),
 ("Hydroboration&#8211;oxidation", "B&#8322;H&#8326; then H&#8322;O&#8322;/OH⁻ → "
  "anti-Markovnikov alcohol, syn addition"),
 ("Ozonolysis", "O&#8323; then Zn/H&#8322;O → two carbonyls; locates the double bond"),
 ("Baeyer's reagent", "cold dilute alkaline KMnO&#8324; → vicinal diol; decolourises "
  "&#8212; a test for unsaturation"),
 ("Friedel&#8211;Crafts", "R−X or RCOCl with anhydrous AlCl&#8323;"),
 ("Hückel's rule", "aromatic if planar, cyclic, fully conjugated with (4n + 2)π electrons"),
], must=[
 "Alkanes undergo free-radical substitution; alkenes and alkynes electrophilic "
 "addition; arenes electrophilic substitution (which preserves aromaticity).",
 "Directing: o/p directors are activating (−OH, −NH&#8322;, −R, −OR) except the "
 "halogens, which deactivate. m-directors are all deactivating (−NO&#8322;, −CN, "
 "−COOH, −CHO, −SO&#8323;H).",
 "Terminal alkynes are weakly acidic (sp carbon) and give precipitates with ammoniacal "
 "AgNO&#8323; or Cu&#8322;Cl&#8322; &#8212; the way to distinguish 1-butyne from "
 "2-butyne.",
 "Stability of alkenes rises with substitution (hyperconjugation), so Saytzeff's rule "
 "gives the more substituted alkene as the major elimination product.",
 "Benzene will not decolourise Baeyer's reagent or bromine water, despite the three "
 "double bonds.",
], traps=[
 "The peroxide effect works for HBr only &#8212; not HCl or HI.",
 "Friedel&#8211;Crafts fails on strongly deactivated rings (nitrobenzene) and on "
 "aniline; alkylation also suffers from polysubstitution and rearrangement, which "
 "acylation does not.",
])

CH['States of Matter'] = dict(formulae=[
 ("Ideal gas", "pV = nRT;  R = 0.0821 L atm K⁻¹mol⁻¹ = 8.314 J K⁻¹mol⁻¹"),
 ("Dalton", "p_total = Σp_i;  p_i = x_i p_total"),
 ("Graham", "r ∝ 1/√M at the same T and p"),
 ("van der Waals", "(p + an²/V²)(V − nb) = nRT"),
 ("Compressibility factor", "Z = pV/nRT;  Z = 1 ideal, &lt;1 attraction dominates, "
  "&gt;1 repulsion"),
 ("Critical constants", "T_c = 8a/27Rb,  p_c = a/27b²,  V_c = 3b"),
 ("Boyle temperature", "T_B = a/Rb"),
], must=[
 "'a' measures intermolecular attraction (and so the ease of liquefaction), 'b' the "
 "excluded volume. Larger a means a higher critical temperature.",
 "A real gas approaches ideal behaviour at low pressure and high temperature; at the "
 "Boyle temperature it behaves ideally over a wide pressure range.",
 "Above the critical temperature a gas cannot be liquefied however great the pressure.",
 "Viscosity and surface tension of a liquid fall as temperature rises; vapour pressure "
 "rises. A liquid boils when its vapour pressure equals the external pressure.",
], traps=[
 "In Graham's law the rate is inversely proportional to √M, so the <i>lighter</i> gas "
 "effuses faster &#8212; and 'time taken' goes the other way.",
 "At very high pressure Z &gt; 1 for every gas, including H&#8322; and He which are "
 "above 1 at all pressures.",
])

CH['Haloalkanes and Haloarenes'] = dict(formulae=[
 ("SN2", "one step, bimolecular, inversion, rate ∝ [RX][Nu⁻];  CH&#8323;X &gt; 1° "
  "&gt; 2° &gt; 3°"),
 ("SN1", "two steps, carbocation intermediate, racemisation, rate ∝ [RX];  3° &gt; "
  "2° &gt; 1°"),
 ("Finkelstein", "R−Cl + NaI in dry acetone → R−I"),
 ("Swarts", "R−X + AgF/Hg&#8322;F&#8322; → R−F"),
 ("Sandmeyer", "ArN&#8322;⁺ + CuX → ArX"),
 ("Grignard", "R−X + Mg/dry ether → RMgX;  destroyed by any source of H⁺"),
], must=[
 "Reactivity of the halide in substitution: R−I &gt; R−Br &gt; R−Cl &gt; R−F, set by "
 "the C&#8211;X bond strength.",
 "Aryl and vinyl halides are very unreactive to nucleophilic substitution: partial "
 "double bond character, sp² carbon, and the ring repels the nucleophile.",
 "Polar protic solvents favour SN1; polar aprotic (acetone, DMSO, DMF) favour SN2.",
 "Elimination competes with substitution: strong bulky bases and higher temperature "
 "favour E2 and the Saytzeff product.",
 "Chlorobenzene will substitute only under forcing conditions (Dow process, 623 K, "
 "300 atm) or with strong electron-withdrawing groups ortho/para to the halogen.",
], traps=[
 "SN2 inverts configuration completely; SN1 gives partial racemisation with a slight "
 "excess of inversion, not exactly 50:50.",
 "A Grignard reagent cannot be made or used in the presence of water, alcohols, amines "
 "or terminal alkynes &#8212; it simply abstracts the proton.",
])

CH['Practical and Analytical Chemistry'] = dict(formulae=[
 ("Group reagents", "I: dil. HCl (Pb²⁺, Ag⁺, Hg&#8322;²⁺);  II: H&#8322;S/dil. HCl;  "
  "III: NH&#8324;OH/NH&#8324;Cl;  IV: H&#8322;S/NH&#8324;OH;  V: "
  "(NH&#8324;)&#8322;CO&#8323;;  VI: Mg²⁺, Na⁺, K⁺"),
 ("Brown ring", "NO&#8323;⁻ + FeSO&#8324; + conc. H&#8322;SO&#8324; → "
  "[Fe(H&#8322;O)&#8325;NO]²⁺"),
 ("Prussian blue", "Fe³⁺ + [Fe(CN)&#8326;]⁴⁻ → nitrogen confirmed"),
 ("Chromatography", "R_f = distance moved by the solute / by the solvent front"),
], must=[
 "Flame colours: Na golden yellow, K lilac, Ca brick red, Sr crimson, Ba apple green, "
 "Cu blue-green, Li crimson.",
 "Borax bead colours: Cu blue, Fe yellow-brown, Cr green, Co blue, Mn violet.",
 "Nessler's reagent gives a brown precipitate with ammonium salts.",
 "R_f is always between 0 and 1 and is characteristic of the compound in a given "
 "solvent system.",
], traps=[
 "Group II and group IV both use H&#8322;S; the difference is the medium, which "
 "controls the sulphide ion concentration through the common ion effect.",
])
