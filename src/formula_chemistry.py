# -*- coding: utf-8 -*-
"""Chemistry formula cards.  One formula, explained, with a figure and an example."""
from card_lib import F

CH = {}

CH['Equilibrium'] = [
 F("Law of mass action", "K_c = [C]&#7580;[D]&#7496; / [A]&#7491;[B]&#7495;",
   "The equilibrium constant is fixed by temperature alone. Changing a "
   "concentration or the pressure moves the <i>position</i> but not the constant, "
   "and a catalyst changes neither &mdash; it only shortens the wait.",
   pyq=['2023-04-08/2/76'],
   ex=("For N&#8322; + 3H&#8322; &#8652; 2NH&#8323;, what happens to K if the "
       "pressure is raised?",
       "Pressure shifts the position towards fewer gas moles, but K depends only "
       "on T.",
       "K is unchanged; the yield of NH&#8323; rises.")),
 F("K_p and K_c", "K_p = K_c(RT)&#7482;&#7505;,  &Delta;n = gas moles products &minus; reactants",
   "Only <i>gaseous</i> species count in &Delta;n. When &Delta;n = 0 the two "
   "constants are equal, which is worth checking before any arithmetic.",
   ex=("For N&#8322; + 3H&#8322; &#8652; 2NH&#8323;, relate K_p and K_c.",
       "&Delta;n = 2 &minus; 4 = &minus;2.",
       "K_p = K_c(RT)&#8315;&sup2;.")),
 F("Reaction quotient", "Q &lt; K forward &middot; Q = K at equilibrium &middot; Q &gt; K backward",
   "Q has the same form as K but uses whatever concentrations you happen to have. "
   "Comparing the two tells you which way the reaction will run.",
   ex=("A mixture has Q = 10 and K = 50. Which way does it go?",
       "Q &lt; K, so more product is needed.",
       "Forward.")),
 F("Gibbs energy and K", "&Delta;G&deg; = &minus;2.303 RT log K",
   "The bridge between thermodynamics and equilibrium. A negative &Delta;G&deg; "
   "means K &gt; 1, but it says nothing whatever about the rate.",
   ex=("A reaction has K = 10&#8310; at 300 K. Find &Delta;G&deg;.",
       "&minus;2.303(8.314)(300)(6).",
       "&asymp; &minus;34.5 kJ/mol.")),
 F("pH and the ionic product of water",
   "pH = &minus;log[H&#8314;];  K_w = 10&#8315;&sup1;&#8308;;  pH + pOH = 14",
   "For a strong acid [H&#8314;] is just the concentration. Below about "
   "10&#8315;&#8310; M even a strong acid needs water's own H&#8314; included, so "
   "10&#8315;&#8312; M HCl has pH just under 7 &mdash; never 8.",
   ex=("Find the pH of 0.001 M HCl.",
       "[H&#8314;] = 10&#8315;&sup3;.",
       "pH = 3.")),
 F("Weak acid", "[H&#8314;] = &radic;(K_a C);  pH = &frac12;(pK_a &minus; log C)",
   "A weak acid dissociates only slightly, so the square-root form applies while "
   "&alpha; is small. Dilution raises &alpha; but lowers [H&#8314;].",
   ex=("Find the pH of 0.01 M acetic acid, K_a = 1.8&times;10&#8315;&#8309;.",
       "[H&#8314;] = &radic;(1.8&times;10&#8315;&#8311;) &asymp; 4.24&times;10&#8315;&#8308;.",
       "pH &asymp; 3.37.")),
 F("Buffer &mdash; Henderson&ndash;Hasselbalch",
   "pH = pK_a + log([salt]/[acid]);  pOH = pK_b + log([salt]/[base])",
   "A buffer resists pH change because either added acid or added base is mopped "
   "up. It works best when salt and acid are equal, and diluting it barely changes "
   "the pH because only the ratio appears.",
   ex=("An acid of pK_a 4.76 is mixed with an equal concentration of its salt. "
       "Find the pH.",
       "log 1 = 0.",
       "4.76.")),
 F("Solubility product",
   "A&#8339;B&#8342;: K_sp = x&#8339;y&#8342; S&#7487;&#8314;&#7486;",
   "Precipitation begins when the ionic product exceeds K_sp. Adding a common ion "
   "pushes the equilibrium back and the solubility falls.",
   ex=("K_sp of AgCl is 1.8&times;10&#8315;&sup1;&#8304;. Find its solubility in "
       "pure water.",
       "S&sup2; = K_sp.",
       "&asymp; 1.34&times;10&#8315;&#8309; M.")),
 F("Salt hydrolysis",
   "weak acid + strong base pH = 7 + &frac12;(pK_a + log C);  "
   "weak acid + weak base pH = 7 + &frac12;(pK_a &minus; pK_b)",
   "Whichever partner is weaker decides the character of the solution. A salt of a "
   "strong acid and a strong base is neutral.",
   ex=("Is sodium acetate solution acidic, basic or neutral?",
       "Salt of a weak acid and a strong base, so the acetate hydrolyses.",
       "Basic.")),
 F("Degree of dissociation", "K = &alpha;&sup2;C/(1 &minus; &alpha;);  &alpha; &asymp; &radic;(K/C)",
   "Ostwald's dilution law. &alpha; rises on dilution, which is why the molar "
   "conductivity of a weak electrolyte climbs steeply near infinite dilution.",
   ex=("A 0.1 M weak acid has K_a = 10&#8315;&#8309;. Find &alpha;.",
       "&alpha; = &radic;(10&#8315;&#8309;/0.1).",
       "0.01, i.e. 1%.")),
]

CH['Coordination Compounds'] = [
 F("Effective atomic number",
   "EAN = Z &minus; oxidation state + 2 &times; coordination number",
   "Counts the electrons round the metal once the ligands have donated their "
   "pairs. An EAN equal to the next noble gas is a rough stability guide, which is "
   "why [Ni(CO)&#8324;] and [Fe(CO)&#8325;] are so stable.",
   ex=("Find the EAN of Fe in [Fe(CN)&#8326;]&#8308;&#8315;.",
       "Fe is +2: 26 &minus; 2 + 12.",
       "36 &mdash; the krypton configuration.")),
 F("Crystal field splitting",
   "&Delta;&#8320; splits d into t&#8322;g (&minus;0.4&Delta;&#8320;) and e_g (+0.6&Delta;&#8320;)",
   "The 0.6 and 0.4 preserve the barycentre: two e_g orbitals up by 0.6 balance "
   "three t&#8322;g down by 0.4. If &Delta;&#8320; beats the pairing energy the "
   "electrons pair &mdash; low spin.",
   fig='cft_splitting', pyq=['2026-04-05/1/62'],
   ex=("A d&#8310; octahedral complex is low spin. Find its CFSE.",
       "All six in t&#8322;g: 6 &times; (&minus;0.4&Delta;&#8320;).",
       "&minus;2.4&Delta;&#8320; (plus pairing terms).")),
 F("Tetrahedral splitting", "&Delta;_t = (4/9)&Delta;&#8320;",
   "The tetrahedral field is much weaker because there are fewer ligands and none "
   "points straight at an orbital. It never beats the pairing energy, so "
   "tetrahedral complexes are <i>always</i> high spin.",
   ex=("Can a tetrahedral complex be low spin?",
       "&Delta;_t is only 4/9 of &Delta;&#8320; and never exceeds the pairing "
       "energy.",
       "No &mdash; tetrahedral complexes are always high spin.")),
 F("Spin-only magnetic moment", "&mu; = &radic;(n(n + 2)) BM",
   "n is the number of unpaired electrons, so a measured moment identifies the "
   "spin state and often the hybridisation. It ignores orbital contribution, which "
   "is why it works for the first transition series but not the lanthanoids.",
   ex=("A complex has &mu; = 5.9 BM. How many unpaired electrons?",
       "n(n+2) = 34.8.",
       "5.")),
 F("Spectrochemical series",
   "I&#8315; &lt; Br&#8315; &lt; Cl&#8315; &lt; F&#8315; &lt; OH&#8315; &lt; "
   "H&#8322;O &lt; NH&#8323; &lt; en &lt; NO&#8322;&#8315; &lt; CN&#8315; &lt; CO",
   "Weak field to strong field. The size of &Delta;&#8320; sets which wavelength "
   "is absorbed and so the colour; a d&#8304; or d&sup1;&#8304; ion has no d&ndash;d "
   "transition available and is colourless.",
   ex=("Why is [Zn(NH&#8323;)&#8324;]&sup2;&#8314; colourless?",
       "Zn&sup2;&#8314; is d&sup1;&#8304;.",
       "No d&ndash;d transition is possible.")),
 F("Isomer counts",
   "MA&#8324;B&#8322; octahedral: 2 (cis, trans);  MA&#8323;B&#8323;: 2 (fac, mer)",
   "Tetrahedral MA&#8322;B&#8322; has no cis/trans, and a square planar complex "
   "cannot be optically active. Counting isomers is often the fastest way to "
   "identify the geometry.",
   ex=("[Pt(NH&#8323;)&#8322;Cl&#8322;] has two geometrical isomers. What shape is "
       "it?",
       "Tetrahedral would allow none.",
       "Square planar.")),
]

CH['Aldehydes, Ketones and Carboxylic Acids'] = [
 F("Nucleophilic addition to C=O",
   "HCN &rarr; cyanohydrin &middot; NaHSO&#8323; &rarr; bisulphite adduct &middot; "
   "RMgX &rarr; alcohol",
   "Oxygen pulls electron density off the carbon, leaving it open to attack. "
   "Aldehydes react faster than ketones on both electronic and steric grounds: "
   "HCHO &gt; CH&#8323;CHO &gt; acetone &gt; acetophenone &gt; benzophenone.",
   ex=("Which reacts faster with HCN, propanal or propanone?",
       "An aldehyde has one alkyl group instead of two.",
       "Propanal.")),
 F("Reactions with ammonia derivatives",
   "NH&#8322;OH &rarr; oxime &middot; NH&#8322;NH&#8322; &rarr; hydrazone &middot; "
   "2,4-DNP &rarr; orange precipitate",
   "All are addition&ndash;elimination, giving a C=N product and water. The "
   "2,4-DNP test is the standard way to show a carbonyl group is present.",
   ex=("An unknown gives an orange precipitate with 2,4-DNP but no silver mirror "
       "with Tollens. What is it?",
       "Carbonyl present, but not oxidisable.",
       "A ketone.")),
 F("Tests for aldehydes",
   "Tollens &rarr; silver mirror;  Fehling &rarr; red Cu&#8322;O;  "
   "iodoform &rarr; yellow CHI&#8323;",
   "Tollens works for any aldehyde; Fehling only for aliphatic ones. The iodoform "
   "test is different &mdash; it needs a CH&#8323;CO&ndash; or "
   "CH&#8323;CH(OH)&ndash; group, so ethanal and acetone answer it but methanal "
   "and benzaldehyde do not.",
   ex=("Which of ethanol, methanol and propan-2-ol give iodoform?",
       "A CH&#8323;CH(OH)&ndash; group is needed.",
       "Ethanol and propan-2-ol.")),
 F("Aldol condensation",
   "2 CH&#8323;CHO + dil. NaOH &rarr; &beta;-hydroxy aldehyde &rarr; &alpha;,&beta;-unsaturated",
   "Needs at least one &alpha;-hydrogen, which the base removes to make the "
   "nucleophile. Heating then eliminates water to give the conjugated product.",
   ex=("Does benzaldehyde undergo the aldol reaction?",
       "It has no &alpha;-hydrogen.",
       "No &mdash; it gives Cannizzaro instead.")),
 F("Cannizzaro reaction",
   "2 PhCHO + conc. NaOH &rarr; PhCH&#8322;OH + PhCOO&#8315;",
   "The disproportionation route taken by aldehydes with <b>no</b> &alpha;-hydrogen "
   "&mdash; HCHO, benzaldehyde, 2,2-dimethylpropanal. One molecule is oxidised and "
   "one reduced.",
   ex=("What does benzaldehyde give with concentrated NaOH?",
       "No &alpha;-H, so Cannizzaro.",
       "Benzyl alcohol and sodium benzoate.")),
 F("Reduction of the carbonyl",
   "NaBH&#8324;/LiAlH&#8324; &rarr; alcohol;  Clemmensen (Zn-Hg/HCl) and "
   "Wolff&ndash;Kishner (NH&#8322;NH&#8322;/KOH) &rarr; alkane",
   "Choose by the rest of the molecule: Clemmensen is acidic and would hydrolyse "
   "an ester, Wolff&ndash;Kishner is basic and would not survive an acid-sensitive "
   "group.",
   ex=("Which reduction converts a ketone to an alkane when an ester is also "
       "present?",
       "Clemmensen's acid would attack the ester.",
       "Wolff&ndash;Kishner.")),
 F("Preparing aldehydes",
   "Rosenmund (RCOCl, H&#8322;/Pd-BaSO&#8324;) &middot; Stephen (RCN, SnCl&#8322;/HCl) "
   "&middot; Etard (toluene, CrO&#8322;Cl&#8322;) &middot; Gattermann&ndash;Koch",
   "All four stop at the aldehyde rather than going on to the alcohol, which is "
   "the whole difficulty they solve. Rosenmund's catalyst is deliberately poisoned "
   "to achieve that.",
   ex=("Why is the palladium in Rosenmund reduction poisoned with BaSO&#8324;?",
       "Unpoisoned it would reduce the aldehyde further.",
       "To stop the reduction at the aldehyde.")),
 F("Acidity of carboxylic acids",
   "HCOOH &gt; CH&#8323;COOH;  Cl&#8323;CCOOH &gt; Cl&#8322;CHCOOH &gt; ClCH&#8322;COOH",
   "The carboxylate spreads its charge over two equivalent oxygens, which is why "
   "acids beat phenols and alcohols. Electron-withdrawing groups strengthen the "
   "acid, and their effect falls off sharply with distance.",
   pyq=['2022-06-24/1/14'],
   ex=("Arrange in increasing acidity: CH&#8323;COOH, ClCH&#8322;COOH, "
       "Cl&#8323;CCOOH.",
       "More chlorines mean more &minus;I stabilisation.",
       "CH&#8323;COOH &lt; ClCH&#8322;COOH &lt; Cl&#8323;CCOOH.")),
 F("HVZ reaction", "RCH&#8322;COOH + X&#8322;/red P &rarr; &alpha;-halo acid",
   "Halogenates at the carbon next to the acid group, which then opens the way to "
   "&alpha;-hydroxy and &alpha;-amino acids. It needs an &alpha;-hydrogen.",
   ex=("Can HVZ be applied to benzoic acid?",
       "There is no &alpha;-hydrogen on an aryl carbon.",
       "No.")),
]

CH['Chemical Bonding and Molecular Structure'] = [
 F("Hybridisation from the steric number",
   "SN = &sigma; bonds + lone pairs &rarr; 2 sp, 3 sp&sup2;, 4 sp&sup3;, "
   "5 sp&sup3;d, 6 sp&sup3;d&sup2;",
   "Count round the central atom. The <i>shape</i> then comes from removing the "
   "lone pairs from the picture while keeping their effect on the angles.",
   fig='vsepr_shapes',
   ex=("Find the hybridisation and shape of SF&#8324;.",
       "4 bonds + 1 lone pair = SN 5.",
       "sp&sup3;d, see-saw.")),
 F("VSEPR repulsion order",
   "lone&ndash;lone &gt; lone&ndash;bond &gt; bond&ndash;bond",
   "A lone pair is held closer to the nucleus and repels more, which is the whole "
   "explanation of CH&#8324; 109.5&deg;, NH&#8323; 107&deg;, H&#8322;O 104.5&deg; "
   "&mdash; same hybridisation, one more lone pair each time.",
   ex=("Why is the bond angle in H&#8322;O smaller than in NH&#8323;?",
       "Two lone pairs against one.",
       "Greater lone pair&ndash;bond pair repulsion.")),
 F("Bond order from molecular orbital theory", "BO = (N_b &minus; N_a)/2",
   "Bond order tracks strength and inversely tracks length. The theory's triumph "
   "is O&#8322;: two electrons stay unpaired in the degenerate &pi;* orbitals, so "
   "oxygen is paramagnetic &mdash; which Lewis structures cannot explain.",
   ex=("Find the bond order of O&#8322;&#8314; and compare its bond length with "
       "O&#8322;.",
       "Removing an antibonding electron raises BO from 2 to 2.5.",
       "Shorter bond in O&#8322;&#8314;.")),
 F("Formal charge", "FC = V &minus; N &minus; B/2",
   "V is the valence electron count, N the non-bonding electrons and B the bonding "
   "ones. The best Lewis structure is the one with formal charges closest to zero.",
   ex=("Find the formal charge on the central O in ozone.",
       "6 &minus; 2 &minus; 6/2.",
       "+1.")),
 F("Dipole moment", "&mu; = q &times; d;  1 D = 3.33&times;10&#8315;&sup3;&#8304; C&middot;m",
   "A symmetric molecule has zero dipole moment however polar its bonds &mdash; "
   "CO&#8322;, BF&#8323;, CCl&#8324;, SF&#8326;. NH&#8323; beats NF&#8323; because "
   "there the bond and lone-pair dipoles reinforce rather than oppose.",
   ex=("Which has the larger dipole moment, NH&#8323; or NF&#8323;?",
       "In NF&#8323; the bond dipoles oppose the lone-pair dipole.",
       "NH&#8323;.")),
 F("Fajans' rules",
   "covalent character rises with a small cation, a large anion and a high charge",
   "A small, highly charged cation polarises a large soft anion, pulling its "
   "electron cloud into the bond. It is why LiI is far more covalent than LiF, and "
   "why AgCl is insoluble while NaCl is not.",
   pyq=['2023-04-08/1/88'],
   ex=("Which is more covalent, AlCl&#8323; or NaCl?",
       "Al&sup3;&#8314; is smaller and more highly charged.",
       "AlCl&#8323;.")),
 F("Hydrogen bonding",
   "needs H bonded to N, O or F",
   "Intermolecular bonding raises melting and boiling points sharply; "
   "intramolecular bonding does the opposite, tying the hydrogen up so it cannot "
   "reach a neighbour. o-nitrophenol is therefore more volatile than the para "
   "isomer.",
   ex=("Why is HF a liquid at room temperature while HCl is a gas?",
       "F is small and highly electronegative.",
       "Strong intermolecular hydrogen bonding in HF.")),
]

CH['Biomolecules, Polymers and Everyday Chemistry'] = [
 F("Glucose and its tests",
   "pentaacetate with (CH&#8323;CO)&#8322;O &middot; oxime with NH&#8322;OH &middot; "
   "gluconic acid with Br&#8322;/H&#8322;O &middot; n-hexane with HI",
   "The acetate shows five &ndash;OH groups and the oxime shows a carbonyl. But "
   "glucose fails the 2,4-DNP, Schiff and NaHSO&#8323; tests and shows "
   "mutarotation, which is the evidence for the cyclic hemiacetal form.",
   ex=("Why does glucose fail the Schiff test?",
       "In solution it is almost entirely cyclic.",
       "There is very little free &ndash;CHO.")),
 F("Reducing and non-reducing sugars",
   "maltose, lactose reducing;  sucrose non-reducing",
   "A sugar reduces Tollens or Fehling only if it has a free anomeric carbon that "
   "can open to an aldehyde. In sucrose both are locked into the glycosidic bond.",
   ex=("Is sucrose a reducing sugar?",
       "Both anomeric carbons are used in the linkage.",
       "No.")),
 F("Amino acids and proteins",
   "zwitterion at the isoelectric point;  peptide bond &minus;CO&ndash;NH&minus;",
   "All natural amino acids are L and all but glycine are chiral. Denaturation "
   "destroys the secondary and tertiary structure but leaves the primary sequence "
   "&mdash; a boiled egg is the same chains, differently folded.",
   ex=("Which natural amino acid is not optically active?",
       "Chirality needs four different groups on the &alpha;-carbon.",
       "Glycine.")),
 F("Nucleic acids", "DNA: A&ndash;T (2 H-bonds), G&ndash;C (3); RNA has uracil and ribose",
   "The base pairing is what makes replication possible. DNA uses deoxyribose and "
   "is double stranded; RNA uses ribose and is usually single stranded.",
   ex=("If a DNA strand reads ATGC, what is the complementary strand?",
       "A pairs with T, G with C.",
       "TACG.")),
 F("Addition and condensation polymers",
   "addition: polythene, PVC, Teflon, Buna-S;  "
   "condensation: nylon-6, nylon-6,6, terylene, bakelite",
   "Addition polymers come from unsaturated monomers with nothing lost; "
   "condensation ones lose a small molecule at each step. Nylon-6 has one monomer "
   "and nylon-6,6 two, and the numbers count carbon atoms.",
   pyq=['2025-04-03/2/63'],
   ex=("What monomers make nylon-6,6?",
       "Two six-carbon units, a diacid and a diamine.",
       "Adipic acid and hexamethylenediamine.")),
 F("Ziegler&ndash;Natta catalyst",
   "TiCl&#8324; + Al(C&#8322;H&#8325;)&#8323; &rarr; linear, high-density polythene",
   "Low pressure and a coordination catalyst give a linear, closely packed chain; "
   "free-radical polymerisation at high pressure gives the branched, low-density "
   "form.",
   ex=("Why is HDPE stiffer than LDPE?",
       "Linear chains pack closely, so the intermolecular forces are stronger.",
       "Closer packing from the unbranched chains.")),
 F("Drugs and cleansing agents",
   "antacid ranitidine &middot; antihistamine cetirizine &middot; analgesic aspirin "
   "&middot; antibiotic penicillin &middot; antiseptic dettol &middot; disinfectant 1% phenol",
   "Soaps are sodium salts of fatty acids and fail in hard water; detergents are "
   "sulphonates whose calcium and magnesium salts stay soluble.",
   pyq=['2023-01-25/1/46'],
   ex=("Why do detergents work in hard water when soaps do not?",
       "Ca&sup2;&#8314; and Mg&sup2;&#8314; sulphonates are soluble.",
       "Their calcium and magnesium salts do not precipitate.")),
]

CH['Basic Principles of Organic Chemistry'] = [
 F("Degree of unsaturation", "DoU = (2C + 2 + N &minus; H &minus; X)/2",
   "Each ring or &pi; bond counts one. It narrows the possible structures for a "
   "molecular formula before you draw anything.",
   ex=("Find the degree of unsaturation of C&#8326;H&#8326;.",
       "(12 + 2 &minus; 6)/2.",
       "4 &mdash; a ring and three &pi; bonds, i.e. benzene.")),
 F("Stability of intermediates",
   "carbocation benzylic &asymp; allylic &gt; 3&deg; &gt; 2&deg; &gt; 1&deg;;  "
   "carbanion the reverse",
   "Alkyl groups donate electrons and offer &alpha;-hydrogens for "
   "hyperconjugation, which stabilises a positive centre and destabilises a "
   "negative one. Free radicals follow the carbocation order.",
   ex=("Which carbocation forms when 2-methylbut-2-ene is protonated?",
       "The proton adds to leave the more stable cation.",
       "The tertiary one.")),
 F("Electronic effects",
   "+M/+R: &ndash;OH, &ndash;OR, &ndash;NH&#8322;, halogens;  "
   "&minus;M/&minus;R: &ndash;NO&#8322;, &ndash;CN, &ndash;CHO, &ndash;COOH",
   "The inductive effect works through &sigma; bonds and dies within about three "
   "bonds; resonance works through &pi; systems and does not weaken with distance.",
   ex=("Is &ndash;Cl activating or deactivating on a benzene ring?",
       "It is &minus;I but +M.",
       "Deactivating, yet ortho/para directing.")),
 F("Counting stereoisomers", "2&#8319; for n dissimilar chiral centres",
   "A meso compound has chiral centres but an internal mirror plane, so it is not "
   "optically active and the count falls below 2&#8319;. R/S comes from CIP "
   "priorities and has no fixed relation to d/l.",
   ex=("How many stereoisomers has a compound with two unlike chiral centres?",
       "2&sup2;.",
       "Four.")),
 F("Estimating nitrogen",
   "Duma %N = 28V/22400 &times; 100/w;  Kjeldahl %N = 1.4MV/w",
   "Duma measures the nitrogen as N&#8322; gas; Kjeldahl converts it to ammonia "
   "and titrates. Kjeldahl fails for nitro, azo and ring nitrogen, which do not "
   "give ammonia.",
   ex=("Why can pyridine's nitrogen not be estimated by Kjeldahl's method?",
       "Ring nitrogen is not converted to ammonium sulphate.",
       "It does not give ammonia on digestion.")),
 F("Lassaigne's test",
   "N &rarr; Prussian blue &middot; S &rarr; black PbS &middot; X &rarr; AgX &middot; "
   "N and S together &rarr; blood red",
   "Sodium fusion turns covalent N, S and halogen into ionic cyanide, sulphide and "
   "halide, which are then easy to test for. The blood-red thiocyanate colour "
   "means both N and S are present.",
   ex=("A compound gives a blood-red colour in Lassaigne's test. What does it "
       "contain?",
       "Thiocyanate forms when both are present.",
       "Nitrogen and sulphur.")),
]

CH['Some Basic Concepts of Chemistry'] = [
 F("The mole", "n = mass/molar mass = N/N_A = V/22.4 L at STP",
   "One mole is 6.022&times;10&sup2;&sup3; particles. Every stoichiometry problem "
   "is the same three steps: convert to moles, use the equation's ratio, convert "
   "back.",
   ex=("How many molecules are in 4 g of oxygen gas?",
       "4/32 = 0.125 mol.",
       "&asymp; 7.5&times;10&sup2;&sup2;.")),
 F("Limiting reagent", "smallest (moles &divide; coefficient)",
   "Everything is computed from the limiting reagent; the others are simply left "
   "over. Identify it before any yield calculation.",
   ex=("2 mol H&#8322; reacts with 2 mol O&#8322; to make water. Which limits?",
       "H&#8322;: 2/2 = 1; O&#8322;: 2/1 = 2.",
       "Hydrogen; 1 mol of O&#8322; is left.")),
 F("Concentration units",
   "M = mol/L solution;  m = mol/kg solvent;  x = mole fraction;  "
   "M = 1000d m/(1000 + m M_B)",
   "Molarity changes with temperature because volume does; molality and mole "
   "fraction do not. That is why the colligative formulae use molality.",
   pyq=['2023-01-24/2/55'],
   ex=("Why is molality preferred for freezing-point work?",
       "The experiment spans a temperature range.",
       "Molality does not depend on temperature.")),
 F("Normality and n-factor",
   "N = M &times; n-factor;  N&#8321;V&#8321; = N&#8322;V&#8322;",
   "The n-factor is the basicity of an acid, the acidity of a base, or the "
   "electrons exchanged in a redox change. Equivalents, not moles, are what react "
   "one for one.",
   ex=("Find the normality of 0.5 M H&#8322;SO&#8324;.",
       "n-factor 2.",
       "1 N.")),
 F("Empirical and molecular formula", "n = molecular mass / empirical formula mass",
   "The empirical formula comes from percentage composition; the molecular formula "
   "needs the molar mass as well. In combustion analysis all the C ends up in "
   "CO&#8322; and all the H in H&#8322;O.",
   ex=("A compound of empirical formula CH&#8322; has molar mass 42. Find its "
       "molecular formula.",
       "42/14 = 3.",
       "C&#8323;H&#8326;.")),
]

CH['Chemical Thermodynamics'] = [
 F("First law", "&Delta;U = q + w;  w = &minus;p_ext&Delta;V",
   "Heat into the system and work done <b>on</b> it are positive in the convention "
   "JEE uses. For a free expansion into vacuum p_ext = 0, so w = 0 and the "
   "temperature of an ideal gas is unchanged.",
   pyq=['2025-01-22/2/12'],
   ex=("A gas absorbs 100 J and does 40 J of work. Find &Delta;U.",
       "&Delta;U = q + w with w = &minus;40.",
       "60 J.")),
 F("Enthalpy", "H = U + pV;  &Delta;H = &Delta;U + &Delta;n&#8347;RT",
   "Only gaseous species count in &Delta;n. The two are equal whenever the number "
   "of gas molecules does not change, which is worth checking first.",
   ex=("For N&#8322;(g) + 3H&#8322;(g) &rarr; 2NH&#8323;(g), is &Delta;H greater or "
       "less than &Delta;U?",
       "&Delta;n&#8347; = &minus;2.",
       "&Delta;H is less, by 2RT.")),
 F("Hess's law", "&Delta;H is the sum along any path",
   "Enthalpy is a state function, so equations may be added, reversed and scaled "
   "freely as long as &Delta;H is treated the same way. Almost every enthalpy "
   "numerical is this one idea.",
   ex=("Given C + O&#8322; &rarr; CO&#8322; (&minus;394) and CO + &frac12;O&#8322; "
       "&rarr; CO&#8322; (&minus;283), find &Delta;H for C + &frac12;O&#8322; &rarr; CO.",
       "Subtract the second from the first.",
       "&minus;111 kJ/mol.")),
 F("Enthalpy from bond energies",
   "&Delta;H = &Sigma;(bonds broken) &minus; &Sigma;(bonds formed)",
   "Breaking costs energy and forming releases it. The calculation needs "
   "<b>gaseous</b> species throughout, so add sublimation or vaporisation "
   "enthalpies if the question does not.",
   ex=("Is a reaction exothermic if the bonds formed are stronger than those "
       "broken?",
       "More energy is released than absorbed.",
       "Yes &mdash; &Delta;H is negative.")),
 F("Entropy", "&Delta;S = q_rev/T;  &Delta;S_fusion = &Delta;H_fus/T_f",
   "Entropy rises with disorder: solid &lt; liquid &lt; gas, and any process that "
   "increases the number of gas molecules raises it.",
   ex=("Ice melts at 273 K with &Delta;H_fus = 6 kJ/mol. Find &Delta;S.",
       "6000/273.",
       "&asymp; 22 J/K/mol.")),
 F("Gibbs energy", "&Delta;G = &Delta;H &minus; T&Delta;S;  spontaneous if &Delta;G &lt; 0",
   "Negative &Delta;H with positive &Delta;S is spontaneous at every temperature; "
   "both negative only at low T; both positive only at high T. &Delta;G&deg; tells "
   "you about K, never about the rate.",
   ex=("&Delta;H = +30 kJ and &Delta;S = +100 J/K. Above what temperature is the "
       "reaction spontaneous?",
       "T &gt; &Delta;H/&Delta;S = 30000/100.",
       "300 K.")),
]

CH['Organic Compounds containing Nitrogen'] = [
 F("Basicity of amines",
   "in water 2&deg; &gt; 1&deg; &gt; 3&deg; &gt; NH&#8323;;  in the gas phase 3&deg; &gt; 2&deg; &gt; 1&deg;",
   "Alkyl groups push electrons in, which helps, but they also block the solvent "
   "from stabilising the protonated ion, which hurts. The water order is the "
   "compromise; with no solvent the clean order appears.",
   ex=("Arrange in water: methylamine, dimethylamine, trimethylamine.",
       "The 2&deg; amine balances donation against solvation best.",
       "Dimethylamine &gt; methylamine &gt; trimethylamine.")),
 F("Aromatic amines", "aniline is a far weaker base than any aliphatic amine",
   "The nitrogen lone pair is delocalised into the ring, so it is less available "
   "to accept a proton. Electron-withdrawing substituents make this worse still.",
   pyq=['2023-01-24/2/45'],
   ex=("Which is the stronger base, aniline or cyclohexylamine?",
       "Aniline's lone pair is tied into the ring.",
       "Cyclohexylamine.")),
 F("Preparing primary amines",
   "Gabriel phthalimide (1&deg; only, not aryl);  Hofmann bromamide "
   "(RCONH&#8322; + Br&#8322;/KOH, loses one C)",
   "Gabriel gives a clean primary amine but fails for aromatic ones. Hofmann "
   "degradation <b>shortens</b> the chain by one carbon, which is its distinguishing "
   "feature.",
   ex=("What amine does CH&#8323;CH&#8322;CONH&#8322; give by Hofmann degradation?",
       "One carbon is lost.",
       "Ethylamine.")),
 F("Diazotisation and Sandmeyer",
   "ArNH&#8322; + NaNO&#8322;/HCl at 0&ndash;5&deg;C &rarr; ArN&#8322;&#8314;;  "
   "then CuCl/CuBr/CuCN &rarr; ArCl/ArBr/ArCN",
   "The gateway to almost every benzene substituent. The salt must be kept below "
   "5&deg;C or it hydrolyses to phenol.",
   ex=("How would you make bromobenzene from aniline?",
       "Diazotise, then treat with CuBr/HBr.",
       "Diazotisation followed by Sandmeyer.")),
 F("Distinguishing the three classes",
   "carbylamine (CHCl&#8323;/alc. KOH) &mdash; 1&deg; only;  "
   "Hinsberg &mdash; 1&deg; soluble in KOH, 2&deg; insoluble, 3&deg; no reaction",
   "The carbylamine test identifies primary amines by their foul-smelling "
   "isocyanide; only Hinsberg separates all three.",
   ex=("An amine gives no reaction with Hinsberg's reagent. Which class?",
       "Only a tertiary amine has no N&ndash;H to sulphonate.",
       "Tertiary.")),
 F("Coupling reaction",
   "ArN&#8322;&#8314; + phenol (mild alkali) or aniline (mild acid) &rarr; azo dye",
   "Coupling happens at the para position and needs an activated ring &mdash; a "
   "phenol or an amine. Benzene itself will not couple.",
   ex=("Why does benzene not couple with a diazonium salt?",
       "Coupling is electrophilic substitution on a strongly activated ring.",
       "Benzene is not activated enough.")),
]

CH['Redox Reactions'] = [
 F("Oxidation number rules",
   "element 0 &middot; O usually &minus;2 (&minus;1 peroxide, +2 in OF&#8322;) &middot; "
   "H +1 (&minus;1 in metal hydrides) &middot; sum = charge",
   "Oxidation number can be fractional &mdash; +8/3 in Fe&#8323;O&#8324;, +2.5 in "
   "S&#8324;O&#8326;&sup2;&#8315; &mdash; because it is an average, not a real "
   "charge.",
   ex=("Find the oxidation number of Mn in KMnO&#8324;.",
       "1 + x &minus; 8 = 0.",
       "+7.")),
 F("Balancing by half-reactions",
   "atoms &rarr; O with H&#8322;O &rarr; H with H&#8314; &rarr; charge with e&#8315;",
   "For an alkaline medium, balance in acid first and then add OH&#8315; to both "
   "sides. Multiply the halves so the electrons cancel.",
   ex=("How many electrons does MnO&#8324;&#8315; gain per ion in acid?",
       "Mn goes from +7 to +2.",
       "Five.")),
 F("n-factor and equivalent mass",
   "equivalent mass = molar mass / n-factor;  KMnO&#8324;: 5 acid, 3 neutral, 1 alkaline",
   "The n-factor depends on the medium, so the equivalent mass does too. Nearly "
   "every question in this chapter turns on that.",
   ex=("Find the equivalent mass of KMnO&#8324; in acid (M = 158).",
       "n-factor 5.",
       "31.6.")),
 F("Reducing and oxidising strength",
   "more negative E&deg; &rarr; stronger reducing agent",
   "A reducing agent gives electrons away. Lithium is the strongest in water "
   "despite its high ionisation enthalpy, because its hydration energy is so large.",
   pyq=['2023-01-25/2/40'],
   ex=("Which is the weakest reducing agent among K, Rb, Na and Li?",
       "Sodium has the least negative reduction potential of the four.",
       "Na.")),
 F("Disproportionation", "one element in an intermediate state is both oxidised and reduced",
   "It needs an element with an accessible state above and below. Fluorine never "
   "disproportionates, having no positive oxidation state.",
   ex=("Why can F&#8322; not disproportionate in alkali as Cl&#8322; does?",
       "Fluorine has no positive oxidation state.",
       "There is nothing for it to be oxidised to.")),
]

CH['Electrochemistry'] = [
 F("Cell emf", "E&deg;_cell = E&deg;_cathode &minus; E&deg;_anode",
   "Both taken as reduction potentials. A positive E&deg;_cell means the reaction "
   "as written is spontaneous, and the anode is where oxidation happens.",
   fig='galvanic_cell',
   ex=("Zn&sup2;&#8314;/Zn is &minus;0.76 V and Cu&sup2;&#8314;/Cu is +0.34 V. Find "
       "E&deg;_cell.",
       "0.34 &minus; (&minus;0.76).",
       "1.10 V.")),
 F("Nernst equation", "E = E&deg; &minus; (0.0591/n) log Q at 298 K",
   "Q is products over reactants for the cell reaction as written, and n is the "
   "electrons in that balanced equation. At equilibrium E = 0, which gives "
   "log K = nE&deg;/0.0591.",
   ex=("A cell has E&deg; = 0.46 V with n = 2. Find log K.",
       "log K = 2(0.46)/0.0591.",
       "&asymp; 15.6.")),
 F("Gibbs energy and emf", "&Delta;G&deg; = &minus;nFE&deg;;  F = 96500 C/mol",
   "E&deg; is intensive, so multiplying the cell reaction through does not change "
   "it &mdash; though it does change &Delta;G&deg;, because n changes.",
   ex=("Find &Delta;G&deg; for a cell with E&deg; = 1.10 V and n = 2.",
       "&minus;2 &times; 96500 &times; 1.10.",
       "&minus;212.3 kJ/mol.")),
 F("Conductivity and molar conductivity",
   "&kappa; = G &times; cell constant;  &Lambda;_m = 1000&kappa;/M",
   "On dilution &kappa; falls (fewer ions per cm&sup3;) while &Lambda;_m rises. "
   "Use &kappa; in S/cm and M in mol/L to get S cm&sup2;/mol &mdash; unit slips "
   "here cost a factor of 1000.",
   ex=("&kappa; = 0.0248 S/cm for a 0.1 M solution. Find &Lambda;_m.",
       "1000 &times; 0.0248/0.1.",
       "248 S cm&sup2;/mol.")),
 F("Kohlrausch's law",
   "&Lambda;&deg;_m = &nu;&#8330;&lambda;&deg;&#8330; + &nu;&#8331;&lambda;&deg;&#8331;;  "
   "&alpha; = &Lambda;_m/&Lambda;&deg;_m",
   "Each ion contributes independently at infinite dilution, which is how "
   "&Lambda;&deg; for a weak electrolyte is obtained &mdash; it cannot be measured "
   "directly.",
   ex=("&Lambda;_m = 48 and &Lambda;&deg;_m = 390 S cm&sup2;/mol. Find &alpha;.",
       "48/390.",
       "&asymp; 0.123.")),
 F("Faraday's laws", "w = (M/nF) It",
   "One faraday deposits one gram-equivalent. Passing the same charge through "
   "cells in series deposits equivalent amounts, not equal masses.",
   ex=("What mass of copper is deposited by 2 A for 965 s? (Cu = 63.5, n = 2)",
       "(63.5/193000) &times; 1930.",
       "&asymp; 0.635 g.")),
]

CH['Chemical Kinetics'] = [
 F("Rate and rate law",
   "r = &minus;(1/a)d[A]/dt;  r = k[A]&#8319;[B]&#7504;",
   "Order is experimental and may be zero, fractional or negative; molecularity "
   "counts molecules in an elementary step and must be a small whole number. The "
   "rate law follows the slowest step, not the overall equation.",
   fig='order_plots',
   ex=("Doubling [A] doubles the rate; doubling [B] does nothing. Find the rate "
       "law.",
       "First order in A, zero in B.",
       "r = k[A].")),
 F("Zero order", "[A] = [A]&#8320; &minus; kt;  t&frac12; = [A]&#8320;/2k",
   "The rate does not depend on concentration at all, so equal amounts disappear "
   "in equal times. The half-life is proportional to the starting concentration.",
   pyq=['2023-02-01/2/58'],
   ex=("A zero-order reaction has t&frac12; = 50 min. How long to fall to one "
       "quarter?",
       "Half in 50 min, the next quarter takes half as long again.",
       "75 min.")),
 F("First order",
   "k = (2.303/t) log([A]&#8320;/[A]);  t&frac12; = 0.693/k",
   "The half-life is constant, which is the fingerprint of first order. The time "
   "for 99.9% completion is always ten half-lives, whatever the start.",
   ex=("A first-order reaction is 50% complete in 30 min. How long for 75%?",
       "75% is two half-lives.",
       "60 min.")),
 F("Arrhenius equation",
   "k = Ae&#8315;&#7476;&#7491;&#8260;&#7476;&#7511;;  "
   "log(k&#8322;/k&#8321;) = (E&#8337;/2.303R)(1/T&#8321; &minus; 1/T&#8322;)",
   "Warming up helps mainly by putting more molecules above the barrier, not by "
   "making collisions more frequent. A catalyst lowers E&#8337; both ways equally, "
   "so K is untouched.",
   fig='activation_energy',
   ex=("Why does a catalyst not change the equilibrium yield?",
       "It lowers the barrier in both directions by the same amount.",
       "Both rates rise equally, so K is unchanged.")),
 F("Units of k identify the order",
   "k units: mol L&#8315;&sup1;s&#8315;&sup1; (zero), s&#8315;&sup1; (first), "
   "L mol&#8315;&sup1;s&#8315;&sup1; (second)",
   "The general form is mol&sup1;&#8315;&#8319; L&#8319;&#8315;&sup1; "
   "s&#8315;&sup1;. Being handed the units of k is being handed the order.",
   ex=("A rate constant has units s&#8315;&sup1;. What is the order?",
       "Only first order gives a reciprocal-time constant.",
       "First.")),
 F("Pseudo-first-order reactions", "one reagent in large excess folds into k",
   "Ester hydrolysis in water and cane sugar inversion are the standard examples: "
   "the water concentration is effectively constant, so a second-order reaction "
   "behaves as first order.",
   ex=("Why is ester hydrolysis in excess water pseudo-first-order?",
       "[H&#8322;O] does not change measurably.",
       "It folds into the rate constant.")),
]

CH['Atomic Structure'] = [
 F("Quantum numbers", "n shell &middot; l 0 to n&minus;1 &middot; m &minus;l to +l &middot; s &plusmn;&frac12;",
   "No two electrons in an atom share all four (Pauli), which is what limits an "
   "orbital to two electrons and a subshell to 2(2l+1).",
   ex=("How many orbitals are there in the n = 3 shell?",
       "l = 0, 1, 2 giving 1 + 3 + 5.",
       "Nine, holding eighteen electrons.")),
 F("Aufbau order and the exceptions",
   "fill by increasing (n + l), then by increasing n",
   "Half-filled and fully-filled subshells are extra stable, which is why chromium "
   "is 3d&#8309;4s&sup1; and copper 3d&sup1;&#8304;4s&sup1;. Electrons fill 4s "
   "first but are <i>removed</i> from 4s first.",
   ex=("Write the ground-state configuration of Cr (Z = 24).",
       "The half-filled d subshell is preferred.",
       "[Ar] 3d&#8309; 4s&sup1;.")),
 F("Nodes", "radial = n &minus; l &minus; 1;  angular = l;  total = n &minus; 1",
   "Questions ask for one or the other and the two are easy to confuse. An orbital "
   "with more angular nodes has fewer radial ones for the same n.",
   ex=("How many radial nodes has a 3p orbital?",
       "3 &minus; 1 &minus; 1.",
       "One.")),
 F("Energy in one-electron species", "E depends only on n",
   "With no electron&ndash;electron repulsion there is nothing to separate the "
   "subshells, so 2s and 2p are degenerate in hydrogen but not in any other atom.",
   pyq=['2025-01-28/1/11'],
   ex=("Which pair has the same energy in hydrogen: 2s and 2p, or 3s and 2p?",
       "Same n means same energy.",
       "2s and 2p.")),
 F("Heisenberg and de Broglie",
   "&Delta;x&middot;&Delta;p &ge; h/4&pi;;  &lambda; = h/mv;  2&pi;r = n&lambda;",
   "The uncertainty principle is why an orbit cannot be a defined path, and the "
   "standing-wave condition is Bohr's quantisation rule rederived.",
   ex=("Why does the uncertainty principle not matter for a cricket ball?",
       "h is about 10&#8315;&sup3;&#8308; J s, so the limit is unmeasurably small.",
       "The uncertainty is far below anything observable.")),
]

CH['Classification of Elements and Periodicity'] = [
 F("Periodic trends",
   "across a period: radius falls, IE and electronegativity rise;  down a group: the reverse",
   "Across a period the nuclear charge grows while the shell stays the same; down a "
   "group a new shell is added. Almost every periodicity question is one of these "
   "two sentences.",
   pyq=['2025-01-24/1/19'],
   ex=("Which has the larger atomic radius, Na or Mg?",
       "Same shell, greater nuclear charge in Mg.",
       "Na.")),
 F("Exceptions to the ionisation trend", "Be &gt; B and N &gt; O (repeated at Mg &gt; Al, P &gt; S)",
   "Filled and half-filled subshells are extra stable, so removing the next "
   "electron is easier than the smooth trend suggests.",
   ex=("Why is the first ionisation enthalpy of N greater than that of O?",
       "N is 2p&sup3;, half-filled and extra stable.",
       "Half-filled subshell stability.")),
 F("Electron gain enthalpy", "most negative for Cl, not F",
   "Fluorine's 2p shell is so compact that adding an electron there costs extra "
   "repulsion. Note 'more negative' means a greater tendency to accept.",
   ex=("Which has the more negative electron gain enthalpy, F or Cl?",
       "F is small, so the incoming electron is crowded.",
       "Cl.")),
 F("Isoelectronic species", "more protons &rarr; smaller",
   "Among species with the same electron count, size falls as nuclear charge rises. "
   "A cation is smaller than its parent atom and an anion larger.",
   ex=("Arrange by size: O&sup2;&#8315;, F&#8315;, Na&#8314;, Mg&sup2;&#8314;.",
       "All have 10 electrons.",
       "O&sup2;&#8315; &gt; F&#8315; &gt; Na&#8314; &gt; Mg&sup2;&#8314;.")),
 F("Lanthanoid contraction and diagonal relationships",
   "4d and 5d elements are nearly the same size;  Li&ndash;Mg, Be&ndash;Al, B&ndash;Si",
   "The steady 4f contraction makes Zr and Hf almost inseparable. The diagonal "
   "pairs arise because the increase down a group offsets the decrease across a "
   "period.",
   ex=("Why are zirconium and hafnium so hard to separate?",
       "The lanthanoid contraction leaves them nearly the same size.",
       "Almost identical radii and chemistry.")),
]

CH['Alcohols, Phenols and Ethers'] = [
 F("Acidity order", "carboxylic acid &gt; phenol &gt; water &gt; alcohol",
   "Phenol is acidic because the phenoxide spreads its charge into the ring; an "
   "alkoxide has nowhere to put it. Nitro groups raise phenol's acidity further, "
   "alkyl groups lower it.",
   ex=("Which is more acidic, phenol or p-nitrophenol?",
       "The nitro group withdraws electrons and stabilises the anion.",
       "p-Nitrophenol.")),
 F("Distinguishing acids from phenols", "only acids effervesce with NaHCO&#8323;",
   "Both dissolve in NaOH, but only a carboxylic acid is strong enough to displace "
   "carbon dioxide from bicarbonate. That is the standard test.",
   ex=("How would you distinguish benzoic acid from phenol?",
       "Add NaHCO&#8323; solution.",
       "Benzoic acid effervesces; phenol does not.")),
 F("Lucas test",
   "ZnCl&#8322;/conc. HCl: 3&deg; at once, 2&deg; in ~5 min, 1&deg; on heating",
   "The order follows carbocation stability, since the reaction goes by SN1 for "
   "the tertiary case. It works only for alcohols soluble in the reagent, so up to "
   "about six carbons.",
   ex=("An alcohol turns cloudy immediately with Lucas reagent. What is it?",
       "Immediate turbidity means a very stable carbocation.",
       "Tertiary.")),
 F("Williamson ether synthesis", "R&ndash;X + R&prime;O&#8315;Na&#8314; &rarr; ether",
   "It is an SN2 reaction, so the halide must be primary. A tertiary halide gives "
   "elimination instead &mdash; choose the combination that puts the halide on the "
   "less hindered carbon.",
   ex=("How would you make tert-butyl methyl ether?",
       "Use methyl iodide with tert-butoxide, not tert-butyl bromide with "
       "methoxide.",
       "CH&#8323;I + (CH&#8323;)&#8323;CO&#8315;.")),
 F("Ether cleavage by HI", "the <i>smaller</i> alkyl group becomes the iodide",
   "SN2 attack goes at the less hindered carbon. With a tertiary group the "
   "mechanism switches to SN1 and the tertiary iodide forms. Anisole gives phenol "
   "and methyl iodide, never iodobenzene.",
   ex=("What does ethyl methyl ether give with excess HI?",
       "SN2 at the methyl carbon.",
       "Methyl iodide and ethanol.")),
 F("Named phenol reactions",
   "Kolbe &rarr; salicylic acid &middot; Reimer&ndash;Tiemann &rarr; salicylaldehyde "
   "&middot; cumene process &rarr; phenol + acetone",
   "Phenol is so strongly activated that it brominates three times in water, "
   "giving 2,4,6-tribromophenol as a white precipitate.",
   pyq=['2025-01-29/1/4'],
   ex=("What forms when phenol reacts with bromine water?",
       "The ring is highly activated, so substitution goes three times.",
       "2,4,6-tribromophenol, as a white precipitate.")),
]

CH['Solutions'] = [
 F("Raoult's law", "p = p&deg;_A x_A + p&deg;_B x_B",
   "Each component contributes in proportion to its mole fraction. An ideal "
   "solution obeys it throughout with no heat or volume change on mixing.",
   fig='vapour_pressure',
   ex=("Equal moles of two liquids with p&deg; = 80 and 40 mm are mixed. Find the "
       "total pressure.",
       "0.5(80) + 0.5(40).",
       "60 mm.")),
 F("Relative lowering of vapour pressure", "(p&deg; &minus; p)/p&deg; = x_solute",
   "The first colligative property, and the one that all the others follow from. "
   "It depends on the mole fraction of solute, not on what the solute is.",
   ex=("1 mol of a non-volatile solute is added to 9 mol of solvent. Find the "
       "relative lowering.",
       "x = 1/10.",
       "0.1.")),
 F("Elevation and depression",
   "&Delta;T_b = K_b m;  &Delta;T_f = K_f m",
   "K_b and K_f are properties of the <b>solvent</b> alone. The formulae use "
   "molality, not molarity, and that conversion is where the marks go.",
   ex=("A solution of molality 0.5 in water has K_f = 1.86. Find the freezing "
       "point.",
       "&Delta;T_f = 0.93, and the freezing point is depressed.",
       "&minus;0.93&deg;C.")),
 F("Osmotic pressure", "&pi; = CRT = (w/MV)RT",
   "The most sensitive colligative property and the one used for polymers and "
   "proteins, because even a tiny molar concentration gives a measurable pressure.",
   ex=("2.5 g of solute in 250 mL exerts 400 Pa at 300 K. Find the molar mass.",
       "M = wRT/&pi;V.",
       "&asymp; 62.4 kg/mol.")),
 F("van't Hoff factor",
   "i = observed/calculated;  dissociation i = 1 + (n&minus;1)&alpha;;  "
   "association i = 1 &minus; &alpha; + &alpha;/n",
   "i &gt; 1 means dissociation, i &lt; 1 association. Benzoic acid dimerises in "
   "benzene and gives i &asymp; 0.5, so its observed molar mass is about double.",
   ex=("Benzoic acid in benzene shows a molar mass of 244 instead of 122. Find i.",
       "i = 122/244.",
       "0.5 &mdash; it exists as a dimer.")),
 F("Henry's law", "p = K_H x",
   "The solubility of a gas is proportional to its partial pressure. K_H rises "
   "with temperature, which means solubility <i>falls</i> &mdash; why a warm fizzy "
   "drink goes flat faster.",
   ex=("Why do divers suffer the bends on surfacing too fast?",
       "Lower pressure lowers nitrogen solubility.",
       "Dissolved nitrogen comes out of the blood as bubbles.")),
]

CH['d- and f-Block Elements'] = [
 F("What makes a transition element", "a partly filled d subshell, in the atom or a common ion",
   "That single feature gives variable oxidation states, colour, paramagnetism, "
   "catalysis and complex formation. Zn, Cd and Hg are d&sup1;&#8304; throughout "
   "and show none of it.",
   ex=("Why is zinc not a typical transition metal?",
       "3d is full in both Zn and Zn&sup2;&#8314;.",
       "It has no partly filled d subshell.")),
 F("Oxidation states peak in the middle", "Mn +7, Cr +6, in oxides and fluorides",
   "The highest states appear where the most d electrons are available, and only "
   "with the most electronegative partners. Towards either end of the series the "
   "range narrows.",
   ex=("Find the oxidation state of Cr in K&#8322;Cr&#8322;O&#8327;.",
       "2(+1) + 2x &minus; 14 = 0.",
       "+6.")),
 F("KMnO&#8324; and K&#8322;Cr&#8322;O&#8327;",
   "MnO&#8324;&#8315; + 8H&#8314; + 5e&#8315; &rarr; Mn&sup2;&#8314;;  "
   "Cr&#8322;O&#8327;&sup2;&#8315; + 14H&#8314; + 6e&#8315; &rarr; 2Cr&sup3;&#8314;",
   "The two standard oxidants of the chapter. Dichromate is used in titrations "
   "because its solution is stable; permanganate is self-indicating.",
   ex=("Why does a permanganate titration need no indicator?",
       "The purple MnO&#8324;&#8315; is decolourised until the end point.",
       "It is self-indicating.")),
 F("What crystal field theory cannot do", "it does not predict the spectrochemical series",
   "CFT treats ligands as point charges, so it accounts for colour, magnetism and "
   "stability once &Delta; is known &mdash; but not why CO and CN&#8315; are "
   "strong-field, which needs &pi; bonding.",
   pyq=['2023-01-24/2/33'],
   ex=("Which of colour, magnetism and the spectrochemical series cannot CFT "
       "explain?",
       "The series is experimental; CFT accommodates but does not predict it.",
       "The order of the spectrochemical series.")),
 F("Lanthanoids and actinoids",
   "+3 dominates;  steady contraction;  actinoids radioactive with more states",
   "The 4f electrons are buried and shielded, so lanthanoid chemistry is very "
   "uniform. Ce&#8308;&#8314; and Eu&sup2;&#8314; are stable because they reach the "
   "empty and half-filled f configurations.",
   ex=("Why are Ce&#8308;&#8314; and Eu&sup2;&#8314; unusually stable?",
       "They reach 4f&#8304; and 4f&#8311;.",
       "Empty and half-filled f-subshell stability.")),
]

CH['Hydrogen and s-Block Elements'] = [
 F("Types of hydride",
   "ionic (s-block) &middot; covalent (p-block) &middot; metallic (d- and f-block)",
   "Ionic hydrides contain H&#8315;, a powerful base that liberates hydrogen from "
   "water. Groups 7&ndash;9 form almost no hydrides at all &mdash; the hydride gap.",
   ex=("What happens when NaH meets water?",
       "H&#8315; is a strong base.",
       "NaOH and hydrogen gas.")),
 F("Preparation of dihydrogen",
   "water gas C + H&#8322;O &rarr; CO + H&#8322;;  shift CO + H&#8322;O &rarr; CO&#8322; + H&#8322;",
   "The industrial route. The shift reaction uses an iron&ndash;copper catalyst to "
   "convert the carbon monoxide and win more hydrogen.",
   pyq=['2023-01-29/2/49'],
   ex=("Which catalyst is used for the water gas shift reaction?",
       "An iron&ndash;copper catalyst at about 673 K.",
       "Fe/Cu.")),
 F("Hydrogen peroxide",
   "volume strength = 11.2 &times; molarity;  open-book structure",
   "H&#8322;O&#8322; acts as both oxidising and reducing agent in either medium. It "
   "is stored in wax-lined dark bottles because light and alkali decompose it.",
   ex=("Find the molarity of '20 volume' hydrogen peroxide.",
       "M = 20/11.2.",
       "&asymp; 1.79 M.")),
 F("Group trends in s-block",
   "down the group: size and metallic and basic character rise, IE falls",
   "Solubility of the hydroxides rises down group 2 while that of the sulphates and "
   "carbonates falls. Lithium and beryllium are anomalous &mdash; small, strongly "
   "polarising, and noticeably covalent.",
   ex=("Why does LiNO&#8323; give Li&#8322;O while NaNO&#8323; gives NaNO&#8322;?",
       "Li&#8314; is small and strongly polarising, like Mg&sup2;&#8314;.",
       "The diagonal relationship with magnesium.")),
 F("Hard water and the industrial compounds",
   "temporary hardness boils off;  Solvay &rarr; Na&#8322;CO&#8323;;  "
   "plaster of Paris CaSO&#8324;&middot;&frac12;H&#8322;O",
   "Temporary hardness is bicarbonate; permanent hardness is sulphate and chloride "
   "and needs washing soda or ion exchange.",
   ex=("What is plaster of Paris and how is it made?",
       "Gypsum heated to about 393 K loses most of its water.",
       "CaSO&#8324;&middot;&frac12;H&#8322;O.")),
]

CH['p-Block Elements'] = [
 F("Inert pair effect", "down groups 13&ndash;15 the lower oxidation state becomes stable",
   "The ns&sup2; pair becomes increasingly reluctant to bond, so Tl&#8314;, "
   "Pb&sup2;&#8314; and Bi&sup3;&#8314; dominate and the higher states are strong "
   "oxidants.",
   ex=("Which is the stronger oxidising agent, Pb&#8308;&#8314; or Sn&#8308;&#8314;?",
       "The +4 state is less stable further down.",
       "Pb&#8308;&#8314;.")),
 F("Why nitrogen differs from its group",
   "no d orbitals, so the octet cannot expand",
   "NCl&#8325; does not exist though PCl&#8325; does; N&#8322; has a triple bond "
   "while phosphorus catenates into P&#8324;; NH&#8323; hydrogen bonds and "
   "PH&#8323; does not.",
   ex=("Why does NF&#8325; not exist while PF&#8325; does?",
       "Nitrogen has no available d orbitals.",
       "It cannot expand its octet.")),
 F("Acid strength of oxoacids", "rises with the oxidation state of the central atom",
   "More oxygens spread the anion's charge further. HClO &lt; HClO&#8322; &lt; "
   "HClO&#8323; &lt; HClO&#8324;, and the same logic orders the sulphur and "
   "nitrogen acids.",
   ex=("Arrange HClO, HClO&#8323; and HClO&#8324; by acid strength.",
       "Acidity rises with the oxidation state of Cl.",
       "HClO &lt; HClO&#8323; &lt; HClO&#8324;.")),
 F("Industrial processes",
   "contact (H&#8322;SO&#8324;, V&#8322;O&#8325;) &middot; Ostwald (HNO&#8323;, Pt/Rh) "
   "&middot; Haber (NH&#8323;, Fe)",
   "All three are equilibrium problems solved by Le Chatelier: high pressure where "
   "the moles fall, a moderate temperature as a compromise, and a catalyst to make "
   "that temperature workable.",
   ex=("Why is a moderate temperature used in the Haber process?",
       "The reaction is exothermic, so a low T favours yield but is too slow.",
       "A compromise between yield and rate.")),
 F("Shapes of xenon compounds",
   "XeF&#8322; linear &middot; XeF&#8324; square planar &middot; XeF&#8326; distorted octahedral",
   "Count the lone pairs: three, two and one respectively. That noble gases form "
   "compounds at all was the surprise that broke the octet dogma.",
   ex=("Why is XeF&#8324; square planar rather than tetrahedral?",
       "Six electron pairs, two of them lone, in an octahedral arrangement.",
       "The two lone pairs take the axial positions.")),
 F("Allotropes and anomalies",
   "O&#8322; against S&#8328; &middot; ozone bent with equal bonds &middot; "
   "Cl&ndash;Cl &gt; Br&ndash;Br &gt; F&ndash;F",
   "Oxygen's small molecules explain its low boiling point against sulphur's. "
   "Fluorine's bond is anomalously weak because the two small atoms' lone pairs "
   "repel.",
   pyq=['2025-01-24/1/2'],
   ex=("Why does sulphur melt far above oxygen?",
       "O&#8322; is a small molecule; S&#8328; is a large ring.",
       "Atomicity, and hence far stronger dispersion forces.")),
]

CH['Solid State and Surface Chemistry'] = [
 F("Counting atoms in a unit cell",
   "corner &#8539; &middot; face &frac12; &middot; edge &frac14; &middot; body centre 1",
   "Gives Z = 1 for simple cubic, 2 for body-centred and 4 for face-centred. "
   "Packing efficiencies are 52%, 68% and 74%.",
   fig='unit_cells',
   ex=("How many atoms per unit cell in fcc?",
       "8(&#8539;) + 6(&frac12;).",
       "4.")),
 F("Radius relations",
   "sc a = 2r;  bcc &radic;3 a = 4r;  fcc &radic;2 a = 4r",
   "Which body diagonal or face diagonal the atoms touch along is the whole "
   "derivation. From these the packing efficiency and the density follow.",
   ex=("A bcc metal has a = 4 &Aring;. Find the atomic radius.",
       "r = &radic;3 a/4.",
       "&asymp; 1.73 &Aring;.")),
 F("Density from the unit cell", "&rho; = ZM/(a&sup3;N_A)",
   "a must be in centimetres for &rho; in g/cm&sup3;, and a is almost always given "
   "in picometres &mdash; that conversion is where the marks go.",
   ex=("An fcc metal (M = 60) has a = 400 pm. Find &rho;.",
       "&rho; = 4(60)/((4&times;10&#8315;&#8312;)&sup3; &times; 6.022&times;10&sup2;&sup3;).",
       "&asymp; 6.2 g/cm&sup3;.")),
 F("Point defects",
   "Schottky: cation and anion vacancies, density falls;  "
   "Frenkel: ion moves to an interstice, density unchanged",
   "Schottky appears when the ions are of similar size (NaCl), Frenkel when they "
   "differ (AgCl). F-centres are anion vacancies holding electrons, and they colour "
   "the crystal.",
   ex=("Which defect lowers the density of a crystal?",
       "Only the one that removes ions altogether.",
       "Schottky.")),
 F("Voids and radius ratio",
   "octahedral N, tetrahedral 2N;  0.414&ndash;0.732 octahedral, 0.225&ndash;0.414 tetrahedral",
   "The radius ratio predicts which hole the smaller ion will sit in, and so the "
   "coordination number and the structure type.",
   ex=("A cation to anion radius ratio is 0.5. Which hole does it occupy?",
       "0.414&ndash;0.732.",
       "Octahedral, coordination number 6.")),
 F("Adsorption isotherms", "Freundlich x/m = k p&#8305;&#8260;&#8319;;  Langmuir monolayer",
   "Physisorption is weak, reversible, multilayer and falls with temperature; "
   "chemisorption is strong, specific, monolayer and first rises with temperature "
   "because it needs activation energy.",
   fig='adsorption_isotherm',
   ex=("Adsorption on charcoal falls as the temperature rises. Which kind is it?",
       "Only physisorption behaves that way throughout.",
       "Physisorption.")),
 F("Colloids and coagulation",
   "Tyndall effect;  Hardy&ndash;Schulze: higher charge coagulates better",
   "Lyophobic sols need a stabiliser and coagulate easily; lyophilic sols are "
   "reversible and self-stabilising. The Tyndall effect distinguishes a colloid "
   "from a true solution.",
   ex=("Which coagulates a negative sol best: NaCl, BaCl&#8322; or AlCl&#8323;?",
       "Hardy&ndash;Schulze &mdash; the highest positive charge.",
       "AlCl&#8323;.")),
]

CH['Isolation of Metals and Environmental Chemistry'] = [
 F("Concentration of the ore",
   "froth flotation (sulphides) &middot; magnetic separation &middot; leaching",
   "All physical. Froth flotation works because sulphide surfaces are preferentially "
   "wetted by oil; bauxite is leached with NaOH and gold with sodium cyanide.",
   ex=("Which method concentrates a sulphide ore?",
       "Sulphide surfaces are wetted by oil rather than water.",
       "Froth flotation.")),
 F("Roasting and calcination",
   "roasting: sulphide + O&#8322; in excess air;  calcination: carbonate or hydroxide in limited air",
   "Both convert the ore to the oxide, which is easier to reduce. Swapping the two "
   "is the standard error &mdash; roasting needs oxygen, calcination does not.",
   ex=("Which process would you use on ZnCO&#8323;?",
       "A carbonate, heated in limited air.",
       "Calcination.")),
 F("Ellingham diagram", "the metal whose line lies lower reduces the oxide above it",
   "Carbon's line slopes downward, so above a certain temperature it can reduce "
   "almost anything &mdash; but not alumina or magnesia, which is why those metals "
   "are won electrolytically.",
   ex=("Why is aluminium not extracted by carbon reduction?",
       "The Al&#8322;O&#8323; line lies below carbon's at every practical "
       "temperature.",
       "Carbon cannot reduce alumina; electrolysis is used.")),
 F("Refining methods",
   "zone refining (Si, Ge) &middot; Mond (Ni via the carbonyl) &middot; van Arkel (Ti, Zr via the iodide)",
   "Zone refining relies on impurities preferring the melt; Mond and van Arkel both "
   "form a volatile compound that is then decomposed to leave the pure metal.",
   ex=("Which method purifies germanium for semiconductors?",
       "Extreme purity, and impurities prefer the molten zone.",
       "Zone refining.")),
 F("Pollution measures",
   "BOD &lt; 5 ppm clean;  classical smog reducing;  photochemical smog oxidising",
   "Classical smog is cold, damp, smoke and SO&#8322;; photochemical smog is warm, "
   "sunny, NO&#8322;, ozone and PAN. CFCs destroy stratospheric ozone through "
   "chlorine radicals.",
   ex=("A water sample has BOD 20 ppm. Is it clean?",
       "Clean water is below about 5 ppm.",
       "No &mdash; heavily polluted.")),
]

CH['Hydrocarbons'] = [
 F("Markovnikov's rule and the peroxide effect",
   "H adds to the carbon with more H;  with peroxide and HBr only, the reverse",
   "The ionic route goes through the more stable carbocation. Peroxides switch the "
   "mechanism to free radicals and reverse the outcome &mdash; but for HBr alone.",
   ex=("What is the major product when HBr adds to propene with peroxide present?",
       "Anti-Markovnikov, radical mechanism.",
       "1-Bromopropane.")),
 F("Named alkane and alkene reactions",
   "Wurtz &middot; Kolbe electrolysis &middot; hydroboration&ndash;oxidation &middot; ozonolysis",
   "Wurtz and Kolbe both couple two alkyl groups, so they give symmetrical alkanes. "
   "Hydroboration gives the anti-Markovnikov alcohol by syn addition; ozonolysis "
   "locates a double bond by cutting it into two carbonyls.",
   ex=("An alkene gives only propanone on ozonolysis. Identify it.",
       "Both halves are the same.",
       "2,3-dimethylbut-2-ene.")),
 F("Aromaticity &mdash; Huckel's rule",
   "planar, cyclic, fully conjugated, (4n + 2)&pi; electrons",
   "That extra stability is why benzene substitutes rather than adds, and why it "
   "will not decolourise bromine water or Baeyer's reagent despite three formal "
   "double bonds.",
   ex=("Is cyclobutadiene aromatic?",
       "4 &pi; electrons is 4n, not 4n + 2.",
       "No &mdash; antiaromatic and very unstable.")),
 F("Directing effects",
   "activating groups direct o/p;  deactivating direct m;  halogens deactivate yet direct o/p",
   "An electron-donating substituent raises the electron density most at the ortho "
   "and para positions. Halogens are the exception because they are &minus;I but +M.",
   fig='benzene_directing',
   ex=("Where does nitration of chlorobenzene occur?",
       "Halogens are &minus;I but +M.",
       "Mainly ortho and para.")),
 F("Terminal alkyne acidity", "gives a precipitate with ammoniacal AgNO&#8323; or Cu&#8322;Cl&#8322;",
   "The sp carbon holds its electrons tightly, so the terminal hydrogen is weakly "
   "acidic. This is the standard way to tell 1-butyne from 2-butyne.",
   ex=("How would you distinguish but-1-yne from but-2-yne?",
       "Only the terminal alkyne has an acidic hydrogen.",
       "Ammoniacal AgNO&#8323; gives a precipitate with but-1-yne only.")),
]

CH['States of Matter'] = [
 F("Ideal gas equation and Dalton's law",
   "pV = nRT;  p_total = &Sigma;p&#8341;;  p&#8341; = x&#8341;p_total",
   "R is 0.0821 L atm/K/mol or 8.314 J/K/mol &mdash; choose by the units of the "
   "answer wanted. Partial pressures add because the molecules do not interact.",
   ex=("2 mol of gas at 300 K occupy 10 L. Find p in atm.",
       "p = nRT/V = 2(0.0821)(300)/10.",
       "&asymp; 4.93 atm.")),
 F("Graham's law of diffusion", "r &prop; 1/&radic;M at the same T and p",
   "The lighter gas effuses faster. Note that 'time taken' goes the other way, "
   "which is where the slips happen.",
   ex=("Compare the rates of effusion of H&#8322; and O&#8322;.",
       "r &prop; 1/&radic;M: &radic;(32/2).",
       "Hydrogen is 4 times faster.")),
 F("van der Waals equation",
   "(p + an&sup2;/V&sup2;)(V &minus; nb) = nRT",
   "'a' corrects for intermolecular attraction and 'b' for the volume the molecules "
   "themselves occupy. A larger 'a' means a higher critical temperature and easier "
   "liquefaction.",
   ex=("Which gas is easier to liquefy, one with a large 'a' or a small one?",
       "'a' measures attraction.",
       "The larger 'a'.")),
 F("Compressibility factor", "Z = pV/nRT",
   "Z = 1 for an ideal gas. Below 1 the attractions dominate; above 1 the molecular "
   "volume does. At very high pressure every gas has Z &gt; 1.",
   ex=("At very high pressure, is Z greater or less than 1?",
       "The finite-volume term takes over.",
       "Greater than 1.")),
 F("Critical constants",
   "T_c = 8a/27Rb;  p_c = a/27b&sup2;;  V_c = 3b;  T_B = a/Rb",
   "Above the critical temperature a gas cannot be liquefied however great the "
   "pressure. At the Boyle temperature a real gas behaves ideally over a wide "
   "pressure range.",
   ex=("Why can oxygen not be liquefied at room temperature by pressure alone?",
       "Its critical temperature is 155 K.",
       "Room temperature is above T_c.")),
]

CH['Haloalkanes and Haloarenes'] = [
 F("SN2 mechanism",
   "one step, bimolecular, inversion;  CH&#8323;X &gt; 1&deg; &gt; 2&deg; &gt; 3&deg;",
   "The nucleophile pushes in as the halide leaves, so the centre turns inside out "
   "&mdash; the Walden inversion. Steric crowding blocks it, which is why tertiary "
   "halides do not react this way.",
   fig='sn1_sn2',
   ex=("Which reacts faster with OH&#8315; by SN2, 1-bromobutane or "
       "2-bromo-2-methylpropane?",
       "SN2 is blocked by crowding.",
       "1-Bromobutane.")),
 F("SN1 mechanism",
   "two steps via a carbocation, rate &prop; [RX] only;  3&deg; &gt; 2&deg; &gt; 1&deg;",
   "The flat carbocation can be attacked from either face, so the product "
   "racemises. Polar protic solvents favour SN1; polar aprotic ones favour SN2.",
   ex=("Why does an SN1 reaction racemise the product?",
       "The intermediate carbocation is planar.",
       "The nucleophile attacks either face equally.")),
 F("Reactivity of the halide", "R&ndash;I &gt; R&ndash;Br &gt; R&ndash;Cl &gt; R&ndash;F",
   "Set by the C&ndash;X bond strength, not by electronegativity. The weakest bond "
   "breaks most readily, so iodide is the best leaving group.",
   ex=("Which is the best leaving group among the halides?",
       "The weakest C&ndash;X bond.",
       "Iodide.")),
 F("Why aryl halides resist substitution",
   "partial double bond character, sp&sup2; carbon, ring repels the nucleophile",
   "Chlorobenzene needs the Dow process at 623 K and 300 atm, unless strong "
   "electron-withdrawing groups sit ortho or para to the halogen.",
   ex=("Why does chlorobenzene not react with aqueous NaOH at room temperature?",
       "Resonance gives the C&ndash;Cl bond partial double-bond character.",
       "The bond is too strong.")),
 F("Named halide reactions",
   "Finkelstein (NaI/acetone) &middot; Swarts (AgF) &middot; Sandmeyer (ArN&#8322;&#8314; + CuX)",
   "Finkelstein works because NaCl and NaBr are insoluble in acetone and precipitate, "
   "pulling the equilibrium over. Sandmeyer is the only practical route to an aryl "
   "halide from an amine.",
   ex=("How would you convert 1-chlorobutane to 1-iodobutane?",
       "NaI in dry acetone; NaCl precipitates.",
       "Finkelstein reaction.")),
 F("Grignard reagents", "R&ndash;MgX, destroyed by any acidic hydrogen",
   "A powerful carbanion source that reacts instantly with water, alcohols, amines "
   "or a terminal alkyne. That is why the ether must be scrupulously dry &mdash; "
   "and it is a way to count active hydrogens.",
   ex=("What happens when ethylmagnesium bromide meets water?",
       "The carbanion takes a proton.",
       "Ethane forms and the reagent is wasted.")),
]

CH['Practical and Analytical Chemistry'] = [
 F("Group separation in qualitative analysis",
   "I dil. HCl &middot; II H&#8322;S/acid &middot; III NH&#8324;OH/NH&#8324;Cl &middot; "
   "IV H&#8322;S/alkaline &middot; V (NH&#8324;)&#8322;CO&#8323;",
   "The scheme works by controlling [S&sup2;&#8315;]. In acid the common ion effect "
   "keeps it low, so only the least soluble sulphides come down; in ammoniacal "
   "solution it is far higher.",
   ex=("Why is H&#8322;S passed in acid for group II but alkali for group IV?",
       "Acid suppresses the ionisation of H&#8322;S.",
       "To control [S&sup2;&#8315;] so only the right sulphides precipitate.")),
 F("Confirmatory tests",
   "brown ring &rarr; nitrate &middot; Prussian blue &rarr; nitrogen &middot; "
   "Nessler &rarr; ammonium",
   "The brown ring is the [Fe(H&#8322;O)&#8325;NO]&sup2;&#8314; complex formed at "
   "the junction of the layers, which is why it must be added carefully down the "
   "side of the tube.",
   ex=("A solution gives a brown ring with FeSO&#8324; and conc. H&#8322;SO&#8324;. "
       "What does it contain?",
       "The ring is the nitroso complex.",
       "Nitrate.")),
 F("Flame and bead colours",
   "Na golden yellow &middot; K lilac &middot; Ca brick red &middot; Ba apple green;  "
   "borax bead Cu blue, Cr green, Co blue, Mn violet",
   "Flame colours come from electronic transitions in the excited atom; the bead "
   "test forms a coloured metaborate. Both are quick, and both are asked as "
   "one-mark recall.",
   ex=("An unknown salt gives an apple-green flame. Which metal is present?",
       "Characteristic flame colour.",
       "Barium.")),
 F("Chromatography", "R_f = distance moved by solute / by the solvent front",
   "Always between 0 and 1, and characteristic of the compound in a given solvent "
   "system. A more polar compound sticks to the plate and has a lower R_f.",
   ex=("A spot moves 3 cm while the solvent front moves 6 cm. Find R_f.",
       "3/6.",
       "0.5.")),
]
